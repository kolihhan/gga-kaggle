"""Synthetic API smoke for the pinned public CPU explorer; not gameplay."""
import importlib.util
import io
import sys
from collections import Counter
from types import SimpleNamespace
from time import perf_counter
from PIL import Image, ImageDraw

def main(path):
    spec = importlib.util.spec_from_file_location("external_agent", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    agent = module.Agent()
    counts = Counter()
    start = perf_counter()
    for game in range(2):
        for tick in range(40):
            image = Image.new("RGB", (320, 200))
            ImageDraw.Draw(image).rectangle((tick*3, 50, tick*3+20, 70), fill="white")
            buf = io.BytesIO()
            image.save(buf, format="JPEG")
            obs = SimpleNamespace(info={"controls":"Arrow keys to move. Space to start.", "description":"Move around.", "width":320,"height":200}, elapsed_s=tick*.2, last_action={} if tick==0 else {"dropped":[]}, image=buf.getvalue(), program_left_s=0)
            action = agent.step(obs, None)
            counts[action.tool] += 1
    print(dict(counts), "calls:", sum(counts.values()), "wall_s:", round(perf_counter()-start,3))

if __name__ == "__main__":
    main(sys.argv[1])
