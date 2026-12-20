"""The docs and diagrams follow the code: see "Definition of Done doc" in AGENTS.md."""

import ast
import hashlib
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS = sorted(p.stem for p in (ROOT / ".claude" / "agents").glob("*.md"))
MANUAL = (ROOT / "docs" / "manuel-factory.html").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")
PIPELINE = (ROOT / "docs" / "diagrams" / "pipeline.mmd").read_text(encoding="utf-8")
# Words that follow "/factory" in an example of free text ("/factory why is #3 waiting?").
FREE_TEXT = {"add", "ajoute", "feedback", "for", "o", "pour", "pourquoi", "qu", "quels", "r", "reject", "rejette",
             "reply", "what", "which", "why"}


def run(*args):
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)


def stages():
    """Every stage of TRANSITIONS in factory/bin/job, read without importing it."""
    tree = ast.parse((ROOT / "factory" / "bin" / "job").read_text(encoding="utf-8"))
    table = next(ast.literal_eval(n.value) for n in tree.body
                 if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "TRANSITIONS")
    return set(table) | set().union(*table.values())


def translations():
    """The manual's strings in both languages, generated ones included."""
    table = json.loads(re.search(r"^var I18N=(.*);$", MANUAL, re.M).group(1))
    generated = json.loads(re.search(r"<script>window\.GEN_I18N=(.*);</script>", MANUAL).group(1))
    return {lang: {**table[lang], **generated[lang]} for lang in ("en", "fr")}


class Generated(unittest.TestCase):
    def test_generated_blocks_are_current(self):
        res = run("docs/diagrams/generate.py", "--check")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_evals_doc_is_current(self):
        res = run("factory/bin/eval", "docs")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.rstrip(), (ROOT / "docs" / "EVALS.md").read_text(encoding="utf-8").rstrip(),
                         "run factory/bin/eval docs > docs/EVALS.md")


class Agents(unittest.TestCase):
    def test_every_agent_is_documented(self):
        manual_table = re.search(r"<!-- gen:agents -->(.*?)<!-- /gen:agents -->", MANUAL, re.S).group(1)
        for name in AGENTS:
            with self.subTest(name):
                self.assertIn(f"`{name}`", README)
                self.assertIn(f"<code>{name}</code>", manual_table)
                self.assertIn(f'{name.replace("-", "_")}["{name}<br/>', PIPELINE)

    def test_no_doc_names_a_missing_agent(self):
        docs = [ROOT / "README.md", ROOT / "AGENTS.md", *sorted((ROOT / "docs").glob("*.md")),
                *sorted((ROOT / "docs" / "diagrams").glob("*.mmd")), ROOT / "docs" / "manuel-factory.html"]
        for path in docs:
            text = path.read_text(encoding="utf-8")
            named = set(re.findall(r"\breviewer-(?:code|ux|ui|security|[a-z]+(?=`|</code>))", text))
            named |= {f"reviewer-{n}" for n in re.findall(r'data-node="rev-([a-z]+)"', text)}
            with self.subTest(path.name):
                self.assertEqual(named - set(AGENTS), set())

    def test_no_doc_names_a_missing_stage(self):
        known = stages() | {"done"}
        simulator = re.search(r"var STAGE_NAME_KEY=\{(.*?)\}", MANUAL).group(1)
        self.assertEqual(set(re.findall(r"(\w+):'st_", simulator)) - known, set())
        steps = README.split("| Step | Who | What it does |")[1].split("\n\n")[0]
        self.assertEqual(set(re.findall(r"^\| ([a-z-]+) \|", steps, re.M)) - known, set())


class Commands(unittest.TestCase):
    def test_every_listed_command_exists_in_the_skill(self):
        skill = (ROOT / ".claude" / "skills" / "factory" / "SKILL.md").read_text(encoding="utf-8")
        known = set(re.findall(r"^/factory ([a-z]+)", skill, re.M))
        self.assertIn("run", known)
        for path in (ROOT / "AGENTS.md", ROOT / "README.md", ROOT / "docs" / "manuel-factory.html"):
            used = set(re.findall(r"/factory ([a-z]+)", path.read_text(encoding="utf-8")))
            with self.subTest(path.name):
                self.assertEqual(used - known - FREE_TEXT, set())


class Manual(unittest.TestCase):
    def test_both_languages_have_the_same_strings(self):
        table = translations()
        self.assertEqual(set(table["en"]) ^ set(table["fr"]), set())
        used = set(re.findall(r'data-(?:i18n|alt|aria)="([\w-]+)"', MANUAL))
        self.assertEqual(used - set(table["en"]), set())

    def test_simulator_follows_the_drawing(self):
        def box(node):
            x, y, w, h = re.search(rf'data-node="{node}"><rect class="[\w-]+" x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)"',
                                   MANUAL).groups()
            return int(x), int(y), int(w), int(h)

        rows = dict(re.findall(r"(\w+):(\d+)", re.search(r"var REVY=\{(.*?)\}", MANUAL).group(1)))
        for lens, y in rows.items():
            with self.subTest(lens):
                self.assertEqual(int(y), box(f"rev-{lens}")[1] + box(f"rev-{lens}")[3] // 2)
        x, y, w, h = box("issues")
        self.assertIn(f"start:'M{x + w} {y + h // 2}H", MANUAL)


class Diagrams(unittest.TestCase):
    def test_every_source_has_a_current_image(self):
        manifest = json.loads((ROOT / "docs" / "img" / "diagrams.json").read_text(encoding="utf-8"))
        sources = sorted((ROOT / "docs" / "diagrams").glob("*.mmd"))
        self.assertEqual(sorted(manifest), [f"docs/img/{s.stem}.png" for s in sources])
        for src in sources:
            with self.subTest(src.name):
                self.assertTrue((ROOT / "docs" / "img" / f"{src.stem}.png").is_file())
                self.assertEqual(manifest[f"docs/img/{src.stem}.png"]["sha256"], hashlib.sha256(src.read_bytes()).hexdigest(),
                                 "the source changed: run docs/diagrams/render.sh")

    def test_every_referenced_image_exists(self):
        for name in set(re.findall(r"docs/img/[\w-]+\.png", README + MANUAL)):
            with self.subTest(name):
                self.assertTrue((ROOT / name).is_file())


if __name__ == "__main__":
    unittest.main()
