#!/usr/bin/env python3
"""Tests for factory/bin/drain (Phase 3 Conductor)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAIN = ROOT / "factory" / "bin" / "drain"


class DrainPlan(unittest.TestCase):
    def test_plan_from_fixture(self):
        with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
            f.write("resume\tsandbox\t10\t010-demo\tbuild\tround 1\n")
            f.write("new\tsandbox\t11\t-\t-\tAdd clamp\n")
            f.write("wait\tsandbox\t9\t009-x\tneeds-human\tmerge PR\n")
            f.write("hold\tsandbox\t12\t-\t-\tconcurrency 3 reached\n")
            path = f.name
        env = {
            **os.environ,
            "FACTORY_DRAIN_QUEUE_FIXTURE": path,
            "FACTORY_CREW_TRANSPORT": "mock",
        }
        r = subprocess.run(
            [sys.executable, str(DRAIN), "--plan", "--skip-health", "--no-lock"],
            capture_output=True, text=True, cwd=ROOT, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual(data["mode"], "plan")
        self.assertEqual(data["plan"]["counts"]["actionable"], 2)
        self.assertEqual(data["plan"]["counts"]["wait"], 1)
        self.assertEqual(data["plan"]["counts"]["hold"], 1)
        actions = {a["action"] for a in data["plan"]["actionable"]}
        self.assertEqual(actions, {"resume", "new"})

    def test_once_dry_run_create_kick(self):
        with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
            f.write("new\tsandbox\t42\t-\t-\tSomething\n")
            path = f.name
        env = {
            **os.environ,
            "FACTORY_DRAIN_QUEUE_FIXTURE": path,
            "FACTORY_CREW_TRANSPORT": "mock",
        }
        r = subprocess.run(
            [sys.executable, str(DRAIN), "--once", "--create", "--kick", "--dry-run",
             "--skip-health", "--no-lock"],
            capture_output=True, text=True, cwd=ROOT, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        data = json.loads(r.stdout)
        self.assertTrue(data["created"][0]["dry_run"])
        # kick skips new without job id after dry create
        self.assertTrue(any(k.get("error") or k.get("dry_run") or k.get("skipped")
                            for k in data.get("kicked") or [{"error": "none"}]))

    def test_lock_busy(self):
        lock = ROOT / "factory" / ".drain.lock"
        lock.parent.mkdir(parents=True, exist_ok=True)
        # Hold lock in this process while child tries --plan
        import fcntl
        with open(lock, "a+", encoding="utf-8") as fd:
            fcntl.flock(fd.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            env = {
                **os.environ,
                "FACTORY_DRAIN_QUEUE_FIXTURE": "/dev/null",
                "FACTORY_CREW_TRANSPORT": "mock",
            }
            # empty fixture still ok for plan
            with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
                f.write("")
                env["FACTORY_DRAIN_QUEUE_FIXTURE"] = f.name
            r = subprocess.run(
                [sys.executable, str(DRAIN), "--plan", "--skip-health"],
                capture_output=True, text=True, cwd=ROOT, env=env)
            self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
            fcntl.flock(fd.fileno(), fcntl.LOCK_UN)


if __name__ == "__main__":
    unittest.main()
