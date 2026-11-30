import json,sys,os
tab=sys.argv[1]
F='../2026-11-30-full/'
g=json.load(open('groups.json'))
L={}
for f in [F+'prof/long_all.json','../2026-11-30-ci/prof/new_all.json','prof/new_long_all.json']:
    L.update({p['channel_id']:p for p in json.load(open(f))})
L.update({p['channel_id']:p for p in json.load(open(F+'tubelab/profiles_tubelab.json'))})
S={p['channel_id']:p for p in json.load(open(F+'prof/short_all.json'))}
for p in json.load(open('prof/short_all.json')):
    p['first_upload']=(L.get(p['channel_id']) or {}).get('first_upload'); p['total_long_videos']=None; S[p['channel_id']]=p
M={m['channel_id']:m for m in json.load(open(F+'money_all.json'))}
M.update({m['channel_id']:m for m in json.load(open('../2026-11-30-ci/money_new.json'))})
for i in range(4):
    if os.path.exists(f'prof/money_{i}.json'): M.update({m['channel_id']:m for m in json.load(open(f'prof/money_{i}.json'))})
rel=set()
for f in ['raw/year_relevance.json','raw/q2_rel.json']:
    rel|={v['channel_id'] for v in json.load(open(f))['videos'] if v['channel_id']}
for f in [F+'raw/relevance.json']:
    rel|={v['channel_id'] for v in json.load(open(f))['videos'] if v['channel_id']}
J={l.split('\t')[0]:l.rstrip('\n').split('\t')[1:] for l in open('judgments.tsv')}
for k,ids in g.items():
    if tab=='long': ps=[L[c] for c in ids if c in L]
    else:
        from subprocess import run
        ps=[S[c] for c in ids if c in S and (S[c].get('videos_sampled') or 0)>=10]
    json.dump(ps,open(f'niches/{k}_{tab}_profiles.json','w'),ensure_ascii=False)
    if tab=='short' and ps:
        run(['python3','/home/user/youtube-studio/.claude/skills/youtube-niche-finder-free/scripts/channel_profile.py','--reflag',f'niches/{k}_{tab}_profiles.json'],capture_output=True)
    json.dump([M[c] for c in ids if c in M],open(f'niches/{k}_{tab}_money.json','w'),ensure_ascii=False)
    tier,diff,risk,term,notes=J[k]
    cfg={'niche':f'{k} [{tab}]','format':k,'language':'mixed (mostly en)','profiles':f'{k}_{tab}_profiles.json','money':f'{k}_{tab}_money.json',
         'trends':'../../2026-11-30-full/raw/trends_en.json','trend_term':term,'channels_from_relevance_search':sum(1 for c in ids if c in rel),
         'judgment':{'advertiser_tier':tier,'production_difficulty':int(diff),'policy_risk':risk,'notes':notes}}
    json.dump(cfg,open(f'niches/{k}_{tab}.json','w'),indent=1,ensure_ascii=False)
print('ok')
