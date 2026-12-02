#!/usr/bin/env python3
"""Validate this repository's shared skill distribution (requires PyYAML)."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


def validate(root):
    root = Path(root).resolve()
    plugins = sorted(p for p in (root / 'plugins').iterdir() if p.is_dir())
    errors = []
    try:
        marketplace = json.loads((root / '.agents/plugins/marketplace.json').read_text())
        legacy = json.loads((root / '.claude-plugin/marketplace.json').read_text())
        for label, market in [('Codex', marketplace), ('Claude', legacy)]:
            if sorted(p['name'] for p in market['plugins']) != [p.name for p in plugins]:
                errors.append(f'{label} marketplace must list each plugin exactly once')
        for plugin in plugins:
            codex = json.loads((plugin / '.codex-plugin/plugin.json').read_text())
            claude = json.loads((plugin / '.claude-plugin/plugin.json').read_text())
            entry = next(p for p in marketplace['plugins'] if p['name'] == plugin.name)
            old_entry = next(p for p in legacy['plugins'] if p['name'] == plugin.name)
            if codex['name'] != plugin.name or claude['name'] != plugin.name:
                errors.append(f'{plugin.name}: plugin names must match the directory')
            if codex['skills'] != './skills/':
                errors.append(f'{plugin.name}: Codex must load the shared skills directory')
            if entry['source']['source'] != 'local' or entry['source']['path'] != f'./plugins/{plugin.name}':
                errors.append(f'{plugin.name}: invalid Codex marketplace source')
            if old_entry['source'] != f'./plugins/{plugin.name}':
                errors.append(f'{plugin.name}: invalid Claude marketplace source')
            if len({codex['version'], claude['version'], old_entry['version']}) != 1:
                errors.append(f'{plugin.name}: plugin and marketplace versions differ')
            portable_path = plugin / 'plugin.json'
            if portable_path.exists():
                portable = json.loads(portable_path.read_text())
                if (portable['name'], portable['version'], portable['extensions']['com.openai']['interface']) != (
                    codex['name'], codex['version'], codex['interface']
                ):
                    errors.append(f'{plugin.name}: portable and Codex manifests differ')
            if not re.fullmatch(r'\d+\.\d+\.\d+', codex['version']):
                errors.append(f'{plugin.name}: expected a numeric release version')
            if f"**Version:** {codex['version']}" not in (plugin / 'README.md').read_text():
                errors.append(f'{plugin.name}: README version differs')
            if not list((plugin / 'skills').glob('*/SKILL.md')):
                errors.append(f'{plugin.name}: no skills discovered')
    except (OSError, ValueError, KeyError, StopIteration, TypeError) as exc:
        errors.append(f'Invalid distribution metadata: {exc}')

    files = sorted((root / 'plugins').glob('*/skills/*/SKILL.md'))
    if not files:
        errors.append('No skills discovered')
    names = set()
    for path in files:
        text = path.read_text()
        label = str(path.relative_to(root))
        try:
            parts = text.split('---', 2)
            if parts[0].strip() or len(parts) != 3:
                raise ValueError('missing YAML frontmatter')
            data = yaml.safe_load(parts[1])
            name, description = data['name'], data['description']
            if name != path.parent.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
                raise ValueError('name does not match directory or naming convention')
            if name in names:
                raise ValueError('duplicate skill name')
            if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
                raise ValueError('description must contain 1-1024 characters')
            # Catch YAML comments silently truncating unquoted one-line descriptions.
            raw = re.search(r'^description: (.+)$', parts[1], re.M)
            if raw and ' #' in raw[1] and not raw[1].startswith(('"', "'")):
                raise ValueError('quote a description containing #')
            if not parts[2].strip() or '[TODO:' in text:
                raise ValueError('empty body or scaffold placeholder')
            names.add(name)
        except (ValueError, KeyError, TypeError, yaml.YAMLError) as exc:
            errors.append(f'{label}: {exc}')
        for target in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', text):
            url = urlsplit(target)
            if url.scheme or not url.path:
                continue
            resolved = (path.parent / unquote(url.path)).resolve()
            # Individual npx installations must retain every linked local resource.
            if not resolved.is_relative_to(path.parent.resolve()) or not resolved.exists():
                errors.append(f'{label}: missing or non-portable reference {target}')
    for plugin in plugins:
        local_skills = {f'{plugin.name}:{p.parent.name}' for p in (plugin / 'skills').glob('*/SKILL.md')}
        for agent in (plugin / 'agents').glob('*.md'):
            try:
                data = yaml.safe_load(agent.read_text().split('---', 2)[1])
                preloads = data.get('skills', [])
                if not isinstance(preloads, list) or any(s not in local_skills for s in preloads):
                    errors.append(f'{agent.relative_to(root)}: agent preloads must name skills in its own plugin')
            except (IndexError, AttributeError, TypeError, yaml.YAMLError) as exc:
                errors.append(f'{agent.relative_to(root)}: invalid agent metadata: {exc}')

        catalog = (plugin / 'README.md').read_text()
        listed = re.findall(r'\]\(skills/([^/]+)/SKILL\.md\)', catalog)
        expected = sorted(p.parent.name for p in (plugin / 'skills').glob('*/SKILL.md'))
        if sorted(listed) != expected:
            errors.append(f'{plugin.name}: plugin catalog mismatch')
    catalog = (root / 'docs/distribution.md').read_text()
    listed = re.findall(r'\]\(\.\./(plugins/[^/]+/skills/[^/]+/SKILL\.md)\)', catalog)
    if sorted(listed) != sorted(str(p.relative_to(root)) for p in files):
        errors.append('Catalog mismatch: each skill must link to its owning plugin exactly once')
    return errors


if __name__ == '__main__':
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        sys.exit(1)
    print('Validated shared skills, bundled links, catalog, and plugin metadata')
