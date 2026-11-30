import json,re,glob,sys
for f in sorted(glob.glob('tubelab/comments_*.json')):
    cs=json.load(open(f))['items'][0]['comments']
    cs=[(c.get('likesCount') or 0,re.sub(r'\s+',' ',c.get('text',''))) for c in cs]; cs.sort(key=lambda x:-x[0])
    txt=' '.join(t.lower() for _,t in cs)
    kw={k:len(re.findall(p,txt)) for k,p in {'request_next':r'(do|make|cover) (a |one |the )?(video|episode)? ?(on|about)|next (video|episode)|part 2|please do','ai':r'\bai\b','voice/narration':r'voice|narrat','animation/art':r'animat|art style|drawing','teacher/school':r'teacher|school|class|exam|homework|college','book/source':r'\bbook|source','money/invest':r'invest|stock'}.items()}
    print('==',f,len(cs),'comments; keyword hits',kw)
    for l,t in cs[:10]: print(f'  [{l}] {t[:140]}')
