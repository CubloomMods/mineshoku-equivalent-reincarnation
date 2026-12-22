"""Reads a ProjectE exploit log; any exploit whose OUTPUT item currently has a heuristic (pattern) value is dropped from the
pattern set so ProjectE derives it from the recipe instead. Writes tools/data/emc_pattern_drop.json. Prints remaining (non-pattern) exploits."""
import re,sys,json,os
log=sys.argv[1]
src=json.load(open('docs/emc_sources.json'))
drop=set(json.load(open('tools/data/emc_pattern_drop.json'))) if os.path.exists('tools/data/emc_pattern_drop.json') else set()
n0=len(drop); other=[]
for l in open(log,encoding='utf-8',errors='replace'):
    if 'EMC Exploit' not in l: continue
    head=l.split('EMC Exploit: ',1)[1]
    m=re.search(r'=> (.*?)\) cost',head) or re.search(r'=> (.*?)" ingredient cost',head)
    if not m: other.append(head[:150]); continue
    outs=re.findall(r'\d+\*minecraft:item: ([\w:]+)',m.group(1))
    hit=False
    for o in outs:
        if src.get(o,[None])[0]=='pattern': drop.add(o); hit=True
    if not hit: other.append(head.strip()[:200])
json.dump(sorted(drop),open('tools/data/emc_pattern_drop.json','w'),indent=0)
print('dropped',len(drop)-n0,'total',len(drop),'| remaining non-pattern exploit lines',len(other))
open('cache/exploits_remaining.txt','w').write('\n'.join(other))
