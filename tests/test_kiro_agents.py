#!/usr/bin/env python3
"""Parity checks for factory/bin/kiro-agents generator."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "factory" / "bin" / "kiro-agents"
OUT = ROOT / ".kiro" / "agents"


class KiroAgents(unittest.TestCase):
    def test_map_lists_roster(self):
        r = subprocess.run([sys.executable, str(GEN), "map"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertIn("intake", data["roster"])
        self.assertIn("eval-judge", data["protected"])

    def test_generate_check_clean(self):
        # Ensure files exist, then --check must pass.
        r = subprocess.run([sys.executable, str(GEN), "generate"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stderr)
        c = subprocess.run([sys.executable, str(GEN), "generate", "--check"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(c.returncode, 0, c.stdout + c.stderr)

    def test_intake_spec_shape(self):
        path = OUT / "factory-intake.json"
        self.assertTrue(path.exists(), "run kiro-agents generate first")
        spec = json.loads(path.read_text())
        self.assertEqual(spec["name"], "factory-intake")
        self.assertIn("prompt", spec)
        self.assertIn("fs_read", spec["tools"])
        self.assertTrue(spec["factory"]["prompt_sha256"])

    def test_check_detects_drift(self):
        path = OUT / "factory-intake.json"
        original = path.read_text()
        try:
            data = json.loads(original)
            data["prompt"] = data["prompt"] + "\n# drift\n"
            path.write_text(json.dumps(data, indent=2) + "\n")
            c = subprocess.run([sys.executable, str(GEN), "generate", "--check"],
                               capture_output=True, text=True, cwd=ROOT)
            self.assertNotEqual(c.returncode, 0)
            self.assertIn("drift", c.stdout + c.stderr)
        finally:
            path.write_text(original)


if __name__ == "__main__":
    unittest.main()
