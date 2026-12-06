"""Exact optional-media closure; no recorder, GUI or provider execution."""

import ast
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
    "docs/qualification.md",
    *(str(SKILL / name) for name in (
        "SKILL.md", "reference.md", "dependencies.json", "project-contract.json")),
}
OWNERS = {"presentation-iteration", "screen-capture", "video-production"}
NEW_OWNERS = {"canva-mcp", "kanso-ma-ux", "marketing-collateral", "social-platform-image-sizes",
              "team-bio-portraits", "website-branding-process"}
OWNERS.update(NEW_OWNERS)
FILES.update({'MIGRATION.md', 'tests/test_media_remainder.py', 'tests/portraits/test_contact_sheet.py'})
for name in NEW_OWNERS:
    FILES.update(f'skills/{name}/{file}' for file in ('SKILL.md', 'dependencies.json'))
for name in ('canva-mcp', 'marketing-collateral', 'social-platform-image-sizes', 'website-branding-process'):
    FILES.add(f'skills/{name}/reference.md')
FILES.update(f'skills/team-bio-portraits/{file}' for file in ('setup.md', 'pillow.lock.json', 'scripts/contact_sheet.py'))
CAPTURE = Path("skills/screen-capture")
PRODUCTION = Path("skills/video-production")
FILES.update(str(CAPTURE / name) for name in (
    "SKILL.md", "dependencies.json", "project-contract.json", "setup.md",
    "reference.md", "capture-modes.md", "capability-intent.md", "native-wayland.md", "x11-window.md",
    "remote-capture.md", "phone-audio-demo.md",
    "scripts/portal_capture_contract.py", "scripts/portal_consent_store.py",
    "scripts/x11_capture_contract.py", "scripts/remote_capture_contract.py",
    "scripts/gstreamer_crop.py"))
FILES.update(str(PRODUCTION / name) for name in (
    "SKILL.md", "dependencies.json", "project-contract.json", "setup.md",
    "reference.md", "quality-profiles.md", "ai-narrated-browser-demo.md",
    "phone-caption-editing.md"))
FILES.update("tests/" + name for name in (
    "test_portal_capture_contract.py", "test_portal_consent_store.py",
    "test_x11_capture_contract.py", "test_remote_capture_contract.py",
    "test_window_crop.py", "native/test_gstreamer_crop.py"))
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
    if index["skills"] != {name: {"manifest": f"skills/{name}/dependencies.json"}
                            for name in OWNERS}:
        raise ValueError("wrong skill owner")
    if index["development"]["marketplace_validation"]["revision"] != PIN:
        raise ValueError("floating marketplace")
    for path in (root / "skills").rglob("*"):
        if not path.is_file():
            continue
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
    for name in {"screen-capture", "video-production"}:
        owner = root / "skills" / name
        entry = (owner / "SKILL.md").read_text()
        for required in (f"name: {name}", "disable-model-invocation: true",
                         "agent-skills-exchange-dependencies: dependencies.json"):
            if required not in entry.split("---", 2)[1]:
                raise ValueError("wrong activation or dependency declaration")
        manifest = load(owner / "dependencies.json")
        if any(p["support"] != {"status": "declared", "evidence": []}
               for p in manifest["platforms"]):
            raise ValueError("false runtime qualification")
        if manifest["network"] or manifest["credentials"] or manifest["hosts"]:
            raise ValueError("unexpected bundled live access")
        if name == "video-production" and (manifest["features"] != ["guidance"]
                                           or manifest["software"]):
            raise ValueError("unrequested production dependency")
        if name == "screen-capture":
            frontmatter = entry.split("---", 2)[1]
            intent = json.loads(frontmatter.split("agent-skills-exchange-capability-intent: >-\n", 1)[1].strip())
            if set(intent) != {"version", "grants", "requires"} or intent["version"] != 1 or intent["grants"] is not False:
                raise ValueError("invalid or authorising capability intent")
            if set(intent["requires"]) != {"file_read", "file_write", "shell"} or "allowed-tools:" in frontmatter:
                raise ValueError("wrong requirements or tool preapproval")
            if set(manifest["features"]) != {"guidance", "offline-contracts", "native-metadata"}:
                raise ValueError("unexpected recorder capability")
            if {s["id"] for s in manifest["software"]} != {"python3", "pygobject", "gstreamer"}:
                raise ValueError("incomplete helper dependency closure")
            for item in manifest["software"]:
                local(root, owner, item["installation"]["instructions"])
        contract = load(owner / "project-contract.json")
        for reference in contract["references"]:
            local(root, owner, reference)
        adapter = contract["project_adapter_contract"]
        local(root, owner, adapter["path"])
        if adapter["bundled"] is not False or "blocks" not in adapter["required_for"]:
            raise ValueError("false runtime bundling")
    for name in NEW_OWNERS:
        owner = root/'skills'/name
        entry = (owner/'SKILL.md').read_text()
        for required in (f'name: {name}', 'disable-model-invocation: true',
                         'agent-skills-exchange-dependencies: dependencies.json'):
            if required not in entry.split('---', 2)[1]:
                raise ValueError('Wrong new skill declaration')
        manifest = load(owner/'dependencies.json')
        if manifest['hosts'] or manifest['network'] or manifest['credentials'] or manifest['skills']:
            raise ValueError('Unexpected host/provider activation')
        if name != 'team-bio-portraits' and (manifest['features'] != ['guidance'] or manifest['software']):
            raise ValueError('Unrequested runtime dependency')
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
    for required in ("short-demo-recording", "retired and not\nincluded", "remain unresolved"):
        if required not in readme:
            raise ValueError("missing retired-recorder disclosure")


class PackageTests(unittest.TestCase):
    def test_complete_candidate(self):
        validate(ROOT)

    def test_helpers_do_not_execute_capture(self):
        for path in (ROOT / CAPTURE / "scripts").glob("*.py"):
            tree = ast.parse(path.read_text())
            for node in ast.walk(tree):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    modules = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module]
                    self.assertFalse(set(modules) & {"subprocess", "socket", "requests", "dbus"})
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                    self.assertNotIn(node.func.attr, {"system", "popen", "execv", "execve", "spawnv"})

    def test_shared_profiles_and_no_legacy_launch(self):
        text = (ROOT / PRODUCTION / "quality-profiles.md").read_text()
        for name in ("Analysis", "Internal explanation", "Customer/social"):
            self.assertIn(name, text)
        self.assertFalse(list((ROOT / CAPTURE).rglob("*.sh")))
        self.assertFalse((ROOT / "skills/short-demo-recording").exists())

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

    def test_capture_missing_helper(self):
        self.mutation(lambda root: (root / CAPTURE / "scripts/portal_capture_contract.py").unlink())

    def test_capture_missing_native_test(self):
        self.mutation(lambda root: (root / "tests/native/test_gstreamer_crop.py").unlink())

    def test_capture_private_context(self):
        self.replace(CAPTURE / "native-wayland.md", "# Window-only", "/home/private\n# Window-only")

    def test_capture_false_bundling(self):
        self.replace(CAPTURE / "project-contract.json", '"bundled": false', '"bundled": true')

    def test_capture_false_runtime_claim(self):
        self.replace(CAPTURE / "dependencies.json", '"status": "declared"', '"status": "verified"')

    def test_intent_never_grants_authority(self):
        self.replace(CAPTURE / "SKILL.md", '"grants":false', '"grants":true')

    def test_production_unconfined_link(self):
        self.replace(PRODUCTION / "SKILL.md", "(setup.md)", "(../../../outside.md)")


if __name__ == "__main__":
    unittest.main()
