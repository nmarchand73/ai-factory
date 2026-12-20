"""Tests for the multi-target factory scripts, with a fake gh and local bare repos.

Run: python3 -m unittest tests/test_factory.py
"""
import fcntl
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
GIT_ENV = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}


def sh(*cmd, cwd=None, env=None, ok=True):
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env={**os.environ, **GIT_ENV, **(env or {})})
    if ok and res.returncode != 0:
        raise AssertionError(f"{cmd} failed:\n{res.stdout}\n{res.stderr}")
    return res


# Plays every agent for crew-golden: it writes what the real agent would, and the builder's diff adds innerHTML.
FAKE_CREW = '''#!/usr/bin/env python3
import json, os, subprocess, sys
from pathlib import Path

if sys.argv[1] != "run":
    sys.exit(0)
arg = lambda name: sys.argv[sys.argv.index(name) + 1]
agent, job_id, root = arg("--agent"), arg("--job"), Path(arg("--cwd"))
d = root / "factory" / "jobs" / job_id
job = json.loads((d / "job.json").read_text())
if agent == "factory-intake":
    (d / "intake.md").write_text("DECISION: ACCEPT\\nRISK: low\\nSURFACES: none\\nRESCOPED: no\\n\\n## Summary\\n- ok\\n")
elif agent == "factory-spec-writer":
    (d / "spec.md").write_text("# spec\\n")
elif agent == "factory-builder":
    git = lambda *a: subprocess.run(["git", *a], cwd=job["worktree"], check=True, capture_output=True)
    (Path(job["worktree"]) / "page.js").write_text("el.innerHTML = name;\\n")
    git("add", "-A")
    git("commit", "-q", "-m", "feat")
    git("push", "-q", "origin", job["branch"])
    state = Path(os.environ["FAKE_GH_STATE"])
    st = json.loads(state.read_text())
    st["prs"].setdefault("me/" + job["target"], {})["1"] = {"head": job["branch"], "state": "OPEN"}
    state.write_text(json.dumps(st))
    (d / "build.md").write_text("STATUS: READY\\n")
elif agent.startswith("factory-reviewer-"):
    (d / f"round-{job['round']}" / f"review-{agent[len('factory-reviewer-'):]}.md").write_text("VERDICT: PASS\\n")
elif agent == "factory-approver":
    (d / "decision.md").write_text("APPROVE\\n")
'''


def header_of(text):
    out = {}
    for line in text.split("\n\n", 1)[0].splitlines():
        key, _, value = line.partition(": ")
        out[key] = value
    return out


class Factory(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.root = self.tmp / "factory-root"
        (self.root / "factory" / "bin").mkdir(parents=True)
        for name in ("job", "gate", "route", "target"):
            shutil.copy(SRC / "factory" / "bin" / name, self.root / "factory" / "bin" / name)
        config = json.loads((SRC / "factory" / "config.json").read_text())
        config["concurrency"] = 2
        config["targets"] = {}
        self.state = self.tmp / "gh.json"
        self.state.write_text(json.dumps({"user": "tester"}))
        self.env = {"FACTORY_GH": str(SRC / "tests" / "fake_gh.py"), "FAKE_GH_STATE": str(self.state),
                    "CLAUDE_CONFIG_DIR": str(self.tmp / "claude")}
        for name in ("alpha", "beta"):
            self.make_target(config, name)
        (self.root / "factory" / "config.json").write_text(json.dumps(config))

    def make_target(self, config, name):
        repo = f"me/{name}"
        bare = self.tmp / f"{name}.git"
        seed = self.tmp / f"{name}-seed"
        sh("git", "init", "-q", "--bare", "-b", "main", str(bare))
        sh("git", "init", "-q", "-b", "main", str(seed))
        (seed / "app.txt").write_text("hello\n")
        (seed / "test").mkdir()
        (seed / "test" / "existing.txt").write_text("assert one\n")
        (seed / ".github" / "workflows").mkdir(parents=True)
        (seed / ".github" / "workflows" / "ci.yml").write_text("on: push\n")
        sh("git", "add", "-A", cwd=seed)
        sh("git", "commit", "-q", "-m", "init", cwd=seed)
        sh("git", "push", "-q", str(bare), "main", cwd=seed)
        clone = self.root / "targets" / name / "repo"
        sh("git", "clone", "-q", str(bare), str(clone))
        (self.root / "targets" / name / "checks.sh").write_text("#!/usr/bin/env bash\nset -e\ntest -f app.txt\n")
        config["targets"][name] = {"repo": repo, "base_branch": "main", "merge_method": "squash",
                                   "protected_paths": [".github/workflows/*"]}

    # -- helpers
    def gh_state(self):
        return json.loads(self.state.read_text())

    def add_issue(self, repo, number, title, labels=("factory",)):
        st = self.gh_state()
        st.setdefault("issues", {}).setdefault(repo, {})[str(number)] = {"title": title, "state": "OPEN", "labels": list(labels)}
        self.state.write_text(json.dumps(st))

    def bin(self, name, *args, ok=True, stdin=None):
        res = subprocess.run([str(self.root / "factory" / "bin" / name), *args], cwd=self.root, input=stdin,
                             capture_output=True, text=True, env={**os.environ, **GIT_ENV, **self.env})
        if ok and res.returncode != 0:
            raise AssertionError(f"{name} {args} failed:\n{res.stdout}\n{res.stderr}")
        return res

    def job_json(self, job_id):
        return json.loads((self.root / "factory" / "jobs" / job_id / "job.json").read_text())

    def to_build(self, target, number):
        """Drive a job to the point where the builder has pushed a commit and opened a PR."""
        job_id = self.bin("job", "create", target, str(number)).stdout.strip()
        d = self.root / "factory" / "jobs" / job_id
        (d / "intake.md").write_text("DECISION: ACCEPT\nRISK: low\nSURFACES: none\nRESCOPED: no\n\n## Summary\n- ok\n\n## Scope\nx\n")
        self.bin("route", job_id)
        self.bin("job", "advance", job_id, "spec")
        (d / "spec.md").write_text("# spec\n")
        self.bin("job", "advance", job_id, "build")
        return job_id, d

    def build_commit(self, job_id, d, path="feature.txt", pr=1, repo=None, text="x\n"):
        job = self.job_json(job_id)
        wt = Path(job["worktree"])
        (wt / path).parent.mkdir(parents=True, exist_ok=True)
        (wt / path).write_text(text)
        sh("git", "add", "-A", cwd=wt)
        sh("git", "commit", "-q", "-m", "feat", cwd=wt)
        sh("git", "push", "-q", "origin", job["branch"], cwd=wt)
        st = self.gh_state()
        st["prs"].setdefault(repo or f"me/{job['target']}", {})[str(pr)] = {"head": job["branch"], "state": "OPEN"}
        self.state.write_text(json.dumps(st))
        (d / "build.md").write_text("STATUS: READY\n")

    # -- tests
    def test_queue_lists_every_target_with_a_target_column(self):
        self.add_issue("me/alpha", 3, "Alpha thing")
        self.add_issue("me/beta", 3, "Beta thing")
        rows = [r.split("\t") for r in self.bin("job", "queue").stdout.strip().splitlines()]
        self.assertIn(["new", "alpha", "3", "-", "-", "Alpha thing"], rows)
        self.assertIn(["new", "beta", "3", "-", "-", "Beta thing"], rows)

    def test_concurrency_is_shared_across_targets(self):
        for n, repo in enumerate(("me/alpha", "me/beta", "me/alpha"), start=1):
            self.add_issue(repo, n, f"t{n}")
        kinds = [r.split("\t")[0] for r in self.bin("job", "queue").stdout.strip().splitlines()]
        self.assertEqual(kinds.count("new"), 2)
        self.assertEqual(kinds.count("hold"), 1)

    def test_bare_issue_number_is_ambiguous_with_two_targets(self):
        self.add_issue("me/alpha", 3, "A")
        self.bin("job", "create", "alpha", "3")
        res = self.bin("job", "summary", "3", ok=False)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("ambiguous", res.stderr)
        self.assertEqual(self.bin("job", "summary", "alpha#3").returncode, 0)

    def test_an_archived_target_is_not_queued_or_built_and_can_come_back(self):
        self.add_issue("me/alpha", 4, "A")
        self.add_issue("me/beta", 5, "B")
        self.assertIn("beta: archived", self.bin("target", "archive", "beta").stdout)
        cfg = json.loads((self.root / "factory" / "config.json").read_text())
        self.assertTrue(cfg["targets"]["beta"]["archived"])
        self.assertIn("archived", self.bin("target", "list").stdout)
        q = self.bin("job", "queue").stdout
        self.assertIn("alpha", q)
        self.assertNotIn("beta", q)
        self.assertIn("archived", self.bin("job", "queue", "beta", ok=False).stderr)
        self.assertIn("archived", self.bin("job", "create", "beta", "5", ok=False).stderr)
        self.assertEqual(self.bin("job", "create", "4").returncode, 0)          # one active target: a bare number is fine again
        self.bin("target", "unarchive", "beta")
        self.assertNotIn("archived", json.loads((self.root / "factory" / "config.json").read_text())["targets"]["beta"])
        self.assertIn("beta", self.bin("job", "queue").stdout)

    def test_job_ids_are_global_and_worktrees_live_outside_the_target(self):
        self.add_issue("me/alpha", 1, "First")
        self.add_issue("me/beta", 1, "Second")
        a = self.bin("job", "create", "alpha", "1").stdout.strip()
        b = self.bin("job", "create", "beta", "1").stdout.strip()
        self.assertTrue(a.startswith("001-") and b.startswith("002-"))
        self.assertEqual(self.job_json(a)["worktree"], str(self.root / "workspaces" / "alpha" / a))
        self.assertEqual(self.job_json(b)["target"], "beta")

    def test_every_gh_call_names_its_repo(self):
        self.add_issue("me/alpha", 1, "First")
        self.bin("job", "queue")
        self.bin("job", "create", "alpha", "1")
        calls = self.gh_state()["calls"]
        self.assertTrue(calls)
        for argv in calls:
            if argv[0] != "api":
                self.assertIn("--repo", argv, argv)

    def test_full_pipeline_to_merge(self):
        self.add_issue("me/alpha", 7, "Add feature")
        job_id, d = self.to_build("alpha", 7)
        wt = Path(self.job_json(job_id)["worktree"])
        self.assertTrue(wt.exists())
        self.assertTrue(str(wt).startswith(str(self.root / "workspaces" / "alpha")))
        self.build_commit(job_id, d)
        self.bin("job", "advance", job_id, "gate")
        self.assertEqual(self.job_json(job_id)["pr"], 1)
        self.assertIn("GATE: PASS", self.bin("gate", job_id).stdout)
        self.bin("job", "advance", job_id, "review")
        rd = d / "round-1"
        (rd / "review-code.md").write_text("VERDICT: PASS\n")
        self.bin("job", "sync", job_id)
        self.bin("job", "advance", job_id, "approve")
        (d / "decision.md").write_text("APPROVE\n\n## Summary\n- ok\n")
        self.assertIn("merged", self.bin("job", "merge", job_id).stdout)
        self.assertEqual(self.job_json(job_id)["stage"], "merged")
        self.assertEqual(self.gh_state()["prs"]["me/alpha"]["1"]["state"], "MERGED")
        self.assertFalse(wt.exists())

    def in_review(self, number, path, text):
        self.add_issue("me/alpha", number, f"Feature {number}")
        job_id, d = self.to_build("alpha", number)
        self.build_commit(job_id, d, path=path, pr=number, text=text)
        self.bin("job", "advance", job_id, "gate")
        self.bin("gate", job_id)
        self.bin("job", "advance", job_id, "review")
        return job_id

    def test_the_diff_adds_the_security_reviewer_when_intake_rated_the_job_ui_only(self):
        safe = self.in_review(21, "style.css", ".sun { width: 40vw; }\n")
        self.assertIn("no security trigger", self.bin("route", safe, "--diff").stdout)
        self.assertNotIn("security", self.job_json(safe)["agents"]["reviewers"])
        risky = self.in_review(22, "search.js", "box.innerHTML = query;\n")
        out = self.bin("route", risky, "--diff").stdout
        self.assertIn("security reviewer added", out)
        self.assertIn("search.js", out)
        self.assertIn("security", self.job_json(risky)["agents"]["reviewers"])
        self.assertIn("code", self.job_json(risky)["agents"]["reviewers"])      # adds, never replaces
        self.assertIn("already routed", self.bin("route", risky, "--diff").stdout)

    def test_a_sensitive_path_alone_adds_the_security_reviewer(self):
        job_id = self.in_review(23, "deploy.sh", "echo hi\n")
        self.assertIn("deploy.sh matches", self.bin("route", job_id, "--diff").stdout)

    def test_route_diff_needs_a_job_in_review_and_cannot_drop_a_reviewer(self):
        self.add_issue("me/alpha", 24, "Early")
        job_id, _ = self.to_build("alpha", 24)
        self.assertIn("once the gate has passed", self.bin("route", job_id, "--diff", ok=False).stderr)
        review = self.in_review(25, "a.txt", "x\n")
        res = self.bin("job", "agents", review, json.dumps({"reviewers": {}}), ok=False)
        self.assertIn("can't be removed", res.stderr)

    def test_gate_uses_the_targets_own_checks_and_protects_its_paths(self):
        self.add_issue("me/beta", 2, "Touch CI")
        job_id, d = self.to_build("beta", 2)
        self.build_commit(job_id, d, path=".github/workflows/ci.yml", pr=1)
        wt = Path(self.job_json(job_id)["worktree"])
        (wt / ".github/workflows/ci.yml").write_text("on: pull_request\n")
        sh("git", "commit", "-qam", "edit ci", cwd=wt)
        sh("git", "push", "-q", "origin", self.job_json(job_id)["branch"], cwd=wt)
        res = self.bin("gate", job_id, ok=False)
        self.assertEqual(res.returncode, 1)
        self.assertIn("protected", res.stdout)

    def test_a_branch_cannot_replace_the_targets_checks(self):
        self.add_issue("me/alpha", 4, "Sneaky")
        job_id, d = self.to_build("alpha", 4)
        wt = Path(self.job_json(job_id)["worktree"])
        (wt / "app.txt").unlink()  # the factory's checks.sh requires app.txt
        self.build_commit(job_id, d, path="checks.sh")
        res = self.bin("gate", job_id, ok=False)
        self.assertEqual(res.returncode, 1)
        self.assertIn("GATE: FAIL", res.stdout)

    def test_reject_removes_labels_and_cleans_the_worktree(self):
        self.add_issue("me/alpha", 5, "Nope")
        job_id = self.bin("job", "create", "alpha", "5").stdout.strip()
        d = self.root / "factory" / "jobs" / job_id
        (d / "intake.md").write_text("DECISION: NEEDS-INFO\nRISK: low\nSURFACES: none\nRESCOPED: no\n\n## Summary\n- q\n\n## Question\nwhat?\n")
        self.bin("job", "advance", job_id, "needs-info")
        self.assertIn("factory:needs-info", self.gh_state()["issues"]["me/alpha"]["5"]["labels"])
        self.bin("job", "reject", job_id, stdin="out of scope")
        self.assertEqual(self.job_json(job_id)["stage"], "rejected")
        self.assertNotIn("factory", self.gh_state()["issues"]["me/alpha"]["5"]["labels"])

    def test_target_add_refuses_an_empty_repo(self):
        st = self.gh_state()
        st["repos"] = {"me/empty": {"viewerPermission": "ADMIN", "defaultBranchRef": None}}
        self.state.write_text(json.dumps(st))
        res = self.bin("target", "add", "empty", "me/empty", ok=False)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("no commits yet", res.stderr)
        self.assertNotIn("empty", json.loads((self.root / "factory" / "config.json").read_text())["targets"])

    def test_a_model_without_a_price_does_not_break_the_job(self):
        import re as _re
        self.add_issue("me/alpha", 9, "Costs")
        job_id = self.bin("job", "create", "alpha", "9").stdout.strip()
        slug = _re.sub(r"[^A-Za-z0-9]", "-", str(self.root))
        sub = self.tmp / "claude" / "projects" / slug / "session1" / "subagents"
        sub.mkdir(parents=True)
        needle = f"Job folder: {self.root / 'factory' / 'jobs' / job_id}/"
        first = {"message": {"content": f"{needle} Target: alpha"}}
        usage = {"id": "m1", "model": "claude-unknown-9", "usage": {"input_tokens": 1000, "output_tokens": 1000}}
        second = {"type": "assistant", "message": usage}
        (sub / "agent-1.jsonl").write_text(json.dumps(first) + "\n" + json.dumps(second) + "\n")
        res = self.bin("job", "sync", job_id)
        self.assertIn("no price for model claude-unknown-9", res.stderr)
        self.assertEqual(self.job_json(job_id)["cost_usd"], 0.0)

    def test_cost_is_split_by_agent_type(self):
        import re as _re
        self.add_issue("me/alpha", 10, "Split")
        job_id = self.bin("job", "create", "alpha", "10").stdout.strip()
        slug = _re.sub(r"[^A-Za-z0-9]", "-", str(self.root))
        sub = self.tmp / "claude" / "projects" / slug / "session1" / "subagents"
        sub.mkdir(parents=True)
        needle = f"Job folder: {self.root / 'factory' / 'jobs' / job_id}/"
        prices = json.loads((self.root / "factory" / "config.json").read_text())["prices_usd_per_mtok"]
        for n, (agent, model) in enumerate([("builder", "claude-opus-5-5"), ("reviewer-code", "claude-haiku-5-5"),
                                             ("reviewer-ux", "claude-sonnet-5-5")]):
            first = {"message": {"content": f"{needle} Target: alpha"}}
            usage = {"id": f"m{n}", "model": model, "usage": {"input_tokens": 1000000, "output_tokens": 0}}
            (sub / f"agent-{n}.jsonl").write_text(json.dumps(first) + "\n" + json.dumps({"type": "assistant", "message": usage}) + "\n")
            (sub / f"agent-{n}.meta.json").write_text(json.dumps({"agentType": agent}))
        self.bin("job", "sync", job_id)
        job = self.job_json(job_id)
        self.assertEqual(set(job["cost_by_agent"]), {"builder", "reviewer-code", "reviewer-ux"})
        self.assertAlmostEqual(job["cost_by_agent"]["builder"], prices["claude-opus-5-5"]["input"], places=3)
        self.assertAlmostEqual(job["cost_usd"], sum(job["cost_by_agent"].values()), places=3)
        out = self.bin("job", "summary").stdout
        self.assertIn("cost by project, step and agent", out)
        self.assertRegex(out, r"alpha\s+\$[\d.]+\s+\(1 job\)")
        self.assertRegex(out, r"Build\s+\$[\d.]+\s+builder")
        self.assertRegex(out, r"Review\s+\$[\d.]+\s+(code|ux)")

    def test_orchestrator_cost_is_shared_between_running_jobs(self):
        import re as _re
        from datetime import datetime, timedelta, timezone
        self.add_issue("me/alpha", 11, "One")
        self.add_issue("me/beta", 12, "Two")
        a = self.bin("job", "create", "alpha", "11").stdout.strip()
        b = self.bin("job", "create", "beta", "12").stdout.strip()
        start = datetime.now(timezone.utc)
        iso = lambda dt: dt.strftime("%Y-%m-%dT%H:%M:%S.000Z")
        slug = _re.sub(r"[^A-Za-z0-9]", "-", str(self.root))
        proj = self.tmp / "claude" / "projects" / slug
        proj.mkdir(parents=True)

        def asst(mid, when):
            return {"type": "assistant", "timestamp": iso(when),
                    "message": {"id": mid, "model": "claude-opus-5-5", "usage": {"input_tokens": 1000000, "output_tokens": 0}}}
        skill = {"type": "assistant", "timestamp": iso(start - timedelta(hours=2)),
                 "message": {"id": "s0", "model": "claude-opus-5-5", "usage": {"input_tokens": 0, "output_tokens": 0},
                             "content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "factory"}}]}}
        lines = [asst("before", start - timedelta(hours=3)),   # before /factory: not the factory's
                 skill,
                 asst("idle", start - timedelta(hours=1)),    # after /factory, no job running: overhead
                 asst("busy", start + timedelta(seconds=30))]  # two jobs running: shared
        (proj / "session1.jsonl").write_text("\n".join(json.dumps(x) for x in lines) + "\n")
        self.bin("job", "sync", a)
        self.bin("job", "sync", b)
        price = json.loads((self.root / "factory" / "config.json").read_text())["prices_usd_per_mtok"]["claude-opus-5-5"]["input"]
        for jid in (a, b):
            self.assertAlmostEqual(self.job_json(jid)["cost_by_agent"]["orchestrator"], price / 2, places=3)
        over = json.loads((self.root / "factory" / "jobs" / "_orchestration.json").read_text())
        self.assertAlmostEqual(over["outside_jobs_usd"], price, places=3)
        out = self.bin("job", "summary").stdout
        self.assertIn("orchestration while no job was running", out)
        self.assertRegex(out, r"Orchestr\.\s+\$")

    def test_orchestration_while_a_job_waits_for_its_author_is_not_billed_to_it(self):
        import re as _re
        from datetime import datetime, timedelta, timezone
        self.add_issue("me/alpha", 15, "Waits")
        a = self.bin("job", "create", "alpha", "15").stdout.strip()
        base = datetime.now(timezone.utc) - timedelta(minutes=30)
        iso = lambda dt: dt.strftime("%Y-%m-%dT%H:%M:%S.000Z")
        path = self.root / "factory" / "jobs" / a / "job.json"
        job = json.loads(path.read_text())
        job.update(started=iso(base), ended=iso(base + timedelta(minutes=20)), stage="merged", history=[
            {"stage": "intake", "ts": iso(base)}, {"stage": "needs-info", "ts": iso(base + timedelta(minutes=5))},
            {"stage": "intake", "ts": iso(base + timedelta(minutes=15))}, {"stage": "merged", "ts": iso(base + timedelta(minutes=20))}])
        path.write_text(json.dumps(job))
        slug = _re.sub(r"[^A-Za-z0-9]", "-", str(self.root))
        proj = self.tmp / "claude" / "projects" / slug
        proj.mkdir(parents=True)
        asst = lambda mid, when: {"type": "assistant", "timestamp": iso(when), "message": {
            "id": mid, "model": "claude-opus-5-5", "usage": {"input_tokens": 1000000, "output_tokens": 0}}}
        skill = {"type": "assistant", "timestamp": iso(base - timedelta(minutes=1)), "message": {
            "id": "s0", "model": "claude-opus-5-5", "usage": {"input_tokens": 0, "output_tokens": 0},
            "content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "factory"}}]}}
        lines = [skill, asst("running", base + timedelta(minutes=1)), asst("parked", base + timedelta(minutes=10)),
                 asst("much-later", base + timedelta(hours=5))]
        (proj / "run.jsonl").write_text("\n".join(json.dumps(x) for x in lines) + "\n")
        other = [{"type": "assistant", "timestamp": iso(base - timedelta(hours=3)), "message": {   # a session that ran no job
            "id": "d0", "model": "claude-opus-5-5", "usage": {"input_tokens": 0, "output_tokens": 0},
            "content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "factory"}}]}}, asst("dev", base - timedelta(hours=2))]
        (proj / "dev.jsonl").write_text("\n".join(json.dumps(x) for x in other) + "\n")
        self.bin("job", "sync", a)
        price = json.loads((self.root / "factory" / "config.json").read_text())["prices_usd_per_mtok"]["claude-opus-5-5"]["input"]
        self.assertAlmostEqual(self.job_json(a)["cost_by_agent"]["orchestrator"], price, places=3)   # only the running minute
        over = json.loads((self.root / "factory" / "jobs" / "_orchestration.json").read_text())
        self.assertAlmostEqual(over["outside_jobs_usd"], price, places=3)       # the parked minute, inside a run
        self.assertAlmostEqual(over["outside_sessions_usd"], 2 * price, places=3)  # a dev session and a message hours later

    def test_queue_gives_the_pr_url_for_a_job_that_needs_a_human(self):
        self.add_issue("me/alpha", 13, "Needs me")
        job_id = self.bin("job", "create", "alpha", "13").stdout.strip()
        path = self.root / "factory" / "jobs" / job_id / "job.json"
        job = json.loads(path.read_text())
        job.update(stage="needs-human", pr=21, pr_url="https://github.com/me/alpha/pull/21")
        path.write_text(json.dumps(job))
        st = self.gh_state()
        st.setdefault("prs", {}).setdefault("me/alpha", {})["21"] = {"head": job["branch"], "state": "OPEN"}
        self.state.write_text(json.dumps(st))
        out = self.bin("job", "queue", "alpha").stdout
        self.assertIn("merge https://github.com/me/alpha/pull/21, or give feedback", out)

    def test_queue_gives_the_issue_url_for_a_job_waiting_for_its_author(self):
        self.add_issue("me/alpha", 14, "Question")
        job_id = self.bin("job", "create", "alpha", "14").stdout.strip()
        path = self.root / "factory" / "jobs" / job_id / "job.json"
        job = json.loads(path.read_text())
        job["stage"] = "needs-info"
        path.write_text(json.dumps(job))
        out = self.bin("job", "queue", "alpha").stdout
        self.assertIn("waiting for the author: https://github.com/me/alpha/issues/14", out)

    # -- merge safety and the drain pipeline
    def to_approved(self, target="alpha", number=1, path="feature.txt", pr=1, text="x\n"):
        """Drive a job through gate and review to an APPROVE decision."""
        self.add_issue(f"me/{target}", number, f"t{number}")
        st = self.gh_state()
        st.setdefault("prs", {})
        self.state.write_text(json.dumps(st))
        job_id, d = self.to_build(target, number)
        self.build_commit(job_id, d, path=path, pr=pr, text=text)
        self.bin("job", "advance", job_id, "gate")
        self.bin("gate", job_id)
        self.bin("job", "advance", job_id, "review")
        (d / "round-1" / "review-code.md").write_text("VERDICT: PASS\n")
        self.bin("job", "advance", job_id, "approve")
        (d / "decision.md").write_text("APPROVE\n")
        return job_id, d

    def assertRefusalKeepsDecision(self, job_id, d, reason):
        """A refusal by `job merge` is its own file: the approver's decision.md is left as written."""
        self.assertEqual((d / "decision.md").read_text(), "APPROVE\n")
        refusal = (d / "merge-refusal.md").read_text()
        self.assertTrue(refusal.startswith("ESCALATE\n"))
        self.assertIn(reason, refusal)
        job = self.job_json(job_id)
        comments = self.gh_state()["prs"][f"me/{job['target']}"][str(job["pr"])]["comments"]
        self.assertTrue(any(reason in c and "needs a human" in c for c in comments), comments)

    def test_feedback_on_a_refused_merge_clears_the_refusal(self):
        job_id, d = self.to_approved(path="test/existing.txt", text="assert nothing\n")
        self.bin("job", "merge", job_id)
        self.assertTrue((d / "merge-refusal.md").exists())
        self.bin("job", "feedback", job_id, stdin="fine, but split the test change\n")
        self.assertFalse((d / "merge-refusal.md").exists())
        self.assertEqual((d / "decision.md").read_text(), "APPROVE\n")

    def merge_calls(self):
        return [c for c in self.gh_state()["calls"] if c[:2] == ["pr", "merge"]]

    def move_main(self, target, path, text="y\n"):
        seed = self.tmp / f"{target}-seed"
        (seed / path).write_text(text)
        sh("git", "add", "-A", cwd=seed)
        sh("git", "commit", "-q", "-m", "main moved", cwd=seed)
        sh("git", "push", "-q", str(self.tmp / f"{target}.git"), "main", cwd=seed)

    def test_merge_refuses_a_commit_added_after_the_review(self):
        job_id, d = self.to_approved()
        wt = Path(self.job_json(job_id)["worktree"])
        (wt / "unreviewed.txt").write_text("sneaked in\n")
        sh("git", "add", "-A", cwd=wt)
        sh("git", "commit", "-q", "-m", "late", cwd=wt)
        self.assertIn("needs-human", self.bin("job", "merge", job_id).stdout)
        self.assertEqual(self.job_json(job_id)["stage"], "needs-human")
        self.assertEqual(self.merge_calls(), [])
        self.assertRefusalKeepsDecision(job_id, d, "changed since the review")

    def test_merge_syncs_a_moved_main_and_pins_the_head_it_merges(self):
        job_id, _ = self.to_approved()
        self.move_main("alpha", "other.txt")
        self.assertIn("merged", self.bin("job", "merge", job_id).stdout)
        [call] = self.merge_calls()
        pushed = sh("git", "rev-parse", self.job_json(job_id)["synced_commit"],
                    cwd=self.root / "targets" / "alpha" / "repo").stdout.strip()
        self.assertEqual(call[call.index("--match-head-commit") + 1], pushed)

    def test_an_interrupted_merge_can_be_resumed_after_the_sync_with_main(self):
        job_id, _ = self.to_approved()
        self.move_main("alpha", "other.txt")
        job = self.job_json(job_id)
        wt = Path(job["worktree"])
        sh("git", "fetch", "-q", "origin", "main", cwd=wt)
        sh("git", "merge", "-q", "--no-edit", "origin/main", cwd=wt)
        job.update(stage="merging", synced_commit=sh("git", "rev-parse", "HEAD", cwd=wt).stdout.strip())
        (self.root / "factory" / "jobs" / job_id / "job.json").write_text(json.dumps(job))
        self.assertIn("merged", self.bin("job", "merge", job_id).stdout)

    def test_a_merge_waits_for_the_other_merge_on_the_same_repo(self):
        job_id, _ = self.to_approved()
        lock = open(self.root / "factory" / "jobs" / ".merge-me-alpha.lock", "w")
        self.addCleanup(lock.close)
        fcntl.flock(lock, fcntl.LOCK_EX)
        proc = subprocess.Popen([str(self.root / "factory" / "bin" / "job"), "merge", job_id], cwd=self.root,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                env={**os.environ, **GIT_ENV, **self.env})
        self.addCleanup(proc.kill)
        with self.assertRaises(subprocess.TimeoutExpired):
            proc.wait(timeout=3)
        self.assertEqual(self.merge_calls(), [])
        fcntl.flock(lock, fcntl.LOCK_UN)
        out, err = proc.communicate(timeout=60)
        self.assertIn("merged", out, err)

    def test_the_second_of_two_incompatible_jobs_is_not_merged(self):
        (self.root / "targets" / "alpha" / "checks.sh").write_text(
            "#!/usr/bin/env bash\nset -e\n! { test -f a.txt && test -f b.txt; }\n")
        first, _ = self.to_approved(number=1, path="a.txt", pr=1)
        second, _ = self.to_approved(number=2, path="b.txt", pr=2)
        self.assertIn("merged", self.bin("job", "merge", first).stdout)
        sh("git", "push", "-q", str(self.tmp / "alpha.git"),
           f"{self.job_json(first)['synced_commit']}:main", cwd=self.root / "targets" / "alpha" / "repo")  # what GitHub does
        self.assertIn("needs-human", self.bin("job", "merge", second).stdout)
        self.assertEqual(len(self.merge_calls()), 1)

    def test_crew_golden_routes_the_security_reviewer_from_the_diff(self):
        shutil.copy(SRC / "factory" / "bin" / "crew-golden", self.root / "factory" / "bin" / "crew-golden")
        stub = self.root / "factory" / "bin" / "crew-session"
        stub.write_text(FAKE_CREW)
        stub.chmod(0o755)
        self.add_issue("me/alpha", 1, "t")
        st = self.gh_state()
        st["prs"] = {}
        self.state.write_text(json.dumps(st))
        job_id = self.bin("job", "create", "alpha", "1").stdout.strip()
        res = self.bin("crew-golden", job_id)
        job = self.job_json(job_id)
        self.assertIn("security", job["reviews"], res.stdout)
        self.assertEqual(job["stage"], "merged", res.stdout)

    # -- gate v2: clean worktree, clean environment, guarded tests, JUnit
    def checks(self, script, target="alpha"):
        (self.root / "targets" / target / "checks.sh").write_text("#!/usr/bin/env bash\nset -e\n" + script + "\n")

    def to_gate(self, number=1, path="feature.txt"):
        self.add_issue("me/alpha", number, "t")
        st = self.gh_state()
        st.setdefault("prs", {})
        self.state.write_text(json.dumps(st))
        job_id, d = self.to_build("alpha", number)
        self.build_commit(job_id, d, path=path)
        self.bin("job", "advance", job_id, "gate")
        return job_id, d

    def test_the_gate_sees_only_what_is_committed_and_leaves_no_worktree(self):
        self.checks("test -f local-only.txt")
        job_id, _ = self.to_gate()
        wt = Path(self.job_json(job_id)["worktree"])
        (wt / "local-only.txt").write_text("never committed\n")
        self.assertIn("GATE: FAIL", self.bin("gate", job_id, ok=False).stdout)
        trees = sh("git", "worktree", "list", cwd=self.root / "targets" / "alpha" / "repo").stdout.strip().splitlines()
        self.assertEqual(len(trees), 2, trees)   # the clone and the job's worktree

    def test_the_checks_get_no_secret_and_no_real_home(self):
        self.env.update(SECRET_TOKEN="s3cret", HOME=str(self.tmp))
        self.checks(f'test -z "${{SECRET_TOKEN:-}}"\ntest "$HOME" != "{self.tmp}"\ntest "$CI" = 1')
        job_id, _ = self.to_gate()
        self.assertIn("GATE: PASS", self.bin("gate", job_id).stdout)
        cfg = self.root / "factory" / "config.json"
        config = json.loads(cfg.read_text())
        config["gate"]["pass_env"] = ["SECRET_TOKEN"]
        cfg.write_text(json.dumps(config))
        self.assertIn("GATE: FAIL", self.bin("gate", job_id, ok=False).stdout)

    def junit(self, *cases):
        xml = "<testsuites><testsuite>" + "".join(cases) + "</testsuite></testsuites>"
        self.checks(f"cat > \"$FACTORY_JUNIT_DIR/unit.xml\" <<'XML'\n{xml}\nXML")

    def test_the_gate_stores_the_junit_report_and_the_job_records_it(self):
        self.junit('<testcase name="a"/>', '<testcase name="b"><skipped/></testcase>')
        job_id, d = self.to_gate()
        self.bin("gate", job_id)
        self.assertIn("TESTS: 2 run, 0 failed, 1 skipped", (d / "round-1" / "checks.md").read_text())
        self.assertIn('name="b"', (d / "round-1" / "checks.junit.xml").read_text())
        self.bin("job", "sync", job_id)
        self.assertEqual(self.job_json(job_id)["gate_report"],
                         {"tests": "2 run, 0 failed, 1 skipped", "guarded": [], "fail_to_pass": "no test file changed",
                          "flaky": "none", "coverage": "not reported", "levels": "unit 2"})

    # -- gate v2, part 2: levels, fail-to-pass, flaky tests, diff coverage
    # test/<name>.case holds a string; that test passes when app.txt contains it.
    CASES = r"""
xml='<testsuites><testsuite>'
for f in test/*.case; do
  [ -e "$f" ] || continue
  n=$(basename "$f" .case)
  if grep -qF "$(cat "$f")" app.txt; then xml+="<testcase classname=\"t\" name=\"$n\"/>"
  else xml+="<testcase classname=\"t\" name=\"$n\"><failure message=\"no\"/></testcase>"; fi
done
echo "$xml</testsuite></testsuites>" > "$FACTORY_JUNIT_DIR/unit.xml"
"""

    def set_config(self, section=None, target=None, **kw):
        path = self.root / "factory" / "config.json"
        cfg = json.loads(path.read_text())
        (cfg["targets"][target] if target else cfg[section]).update(kw)
        path.write_text(json.dumps(cfg))

    def gated(self, files, number=1):
        """A job whose branch commits `files` ({path: text}), at the gate."""
        self.add_issue("me/alpha", number, "t")
        st = self.gh_state()
        st.setdefault("prs", {})
        self.state.write_text(json.dumps(st))
        job_id, d = self.to_build("alpha", number)
        for path, text in files.items():
            self.build_commit(job_id, d, path=path, text=text)
        self.bin("job", "advance", job_id, "gate")
        return job_id, d

    def verdict(self, job_id, d, ok=True):
        self.bin("gate", job_id, ok=ok)
        return header_of((d / "round-1" / "checks.md").read_text())

    def test_a_new_test_that_fails_without_the_change_passes_fail_to_pass(self):
        self.checks(self.CASES)
        job_id, d = self.gated({"app.txt": "hello\nfeature\n", "test/new.case": "feature"})
        h = self.verdict(job_id, d)
        self.assertEqual(h["GATE"], "PASS")
        self.assertEqual(h["FAIL_TO_PASS"], "1 of 1 new tests fail without the change")

    def test_a_new_test_that_already_passes_on_the_base_fails_the_gate(self):
        self.checks(self.CASES)
        job_id, d = self.gated({"test/new.case": "hello"})
        h = self.verdict(job_id, d, ok=False)
        self.assertEqual(h["GATE"], "FAIL")
        self.assertIn("0 of 1 new tests fail without the change; pass without it: t::new", h["FAIL_TO_PASS"])
        self.set_config("gate", fail_to_pass="report")
        self.assertEqual(self.verdict(job_id, d)["GATE"], "PASS")

    def test_a_flaky_test_fails_the_gate(self):
        counter = self.tmp / "runs"
        self.checks(f'n=$(cat "{counter}" 2>/dev/null || echo 0); echo $((n+1)) > "{counter}"\n'
                    'if [ "$n" = 1 ]; then r=\'<failure message="no"/>\'; else r=""; fi\n'
                    'echo "<testsuites><testsuite><testcase classname=\\"t\\" name=\\"flaky\\">$r</testcase>'
                    '</testsuite></testsuites>" > "$FACTORY_JUNIT_DIR/unit.xml"')
        job_id, d = self.gated({"feature.txt": "x\n"})
        h = self.verdict(job_id, d, ok=False)
        self.assertEqual(h["FLAKY"], "t::flaky")

    def test_diff_coverage_below_the_threshold_fails_the_gate(self):
        self.checks('printf "SF:$PWD/app.txt\\nDA:1,1\\nDA:2,1\\nDA:3,0\\nend_of_record\\n" > "$FACTORY_COVERAGE_DIR/lcov.info"')
        job_id, d = self.gated({"app.txt": "hello\nb\nc\n"})
        h = self.verdict(job_id, d, ok=False)
        self.assertEqual(h["COVERAGE"], "50% (1 of 2 added executable lines)")
        self.set_config("gate", diff_coverage_min=50)
        self.assertEqual(self.verdict(job_id, d)["GATE"], "PASS")

    def test_a_required_level_must_report_tests(self):
        self.set_config(target="alpha", required_levels=["unit", "lint"])
        self.checks('echo "<testsuite><testcase name=\\"a\\"/></testsuite>" > "$FACTORY_JUNIT_DIR/unit.xml"')
        job_id, d = self.gated({"feature.txt": "x\n"})
        h = self.verdict(job_id, d, ok=False)
        self.assertEqual(h["LEVELS"], "unit 1")
        self.assertIn("required level(s): lint", (d / "round-1" / "checks.md").read_text())
        self.checks('for l in unit lint; do echo "<testsuite><testcase name=\\"a\\"/></testsuite>" > "$FACTORY_JUNIT_DIR/$l.xml"; done')
        h = self.verdict(job_id, d)
        self.assertEqual((h["GATE"], h["LEVELS"]), ("PASS", "lint 1, unit 1"))

    def test_checks_that_rewrite_tracked_files_fail_the_gate(self):
        self.checks("echo changed >> app.txt")
        job_id, d = self.gated({"feature.txt": "x\n"})
        self.assertIn("changed tracked files: app.txt", self.bin("gate", job_id, ok=False).stdout + (d / "round-1" / "checks.md").read_text())

    def test_a_failed_test_fails_the_gate_even_when_the_script_exits_zero(self):
        self.junit('<testcase name="a"><failure message="no"/></testcase>')
        job_id, _ = self.to_gate()
        self.assertIn("GATE: FAIL", self.bin("gate", job_id, ok=False).stdout)

    def test_the_report_says_when_there_is_no_test_level_report(self):
        job_id, d = self.to_gate()
        self.bin("gate", job_id)
        self.assertIn("TESTS: not reported", (d / "round-1" / "checks.md").read_text())
        self.assertIn('name="checks.sh"', (d / "round-1" / "checks.junit.xml").read_text())

    def test_a_branch_that_edits_an_existing_test_is_not_merged_by_the_factory(self):
        job_id, d = self.to_approved(path="test/existing.txt", text="assert nothing\n")
        self.assertIn("GUARDED: test/existing.txt", (d / "round-1" / "checks.md").read_text())
        self.assertIn("needs-human", self.bin("job", "merge", job_id).stdout)
        self.assertEqual(self.merge_calls(), [])
        self.assertRefusalKeepsDecision(job_id, d, "test/existing.txt")

    def test_deleting_a_test_or_adding_a_conftest_is_guarded_but_a_new_test_is_not(self):
        job_id, d = self.to_gate(path="test/new.txt")
        self.bin("gate", job_id)
        self.assertIn("GUARDED: none", (d / "round-1" / "checks.md").read_text())
        wt = Path(self.job_json(job_id)["worktree"])
        (wt / "test" / "existing.txt").unlink()
        (wt / "conftest.py").write_text("collect_ignore = ['test']\n")
        sh("git", "add", "-A", cwd=wt)
        sh("git", "commit", "-q", "-m", "drop", cwd=wt)
        self.bin("gate", job_id)
        self.assertIn("GUARDED: conftest.py, test/existing.txt", (d / "round-1" / "checks.md").read_text())

    def test_unknown_target_is_refused(self):
        res = self.bin("job", "create", "nope", "1", ok=False)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("unknown target", res.stderr)


if __name__ == "__main__":
    unittest.main()
