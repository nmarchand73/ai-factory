#!/usr/bin/env python3
"""Tests for crew-backup, crew-health, and crew-policy-smoke."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKUP = ROOT / "factory" / "bin" / "crew-backup"
HEALTH = ROOT / "factory" / "bin" / "crew-health"
POLICY_SMOKE = ROOT / "factory" / "bin" / "crew-policy-smoke"
GEN = ROOT / "factory" / "bin" / "kiro-agents"
INTAKE = ROOT / ".kiro" / "agents" / "factory-intake.json"


class CrewPolicy(unittest.TestCase):
    def test_smoke_passes(self):
        r = subprocess.run([sys.executable, str(POLICY_SMOKE)], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("pass", r.stdout)

    def test_intake_denies_execute_bash(self):
        spec = json.loads(INTAKE.read_text())
        self.assertNotIn("execute_bash", spec["allowedTools"])
        self.assertIn("fs_read", spec["allowedTools"])
        self.assertEqual(spec["factory"].get("policy"), "factory/crew-policy.json")

    def test_generate_applies_policy(self):
        r = subprocess.run([sys.executable, str(GEN), "generate", "--check"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class CrewHealth(unittest.TestCase):
    def test_mock_gateway_ok(self):
        env = {**os.environ, "FACTORY_CREW_TRANSPORT": "mock"}
        # Ignore host disk pressure — this test only asserts gateway under mock.
        r = subprocess.run(
            [sys.executable, str(HEALTH), "--disk-warn-pct", "0", "--disk-fail-pct", "0"],
            capture_output=True, text=True, cwd=ROOT, env=env)
        self.assertIn(r.returncode, (0, 1), r.stdout + r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual(data["gateway"]["ok"], True)
        self.assertNotIn("gateway_unreachable", data.get("failures") or [])


class CrewBackup(unittest.TestCase):
    def test_backup_restore_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            home = td_path / "crew-home"
            (home / "sessions").mkdir(parents=True)
            (home / "sessions" / "s1.json").write_text('{"id":"s1"}\n')
            dest = td_path / "backups"
            env = {**os.environ, "KIROCREW_HOME": str(home), "FACTORY_BACKUP_DIR": str(dest)}
            b = subprocess.run(
                [sys.executable, str(BACKUP), "backup", "--out", str(dest)],
                capture_output=True, text=True, cwd=ROOT, env=env)
            self.assertEqual(b.returncode, 0, b.stdout + b.stderr)
            meta = json.loads(b.stdout)
            archive = Path(meta["archive"])
            self.assertTrue(archive.exists())

            restore_home = td_path / "restore-home"
            env["KIROCREW_HOME"] = str(restore_home)
            r = subprocess.run(
                [sys.executable, str(BACKUP), "restore", str(archive), "--crew-only", "--force"],
                capture_output=True, text=True, cwd=ROOT, env=env)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertTrue((restore_home / "sessions" / "s1.json").exists())


if __name__ == "__main__":
    unittest.main()
