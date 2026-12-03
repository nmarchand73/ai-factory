#!/usr/bin/env python3
"""Unit tests for factory/bin/executor resolve rules."""

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXEC = ROOT / "factory" / "bin" / "executor"


class ExecutorResolve(unittest.TestCase):
    def run_exec(self, *args, env=None):
        e = os.environ.copy()
        for k in ("FACTORY_EXECUTOR", "FACTORY_EXECUTOR_KILL", "FACTORY_EXECUTOR_CANARY"):
            e.pop(k, None)
        if env:
            e.update(env)
        return subprocess.run(
            [sys.executable, str(EXEC), "--json", *args],
            capture_output=True, text=True, env=e, cwd=ROOT)

    def test_default_crew(self):
        r = self.run_exec()
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual(data["executor"], "crew")
        self.assertEqual(data["reason"], "default")

    def test_kill_switch_beats_env(self):
        r = self.run_exec(env={"FACTORY_EXECUTOR": "crew", "FACTORY_EXECUTOR_KILL": "1"})
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual(data["executor"], "claude")
        self.assertEqual(data["reason"], "kill_switch")

    def test_explicit_claude(self):
        r = self.run_exec(env={"FACTORY_EXECUTOR": "claude"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["executor"], "claude")

    def test_canary_buckets(self):
        # 0% → always claude
        r = self.run_exec("--job", "005-add-a-clamp-min", env={"FACTORY_EXECUTOR_CANARY": "0"})
        self.assertEqual(json.loads(r.stdout)["executor"], "claude")
        # 100% → always crew
        r = self.run_exec("--job", "005-add-a-clamp-min", env={"FACTORY_EXECUTOR_CANARY": "100"})
        self.assertEqual(json.loads(r.stdout)["executor"], "crew")
        # Stable bucket for a given job
        a = json.loads(self.run_exec("--job", "job-a", env={"FACTORY_EXECUTOR_CANARY": "50"}).stdout)
        b = json.loads(self.run_exec("--job", "job-a", env={"FACTORY_EXECUTOR_CANARY": "50"}).stdout)
        self.assertEqual(a["canary_bucket"], b["canary_bucket"])
        self.assertEqual(a["executor"], b["executor"])

    def test_target_pin(self):
        cfg_path = ROOT / "factory" / "config.json"
        original = cfg_path.read_text()
        try:
            cfg = json.loads(original)
            cfg["targets"]["sandbox"]["executor"] = "claude"
            cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
            r = self.run_exec("--target", "sandbox")
            self.assertEqual(r.returncode, 0, r.stderr)
            data = json.loads(r.stdout)
            self.assertEqual(data["executor"], "claude")
            self.assertEqual(data["reason"], "target:sandbox")
        finally:
            cfg_path.write_text(original)


if __name__ == "__main__":
    unittest.main()
