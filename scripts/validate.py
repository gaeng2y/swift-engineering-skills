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
    plugin = root / 'plugins/swift-engineering'
    errors = []
    try:
        codex = json.loads((plugin / '.codex-plugin/plugin.json').read_text())
        claude = json.loads((plugin / '.claude-plugin/plugin.json').read_text())
        marketplace = json.loads((root / '.agents/plugins/marketplace.json').read_text())
        legacy = json.loads((root / '.claude-plugin/marketplace.json').read_text())
        entry = next(p for p in marketplace['plugins'] if p['name'] == 'swift-engineering')
        old_entry = next(p for p in legacy['plugins'] if p['name'] == 'swift-engineering')
        if codex['name'] != plugin.name or claude['name'] != plugin.name:
            errors.append('Plugin names must match the plugin directory')
        if codex['skills'] != './skills/':
            errors.append('Codex must load the shared skills directory')
        if (root / entry['source']['path']).resolve() != plugin:
            errors.append('Codex marketplace must resolve to the shared plugin')
        if (root / old_entry['source']).resolve() != plugin:
            errors.append('Claude marketplace must resolve to the shared plugin')
        if len({codex['version'], claude['version'], old_entry['version']}) != 1:
            errors.append('Plugin and marketplace versions differ')
        if not re.fullmatch(r'\d+\.\d+\.\d+', codex['version']):
            errors.append('Expected a numeric release version')
        if f"**Version:** {codex['version']}" not in (plugin / 'README.md').read_text():
            errors.append('Plugin README version differs')
    except (OSError, ValueError, KeyError, StopIteration, TypeError) as exc:
        errors.append(f'Invalid distribution metadata: {exc}')

    files = sorted((plugin / 'skills').glob('*/SKILL.md'))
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
    catalog = (root / 'README.md').read_text()
    listed = set(re.findall(r'\]\(plugins/swift-engineering/skills/([^/]+)/SKILL\.md\)', catalog))
    if listed != names:
        errors.append(f'Catalog mismatch: missing {sorted(names-listed)}, stale {sorted(listed-names)}')
    return errors


if __name__ == '__main__':
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        sys.exit(1)
    print('Validated shared skills, bundled links, catalog, and plugin metadata')
