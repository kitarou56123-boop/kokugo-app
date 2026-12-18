# 採点：python3 score.py <フォルダ> <名前> [比べる名前]
import json,sys,os,re,unicodedata
D=sys.argv[1]; A=json.load(open(os.path.join(D,'ans.json'))); R=json.load(open(os.path.join(D,f'res_{sys.argv[2]}.json')))
B=json.load(open(os.path.join(D,f'res_{sys.argv[3]}.json'))) if len(sys.argv)>3 else None
def hira(s): return ''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
def norm(s):
    s=unicodedata.normalize('NFKC',s); s=hira(s).lower()
    return re.sub(r'[\s、。・,\.\(\)（）「」『』【】!！?？:：;；/\-‐ー―〜~｜|]','',s)
def blocks(res,im):
    log=res[im['img']]['log']; out=[]; k=res[im['img']]['W']/im.get('W',1500)
    for bl in im['blocks']:
        x0,y0,x1,y1=[v*k for v in bl['box']]; es=[]
        for e in log:
            cx=e['x0']+(e['w']/2 if e['v'] else (e['a']+e['z'])/2); cy=e['y0']+((e['a']+e['z'])/2 if e['v'] else e['h']/2)
            if x0<=cx<=x1 and y0<=cy<=y1: es.append(e)
        if im['vert']: es.sort(key=lambda e:(-round(e['x0']/(40*k)),e['y0']+e['a']))
        else: es.sort(key=lambda e:(round(e['y0']/(40*k)),e['x0']+e['a']))
        t=''.join(e['t'] for e in es); r=''.join((rd or sf) for e in es for sf,rd in e['rs'])
        out.append((bl['idx'],t,r))
    return out
_rc={}
def ansre(a):
    # 正しい読みの書き方：[4:し]がつ＝「4」でも「し」でもよい、{かた/ほう}＝どちらでもよい
    if a in _rc: return _rc[a]
    out=''; pos=0
    for m in re.finditer(r'\[([^\]:]*):([^\]]*)\]|\{([^}]*)\}',a):
        out+=re.escape(norm(a[pos:m.start()]))
        alts=[m.group(1),m.group(2)] if m.group(3) is None else m.group(3).split('/')
        out+='(?:'+'|'.join(re.escape(norm(x)) for x in alts)+')'; pos=m.end()
    out+=re.escape(norm(a[pos:])); _rc[a]=re.compile(out); return _rc[a]
cats={}; fails=[]; tot=ok=okt=0; per={}
for im in A['imgs']:
    if im['img'] not in R: continue
    for idx,t,r in blocks(R,im):
        c=A['cases'][idx]; want_t=norm(''.join(c['lines'])); want_r=c['ans']
        gt=norm(t)==want_t; gr=ansre(c['ans']).fullmatch(norm(r)) is not None
        k=c['cat']+'/'+im['sty']; cs=cats.setdefault(k,[0,0,0]); cs[0]+=1; cs[1]+=gt; cs[2]+=gr
        tot+=1; okt+=gt; ok+=gr; per[(im['sty'],idx)]=gr
        if not gr: fails.append((im['sty'],c['cat'],''.join(c['lines']),t,norm(r),want_r,gt))
print(f'全体 {ok}/{tot}（字が正しい {okt}/{tot}）')
for k in sorted(cats): print(f'  {k}: 読み {cats[k][2]}/{cats[k][0]}  字 {cats[k][1]}/{cats[k][0]}')
if '-f' in sys.argv or len(sys.argv)<=3:
    for f in fails: print(('[字]' if not f[6] else '[読]'),f[0],f[1],f[2],'→',f[3],'|',f[4],'≠',f[5])
