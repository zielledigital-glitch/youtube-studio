import json,subprocess,sys
ids=open('proof_ids.txt').read().split()
res={}
for i in ids:
    r=subprocess.run(['yt-dlp','--skip-download','--print','%(upload_date)s|%(like_count)s','https://www.youtube.com/watch?v='+i],capture_output=True,text=True,timeout=90)
    res[i]=r.stdout.strip() or ('ERR '+r.stderr.strip().splitlines()[-1][:80] if r.stderr.strip() else 'ERR')
    print(i,res[i],flush=True)
json.dump(res,open('proof_dates.json','w'),indent=1)
