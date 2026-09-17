#!/usr/bin/env python3
"""Exercise the pinned Skills CLI in temporary projects, never global config."""
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PLUGINS = sorted(p for p in (ROOT / 'plugins').iterdir() if p.is_dir())


def verify(source, plugins, agent):
    expected = {p.parent.name: p.parent for plugin in plugins for p in (plugin / 'skills').glob('*/SKILL.md')}
    with tempfile.TemporaryDirectory(prefix='swift-skills-install-') as folder:
        result = subprocess.run(
            ['npx', '--yes', 'skills@1.5.26', 'add', str(source),
             '--agent', agent, '--skill', '*', '--yes', '--copy'],
            cwd=folder, env={**os.environ, 'DISABLE_TELEMETRY': '1'},
            text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        if result.returncode:
            raise RuntimeError(result.stdout)
        installed = Path(folder) / ('.agents/skills' if agent == 'codex' else '.claude/skills')
        assert {p.parent.name for p in installed.glob('*/SKILL.md')} == set(expected), result.stdout
        count = 0
        for name, skill in expected.items():
            original = {p.relative_to(skill): p.read_bytes() for p in skill.rglob('*') if p.is_file()}
            target = installed / name
            copied = {p.relative_to(target): p.read_bytes() for p in target.rglob('*') if p.is_file()}
            assert copied == original, f'{source.name}/{agent}: different files for {name}'
            count += len(original)
        print(f'{source.name}/{agent}: {len(expected)} skills, {count} files match', flush=True)


if __name__ == '__main__':
    for agent in ['codex', 'claude-code']:
        verify(ROOT, PLUGINS, agent)
    for plugin in PLUGINS:
        verify(plugin, [plugin], 'codex')
