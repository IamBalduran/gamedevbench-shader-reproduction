"""Re-encode the frozen shader training release for Qwen2.5-Coder-7B-Instruct."""
import argparse
from array import array
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

import numpy as np

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent.parent
WORKSPACE = BENCH.parent.parent
MODEL = "Qwen/Qwen2.5-Coder-7B-Instruct"
REVISION = "c03e6d358207e414f1eca0bb1891e29f1db0e242"
TOKENIZER_FILES = {
    "merges.txt": "599bab54075088774b1733fde865d5bd747cbcc7a547c5bc12610e874e26f5e3",
    "vocab.json": "ca10d7e9fb3ed18575dd1e277a2579c16d108e32f27439684afa0e10b1440910",
    "tokenizer.json": "c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539",
    "tokenizer_config.json": "959e7f1d9a1b7641a6d6ce05ca97b75c7894fcb66cbe5a040406458fb1128ee4",
}
SOURCE_SHA = {
    "train.jsonl": "129fb7ce394681b8aeb8d7ccb8b00c6bbb4b40ac07956a67c6312009fc65f622",
    "validation.jsonl": "f95b31cf2f862b4151ddfffea02565f17a542907a71947e4cbde096f008e6a45",
    "smoke9.prompts.jsonl": "2cfd0604a6bd14fea6151b15002ce1a5b8968980c5927ee357bd7f129871e79b",
}
IGNORE = -100
EOS = 151645
GRAPH = re.compile(r"(?ms)^@@ scene\.json[ \t]*\n(\s*\{.*?\})(?=\s*\n@@ )")
COMMENTS = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)
CODE_TOKENS = re.compile(r"[A-Za-z_]\w*|(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?|[^\s]")


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def file_hash(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def digest(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def read_rows(path):
    with path.open(encoding="utf8") as stream:
        for line in stream:
            if line.strip():
                yield json.loads(line)


def signature(row):
    messages = row["messages"]
    question = json.dumps(messages[:-1], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    answer = messages[-1]["content"]
    normalized = " ".join(CODE_TOKENS.findall(COMMENTS.sub("", answer)))
    return {
        "id": row["id"],
        "task_id": row["task_id"],
        "family": row["family"],
        "source_group": row["source_group"],
        "prompt_sha256": digest(question),
        "code_sha256": digest(answer),
        "normalized_code_sha256": digest(normalized),
    }


def heldout_signatures(validation, smoke):
    full = {r["id"]: r for r in read_rows(validation)}
    smoke_rows = list(read_rows(smoke))
    require(len(full) == 180 and len(smoke_rows) == len({r["id"] for r in smoke_rows}) == 9, "Wrong held-out cardinality")
    for r in smoke_rows:
        require(full[r["id"]]["messages"][:-1] == r["messages"], "Smoke prompt differs from release: " + r["id"])
    groups = {"smoke9": [full[r["id"]] for r in smoke_rows], "validation180": list(full.values())}
    output = {}
    for name, rows in groups.items():
        sigs = [signature(r) for r in rows]
        output[name] = {key: {s[key] for s in sigs} for key in sigs[0]}
    return output


def load_tokenizer(snapshot):
    for name, expected in TOKENIZER_FILES.items():
        require(file_hash(snapshot/name) == expected, "Unexpected upstream tokenizer: " + name)
    require(not (snapshot/"chat_template.jinja").exists() and not (snapshot/"chat_templates").exists(),
            "Unexpected chat template override")
    try:
        from transformers import AutoTokenizer
    except ModuleNotFoundError:
        runtime = WORKSPACE/"tmp/qwen35-autodl/local-runtime"
        if not runtime.is_dir():
            raise
        sys.path.insert(0, str(runtime))
        from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(snapshot, local_files_only=True, trust_remote_code=False)
    require(tokenizer.is_fast and tokenizer.eos_token_id == EOS and tokenizer.pad_token_id == 151643,
            "Unexpected tokenizer protocol")
    return tokenizer


def encode(row, tokenizer):
    messages = row["messages"]
    roles = [m["role"] for m in messages]
    require(roles in (["user", "assistant"], ["system", "user", "assistant"]), "Unsupported turns: " + row["id"])
    answer = messages[-1]["content"]
    require(isinstance(answer, str) and answer.strip(), "Empty target: " + row["id"])
    prefix = tokenizer.apply_chat_template(messages[:-1], tokenize=False, add_generation_prompt=True)
    full = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=False)
    require(full == prefix + answer + "<|im_end|>\n", "Template boundary mismatch: " + row["id"])
    # Encode the canonical full text for the actual model. Offsets are character
    # spans in the same string (including Chinese), not UTF-8 byte offsets.
    parsed = tokenizer.backend_tokenizer.encode(full, add_special_tokens=False)
    ids = parsed.ids
    offsets = parsed.offsets
    end = len(prefix) + len(answer)
    require(ids[-2:] == [EOS, 198] and offsets[-2] == (end, end+len("<|im_end|>")),
            "Invalid target terminator: " + row["id"])
    ids = ids[:-1]  # The next turn's separator has no training target.
    prefix_ids = tokenizer.backend_tokenizer.encode(prefix, add_special_tokens=False).ids
    before = len(prefix_ids)
    require(ids[:before] == prefix_ids and offsets[before][0] == len(prefix) and offsets[before-1][1] <= len(prefix),
            "Prompt boundary inside a token: " + row["id"])
    supervised = ids[before:-1]
    require(not ({151643, 151644, EOS} & set(supervised)) and
            tokenizer.decode(supervised, skip_special_tokens=False, clean_up_tokenization_spaces=False) == answer,
            "Assistant decoding differs from the released GLSL: " + row["id"])
    labels = [IGNORE] * before + ids[before:]
    masked = 0
    if "scene.json" in row.get("labels", {}).get("provided_files", []):
        matches = list(GRAPH.finditer(answer))
        require(len(matches) == 1, "Missing or ambiguous supplied graph: " + row["id"])
        lo, hi = (len(prefix)+x for x in matches[0].span(1))
        for index in range(before, len(ids)-1):
            start, stop = offsets[index]
            if start < hi and stop > lo:
                labels[index] = IGNORE
                masked += 1
        require(masked > 0, "Supplied graph was not masked: " + row["id"])
    require(labels[-1] == EOS and before > 0 and len(ids) <= 16384, "Context or EOS error: " + row["id"])
    return ids, labels, before, masked


def prepare(snapshot, release, smoke, dest):
    for name, path in (("train.jsonl", release/"train.jsonl"), ("validation.jsonl", release/"validation.jsonl"),
                       ("smoke9.prompts.jsonl", smoke)):
        require(file_hash(path) == SOURCE_SHA[name], "Unrecognized release input: " + str(path))
    heldout = heldout_signatures(release/"validation.jsonl", smoke)
    tokenizer = load_tokenizer(snapshot)
    tokens, labels, offsets = array("i"), array("i"), array("q", [0])
    require(tokens.itemsize == 4 and offsets.itemsize == 8, "Unsupported array representation")
    row_ids = []
    seen = set()
    domains, kinds, rights, ai_marks = (Counter() for _ in range(4))
    supervised = masked_tokens = masked_rows = 0
    for row in read_rows(release/"train.jsonl"):
        rid = row["id"]
        require(row["split"] == "train" and rid not in seen, "Duplicate or wrong split: " + rid)
        seen.add(rid)
        sig = signature(row)
        for scope, groups in heldout.items():
            for k, values in groups.items():
                require(sig[k] not in values, f"Train/{scope} overlap on {k}: {rid}")
        require(not row.get("exclude_ai") and row.get("ai_status") in
                (None, "no_explicit_restriction_identified_in_snapshot", "no_restriction_found"),
                "Unreviewed AI restriction field: " + rid)
        ids, target, before, masked = encode(row, tokenizer)
        tokens.extend(ids)
        labels.extend(target)
        offsets.append(len(tokens))
        row_ids.append(rid)
        supervised += len(ids) - before - masked
        masked_tokens += masked
        masked_rows += bool(masked)
        domains[row["domain"]] += 1
        kinds[row["kind"]] += 1
        rights[row["rights"]] += 1
        ai_marks[str(row.get("ai_status"))] += 1
    require(len(row_ids) == 10240 and masked_rows == 48, "Incomplete release or historical masking")
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest) as work:
        temp = Path(work)
        arrays = {"input_ids": np.frombuffer(tokens,dtype=np.int32), "labels": np.frombuffer(labels,dtype=np.int32),
                  "offsets": np.frombuffer(offsets,dtype=np.int64)}
        np.savez_compressed(temp/"train.npz", **arrays)
        with np.load(temp/"train.npz",allow_pickle=False) as saved:
            require(set(saved.files) == set(arrays), "Unexpected NPZ field")
            for key, value in arrays.items():
                require(np.array_equal(saved[key],value), "NPZ round trip differs: " + key)
        lengths = np.diff(arrays["offsets"])
        effective = arrays["labels"]
        require(int(np.count_nonzero(effective != IGNORE)) == supervised and
                np.all(effective[arrays["offsets"][1:]-1] == EOS), "Recomputed target count or EOS differs")
        (temp/"train-ids.jsonl").write_bytes("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in row_ids).encode("utf8"))
        import transformers
        import tokenizers
        manifest = dict(
            schema_version=1, model=MODEL, revision=REVISION, rows=len(row_ids), split="train",
            train_npz_sha256=file_hash(temp/"train.npz"), train_ids_sha256=file_hash(temp/"train-ids.jsonl"),
            train_npz_bytes=(temp/"train.npz").stat().st_size,
            source_sha256=SOURCE_SHA, tokenizer_sha256=TOKENIZER_FILES,
            transformers_version=transformers.__version__, tokenizers_version=tokenizers.__version__,
            input_tokens=len(tokens), supervised_tokens=supervised, ignore_index=IGNORE, eos_token_id=EOS,
            pad_token_id=151643, truncations=0, supplied_manifest_masked_rows=masked_rows,
            supplied_manifest_masked_tokens=masked_tokens, lengths=dict(
                minimum=int(lengths.min()),p50=int(np.percentile(lengths,50,method="higher")),
                p95=int(np.percentile(lengths,95,method="higher")),p99=int(np.percentile(lengths,99,method="higher")),
                maximum=int(lengths.max()),over_4096=int((lengths>4096).sum()),over_8192=int((lengths>8192).sum())),
            holdout_overlaps={scope:{key:0 for key in groups} for scope,groups in heldout.items()},
            split_policy="9 families withheld; smoke9 is an exact prompt subset of validation180. Shared short GLSL helpers are possible.",
            source_domains=domains, task_kinds=kinds, source_rights=rights, recorded_ai_marks=ai_marks,
            scope="Private project research per source ledger. Includes noncommercial and ambiguous-license items; no public or commercial redistribution grant inferred.",
            loss_policy="Native chat template; supervise final assistant tokens and EOS only. Supplied scene.json content is masked. No truncation or padding.",
        )
        (temp/"manifest.json").write_bytes((json.dumps(manifest,ensure_ascii=False,indent=2)+"\n").encode("utf8"))
        for name in ("train.npz","train-ids.jsonl","manifest.json"):
            os.replace(temp/name,dest/name)
    print(json.dumps(manifest,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--snapshot",type=Path,default=WORKSPACE/"tmp/glsl-qlora-pilot/base")
    ap.add_argument("--release",type=Path,default=BENCH/"results/round1-balanced")
    ap.add_argument("--smoke",type=Path,default=BENCH/"results/round1-baseline/smoke9.prompts.jsonl")
    ap.add_argument("--output",type=Path,default=WORKSPACE/"tmp/qwen25-round1-sft/data")
    args=ap.parse_args()
    prepare(args.snapshot,args.release,args.smoke,args.output)
