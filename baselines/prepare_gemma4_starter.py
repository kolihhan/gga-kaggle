"""Prepare a private-only copy of a pinned official notebook; does not call Kaggle."""
import argparse
import hashlib
import json
import pathlib
import re
import sys

EXPECTED_SHA = "fd17da8dcd6e48813f12d1d2a20465db44f707763766851d0be98cbf316e3558"
MODEL = "google/gemma-4/Other/gemma-4-31b-it-qat-w4a16-ct/2"
GAMES = ("asteroid_capitalist", "blarglike", "cavebots", "off_line")
PATTERN = re.compile(r"(?m)^GAME\s*=\s*['\"](?:asteroid_capitalist|blarglike|cavebots|off_line)['\"][^\r\n]*")
GUARD = '''
import os
if os.environ.get("KAGGLE_IS_COMPETITION_RERUN"):
    raise RuntimeError("Private development notebook only; do not submit this version")
'''
def read_source(cell):
    return "".join(cell["source"])

def prepare(pulled, target, owner, game):
    if not re.fullmatch(r"[a-zA-Z0-9_]{1,40}", owner) or game not in GAMES:
        raise ValueError("Invalid Kaggle owner or public sample")
    actual = json.loads((pulled / "kernel-metadata.json").read_text())
    expected = {"competition_sources": ["generalist-gaming-agent"],
                "model_sources": [MODEL],
                "machine_shape": "NvidiaRtxPro6000",
                "dataset_sources": [], "kernel_sources": []}
    for key, value in expected.items():
        if actual.get(key) != value:
            raise ValueError(f"Pinned notebook metadata mismatch for {key}")
    if actual.get("enable_gpu") not in (True, "true") or actual.get("enable_internet") not in (False, "false"):
        raise ValueError("Pinned notebook runtime flags mismatched")
    source = (pulled / pathlib.Path(actual["code_file"]).name).read_bytes()
    if hashlib.sha256(source).hexdigest() != EXPECTED_SHA:
        raise ValueError("Pinned starter SHA-256 mismatch; not preparing an unreviewed version")
    nb = json.loads(source)
    selected = 0
    for cell in nb["cells"]:
        if cell["cell_type"] != "code":
            continue
        new, n = PATTERN.subn(f"GAME = {game!r}  # organizer-published practice sample", read_source(cell))
        selected += n
        if n:
            cell["source"] = new.splitlines(keepends=True)
        cell["outputs"] = []
        cell["execution_count"] = None
    if selected != 1:
        raise ValueError("Expected exactly one selectable practice sample line")
    nb["cells"].insert(0, {"cell_type": "code", "id": "private-run-only", "metadata": {},
                           "execution_count": None, "outputs": [],
                           "source": GUARD.splitlines(keepends=True)})
    config = {"id": owner+"/gga-gemma4-31b-v4-private-baseline",
              "title": "GGA Gemma4 31B V4 Private Baseline", "code_file": "starter.ipynb",
              "language": "python", "kernel_type": "notebook", "is_private": "true",
              "enable_gpu": "true", "enable_internet": "false", **expected}
    target.mkdir(mode=0o700)
    (target/"starter.ipynb").write_text(json.dumps(nb, indent=1)+"\n")
    (target/"kernel-metadata.json").write_text(json.dumps(config, indent=2)+"\n")
    print(f"prepared_owner_valid=true sample={game} private=true internet=false accelerator=NvidiaRtxPro6000")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", required=True, type=pathlib.Path)
    p.add_argument("--target", required=True, type=pathlib.Path)
    p.add_argument("--owner", required=True)
    p.add_argument("--game", choices=GAMES, default="asteroid_capitalist")
    a = p.parse_args()
    prepare(a.source, a.target, a.owner, a.game)

if __name__ == "__main__":
    main()
