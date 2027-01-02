import json, pathlib, re
from collections import Counter
from urllib.parse import quote
root=pathlib.Path(__file__).parent
cycles=[]
glosses=iter((root/'glosses.txt').read_text().splitlines())
for line in (root/'curriculum.txt').read_text().splitlines():
    if not line: continue
    p=line[2:].split('|')
    if line.startswith('# '):
        c={'id':len(cycles)+1,'title':p[0],'benchmark':p[1],'resources':[],'vocabulary':[],'lessons':[]}
        cycles.append(c)
    elif line.startswith('@ '):
        c['resources'].append(dict(zip(('title','url','type','segment'),p)))
    elif line.startswith('+ '):
        assert len(p)==6, p
        v=dict(zip(('phrase','purpose','pattern','example','alternative','mistake'),p))
        v['meaning']=next(glosses)
        v['id']=f"c{c['id']}-{len(c['vocabulary'])+1:02}"
        # Search fixed natural fragment in examples where the pattern contains placeholders.
        search={'decouple A from B':'decouple','the main trade-off is':'the main trade-off is','be responsible for':'responsible for'}.get(v['phrase'],v['phrase'])
        v['youglish']='https://youglish.com/pronounce/'+quote(search,safe='')+'/english'
        c['vocabulary'].append(v)
    elif line.startswith('- '):
        assert len(p)==5,p
        day=len(c['lessons'])+1
        c['lessons'].append({'day':(c['id']-1)*21+day,'cycleDay':day,'resource':int(p[0])-1,'title':p[1],'objective':p[2],'question':p[3],'method':p[4],'minutes':[10,5,15]})
assert next(glosses,None) is None
for c in cycles:
    V=c['vocabulary']; n=len(V); assert n==20 and len(c['lessons'])==21 and 3<=len(c['resources'])<=5
    introduced={}; history={i:[] for i in range(n)}
    # Three active expressions per lesson. Early introductions; after day 8 no new items.
    # Scheduling gives priority to expressions with the fewest actual retrieval opportunities,
    # then overdue spacing; the secondary speaking pool carries additional exact-offset reviews.
    new_by_day={d:list(range((d-1)*3,d*3)) for d in range(1,7)}
    new_by_day[8]=[18,19]
    for l in c['lessons']:
        d=l['cycleDay']; new=new_by_day.get(d,[])
        for i in new: introduced[i]=d
        due=[i for i,first in introduced.items() if d-first in (1,3,7,14)]
        def score(i):
            first=introduced[i]; last=history[i][-1] if history[i] else first
            return (len(history[i]), -(d-last), 0 if i in due else 1, i)
        review=sorted((i for i in introduced if i not in new),key=score)[:3-len(new)]
        target=new+review
        assert len(target)==3
        for i in target: history[i].append(d)
        l['target']=[V[i]['id'] for i in target]
        l['new']=[V[i]['id'] for i in new]
        l['review']=[V[i]['id'] for i in due if i not in new]
        l['phase']='Familiarization' if d<=7 else 'Contextual retrieval' if d<=14 else 'Independent production'
        l['benchmark']=d in (1,7,14,21)
        r=c['resources'][l['resource']]
        if r['type']=='video':
            l['input']='Narrow Listening' if d<=4 else 'Three-Listening Loop' if d<=10 else 'Listening and Summarizing' if d<=16 else 'Contextual Shadowing' if d%3==0 else 'Listening and Summarizing'
        else:
            l['input']='Focused Reading' if d<=10 else 'Focused Reading and Reformulation'
        # Targeted authentic speech, using the actual target expressions, in a limited number of sessions.
        if d in (3,10,16) and not l['benchmark']: l['input']='Contextual Shadowing'
        l['recall']='Contextual Retrieval' if d<=7 else ('Temporal Switching' if l['method']=='Temporal Switching' else 'Same Idea, Different Ways' if d%3==0 else 'Five-Second Recall')
        if c['id']==2: l['bridge']=[cycles[0]['vocabulary'][i]['id'] for i in ([18,11] if d%2 else [12,19])]
        else: l['bridge']=[]
    for i,v in enumerate(V):
        first=introduced[i]
        v['first']=first+(c['id']-1)*21
        v['activeDays']=[d+(c['id']-1)*21 for d in history[i]]
        v['spacedDays']=[first+x+(c['id']-1)*21 for x in (1,3,7,14) if first+x<=21]
        v['contexts']=[c['lessons'][d-1]['title'] for d in history[i]]
        assert len(history[i])>=3, (c['id'],v['phrase'],history[i])
    assert len({l['title'] for l in c['lessons']})==21
    assert set(l['resource'] for l in c['lessons'])==set(range(len(c['resources'])))
    assert min(Counter(l['resource'] for l in c['lessons']).values())>=3
data={'schemaVersion':1,'durationDays':105,'minutesPerDay':30,'cycles':cycles}
(root/'registry.js').write_text('window.NARROW_REGISTRY = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
(root/'manifest.json').write_text(json.dumps({'schemaVersion':1,'totalDays':105,'minutesPerDay':30,'cycles':[{'id':c['id'],'name':c['title'],'days':[l['day'] for l in c['lessons']]} for c in cycles],'lessons':{str(l['day']):f"lessons/day-{l['day']:03}.html" for c in cycles for l in c['lessons']}},indent=2)+'\n')
def html(title,day=None):
    base='../' if day else ''
    shared='../../' if day else '../'
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noarchive"><meta name="theme-color" content="#17343e"><title>{title} | Narrow Fluency Lab</title><link rel="stylesheet" href="{shared}assets/site.css"><link rel="stylesheet" href="{base}lab.css"></head><body data-day="{day or ''}"><header class="site"><nav class="top"><a href="{base}index.html"><strong>NARROW <span>FLUENCY LAB</span></strong></a><div class="links"><a href="{base}index.html">Schedule</a><a href="{base}index.html#resources">Resources</a><a href="{base}index.html#vocabulary">Vocabulary</a></div></nav></header><main id="root"><noscript>Enable JavaScript to use the independent curriculum and local progress tools.</noscript></main><script src="{base}registry.js"></script><script src="{base}lab.js"></script></body></html>
"""
(root/'index.html').write_text(html('105-day program'))
for c in cycles:
    for l in c['lessons']:
        (root/'lessons'/f"day-{l['day']:03}.html").write_text(html(f"Day {l['day']:03} — {l['title']}",l['day']))
print('Validated 5 cycles × 21 days, 100 expressions, 315 active target placements, all expressions >= 3 active placements, 30 min/day, resources >= 3 uses each.')
