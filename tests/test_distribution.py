"""Regression checks for broken install metadata and portable skill resources."""
import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validate', ROOT / 'scripts/validate.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class DistributionTest(unittest.TestCase):
    def test_distribution_and_regressions(self):
        self.assertEqual(validator.validate(ROOT), [])
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / 'repo'
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            skill = root / 'plugins/swift-engineering/skills/swift-testing/SKILL.md'
            original = skill.read_text()
            skill.write_text(original + '\n[Required](references/missing.md)\n')
            self.assertTrue(any('missing or non-portable' in e for e in validator.validate(root)))
            skill.write_text(original.replace('description: "', 'description: ', 1))
            self.assertTrue(any('quote a description' in e for e in validator.validate(root)))
            skill.write_text(original)
            manifest = root / 'plugins/swift-engineering/.codex-plugin/plugin.json'
            manifest.write_text(manifest.read_text().replace('"./skills/"', '"./missing/"'))
            self.assertTrue(any('shared skills directory' in e for e in validator.validate(root)))


if __name__ == '__main__':
    unittest.main()
