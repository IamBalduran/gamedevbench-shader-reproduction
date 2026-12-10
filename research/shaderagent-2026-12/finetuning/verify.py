"""Offline verification of metadata, recorded submissions, images and summary counts."""
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def lines(path):
    return [json.loads(s) for s in path.read_bytes().splitlines() if s.strip()]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = set()

    def handle_starttag(self, tag, attrs):
        self.targets.update(value for name, value in attrs if name in ("href", "src") and value)


def verify():
    manifest = ROOT / "MANIFEST.sha256"
    for row in manifest.read_text(encoding="utf8").splitlines():
        expected, name = row.split("  ", 1)
        assert digest(ROOT / name) == expected, name
    for page in ROOT.glob("*.html"):
        html = Links()
        html.feed(page.read_text(encoding="utf8"))
        for url in html.targets:
            path = urlsplit(url)
            if not path.scheme and path.path:
                assert (page.parent / unquote(path.path)).is_file(), url
    summary = json.loads((ROOT / "scores/summary.json").read_bytes())
    for panel, group in summary.items():
        counts = Counter()
        tasks = {row["id"] for row in lines(ROOT / "tasks" / (panel + ".jsonl"))}
        for row in lines(ROOT / "scores" / (panel + ".jsonl")):
            assert row["id"] in tasks
            assert digest(ROOT / row["code"]) == row["answer_sha256"]
            if row.get("image"):
                image = ROOT / row["image"]
                assert image.stem == digest(image)
            if row.get("trials"):
                assert row["passed"] == all(t["pass"] for t in row["trials"])
            key = row["model"], row["stage"]
            counts[key, "tasks"] += 1
            counts[key, "rendered"] += bool(row["rendered"])
            counts[key, "passed"] += bool(row["passed"])
        for arm, stages in group.items():
            for stage, stats in stages.items():
                for metric, expected in stats.items():
                    assert counts[(arm, stage), metric] == expected, (panel, arm, stage, metric)
    for batch in json.loads((ROOT / "data-index/manifest.json").read_bytes()):
        path = ROOT / batch["index"]
        assert len(lines(path)) == batch["rows"] and digest(path) == batch["index_sha256"]
    print("OK: package hashes, local HTML links, model answers, GPU images, dataset indexes and scores.")


if __name__ == "__main__":
    verify()
