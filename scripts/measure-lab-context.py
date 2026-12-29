#!/usr/bin/env python3
"""Compare documentation payloads; optionally count tokens with a supplied tokenizer."""
import argparse
from pathlib import Path
import re
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--base', required=True, help='Git revision before the documentation change')
parser.add_argument('--encoding', help='Optional tiktoken encoding, e.g. o200k_base; install tiktoken separately')
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]

def before(path):
    return subprocess.check_output(['git', 'show', f'{args.base}:{path}'], cwd=root, text=True)

def after(path):
    return (root / path).read_text()

count = len
unit = 'characters'
if args.encoding:
    try:
        import tiktoken
    except ImportError:
        parser.error('--encoding requires tiktoken in the active Python environment')
    encoding = tiktoken.get_encoding(args.encoding)
    count = lambda text: len(encoding.encode(text, disallowed_special=()))
    unit = f'tokens ({args.encoding})'

shared = ['skills/lab-impl/SKILL.md', 'docs/lab/README.md', 'docs/lab/project-policy.md',
          'docs/lab/principles.md', 'docs/lab/testing.md']
old_fixed = [before(path) for path in shared]
new_fixed = [after(path) for path in shared] + [after('docs/lab/patterns/common.md')]
old_patterns = before('docs/lab/coding-patterns.md')
sections = re.split(r'(?=^## )', old_patterns, flags=re.M)
by_title = {section.splitlines()[0]: section for section in sections[1:]}
common = sections[0] + by_title['## Readability'] + by_title['## Constructors']
titles = {'model': '## 1. Model', 'repository': '## 2. Repository (golden source, concrete)',
          'usecase': '## 3. usecase', 'endpoint': '## 4. http/endpoint', 'wiring': '## 5. Wiring entry points'}

def size(parts):
    # Files are counted independently; tool wrappers and conversation tokens are excluded.
    return sum(count(part) for part in parts)

print(f'Unit: {unit}. Documentation payload only; no billing or efficacy claim.')
print('| Scenario | Previous full file | Previous selected sections | Proposed rules | Proposed + layer examples | Reduction vs selected |')
print('| --- | ---: | ---: | ---: | ---: | ---: |')
for label, layers in [('Usecase', ['usecase']), ('Model + usecase', ['model', 'usecase']),
                      ('Endpoint + usecase', ['endpoint', 'usecase']),
                      ('All five layers', list(titles))]:
    old_scoped = size(old_fixed + [common] + [by_title[titles[layer]] for layer in layers])
    rules = new_fixed + [after(f'docs/lab/patterns/{layer}.md') for layer in layers]
    new_size = size(rules)
    expanded = size(rules + [after(f'docs/lab/patterns/examples/{layer}.md') for layer in layers])
    reduction = (1 - new_size / old_scoped) * 100
    print(f'| {label} | {size(old_fixed + [old_patterns]):,} | {old_scoped:,} | {new_size:,} | {expanded:,} | {reduction:.1f}% |')
print('\nConcern-specific guides, service instructions/code, manifest, examples for layout/tests, tool calls,')
print('outputs, cached-input pricing, and retries are excluded. Add actual required readings for each task.')
