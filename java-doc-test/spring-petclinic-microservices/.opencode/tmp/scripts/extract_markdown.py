"""Extract document items for human evaluation; does not assign verdicts or scores."""
import json
import re
import sys
from pathlib import Path
import spacy

root = Path(__file__).resolve().parents[3]
iteration = int(sys.argv[1]) if len(sys.argv) > 1 else 1
doc_path = root / f'.opencode/tmp/generated_document_iteration_{iteration}.md'
assert doc_path.is_file() and doc_path.stat().st_size > 0
md = doc_path.read_text(encoding='utf-8')
nlp = spacy.blank('en')
nlp.add_pipe('sentencizer')
def clean(text):
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    return text.replace('`', '').strip()

claims, titles, paragraphs, snippets, texts = [], [], [], [], []
chapter, para, prose = '', [], []
def flush():
    if not para:
        return
    raw = ' '.join(para)
    text = clean(raw)
    paragraphs.append(text)
    texts.append(raw)
    for sent in nlp(text.replace('/. An ', '/.\nAn ')).sents:
        if sent.text.strip():
            claims.append({'id':len(claims)+1, 'section':chapter, 'kind':'sentence', 'text':sent.text.strip()})
    para.clear()

lines = md.splitlines()
i = 0
while i < len(lines):
    line = lines[i]
    if line.startswith('```'):
        flush()
        lang = line[3:].strip()
        block = []
        i += 1
        while i < len(lines) and not lines[i].startswith('```'):
            block.append(lines[i])
            i += 1
        code = '\n'.join(block)
        claims.append({'id':len(claims)+1,'section':chapter,'kind':lang,'text':code})
        if lang in {'java','python'}:
            snippets.append(code)
        if texts:
            texts[-1] += '\n```' + lang + '\n' + code + '\n```'
    elif line.startswith('#'):
        flush()
        title = re.sub(r'^#+\s*','',line)
        titles.append(title)
        if line.startswith('# '):
            chapter = title
    elif line.startswith('|'):
        flush()
        is_header = i + 1 < len(lines) and re.match(r'^\|[ :|\-]+\|$', lines[i+1])
        if '---' not in line and not is_header and 'Table of Contents' not in titles[-1:] and chapter:
            claims.append({'id':len(claims)+1,'section':chapter,'kind':'table_row','text':clean(line)})
    elif re.match(r'^\s*[-*] ',line):
        flush()
        claims.append({'id':len(claims)+1,'section':chapter,'kind':'list_item','text':clean(line)})
    elif not line.strip():
        flush()
    else:
        para.append(line)
    i += 1
flush()
links = sorted(set(re.findall(r'https?://[^\s\)\]<>"\'`]+',md)))
files = []
for target in re.findall(r'\]\(([^\)]+)\)',md):
    if target.startswith('../'):
        files.append(target.split('#')[0][3:])
    elif target.startswith('tmp/'):
        files.append('.opencode/' + target.split('#')[0])
files = sorted(set(files))
items = {'repo_path':str(root),'titles':titles,'texts':texts,'paragraphs':paragraphs,'code_snippets':snippets,'links':links,'files':files}
(root/f'.opencode/tmp/dus_inputs_iteration_{iteration}.json').write_text(json.dumps(items,indent=2),encoding='utf-8')
(root/f'.opencode/tmp/claims_iteration_{iteration}.json').write_text(json.dumps(claims,indent=2),encoding='utf-8')
for c in claims:
    print(f"{c['id']:03d} [{c['kind']}] {c['text']}")
print(f'CLAIMS={len(claims)} PARAGRAPHS={len(paragraphs)} TITLES={len(titles)}')
