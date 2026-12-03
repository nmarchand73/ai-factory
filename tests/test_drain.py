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
        import fcntl
        with open(lock, "a+", encoding="utf-8") as fd:
            fcntl.flock(fd.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            env = {
                **os.environ,
                "FACTORY_CREW_TRANSPORT": "mock",
            }
            with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
                f.write("")
                env["FACTORY_DRAIN_QUEUE_FIXTURE"] = f.name
            r = subprocess.run(
                [sys.executable, str(DRAIN), "--plan", "--skip-health"],
                capture_output=True, text=True, cwd=ROOT, env=env)
            self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
            fcntl.flock(fd.fileno(), fcntl.LOCK_UN)

    def test_parallel_kick_dry_run(self):
        with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
            f.write("resume\tsandbox\t10\t010-a\tbuild\tround 1\n")
            f.write("resume\tsandbox\t11\t011-b\tspec\tround 1\n")
            f.write("resume\tsandbox\t12\t012-c\tintake\tround 1\n")
            path = f.name
        env = {
            **os.environ,
            "FACTORY_DRAIN_QUEUE_FIXTURE": path,
            "FACTORY_CREW_TRANSPORT": "mock",
            "FACTORY_EXECUTOR": "crew",
        }
        r = subprocess.run(
            [sys.executable, str(DRAIN), "--once", "--kick", "--max", "0", "--dry-run",
             "--skip-health", "--no-lock"],
            capture_output=True, text=True, cwd=ROOT, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        data = json.loads(r.stdout)
        self.assertTrue(data["parallel"])
        self.assertGreaterEqual(data["kick_limit"], 1)
        self.assertEqual(len(data["kicked"]), 3)
        self.assertTrue(all(k.get("dry_run") for k in data["kicked"]))

    def test_claude_kick_hook_dry_run(self):
        with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
            f.write("resume\tsandbox\t10\t010-a\tbuild\tround 1\n")
            path = f.name
        env = {
            **os.environ,
            "FACTORY_DRAIN_QUEUE_FIXTURE": path,
            "FACTORY_CREW_TRANSPORT": "mock",
            "FACTORY_EXECUTOR": "claude",
            "FACTORY_DRAIN_CLAUDE_CMD": "echo claude-kick {job}",
        }
        r = subprocess.run(
            [sys.executable, str(DRAIN), "--once", "--kick", "--dry-run",
             "--skip-health", "--no-lock", "--sequential"],
            capture_output=True, text=True, cwd=ROOT, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        data = json.loads(r.stdout)
        k = data["kicked"][0]
        self.assertTrue(k["dry_run"])
        self.assertEqual(k["executor"], "claude")
        self.assertIn("010-a", k["cmd"])

    def test_claude_kick_without_hook_skips(self):
        with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
            f.write("resume\tsandbox\t10\t010-a\tbuild\tround 1\n")
            path = f.name
        env = {
            **os.environ,
            "FACTORY_DRAIN_QUEUE_FIXTURE": path,
            "FACTORY_CREW_TRANSPORT": "mock",
            "FACTORY_EXECUTOR": "claude",
        }
        env.pop("FACTORY_DRAIN_CLAUDE_CMD", None)
        r = subprocess.run(
            [sys.executable, str(DRAIN), "--once", "--kick", "--dry-run",
             "--skip-health", "--no-lock", "--sequential"],
            capture_output=True, text=True, cwd=ROOT, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        k = json.loads(r.stdout)["kicked"][0]
        self.assertTrue(k.get("skipped"))
        self.assertIn("FACTORY_DRAIN_CLAUDE_CMD", k.get("reason", ""))


if __name__ == "__main__":
    unittest.main()

