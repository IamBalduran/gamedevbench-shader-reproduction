"""Restore optional private dependencies from a locally owned original benchmark checkout."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("destination", type=Path)
parser.add_argument("--verify-only",action="store_true")
args=parser.parse_args()
source=args.source.resolve()
destination=args.destination.resolve()
if source==destination or source in destination.parents or destination in source.parents:
    parser.error("Source and destination must be separate non-nested directories.")
manifest=json.loads(Path(__file__).with_name("restore-manifest.json").read_bytes())
def safe(root,key):
    path=(root/key).resolve()
    if root not in path.parents:
        raise ValueError("Out-of-scope path")
    return path
def matches(path,record):
    return path.is_file() and path.stat().st_size==record["bytes"] and hashlib.sha256(path.read_bytes()).hexdigest()==record["sha256"]
records=manifest["files"]
errors=[]
for r in records:
    origin=safe(source,r["path"])
    target=safe(destination,r["path"])
    if not matches(origin,r):
        errors.append(r["path"])
    elif target.exists() and not matches(target,r):
        errors.append(r["path"]+" (destination differs)")
if errors:
    raise SystemExit("Missing or modified files: "+str(len(errors))+"\n"+"\n".join(errors[:30]))
if not args.verify_only:
    for r in records:
        target=safe(destination,r["path"])
        if target.exists():continue
        target.parent.mkdir(parents=True,exist_ok=True)
        with safe(source,r["path"]).open("rb") as src, target.open("xb") as dst:
            shutil.copyfileobj(src,dst)
        if not matches(target,r):raise RuntimeError("Copy verification failed: "+r["path"])
print("Verified",len(records),"original files.")
