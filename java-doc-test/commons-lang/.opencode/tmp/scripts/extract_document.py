"""Extract Markdown atoms and invoke the DUS statistics utility once."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[3]
document = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root.parents[1] / '.opencode/skills/evaluate-dus'))
from md_quality_metrics import get_total_info, _get_spacy_nlp

text = document.read_text(encoding='utf-8')
assert text.strip(), 'Document must be nonempty'
out = root / '.opencode/tmp' / document.stem
out.mkdir(exist_ok=True)

def clean(value):
    value = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', value)
    return re.sub(r'[`*_]', '', value).strip()

fences = []
def mask_fence(match):
    fences.append(match.group(0))
    return f'FENCEDBLOCK{len(fences) - 1}END'
masked = re.sub(r'```.*?```', mask_fence, text, flags=re.S)
titles = re.findall(r'^#{1,6}\s+(.+)$', masked, re.M)
snippets = re.findall(r'```(?:java|python)\s*\n(.*?)```', text, re.S)
links = sorted(set(re.findall(r'https?://[^\s)<>"`]+', text)))
files = set()
for target in re.findall(r'\]\(([^)]+)\)', text):
    if target.startswith(('#', 'http:', 'https:')):
        continue
    path = (document.parent / target.split('#')[0]).resolve()
    try:
        files.add(path.relative_to(root).as_posix())
    except ValueError:
        files.add(str(path))
for path in re.findall(r'`((?:src/|\.github/)[^`]+)`', text):
    files.add(path)

paragraphs = []
texts = []
for masked_block in re.split(r'^#{1,6}\s+.*$', masked, flags=re.M):
    block = re.sub(r'FENCEDBLOCK(\d+)END', lambda m: fences[int(m[1])], masked_block)
    without_code = re.sub(r'```.*?```', '', block, flags=re.S)
    prose_lines = [line for line in without_code.splitlines() if not line.lstrip().startswith(('|', '- ', '#'))]
    prose = clean('\n'.join(prose_lines))
    if prose.strip():
        paragraphs.append(re.sub(r'\s+', ' ', prose))
        texts.append(re.sub(r'```([^\n]*)\n.*?```', lambda m: m[0] if m[1].strip() in ('java', 'python') else '', block, flags=re.S))

claims = []
nlp = _get_spacy_nlp()
for part in re.split(r'(```.*?```)', text, flags=re.S):
    if part.startswith('```'):
        claims.append({'text': part.strip(), 'kind': 'code'})
        continue
    for paragraph in re.split(r'\n\s*\n', part):
        lines = [line for line in paragraph.splitlines() if not line.startswith('#')]
        if not lines:
            continue
        if all(line.startswith('- ') for line in lines):
            claims.extend({'text': clean(line[2:]), 'kind': 'list'} for line in lines)
        elif all(line.startswith('|') for line in lines):
            claims.extend({'text': clean(line), 'kind': 'table'} for line in lines if not re.match(r'^\|[\s:|\-]+$', line))
        else:
            plain = clean(' '.join(lines))
            claims.extend({'text': sent.text.strip(), 'kind': 'sentence'} for sent in nlp(plain).sents if sent.text.strip())
for i, claim in enumerate(claims, 1):
    claim['id'] = f'C{i:03d}'

atoms = {'titles': titles, 'paragraphs': paragraphs, 'texts': texts, 'code_snippets': snippets, 'links': links, 'files': sorted(files)}
(out / 'atoms.json').write_text(json.dumps(atoms, indent=2), encoding='utf-8')
(out / 'claims.json').write_text(json.dumps(claims, indent=2), encoding='utf-8')
metrics = get_total_info(repo_path=str(root), **atoms)
(out / 'dus_tool_metrics.json').write_text(json.dumps(metrics, indent=2), encoding='utf-8')
print(json.dumps({'counts': {k: len(v) for k, v in atoms.items()}, 'claims': len(claims), 'metrics': metrics}, indent=2))
