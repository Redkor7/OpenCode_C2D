import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[3]
tmp = root / '.opencode/tmp'
md = (tmp / 'generated_document_iteration_1.md').read_text(encoding='utf-8')

def clean(text):
    text = re.sub(r'\[([^\]]+)\]\([^\n]*?\)', r'\1', text)
    return re.sub(r'[`*_]', '', text).strip()

titles = []
paragraphs = []
texts = []
snippets = []
claims = []
section = ''
for match in re.finditer(r'```([^\n]*)\n([\s\S]*?)```|([^\n]+(?:\n(?!\n)[^\n]+)*)', md):
    if match.group(1) is not None:
        language, code = match.group(1).strip(), match.group(2)
        if language in ('java', 'python'):
            snippets.append(code)
        claims.append({'section':section,'kind':'code','text':language+'\n'+code,'line':md.count('\n',0,match.start())+1})
        continue
    block = match.group(3).strip()
    if not block:
        continue
    lines = block.splitlines()
    if lines[0].startswith('#'):
        for line in lines:
            if line.startswith('#'):
                title = re.sub(r'^#{1,6}\s+', '', line)
                titles.append(clean(title))
                section = title
        continue
    if all(line.startswith('|') for line in lines):
        for line in lines[2:]:
            claims.append({'section':section,'kind':'table','text':clean(line),'line':md.count('\n',0,match.start())+1})
        continue
    if all(line.startswith('- ') for line in lines):
        if section != 'Table of Contents':
            for line in lines:
                claims.append({'section':section,'kind':'list','text':clean(line[2:]),'line':md.count('\n',0,match.start())+1})
        continue
    prose = clean(' '.join(lines))
    paragraphs.append(prose)
    texts.append(block)
    for sentence in re.split(r'(?<=[.!?])\s+(?=[A-Z])', prose):
        claims.append({'section':section,'kind':'sentence','text':sentence,'line':md.count('\n',0,match.start())+1})

links = list(dict.fromkeys(re.findall(r'https?://[^\s<>"\)]+', md)))
files = []
for link in links:
    if '/blob/HEAD/' in link:
        files.append(link.split('/blob/HEAD/',1)[1].split('#')[0])
for path in re.findall(r'`((?:src/|\.github/)[^`]+|pom\.xml|SECURITY\.md|LICENSE)`', md):
    files.append(path)
files = list(dict.fromkeys(files))
extraction = {'repo_path':str(root),'titles':titles,'texts':texts,'paragraphs':paragraphs,'code_snippets':snippets,'links':links,'files':files}
(tmp / 'document_extraction.json').write_text(json.dumps(extraction,indent=2),encoding='utf-8')
for index, claim in enumerate(claims,1):
    claim['id'] = f'C{index:03d}'
(tmp / 'claims.json').write_text(json.dumps(claims,indent=2),encoding='utf-8')
reference_issues = []
for link in links:
    m = re.search(r'/blob/HEAD/([^#]+)#L(\d+)-L(\d+)',link)
    if m:
        path = root / m.group(1)
        count = len(path.read_text(encoding='utf-8').splitlines()) if path.exists() else 0
        if not (1 <= int(m.group(2)) <= int(m.group(3)) <= count):
            reference_issues.append({'url':link,'actual_lines':count})
(tmp / 'reference_issues.json').write_text(json.dumps(reference_issues,indent=2),encoding='utf-8')
print(json.dumps({'counts':{k:len(v) for k,v in extraction.items() if isinstance(v,list)},'reference_issues':reference_issues},indent=2))
for claim in claims:
    print(f"{claim['id']} L{claim['line']} [{claim['section']}] {claim['text']}")
