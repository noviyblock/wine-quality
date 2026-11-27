"""Verify remote recovery in fresh clones without a shared DVC cache."""

import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DVC = ROOT / ".venv/bin/dvc"
REMOTE = ROOT.parent / "wine-quality-dvc-remote"


def run(args, cwd):
    result = subprocess.run(args, cwd=cwd, check=True, text=True, capture_output=True)
    print("$", " ".join(map(str, args)), flush=True)
    print(result.stdout, end="", flush=True)


def main():
    hashes = []
    for tag, expected in [("data-v1", 1599), ("data-v2", 1359)]:
        with tempfile.TemporaryDirectory(prefix="wine-restore-") as directory:
            clone = Path(directory) / "repo"
            run(["git", "clone", "--quiet", "--branch", tag, str(ROOT), str(clone)], ROOT)
            run([str(DVC), "remote", "modify", "--local", "local", "url", str(REMOTE)], clone)
            assert not (clone / ".dvc/cache").exists()
            assert not (clone / "data/raw/winequality-red.csv").exists()
            run([str(DVC), "pull"], clone)
            run([str(DVC), "status"], clone)
            summary = json.loads((clone / "data/processed/summary.json").read_text())
            assert summary["output_rows"] == expected
            digest = hashlib.sha256((clone / "data/processed/wine.csv").read_bytes()).hexdigest()
            hashes.append(digest)
            print(tag, json.dumps(summary), "sha256=" + digest, flush=True)
    assert hashes[0] != hashes[1]
    print("PASS: both versions restored from remote into empty caches")


if __name__ == "__main__":
    main()
