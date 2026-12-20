#!/usr/bin/env python3
"""Unit tests for factory/bin/crew-session (mock transport; no live gateway)."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CREW = ROOT / "factory" / "bin" / "crew-session"


class CrewSessionMock(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = os.environ.copy()
        self.env["FACTORY_CREW_TRANSPORT"] = "mock"
        self.env["FACTORY_CREW_MOCK_DIR"] = str(Path(self.tmp.name) / "mock")
        self.env["FACTORY_CREW_MOCK_AUTO_FINISH"] = "1"

    def tearDown(self):
        self.tmp.cleanup()

    def run_crew(self, *args):
        return subprocess.run(
            [sys.executable, str(CREW), *args],
            capture_output=True, text=True, env=self.env, cwd=ROOT)

    def test_doctor_mock(self):
        r = self.run_crew("doctor")
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertTrue(data["ok"])
        self.assertEqual(data["transport"], "mock")
        self.assertIn("kirocrew_home", data)

    def test_start_wait_status(self):
        r = self.run_crew(
            "start", "--agent", "factory-intake", "--job", "t1",
            "--prompt", "Job folder: /tmp/t1/. Decide ACCEPT.")
        self.assertEqual(r.returncode, 0, r.stderr)
        started = json.loads(r.stdout)
        sid = started["session_id"]
        self.assertTrue(sid.startswith("mock-"))

        w = self.run_crew("wait", sid, "--timeout", "5", "--poll", "0.1")
        self.assertEqual(w.returncode, 0, w.stderr)
        done = json.loads(w.stdout)
        self.assertEqual(done["state"], "idle")
        self.assertTrue(done.get("cost_degraded"))

        s = self.run_crew("status", sid)
        self.assertEqual(s.returncode, 0, s.stderr)
        self.assertEqual(json.loads(s.stdout)["state"], "idle")

    def test_stamp_job_json(self):
        real_jobs = ROOT / "factory" / "jobs"
        real_jobs.mkdir(exist_ok=True)
        job_dir = real_jobs / "test-crew-stamp"
        job_dir.mkdir(exist_ok=True)
        job_path = job_dir / "job.json"
        job_path.write_text(json.dumps({"id": "test-crew-stamp", "stage": "intake"}))
        try:
            r = self.run_crew(
                "stamp", "--job", "test-crew-stamp",
                "--session", "mock-abc", "--agent", "factory-intake")
            self.assertEqual(r.returncode, 0, r.stderr)
            job = json.loads(job_path.read_text())
            self.assertEqual(job["crew_session_id"], "mock-abc")
            self.assertEqual(job["crew_agent_id"], "factory-intake")
            self.assertEqual(job["crew_sessions"][0]["session_id"], "mock-abc")
        finally:
            for p in job_dir.iterdir():
                p.unlink()
            job_dir.rmdir()

    def test_stamp_with_cost_and_transcript(self):
        real_jobs = ROOT / "factory" / "jobs"
        real_jobs.mkdir(exist_ok=True)
        job_dir = real_jobs / "test-crew-cost"
        job_dir.mkdir(exist_ok=True)
        job_path = job_dir / "job.json"
        job_path.write_text(json.dumps({"id": "test-crew-cost", "stage": "intake"}))
        transcript = Path(self.tmp.name) / "sess.jsonl"
        transcript.write_text(
            json.dumps({"_type": "metadata"}) + "\n"
            + json.dumps({
                "role": "assistant",
                "meta": {"turn_stats": {"cost_usd": 0.042, "model": "opus"}},
            }) + "\n"
        )
        try:
            r = self.run_crew(
                "stamp", "--job", "test-crew-cost",
                "--session", "mock-cost", "--agent", "factory-intake",
                "--transcript", str(transcript))
            self.assertEqual(r.returncode, 0, r.stderr)
            out = json.loads(r.stdout)
            self.assertEqual(out["cost_usd"], 0.042)
            self.assertFalse(out["cost_degraded"])
            job = json.loads(job_path.read_text())
            self.assertEqual(job["crew_sessions"][-1]["cost_usd"], 0.042)
        finally:
            for p in job_dir.iterdir():
                p.unlink()
            job_dir.rmdir()

    def test_run_start_wait_stamp(self):
        real_jobs = ROOT / "factory" / "jobs"
        real_jobs.mkdir(exist_ok=True)
        job_dir = real_jobs / "test-crew-run"
        job_dir.mkdir(exist_ok=True)
        job_path = job_dir / "job.json"
        job_path.write_text(json.dumps({"id": "test-crew-run", "stage": "intake"}))
        try:
            r = self.run_crew(
                "run", "--agent", "factory-intake", "--job", "test-crew-run",
                "--prompt", "Job folder: /tmp/test-crew-run/. Decide ACCEPT.",
                "--timeout", "5", "--poll", "0.1")
            self.assertEqual(r.returncode, 0, r.stderr)
            out = json.loads(r.stdout)
            self.assertIn("start", out)
            self.assertIn("wait", out)
            self.assertIn("stamp", out)
            self.assertEqual(out["wait"]["state"], "idle")
            self.assertEqual(out["stamp"]["agent_id"], "factory-intake")
            job = json.loads(job_path.read_text())
            self.assertEqual(job["crew_session_id"], out["start"]["session_id"])
            self.assertEqual(job["crew_agent_id"], "factory-intake")
        finally:
            for p in job_dir.iterdir():
                p.unlink()
            job_dir.rmdir()

    def test_run_without_job_json_skips_stamp(self):
        r = self.run_crew(
            "run", "--agent", "factory-intake", "--job", "no-such-job-xyz",
            "--prompt", "Job folder: /tmp/no-such/. Decide ACCEPT.",
            "--timeout", "5", "--poll", "0.1")
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertIsNone(out["stamp"])
        self.assertEqual(out["wait"]["state"], "idle")

    def test_cost_cap_blocks_start(self):
        real_jobs = ROOT / "factory" / "jobs"
        job_dir = real_jobs / "test-crew-cap"
        job_dir.mkdir(parents=True, exist_ok=True)   # factory/jobs is gitignored: a fresh clone has none
        job_path = job_dir / "job.json"
        job_path.write_text(json.dumps({
            "id": "test-crew-cap",
            "stage": "intake",
            "crew_sessions": [{"session_id": "mock-x", "agent_id": "factory-intake", "cost_usd": 1.5}],
        }))
        self.env["FACTORY_CREW_COST_CAP_USD"] = "1.0"
        try:
            r = self.run_crew(
                "start", "--agent", "factory-intake", "--job", "test-crew-cap",
                "--prompt", "Job folder: /tmp/test-crew-cap/. Decide ACCEPT.")
            self.assertEqual(r.returncode, 6, r.stderr + r.stdout)
            self.assertIn("cost cap", r.stderr.lower())
        finally:
            self.env.pop("FACTORY_CREW_COST_CAP_USD", None)
            for p in job_dir.iterdir():
                p.unlink()
            job_dir.rmdir()


if __name__ == "__main__":
    unittest.main()
