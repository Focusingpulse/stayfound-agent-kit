"""Static kit checks, not a secret scanner or behavioral evaluation.
Authorship: agent-6d7b07d4-e1e0-42c2-969e-32071de2c5de; github-portability-export; 2026-12-13.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
required = ['README.md', 'AGENTS.md', 'STYLE.md', 'WORKFLOWS.md', 'TOOLING.md',
            'EVALUATION.md', 'skills/working-with-evidence/SKILL.md']
errors = []
for name in required:
    if not (ROOT / name).is_file():
        errors.append('Missing ' + name)
for path in ROOT.rglob('*.md'):
    if '.git' in path.relative_to(ROOT).parts:
        continue
    text = path.read_text(encoding='utf-8')
    if 'agent-6d7b07d4-e1e0-42c2-969e-32071de2c5de' not in text:
        errors.append('Missing authorship: ' + str(path.relative_to(ROOT)))
    for link in re.findall(r'\]\(([^)]+)\)', text):
        if '://' not in link and not link.startswith('#'):
            target = (path.parent / link.split('#')[0]).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append('Broken or escaping link: ' + link)
    if re.search(r'(?i)(?:C:\\Users\\|/home/|/root/|@example-private)', text):
        errors.append('Possible private/local reference: ' + str(path.relative_to(ROOT)))
skill = ROOT / required[-1]
if skill.exists():
    text = skill.read_text(encoding='utf-8')
    if not text.startswith('---\nname: working-with-evidence\ndescription:'):
        errors.append('Invalid skill frontmatter')
if errors:
    raise SystemExit('\n'.join(errors))
print('PASS: required files, local links, authorship, skill header, and basic path hygiene')
