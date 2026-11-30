import json,subprocess
res={}
for i in open('outlier_ids.txt').read().split():
    try: r=subprocess.run(['yt-dlp','--skip-download','--print','%(upload_date)s','https://www.youtube.com/watch?v='+i],capture_output=True,text=True,timeout=60); res[i]=r.stdout.strip() or 'ERR'
    except Exception: res[i]='ERR'
    json.dump(res,open('raw/outlier_dates.json','w'),indent=0)
