"""Rebuild the original supervised token arrays from a complete, hash-matched JSONL."""
import argparse
from array import array
import hashlib
import json
from pathlib import Path
import tempfile

import numpy as np
from repair_encoding import baseline, encode_turns

HERE=Path(__file__).resolve().parent

def encode(version,source,snapshot,output):
    manifest=json.loads((HERE/version/"input-manifest.json").read_bytes())
    expected=manifest.get("train_jsonl_sha256") or manifest["source_sha256"]["train.jsonl"]
    if baseline.file_hash(source)!=expected:
        raise ValueError("Input JSONL differs from the complete training snapshot; see datasets/README.md.")
    if output.exists():
        raise FileExistsError(f"Output already exists: {output}")
    tok=baseline.load_tokenizer(snapshot)
    ids=array("i");labels=array("i");offsets=array("q",[0]);names=[]
    for row in baseline.read_rows(source):
        if version=="round1-balanced":
            x,y,_,_=baseline.encode(row,tok)
        else:
            if version=="round3-spec":
                real_repair=sum(m["role"]=="assistant" for m in row["messages"])==2
                row={**row,"record_type":"repair" if real_repair else "single"}
            x,y,_,_=encode_turns(row,tok)
        if len(x)>8192 or len(x)!=len(y) or x[-1]!=y[-1] or y[-1]!=baseline.EOS:
            raise ValueError("Incorrect supervised token boundary: "+row["id"])
        ids.extend(x);labels.extend(y);offsets.append(len(ids));names.append(row["id"])
    vectors={"input_ids":np.asarray(ids,dtype="<i4"),"labels":np.asarray(labels,dtype="<i4"),"offsets":np.asarray(offsets,dtype="<i8")}
    fingerprints=json.loads((HERE/"source-digests.json").read_bytes())[version]["original_arrays"]
    for name,vector in vectors.items():
        if hashlib.sha256(vector.tobytes()).hexdigest()!=fingerprints[name]["sha256"]:
            raise ValueError("Reconstructed array differs from the training kit: "+name)
    if len(names)!=manifest["rows"] or int(np.count_nonzero(vectors["labels"]!=-100))!=manifest["supervised_tokens"]:
        raise ValueError("Unexpected row or supervised token count")
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        stage=Path(tmp)/"verified";stage.mkdir()
        records="".join(json.dumps(name,ensure_ascii=False)+"\n" for name in names)
        (stage/"train-ids.jsonl").write_bytes(records.encode("utf8"))
        if baseline.file_hash(stage/"train-ids.jsonl")!=manifest["train_ids_sha256"]:
            raise ValueError("Row order differs from the training kit")
        np.savez_compressed(stage/"train.npz",**vectors)
        new_digest=baseline.file_hash(stage/"train.npz")
        # ZIP/DEFLATE may differ by library version despite identical token arrays.
        if manifest["train_npz_sha256"]!=new_digest:
            manifest["train_npz_sha256"]=new_digest
            if "train_npz_bytes" in manifest:manifest["train_npz_bytes"]=(stage/"train.npz").stat().st_size
            (stage/"manifest.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding="utf8")
        else:
            (stage/"manifest.json").write_bytes((HERE/version/"input-manifest.json").read_bytes())
        stage.replace(output)
    print(f"{version}: {len(names)} rows, {manifest['supervised_tokens']} supervised tokens; all array digests match.")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("version",choices=sorted(json.loads((HERE/"source-digests.json").read_bytes())))
    for arg in ("source","snapshot","output"):parser.add_argument("--"+arg,type=Path,required=True)
    args=parser.parse_args()
    encode(args.version,args.source,args.snapshot,args.output)
