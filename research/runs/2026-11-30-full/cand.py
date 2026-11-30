import json,collections,sys
q2n={}
for l in open('niche_queries.tsv'):
    n,lang,q=l.rstrip('\n').split('\t'); q2n[q]=n
C=collections.defaultdict(lambda:{'win':set(),'hits':0,'max':0,'durs':[],'title':'','name':'','tv':0})
for f in ['month','year','relevance','month_short']:
    for v in json.load(open(f'raw/{f}.json'))['videos']:
        if not v['channel_id']: continue
        k=(q2n[v['query']],v['channel_id']); c=C[k]
        c['win'].add(f[0]+('s' if 'short' in f else '')); c['hits']+=1; c['name']=v['channel']
        if v['duration']: c['durs'].append(v['duration'])
        if (v['views'] or 0)>c['max']: c['max']=v['views'] or 0; c['title']=v['title']
G=collections.defaultdict(list)
for (n,cid),c in C.items(): G[n].append((cid,c))
out={}
sel=sys.argv[1]
for n in sorted(G):
    if not n.startswith(sel): continue
    rows=sorted(G[n],key=lambda x:(-len(x[1]['win']),-x[1]['hits']))[:int(sys.argv[2])]
    print('##',n)
    for cid,c in rows:
        d=sorted(c['durs']);md=d[len(d)//2] if d else 0
        print(f"{cid} {''.join(sorted(c['win'])):5} h{c['hits']:<2} {c['max']:>10,} {md:>5}s {c['name'][:22]:22} | {c['title'][:50]}")
