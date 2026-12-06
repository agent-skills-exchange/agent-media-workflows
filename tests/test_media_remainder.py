"""Offline source/dependency tests; optional pixel tests live separately."""
import ast
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
TEAM = ROOT/'skills/team-bio-portraits'


class MediaRemainderTests(unittest.TestCase):
    def test_explicit_non_granting_capability_intent(self):
        header = (TEAM/'SKILL.md').read_text().split('---', 2)[1]
        intent = json.loads(header.split('agent-skills-exchange-capability-intent: >-\n')[1].strip())
        self.assertEqual(intent, {'version': 1, 'grants': False, 'requires': ['file_read', 'file_write']})
        self.assertNotIn('allowed-tools:', header)

    def test_pillow_dependency_lock(self):
        manifest = json.loads((TEAM/'dependencies.json').read_text())
        self.assertEqual(manifest['features'], ['guidance', 'contact-sheet'])
        self.assertEqual({item['id'] for item in manifest['software']}, {'python3', 'pillow'})
        pillow = next(item for item in manifest['software'] if item['id'] == 'pillow')
        self.assertEqual(pillow['version'], {'scheme': 'exact', 'constraint': '12.1.1'})
        lock = manifest['lockfiles'][0]
        self.assertEqual(hashlib.sha256((TEAM/lock['path']).read_bytes()).hexdigest(), lock['sha256'])
        source = json.loads((TEAM/lock['path']).read_text())
        self.assertEqual(source['license'], 'MIT-CMU')
        self.assertEqual(source['sha256'], '9ad8fa5937ab05218e2b6a4cff30295ad35afd2f83ac592e68c0d871bb0fdbc4')

    def test_no_service_or_command_executor(self):
        tree = ast.parse((TEAM/'scripts/contact_sheet.py').read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                self.assertFalse({item.name for item in node.names} & {'socket', 'subprocess', 'requests'})
            if isinstance(node, ast.ImportFrom):
                self.assertNotIn(node.module, {'socket', 'subprocess', 'requests'})

    def test_no_private_identity_markers(self):
        for name in ('canva-mcp', 'kanso-ma-ux', 'marketing-collateral', 'social-platform-image-sizes',
                     'team-bio-portraits', 'website-branding-process'):
            for path in (ROOT/'skills'/name).rglob('*'):
                if path.is_file():
                    text = path.read_text().lower()
                    for marker in ('ajlennon', 'dynamicdevices', 'active-esl', 'salvus', 'dionne', 'elanco'):
                        self.assertNotIn(marker, text)

    def test_old_size_tables_not_fresh_defaults(self):
        text = (ROOT/'skills/social-platform-image-sizes/SKILL.md').read_text()
        self.assertIn('current official', text)
        self.assertIn('secondary guide', text)
        self.assertIn('old example', text)

    def test_branding_approval_and_evidence_retained(self):
        text = (ROOT/'skills/website-branding-process/reference.md').read_text()
        for term in ('4.5:1', '3:1', '44px', 'explicit approval', "isn't automatically full sign-off"):
            self.assertIn(term, text)
