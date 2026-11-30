import json,sys
tab=sys.argv[1] if len(sys.argv)>1 else 'long'
cur=json.load(open('curated.json')); keep=json.load(open('ontopic_ids.json'))
J={l.split('\t')[0]:l.rstrip('\n').split('\t')[1:] for l in open('judgments.tsv')}
q2n={l.split('\t')[2].strip():l.split('\t')[0] for l in open('niche_queries.tsv')}
q2l={l.split('\t')[2].strip():l.split('\t')[1] for l in open('niche_queries.tsv')}
rel={}
for v in json.load(open('raw/relevance.json'))['videos']:
    if v['channel_id']: rel.setdefault(v['channel_id'],set()).update({q2n[v['query']],'lang:'+q2l[v['query']]})
for f in ['raw/pt2_rel.json']:
    try:
        for v in json.load(open(f))['videos']:
            if v['channel_id']: rel.setdefault(v['channel_id'],set()).add('lang:pt')
    except FileNotFoundError: pass
for n,v in cur.items():
    tier,diff,risk,term,notes=J[n]
    lang=v['lang'].split('/')[0]
    if n[0]=='N': hit=lambda c: n in rel.get(c,())
    else: hit=lambda c: ('lang:'+lang) in rel.get(c,()) or ('lang:pt' in rel.get(c,()) or 'lang:es' in rel.get(c,())) and n=='X26'
    trf={'en':'../raw/trends_en.json','pt':'../raw/trends_pt.json','es':'../raw/trends_es.json'}[lang]
    cfg={'niche':v['label']+(' [SHORTS]' if tab=='short' else ''),'format':v['label'],'language':v['lang'],
         'profiles':f'{n}_{tab}_profiles.json','money':f'{n}_{tab}_money.json','trends':trf,'trend_term':term,
         'channels_from_relevance_search':sum(1 for c in keep[n] if hit(c)),
         'judgment':{'advertiser_tier':tier,'production_difficulty':int(diff),'policy_risk':risk,'notes':notes}}
    json.dump(cfg,open(f'niches/{n}_{tab}.json','w'),indent=1,ensure_ascii=False)
print('ok')
