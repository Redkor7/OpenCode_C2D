"""Apply evaluate-dus rubric to saved unified metrics and agent judgments only."""
import json
from pathlib import Path
from statistics import mean

folder = Path(__file__).resolve().parents[1]
inputs = json.loads((folder / 'dus_inputs_iteration_1.json').read_text())
metrics = json.loads((folder / 'dus_tool_metrics_iteration_1.json').read_text())
review = json.loads((folder / 'dus_editorial_review_iteration_1.json').read_text())
titles = []
for position, (text, stats) in enumerate(zip(inputs['titles'], metrics['titles_stats']), 1):
    if position in review['excluded_title_input_positions']:
        continue
    length = stats['title_length']
    score = 1.0 if 2 <= length <= 6 else 0.5 if 7 <= length <= 10 else 0.0
    titles.append({'text': text, 'score': score, 'reason': f'{length} tokens; mandatory single-word module headings are penalized by the rubric.'})
paragraphs = []
assert len(review['paragraph_judgments']) == len(inputs['paragraphs'])
for text, stats, judgments in zip(inputs['paragraphs'], metrics['paragraphs_stats'], review['paragraph_judgments']):
    intent, frequency, voice, density = judgments
    fre = stats['paragraph_flesch_reading_ease']
    long = stats['count_of_long_sents']
    readability = 0.0 if fre < 0 or long > 3 else 1.0 if fre >= 35 and long == 0 else 0.5
    count = stats['sentences_count']
    sizing = 1.0 if 2 <= count <= 5 else 0.5 if 6 <= count <= 8 else 0.0
    subscores = [intent, frequency, readability, sizing, voice, density]
    paragraphs.append({'text': ' '.join(text.split()[:10]), 'score': mean(subscores),
                       'reason': f'Intent/example/readability/sizing/voice/density={subscores}; FRE={fre}; sentences={count}; long sentences={long}.'})
code = [{'text': text.splitlines()[0], 'score': score, 'reason': reason}
        for text, score, reason in zip(inputs['code_snippets'], review['code_scores'], review['code_reasons'])]
s1, s2, s3 = mean(x['score'] for x in titles), mean(x['score'] for x in paragraphs), mean(x['score'] for x in code)
s4, s5 = metrics['correct_urls_percent'], metrics['correct_filepaths_percent']
if s4 > 0 and s5 > 0:
    penalty, divisor = 0.0, 5
elif s5 > 0:
    penalty, divisor = 0.15, 4
else:
    penalty, divisor = 0.25, 3
result = {
    'extraction_summary': {'titles_count':len(titles),'paragraphs_count':len(paragraphs),
                           'code_snippets_count':len(code),'urls_count':len(inputs['links']),'files_count':len(inputs['files'])},
    'tool_metrics': {'correct_urls_percent':s4,'correct_filepaths_percent':s5},
    'item_scores': {'titles':titles,'paragraphs':paragraphs,'code_snippets':code,
                    'contextual_anchors':{'raw_url_score':s4,'raw_filepath_score':s5,
                    'network_available_status':'available' if metrics['network_available_status'] else 'unavailable',
                    'reason':'Exact raw tool percentages; path normalization checks repository existence, not line anchors or document-relative navigation.'}},
    'aggregate_averages':{'avg_title_score':s1,'avg_paragraph_score':s2,'avg_code_score':s3},
    'final_dus_score':(1-penalty)*(s1+s2+s3+s4+s5)/divisor,
    'penalty_score':penalty,
    'architect_summary':'The source-linked guide is actionable, but mandated one-word headings, long technical sentences and a defective deployment line range prevent a flawless reference experience.'
}
(folder / 'dus_result_iteration_1.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
