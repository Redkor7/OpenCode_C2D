"""Extract Markdown claims and DUS inputs; no verdicts or score calculation."""
import json
import re
from pathlib import Path
import spacy

root = Path(__file__).resolve().parents[3]
path = root / '.opencode/tmp/generated_document_iteration_1.md'
text = path.read_text(encoding='utf-8')
assert path.stat().st_size > 0
nlp = spacy.blank('en')
nlp.add_pipe('sentencizer')

def clean(value):
    value = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', value)
    return re.sub(r'[`*_]', '', value).strip()

claims = []
paragraphs = []
texts = []
for match in re.finditer(r'```[^\n]*\n[\s\S]*?```|(?:[^\n]+\n?)+', text):
    block = match.group().strip()
    if block.startswith('```'):
        claims.append({'id': len(claims)+1, 'claim': block, 'kind': 'code'})
        continue
    if block.startswith('#'):
        continue
    if block.startswith('|'):
        rows = block.splitlines()
        for row in rows[2:]:
            claims.append({'id':len(claims)+1,'claim':clean(row),'kind':'table_row'})
        continue
    if block.startswith('- '):
        for row in block.splitlines():
            claims.append({'id':len(claims)+1,'claim':clean(row[2:]),'kind':'list_item'})
        continue
    prose = clean(block.replace('\n', ' '))
    paragraphs.append(prose)
    texts.append(block)
    for sentence in nlp(prose).sents:
        claims.append({'id':len(claims)+1,'claim':sentence.text,'kind':'sentence'})

titles = re.findall(r'^#{1,6}\s+(.+)$', text, re.M)
snippets = re.findall(r'```(?:java|python)\n([\s\S]*?)```',text)
links = list(dict.fromkeys(re.findall(r'https?://[^\s)<>]+',text)))
files = []
bad_ranges = []
for target in re.findall(r'\]\(([^)]+)\)',text):
    if target.startswith(('#','http://','https://')):
        continue
    core, _, fragment = target.partition('#')
    core = re.sub(r'^(?:\.\./)+','',core)
    files.append(core)
    local = root / core
    if fragment and local.is_file():
        nums = list(map(int,re.findall(r'\d+',fragment)))
        count = len(local.read_text(encoding='utf-8').splitlines())
        if any(n > count or n < 1 for n in nums):
            bad_ranges.append({'target':target,'actual_lines':count})
inputs = {'repo_path':str(root),'titles':titles,'texts':texts,'paragraphs':paragraphs,
          'code_snippets':snippets,'links':links,'files':list(dict.fromkeys(files))}
(root/'.opencode/tmp/claims_iteration_1.json').write_text(json.dumps(claims,indent=2),encoding='utf-8')
(root/'.opencode/tmp/dus_inputs_iteration_1.json').write_text(json.dumps(inputs,indent=2),encoding='utf-8')
print(json.dumps({'bytes':path.stat().st_size,'claims':claims,'bad_source_ranges':bad_ranges},indent=2))
