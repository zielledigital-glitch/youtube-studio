import json,collections,re
q2n={};q2l={}
for l in open('niche_queries.tsv'):
    n,lang,q=l.rstrip('\n').split('\t'); q2n[q]=n; q2l[q]=lang
C=collections.defaultdict(lambda:{'win':set(),'hits':0,'max':0,'durs':[],'title':'','name':'','titles':[]})
for f in ['month','year','relevance','month_short']:
    for v in json.load(open(f'raw/{f}.json'))['videos']:
        if not v['channel_id']: continue
        c=C[(q2n[v['query']],v['channel_id'])]
        c['win'].add(f); c['hits']+=1; c['name']=v['channel']; c['titles'].append(v['title'] or '')
        if v['duration']: c['durs'].append(v['duration'])
        if (v['views'] or 0)>c['max']: c['max']=v['views'] or 0; c['title']=v['title']
BAD=re.compile(r'kids|nursery|rhyme|cocomelon|toddler|peppa|preschool|baby|song|fortnite|brawl|netflix|trailer|official|class \d|ncert|cbse|hindi|bengali|tamil|urdu|kannada|tagalog|telugu|malayalam|marathi|claude|chatgpt|how to make|tutorial|course|minecraft|roblox|lyrics|music video|pokemon|pokémon|gojo|anime|digital circus|shinchan|doraemon|chudail|bhoot|kahani|cartoon',re.I)
NONLAT=re.compile(r'[ऀ-෿؀-ۿ一-鿿぀-ヿ가-힯฀-๿]')
G=collections.defaultdict(list)
for (n,cid),c in C.items():
    t=' '.join(c['titles'][:5])+' '+c['name']
    if c['max']<3000 or BAD.search(t) or NONLAT.search(t): continue
    G[n].append((cid,c))
sel={}
for n in sorted(G):
    rows=sorted(G[n],key=lambda x:(-len(x[1]['win']),-x[1]['hits'],-x[1]['max']))[:12]
    sel[n]=[{'id':cid,'name':c['name'],'max':c['max'],'title':c['title'],'med_dur':(sorted(c['durs'])[len(c['durs'])//2] if c['durs'] else None),'windows':sorted(c['win'])} for cid,c in rows]
    print(n,' | '.join(f"{c['name'][:18]}({c['max']//1000}k,{(sorted(c['durs'])[len(c['durs'])//2] if c['durs'] else 0)}s)" for cid,c in rows))
json.dump(sel,open('selection_auto.json','w'),indent=1,ensure_ascii=False)
print(len({c['id'] for v in sel.values() for c in v}),'unique channels')
