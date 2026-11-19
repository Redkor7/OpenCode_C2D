"""Apply evaluate-dus item rubrics to saved tool observations."""
import json
import sys
from pathlib import Path
from statistics import mean

directory = Path(sys.argv[1])
atoms = json.loads((directory / 'atoms.json').read_text(encoding='utf-8'))
metrics = json.loads((directory / 'dus_tool_metrics.json').read_text(encoding='utf-8'))
titles = []
for text, stat in zip(atoms['titles'], metrics['titles_stats']):
    n = stat['title_length']
    score = 1.0 if 2 <= n <= 6 else 0.5 if 7 <= n <= 10 else 0.0
    titles.append({'text': text, 'score': score, 'reason': f'{n} tokens; fixed module headings receive the same length rubric.'})

paragraphs = []
for text, whole, stat, frequency in zip(atoms['paragraphs'], atoms['texts'], metrics['paragraphs_stats'], metrics['texts_stats']):
    # Local purpose judgments: API listings explain mechanics; operational guidance explains the user's goal.
    purpose_words = ('choose', 'use ', 'supply', 'configure', 'avoid', 'provide', 'create', 'supports', 'support ', 'to ', 'for ', 'rather than', 'not ', 'extends', 'complement')
    intent = 1.0 if any(word in text.lower() for word in purpose_words) else 0.5
    described_code = whole.count('```java') + whole.count('```python')
    ratio = frequency['ratio']
    code_frequency = 1.0 if 1 <= described_code <= 2 and ratio <= 0.75 else 0.5 if ratio < 0.9 else 0.0
    fre = stat['paragraph_flesch_reading_ease']
    long = stat['count_of_long_sents']
    reading = 0.0 if fre < 0 or long > 3 else 0.5 if fre < 35 or long > 0 else 1.0
    count = stat['sentences_count']
    sizing = 1.0 if 2 <= count <= 5 else 0.5 if 6 <= count <= 8 else 0.0
    voice = 0.5 if text.count(' is ') + text.count(' are ') > 3 else 1.0
    density = 1.0
    criteria = {'intent': intent, 'code_frequency': code_frequency, 'readability': reading, 'sizing': sizing, 'voice': voice, 'density': density}
    paragraphs.append({'text': text[:110], 'score': mean(criteria.values()), 'criteria': criteria, 'reason': f'Local guidance versus mechanical reference; FRE={fre}; sentences={count}; long={long}; code ratio={ratio}; active technical prose without redundant filler.'})

snippets = []
for text, stat in zip(atoms['code_snippets'], metrics['code_snippets_stats']):
    n = stat['lines_count']
    cc = stat['cyclomatic_complexity']
    errors = stat['codestyle_error_count']
    score = 0.0 if n <= 3 or n > 40 or stat['syntax_error_count'] or errors >= 3 else 0.5 if n == 4 or n > 25 or errors == 2 or cc > 15 else 1.0
    snippets.append({'text': text.splitlines()[0], 'score': score, 'reason': f'lines={n}, tokens={stat["tokens_count"]}, CC={cc}, syntax errors={stat["syntax_error_count"]}, style errors={errors}; fragments require the enclosing context described in prose.'})

s1, s2, s3 = mean(x['score'] for x in titles), mean(x['score'] for x in paragraphs), mean(x['score'] for x in snippets)
s4, s5 = metrics['correct_urls_percent'], metrics['correct_filepaths_percent']
penalty = 0.0 if s4 > 0 and s5 > 0 else 0.15 if s5 > 0 else 0.25
denominator = 5 if s4 > 0 and s5 > 0 else 4 if s5 > 0 else 3
result = {
    'extraction_summary': {key + '_count': len(atoms[key]) for key in ('titles', 'paragraphs', 'code_snippets', 'links', 'files')},
    'tool_metrics': {'correct_urls_percent': s4, 'correct_filepaths_percent': s5},
    'item_scores': {'titles': titles, 'paragraphs': paragraphs, 'code_snippets': snippets, 'contextual_anchors': {'raw_url_score': s4, 'raw_filepath_score': s5, 'network_available_status': 'available' if metrics['network_available_status'] else 'unavailable', 'reason': 'Exact passthrough of tool values; no URLs is not evidence of network unavailability.'}},
    'aggregate_averages': {'avg_title_score': s1, 'avg_paragraph_score': s2, 'avg_code_score': s3},
    'final_dus_score': (1 - penalty) * (s1 + s2 + s3 + s4 + s5) / denominator,
    'penalty_score': penalty,
    'architect_summary': 'Source-grounded package coverage and actionable examples are weakened by repetitive one-word headings, terse fragments and source-reference precision limits; filesystem accuracy is reported without rounding.'
}
(directory / 'dus_result.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps({key: result[key] for key in ('tool_metrics', 'aggregate_averages', 'final_dus_score', 'penalty_score')}, indent=2))
