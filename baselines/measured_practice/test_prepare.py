import ast, json, tempfile, unittest
from pathlib import Path
from prepare import prepare

class Test(unittest.TestCase):
    def test_real_pinned_starter_builder_no_placeholder(self):
        with tempfile.TemporaryDirectory() as d:
            dest=Path(d)
            prepare(Path("public-v4.ipynb"),dest,"example")
            nb=json.loads((dest/"starter.ipynb").read_text())
            meta=json.loads((dest/"kernel-metadata.json").read_text())
            src=["".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code"]
            for s in src: ast.parse(s)
            self.assertEqual(len(src),4)
            self.assertIn("model.generate(",src[2])
            self.assertIn("game.handle_tool",src[3])
            self.assertNotIn("GGAInferenceServer().run()", "".join(src))
            self.assertTrue(all(c.get("outputs", []) == [] for c in nb["cells"]))
            self.assertEqual((meta["is_private"],meta["enable_internet"]),("true","false"))
    def test_wrong_source_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            dest=Path(d)
            bad=dest/"fake.ipynb"
            bad.write_text("{}")
            with self.assertRaises(ValueError):prepare(bad,dest,"example")
