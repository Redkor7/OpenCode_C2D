"""Extract source coordinates and declarations for documentation research only."""
import json
from pathlib import Path
from tree_sitter import Language, Parser
import tree_sitter_java

root = Path(__file__).resolve().parents[3]
parser = Parser(Language(tree_sitter_java.language()))
results = []
for path in sorted(root.glob('*/src/main/java/**/*.java')):
    data = path.read_bytes()
    tree = parser.parse(data)
    declarations = []
    def visit(node):
        if node.type in {'class_declaration', 'record_declaration', 'interface_declaration', 'method_declaration'}:
            name = node.child_by_field_name('name')
            body = node.child_by_field_name('body')
            declarations.append({
                'kind': node.type,
                'name': name.text.decode() if name else '',
                'start': node.start_point.row + 1,
                'end': node.end_point.row + 1,
                'signature': data[node.start_byte:body.start_byte if body else node.end_byte].decode().strip()
            })
        for child in node.children:
            visit(child)
    visit(tree.root_node)
    results.append({'file': path.relative_to(root).as_posix(), 'parse_error': tree.root_node.has_error, 'declarations': declarations})
(root / '.opencode/tmp/java_insights.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
print(json.dumps(results, indent=2))
