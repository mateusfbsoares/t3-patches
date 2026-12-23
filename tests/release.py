"""Exercise real directory exchanges, rejection and rollback in a temporary state."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

BIN = Path(__file__).resolve().parents[1] / "bin" / "frontend-release"


class ReleaseTest(unittest.TestCase):
    def test_switch(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp)
            live = state / "frontend"
            live.mkdir()
            (live / "thread-summaries.json").write_text("private")
            (state / "update-status.json").write_text('{"state":"current","installed":"v0"}')

            def run(tag, *args, ok=True):
                result = subprocess.run([BIN, state, tag, *args], capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, ok, result.stderr)
                return result.stderr

            def build(name):
                dist = state / name
                (dist / "assets").mkdir(parents=True)
                (dist / "index.html").write_text(f"assets/{name}.js")
                (dist / "assets" / f"{name}.js").write_text(name)
                return dist

            def read_chunk(index):
                return (live / index).read_text()

            index = live / "index.html"
            run("v1", build("A"), "revision", "first")
            self.assertEqual((live / "update-status.json").read_text(), '{"state":"current","installed":"v0"}')
            old, mtime = index.read_text(), index.stat().st_mtime_ns
            broken = build("bad")
            (broken / "index.html").unlink()
            run("v1", broken, "revision", "bad", ok=False)
            self.assertEqual(index.stat().st_mtime_ns, mtime)
            self.assertEqual(read_chunk(index.read_text()), "A")
            run("v1", build("B"), "revision", "second")
            self.assertGreater(index.stat().st_mtime_ns, mtime)
            new = index.read_text()
            self.assertEqual(read_chunk(old), "A")
            self.assertEqual(read_chunk(new), "B")
            self.assertIn("Restore Bundled Frontend", run("v2", ok=False))
            self.assertEqual(index.read_text(), new)
            run("v1")
            self.assertEqual(index.read_text(), old)
            self.assertEqual(read_chunk(new), "B")
            self.assertEqual((live / "thread-summaries.json").read_text(), "private")
            self.assertFalse(list((state / "validated").rglob("thread-summaries.json")))
            data = json.loads((state / "deployment.json").read_text())
            self.assertEqual(data["active"]["fingerprint"], "first")
            # A build prepared for the next version must match the file list saved beside it.
            prepared = state / "next" / "www"
            shutil.copytree(build("C"), prepared)
            (prepared.parent / "files.json").write_text("{}")
            self.assertIn("Damaged prepared build", run("v1", prepared, "revision", "next", ok=False))
            self.assertEqual(index.read_text(), old)
            previous = state / "validated" / data["previous"]["release"]
            (previous / "www" / new).write_text("damaged")
            run("v1", ok=False)
            self.assertEqual(read_chunk(index.read_text()), "A")


if __name__ == "__main__":
    unittest.main()
