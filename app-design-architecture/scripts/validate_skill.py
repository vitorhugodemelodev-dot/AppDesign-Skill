#!/usr/bin/env python3
"""Simple dependency-free structural validation; not a substitute for agent tests."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []
main = root / 'SKILL.md'
if not main.is_file():
    print('ERROR: SKILL.md missing')
    sys.exit(1)
text = main.read_text(encoding='utf-8')
match = re.match(r'\A---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)
if not match:
    errors.append('YAML frontmatter delimited by --- is missing')
else:
    front = match.group(1)
    name_match = re.search(r'^name:\s*(.+?)\s*$', front, re.MULTILINE)
    desc_match = re.search(r'^description:\s*(.+?)\s*$', front, re.MULTILINE)
    name = name_match.group(1).strip('"\'') if name_match else ''
    desc = desc_match.group(1).strip('"\'') if desc_match else ''
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
        errors.append('invalid name')
    if name != root.name:
        errors.append('name must match directory name')
    if not (1 <= len(desc) <= 1024):
        errors.append('description must contain between 1 and 1024 characters')

required = [
    'references/research-and-genres.md', 'references/ux-and-accessibility.md',
    'references/architecture.md', 'references/validation.md', 'references/sources.md',
    'references/surfaces-and-notifications.md', 'references/perceived-quality.md',
    'references/mobile-prototypes-and-evaluation.md',
    'assets/design-template.md', 'assets/architecture-template.md',
    'examples/habit-app-example.md', 'evaluations/scenarios.md',
]
for relative in required:
    if not (root / relative).is_file():
        errors.append(f'Missing file: {relative}')
for reference in re.findall(r'`((?:references|assets|examples|evaluations)/[^`]+\.md)`', text):
    if not (root / reference).is_file():
        errors.append(f'Broken reference in SKILL.md: {reference}')
if errors:
    for error in errors:
        print(f'ERROR: {error}')
    sys.exit(1)
print(f'OK: {root.name}; basic frontmatter and {len(required)} files verified.')
print('Note: structural check only; not a YAML parser or content audit.')
