"""Verify released JSONL and restore training order when licensed original rows are available."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

def sha(data):
    return hashlib.sha256(data).hexdigest()

def check_archive(archive, digest=None):
    if digest:
        with archive.open("rb") as f:
            assert hashlib.file_digest(f, "sha256").hexdigest() == digest, "archive digest mismatch"
    with ZipFile(archive) as z:
        sums=json.loads(z.read("members.json"))
        assert set(z.namelist()) == set(sums) | {"members.json"}
        for name, expected in sums.items():
            assert sha(z.read(name)) == expected, name
        receipt=json.loads(z.read("dataset.json"))
        rows=z.read("train.jsonl").splitlines(keepends=True)
        index=[json.loads(s) for s in z.read("ordered-index.jsonl").splitlines()]
        assert len(index)==receipt["training_rows_original"] and len(rows)==receipt["training_rows_in_archive"]
        visible={r["id"]:r["line_sha256"] for r in index if r["included"]}
        assert len(visible)==len(rows) and len(set(q["id"] for q in index))==len(index)
        assert [json.loads(b)["id"] for b in rows]==list(visible)
        assert all(sha(b)==visible[json.loads(b)["id"]] for b in rows)
        assert sha(b"".join(rows))==receipt["train_jsonl_archive_sha256"]
        if len(rows)==len(index):assert sha(b"".join(rows))==receipt["train_jsonl_original_sha256"]
        if "validation.jsonl" in sums:
            val=z.read("validation.jsonl")
            assert len(val.splitlines())==receipt["validation_rows"] and sha(val)==receipt["validation_sha256"]
        return receipt,index,rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("archive",type=Path)
    parser.add_argument("--index",type=Path,help="release-index.json checked into the repository")
    parser.add_argument("--supplement",type=Path,help="original JSONL from an authorized copy, original line encoding")
    parser.add_argument("--output",type=Path,help="write the restored, hash-verified complete JSONL")
    args=parser.parse_args()
    digest=None
    if args.index:
        files=json.loads(args.index.read_bytes())["versions"]
        digest=next(r["asset_sha256"] for r in files if r["asset"]==args.archive.name)
    receipt,index,rows=check_archive(args.archive,digest)
    if bool(args.supplement)!=bool(args.output):
        parser.error("--supplement and --output must be supplied together")
    if args.supplement:
        records={json.loads(b)["id"]:b for b in rows}
        for b in args.supplement.read_bytes().splitlines(keepends=True):
            records.setdefault(json.loads(b)["id"],b)
        restored=[]
        for r in index:
            b=records.get(r["id"])
            if b is None or sha(b)!=r["line_sha256"]:raise ValueError("Missing or different original row: "+r["id"])
            restored.append(b)
        data=b"".join(restored)
        assert sha(data)==receipt["train_jsonl_original_sha256"]
        with args.output.open("xb") as output:output.write(data)
    print(f'{receipt["version"]}: {len(rows)} distributed / {len(index)} training rows; verified')

if __name__=="__main__":main()
