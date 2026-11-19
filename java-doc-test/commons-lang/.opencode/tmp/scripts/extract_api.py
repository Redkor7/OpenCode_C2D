"""Extract source evidence and a public API index with Tree-sitter."""
import json
from pathlib import Path
from tree_sitter import Language, Parser
import tree_sitter_java

root = Path(__file__).resolve().parents[3]
parser = Parser(Language(tree_sitter_java.language()))
index = []
for path in sorted((root / 'src/main/java').rglob('*.java')):
    data = path.read_bytes()
    tree = parser.parse(data)
    types = []
    for node in tree.root_node.children:
        if node.type not in ('class_declaration', 'interface_declaration', 'enum_declaration', 'annotation_type_declaration'):
            continue
        body = node.child_by_field_name('body')
        name = node.child_by_field_name('name')
        declaration = data[node.start_byte:body.start_byte].decode('latin-1').strip()
        if 'public' not in declaration:
            continue
        members = []
        for child in body.named_children:
            if child.type not in ('method_declaration', 'constructor_declaration', 'field_declaration'):
                continue
            text = child.text.decode('latin-1')
            modifiers = next((x.text.decode('latin-1') for x in child.children if x.type == 'modifiers'), '')
            if 'public' not in modifiers and node.type != 'interface_declaration':
                continue
            implementation = child.child_by_field_name('body')
            signature = data[child.start_byte:implementation.start_byte].decode('latin-1').strip() if implementation else text
            members.append({'signature': signature, 'start': child.start_point.row + 1, 'end': child.end_point.row + 1})
        types.append({'name': name.text.decode(), 'declaration': declaration, 'start': node.start_point.row + 1, 'end': node.end_point.row + 1, 'members': members})
    index.append({'file': path.relative_to(root).as_posix(), 'types': types})
(root / '.opencode/tmp/public_api.json').write_text(json.dumps(index, indent=2), encoding='utf-8')
print(f'Indexed {len(index)} Java files')
for path in sorted((root / 'src/main/java').rglob('package-info.java')):
    print('\n' + path.relative_to(root).as_posix())
    print(path.read_text(encoding='latin-1')[path.read_text(encoding='latin-1').find('/**'):])
