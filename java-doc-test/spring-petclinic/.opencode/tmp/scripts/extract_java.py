"""Extract Java declarations and source coordinates; no scoring or generation."""
import json
from pathlib import Path
from tree_sitter import Language, Parser
import tree_sitter_java

root = Path(__file__).resolve().parents[3]
parser = Parser(Language(tree_sitter_java.language()))
records = []
for path in sorted((root / 'src/main/java').rglob('*.java')):
    source = path.read_bytes()
    tree = parser.parse(source)
    stack = [tree.root_node]
    declarations = []
    while stack:
        node = stack.pop()
        if node.type in {'class_declaration', 'interface_declaration', 'method_declaration', 'constructor_declaration'}:
            name = node.child_by_field_name('name')
            body = node.child_by_field_name('body')
            end = body.start_byte if body else node.end_byte
            declarations.append({'kind': node.type, 'name': name.text.decode() if name else '',
                                 'start': node.start_point.row + 1, 'end': node.end_point.row + 1,
                                 'signature': source[node.start_byte:end].decode().strip()})
        stack.extend(reversed(node.children))
    records.append({'file': path.relative_to(root).as_posix(), 'parse_errors': tree.root_node.has_error,
                    'declarations': declarations})
output = root / '.opencode/tmp/java_declarations.json'
output.write_text(json.dumps(records, indent=2), encoding='utf-8')
print(json.dumps(records, indent=2))
