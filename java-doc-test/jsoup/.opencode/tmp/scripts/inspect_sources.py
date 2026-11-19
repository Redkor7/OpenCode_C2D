import json
from pathlib import Path
from tree_sitter import Language, Parser
import tree_sitter_java

root = Path(__file__).resolve().parents[3]
parser = Parser(Language(tree_sitter_java.language()))
records = []
for base in (root / 'src/main/java', root / 'src/main/java11'):
    for path in sorted(base.rglob('*.java')):
        data = path.read_bytes()
        tree = parser.parse(data)
        declarations = []
        def visit(node):
            if node.type in ('class_declaration', 'interface_declaration', 'enum_declaration', 'method_declaration', 'constructor_declaration'):
                name = node.child_by_field_name('name')
                body = node.child_by_field_name('body')
                end = body.start_byte if body else node.end_byte
                signature = data[node.start_byte:end].decode('utf-8').strip()
                declarations.append({'kind':node.type,'name':name.text.decode() if name else '', 'start':node.start_point.row+1,'end':node.end_point.row+1,'signature':signature})
            for child in node.named_children:
                visit(child)
        visit(tree.root_node)
        records.append({'file':path.relative_to(root).as_posix(),'parse_error':tree.root_node.has_error,'declarations':declarations})
(root / '.opencode/tmp/source_inventory.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
for record in records:
    print(record['file'])
    for decl in record['declarations']:
        if decl['kind'] != 'method_declaration' or 'public ' in decl['signature']:
            print(f"  L{decl['start']}-{decl['end']}: {' '.join(decl['signature'].split())}")
