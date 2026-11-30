import json,urllib.request,re,statistics as st,datetime as dt,sys,time
rows=json.load(open('channels_ci.json')); out={}
for n,c,nm in rows:
    try:
        x=urllib.request.urlopen(f'https://www.youtube.com/feeds/videos.xml?channel_id={c}',timeout=30).read().decode()
    except Exception as e:
        out[c]={'niche':n,'channel':nm,'error':str(e)[:80]}; continue
    ents=re.findall(r'<entry>.*?<yt:videoId>(.*?)</yt:videoId>.*?<title>(.*?)</title>.*?<published>(.*?)</published>.*?(?:<media:statistics views="(\d+)")?',x,re.S)
    ds=[dt.datetime.fromisoformat(p[2].replace('Z','+00:00')) for p in ents]
    gaps=[(ds[i]-ds[i+1]).days for i in range(len(ds)-1)]
    out[c]={'niche':n,'channel':nm,'n':len(ents),'newest':ds[0].date().isoformat() if ds else None,'oldest_in_feed':ds[-1].date().isoformat() if ds else None,
            'median_gap_days':st.median(gaps) if gaps else None,'videos':[{'id':p[0],'title':p[1],'published':p[2][:10]} for p in ents]}
    time.sleep(0.3)
json.dump(out,open('raw/rss.json','w'),indent=1,ensure_ascii=False)
for c,v in out.items(): print(v['niche'],v['channel'][:24],v.get('n'),v.get('newest'),v.get('oldest_in_feed'),'gap',v.get('median_gap_days'),v.get('error',''))
