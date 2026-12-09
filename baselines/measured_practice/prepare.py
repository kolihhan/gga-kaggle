"""Build a private, practice-only notebook from the pinned organizer V4."""
import argparse
import hashlib
import json
import re
from pathlib import Path

HASHES = {
    "d49fd59021315d56538b4f646bd07fde25545db8813b09f24c9df19b0cce5fef",
    "fd17da8dcd6e48813f12d1d2a20465db44f707763766851d0be98cbf316e3558",
}

def code(source, ident):
    compile(source, ident, "exec")
    return {"cell_type": "code", "id": ident, "metadata": {},
            "execution_count": None, "outputs": [], "source": source.splitlines(True)}

def prepare(source, target, owner):
    data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() not in HASHES:
        raise ValueError("Unrecognized official V4 bytes")
    if not re.fullmatch(r"[A-Za-z0-9_]{1,40}", owner):
        raise ValueError("Invalid account name")
    nb = json.loads(data)
    cells = nb["cells"]
    assert len(cells) == 8
    selected = ["".join(cells[i]["source"]) for i in (1, 3, 5, 7)]
    assert all(cells[i]["cell_type"] == "code" for i in (1, 3, 5, 7))
    assert "model.generate(" in selected[1] and "game.handle_tool(" in selected[2]
    assert "GGAInferenceServer().run()" in selected[3]
    base = Path(__file__).resolve().parent
    tape = (base / "telemetry.py").read_text()
    runner = (base / "practice.py").read_text().replace("from telemetry import Evidence\n", "")
    launch = """
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from gga.game import Game
from gga.protocol import Action

with TemporaryDirectory() as scratch:
    def public_game(name):
        return Game(name, video_dir=scratch)

    results = []
    for arm in ("noop", "active"):
        m = run_practice(arm, public_game, Agent, Action, model, seconds=30, cadence=1.25)
        results.append(m)
        print("GGA_MEASURED " + json.dumps(m, sort_keys=True), flush=True)

Path("/kaggle/working/gga-practice-metrics.json").write_text(json.dumps(results, indent=2))
noop, active = results
if not (noop["terminal"] and noop["observations"] > 0 and noop["accepted_skip"] > 0
        and noop["inferences"] == 0 and not noop["accepted_non_skip"]
        and active["real_agent_evidence"]):
    raise RuntimeError("Practice evidence gate not met; this is not a submission")
"""
    guard = """import os
if os.getenv('KAGGLE_IS_COMPETITION_RERUN'):
    raise RuntimeError("Private public-practice check; do not submit")
"""
    nb["cells"] = [code(guard, "practice-only"), code(selected[0], "official-model"),
                   code(selected[1], "official-agent"), code(tape + "\n" + runner + "\n" + launch,
                                                             "measured-practice")]
    metadata = {
        "id": owner + "/gga-gemma4-v4-measured-private", "title": "GGA Gemma V4 Measured Practice",
        "code_file": "starter.ipynb", "language": "python", "kernel_type": "notebook",
        "is_private": "true", "enable_gpu": "true", "enable_internet": "false",
        "competition_sources": ["generalist-gaming-agent"], "dataset_sources": [], "kernel_sources": [],
        "model_sources": ["google/gemma-4/Other/gemma-4-31b-it-qat-w4a16-ct/2"],
        "machine_shape": "NvidiaRtxPro6000",
    }
    target.mkdir(mode=0o700, parents=True, exist_ok=True)
    (target / "starter.ipynb").write_text(json.dumps(nb, indent=1) + "\n")
    (target / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--target", type=Path, required=True)
    p.add_argument("--owner", required=True)
    a = p.parse_args()
    prepare(a.source, a.target, a.owner)
