"""Presentation-only closure checks; no recorder, GUI or provider execution."""

import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skills/presentation-iteration")
FILES = {
    ".gitignore", ".github/workflows/validate.yml", "README.md", "LICENSE",
    "NOTICE.md", "CONTRIBUTING.md", "dependencies.json",
    "scripts/validate-marketplace.py", "tests/test_package.py",
    *(str(SKILL / name) for name in (
        "SKILL.md", "reference.md", "dependencies.json", "project-contract.json")),
}
PRIVATE = re.compile(
    r"/home/|/data_drive/|(?:\d{1,3}\.){3}\d{1,3}|"
    r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}|"
    r"\.cursor-secrets|\.skillspector-baseline", re.I)
PIN = "39565f41e7743f64b3216106eabf9f7894aaf215"
ACTION = "actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803"


def load(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate key")
            result[key] = value
        return result
    return json.loads(path.read_text(), object_pairs_hook=unique)


def local(root, parent, relative):
    if not relative or Path(relative).is_absolute():
        raise ValueError("empty or absolute reference")
    path = (parent / relative).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError("missing or unconfined reference")
    return path


def validate(root):
    if root.is_symlink():
        raise ValueError("symlink root")
    actual = set()
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if relative.parts[0] == ".git":
            continue
        if path.is_symlink():
            raise ValueError("symlink dependency")
        if path.is_file():
            actual.add(str(relative))
    if actual != FILES:
        raise ValueError("missing or unexplained package member")
    folder = root / SKILL
    index = load(root / "dependencies.json")
    if index["skills"] != {"presentation-iteration": {
        "manifest": str(SKILL / "dependencies.json")
    }}:
        raise ValueError("wrong skill owner")
    if index["development"]["marketplace_validation"]["revision"] != PIN:
        raise ValueError("floating marketplace")
    for path in folder.iterdir():
        text = path.read_text()
        if PRIVATE.search(text):
            raise ValueError("private source marker")
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)]+)\)", text):
                local(root, path.parent, link.split("#", 1)[0])
    entry = (folder / "SKILL.md").read_text()
    if not entry.startswith("---\n"):
        raise ValueError("missing frontmatter")
    frontmatter = entry.split("---", 2)[1]
    for required in ("name: presentation-iteration",
                     "disable-model-invocation: true",
                     "agent-skills-exchange-dependencies: dependencies.json"):
        if required not in frontmatter:
            raise ValueError("missing activation/dependency declaration")
    manifest = load(folder / "dependencies.json")
    if manifest != {
        "schema_version": 1, "features": ["guidance"],
        "platforms": [{"id": "instruction-only", "os": "any",
                       "distribution": "any", "version": {"scheme": "none", "constraint": ""},
                       "architectures": ["any"], "applies_to": ["guidance"],
                       "support": {"status": "declared", "evidence": []}}],
        "hosts": [], "software": [], "skills": [], "network": [],
        "credentials": [], "lockfiles": []
    }:
        raise ValueError("changed guidance-only dependency contract")
    contract = load(folder / "project-contract.json")
    for reference in contract["references"]:
        local(root, folder, reference)
    adapter = contract["project_adapter_contract"]
    local(root, folder, adapter["path"])
    if adapter["bundled"] is not False or "blocks" not in adapter["required_for"]:
        raise ValueError("false bundling or optional mandatory check")
    workflow = (root / ".github/workflows/validate.yml").read_text()
    if re.findall(r"uses: (\S+)", workflow) != [ACTION, ACTION]:
        raise ValueError("unpinned action")
    for required in ("contents: read", f"ref: {PIN}", "packages:",
                     "python3 -B -I -m unittest", "scripts/validate-marketplace.py"):
        if required not in workflow:
            raise ValueError("missing offline CI requirement")
    if workflow.count("persist-credentials: false") != 2:
        raise ValueError("persisted credentials")
    if "GNU GENERAL PUBLIC LICENSE" not in (root / "LICENSE").read_text():
        raise ValueError("missing licence")
    readme = (root / "README.md").read_text()
    for required in ("only", "short-demo-recording", "not included", "remain unresolved"):
        if required not in readme:
            raise ValueError("missing unfinished-recorder disclosure")


class PackageTests(unittest.TestCase):
    def test_complete_candidate(self):
        validate(ROOT)

    def mutation(self, mutate):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "candidate"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git"))
            mutate(root)
            with self.assertRaises((ValueError, KeyError)):
                validate(root)

    def test_missing_reference(self):
        self.mutation(lambda root: (root / SKILL / "reference.md").unlink())

    def test_unexplained_payload(self):
        self.mutation(lambda root: (root / "extra.txt").write_text("unexplained"))

    def test_duplicate_owner(self):
        self.mutation(lambda root: shutil.copytree(root / SKILL, root / "skills/copy"))

    def test_symlink_reference(self):
        def mutate(root):
            path = root / SKILL / "reference.md"
            path.unlink()
            path.symlink_to(root / "README.md")
        self.mutation(mutate)

    def replace(self, path, old, new):
        def mutate(root):
            target = root / path
            text = target.read_text()
            self.assertIn(old, text)
            target.write_text(text.replace(old, new))
        self.mutation(mutate)

    def test_unconfined_link(self):
        self.replace(SKILL / "SKILL.md", "(reference.md)", "(../../../outside.md)")

    def test_private_context(self):
        self.replace(SKILL / "reference.md", "# Project", "/home/private\n# Project")

    def test_duplicate_json_key(self):
        self.replace(SKILL / "dependencies.json", '"schema_version": 1,',
                     '"schema_version": 1, "schema_version": 1,')

    def test_false_bundling(self):
        self.replace(SKILL / "project-contract.json", '"bundled": false', '"bundled": true')

    def test_floating_action(self):
        self.replace(Path(".github/workflows/validate.yml"), ACTION, "actions/checkout@main")

    def test_unreported_recorder(self):
        self.replace(Path("README.md"), "remain unresolved", "passed")

    def test_false_runtime_claim(self):
        self.replace(SKILL / "dependencies.json", '"status": "declared"', '"status": "verified"')


if __name__ == "__main__":
    unittest.main()
