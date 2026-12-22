import json,collections,sys
pre={e['item']:e['emc'] for e in json.load(open(sys.argv[1]))}
items=json.load(open('test/server/kubejs/exported/all_items.json'))['items']
by=collections.defaultdict(lambda:[0,0]);miss=collections.defaultdict(list)
for i in items:
    ns=i.split(':')[0]; by[ns][1]+=1
    if i in pre: by[ns][0]+=1
    else: miss[ns].append(i)
print('total',len(items),'with emc',sum(v[0] for v in by.values()))
for ns,(a,b) in sorted(by.items(),key=lambda x:-x[1][1]): print(f'{ns:22}{a:5}/{b:<5}')
json.dump(miss,open('cache/missing_emc.json','w'),indent=0)
