"""Regression checks for broken install metadata and portable skill resources."""
import importlib.util
import json
import shutil
import subprocess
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
            skill = root / 'plugins/swift-quality/skills/swift-testing/SKILL.md'
            original = skill.read_text()
            skill.write_text(original + '\n[Required](references/missing.md)\n')
            self.assertTrue(any('missing or non-portable' in e for e in validator.validate(root)))
            skill.write_text(original.replace('description: "', 'description: ', 1))
            self.assertTrue(any('quote a description' in e for e in validator.validate(root)))
            skill.write_text(original)
            manifest = root / 'plugins/swift-quality/.codex-plugin/plugin.json'
            original = manifest.read_text()
            manifest.write_text(original.replace('"./skills/"', '"./missing/"'))
            self.assertTrue(any('shared skills directory' in e for e in validator.validate(root)))
            manifest.write_text(original)

            market = root / '.agents/plugins/marketplace.json'
            original = market.read_text()
            data = json.loads(original)
            data['plugins'].pop()
            market.write_text(json.dumps(data))
            self.assertTrue(any('exactly once' in e for e in validator.validate(root)))
            market.write_text(original)
            data = json.loads(original)
            data['plugins'][0]['source']['path'] = './plugins/swift-quality'
            market.write_text(json.dumps(data))
            self.assertTrue(any('invalid Codex marketplace source' in e for e in validator.validate(root)))
            market.write_text(original)

            agent = root / 'plugins/swift-quality/agents/swift-test-creator.md'
            original = agent.read_text()
            agent.write_text(original.replace('  - swift-quality:swift-testing', '  - swift-language:modern-swift'))
            self.assertTrue(any('own plugin' in e for e in validator.validate(root)))
            agent.write_text(original)

            script = root / 'scripts/bump-plugin-version.sh'
            before = {p: p.read_bytes() for p in root.rglob('*') if p.is_file()}
            for args in [('../swift-quality',), ('swift-quality', 'typo'), ('unknown',)]:
                result = subprocess.run(['bash', str(script), *args], capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(before, {p: p.read_bytes() for p in root.rglob('*') if p.is_file()})
            major, minor, _ = map(int, json.loads(manifest.read_text())['version'].split('.'))
            subprocess.run(['bash', str(script), 'swift-quality', 'minor'], check=True, capture_output=True)
            self.assertEqual(json.loads(manifest.read_text())['version'], f'{major}.{minor + 1}.0')
            self.assertEqual(validator.validate(root), [])
            changed = {str(p.relative_to(root)) for p, content in before.items() if p.read_bytes() != content}
            self.assertEqual(changed, {
                '.claude-plugin/marketplace.json',
                'plugins/swift-quality/.claude-plugin/plugin.json',
                'plugins/swift-quality/.codex-plugin/plugin.json',
                'plugins/swift-quality/README.md',
            })
            subprocess.run(['bash', str(script), 'poteto', 'patch'], check=True, capture_output=True)
            self.assertEqual(validator.validate(root), [])


if __name__ == '__main__':
    unittest.main()
