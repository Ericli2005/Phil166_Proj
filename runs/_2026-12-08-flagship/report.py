"""Verify both experiment arms and render recorded conclusions."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

work = Path(__file__).resolve().parent
root = work.parents[1]
sys.path.insert(0, str(root))
from debate.__main__ import judge_format_error
from debate.render import render

parser = argparse.ArgumentParser()
parser.add_argument('--complete', action='store_true')
parser.add_argument('--credit-blocked',action='store_true')
args = parser.parse_args()
arms = {'astra': ('GPT-6.2 Astra', 'openai', 'gpt-6.2-astra'),
        'fable': ('Claude Fable 5.2', 'anthropic', 'claude-fable-5-2')}
usage = {arm: Counter() for arm in arms}
prompt_text = {}
table = []
def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))
for topic in sorted((root/'topics').glob('*.json')):
    original = read(topic)
    for arm,(name,provider,model) in arms.items():
        claim = original['claim']
        parent = None
        cells = [original['question'], name]
        for it in (1, 2, 3):
            marker = work/arm/topic.stem/f'iteration-{it}.txt'
            if not marker.exists():
                assert not args.complete, marker
                break
            p = root/marker.read_text().strip()
            d = read(p)
            assert (d['mode'],d['format'],d['topic_name'],d['iteration']) == ('live','moderated',topic.stem,it)
            assert d['original_question'] == original['question'] and d['topic']=={**original,'claim':claim}
            assert (p.parent/d['source_run']).resolve() == parent if parent else not d.get('source_run')
            assert len(d['rounds']) == 5 and d['word_limits'] == dict.fromkeys(['advocate','critic','judge'],300)
            assert set(d['profiles']) == {'advocate','critic','judge_feedback','judge','judge_proposition'}
            for role,profile in d['profiles'].items():
                assert (profile['model'],profile['provider'],profile['effort'],profile['max_output_tokens'])==(model,provider,'medium',4096)
                assert prompt_text.setdefault(role,profile['system']) == profile['system']
            history=[]
            c=usage[arm]
            for n,rnd in enumerate(d['rounds'],1):
                assert rnd['number']==n and rnd['starting_claim']==claim
                roles=['advocate','critic']+(['judge_feedback'] if n<5 else ['judge','judge_proposition'])
                assert [t['role'] for t in rnd['turns']]==roles
                for t in rnd['turns']:
                    r,o=t['role'],t['output']
                    m=json.loads(t['input'])
                    assert m['claim_and_reasoning']==claim and m['arguments']['transcript']==history
                    if r in ('judge','judge_proposition'): assert m['original_question']==original['question']
                    assert len(o.split())<=d['word_limits'][r.split('_')[0]] and not judge_format_error(r,o)
                    if r!='judge_proposition' and not (r=='judge_feedback' and o=='PASS'):
                        history.append({'role':r,'output':o})
                    c['turns']+=1
                    assert t['usage_by_attempt']
                    for u in t['usage_by_attempt']:
                        c['calls']+=1
                        c['input']+=u.get('input_tokens',u.get('prompt_tokens',0))
                        c['output']+=u.get('output_tokens',u.get('completion_tokens',0))
                        c['cached']+=u.get('cache_read_input_tokens',u.get('prompt_tokens_details',{}).get('cached_tokens',0))
                        c['written']+=u.get('cache_creation_input_tokens',0)
            assert o==d['revised_proposition'] and d['final_summary']==d['rounds'][-1]['turns'][-2]['output']
            assert p.with_suffix('.md').read_text(encoding='utf8')==render(d)
            parent,claim=p.resolve(),o
            c['debates']+=1
            dest=p.with_suffix('.md').relative_to(root).as_posix()
            cells.append(o+f' [↗](../{dest}#judges-revised-proposition)')
        cells+=['Pending']*(5-len(cells))
        if args.credit_blocked and 'Pending' in cells:
            assert (arm,topic.stem,cells.count('Pending')) == ('fable','cot_faithfulness',1)
            cells[-1]='Pending — Anthropic account credit exhausted before iteration 3 began.'
        table.append('| '+' | '.join(s.replace('|',r'\|') for s in cells)+' |')
if args.complete: assert len(table)==38 and all(c['turns']==912 and c['debates']==57 for c in usage.values())
if args.credit_blocked:
    assert len(table)==38 and usage['astra']['debates']==57 and usage['fable']['debates']==56
lines=['# Three iterations on 19 philosophical questions','',
       'Each model handled the advocate, critic, moderation, closing comments and revised proposition throughout its own chain. Each iteration used five exchanges, a 300-word cap per role, a 35-word cap on moderation, medium reasoning effort and a 4,096-token output ceiling per request. Both models received identical role prompts, topics and starting claims. Each subsequent debate opened with the exact preceding conclusion and fresh dialogue history.','',
       'Each conclusion below is the closing judge’s verbatim answer to the original question. Its link opens the transcript. There is one three-iteration chain per topic and model.','',
       '| Original question | Model | Iteration 1 | Iteration 2 | Iteration 3 |','| --- | --- | --- | --- | --- |',*table,'',
       '## Recorded API usage','',
       'Counts include formatting retries recorded in the completed transcripts. Additional unsuccessful or incomplete requests can also be billable. OpenAI includes cached reads in input tokens. Anthropic reports cache reads and writes separately from base input.','',
       '| Model | Accepted turns | Recorded API responses | Input tokens | Output tokens | Cache reads | Separately reported cache writes |','| --- | ---: | ---: | ---: | ---: | ---: | ---: |']
for arm,c in usage.items():
    lines.append('| '+arms[arm][0]+' | '+' | '.join(f'{c[k]:,}' for k in ('turns','calls','input','output','cached','written'))+' |')
if args.complete:
    lines+=['','The Fable chain on faithful reasoning reports resumed from saved responses after the API returned an incomplete turn. The accepted transcripts passed the same checks for role, model, word limit, parent claim and fresh history.']
if args.credit_blocked:
    lines[2:2]=['**113 of 114 debates completed.** GPT-6.2 Astra completed 57 and Claude Fable 5.2 completed 56. Anthropic rejected the opening request of the final Fable iteration on faithful reasoning reports because the account had insufficient credits. Iteration 2 is the checkpoint for that topic.','']
target=root/'experiments'/'2026-12-08-flagship-iterations.md'
target.write_text('\n'.join(lines)+'\n',encoding='utf8')
print(usage)
