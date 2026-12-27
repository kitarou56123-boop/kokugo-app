import json,re,sys,sqlite3,gzip,random
from collections import defaultdict,Counter
sys.path.insert(0,'.'); from imi import D,get
W=json.load(open('W.json')); c=sqlite3.connect('jam.db'); q=lambda s:c.execute(s).fetchall()
hira=lambda s:''.join(chr(ord(x)-96) if 'ァ'<=x<='ヶ' else x for x in s)
RD=defaultdict(lambda:[[],[]])
for l,t,v in q("select h.literal,r.r_type,r.value from character h join rm_group g on g.cid=h.ID join reading r on r.gid=g.ID where r.r_type in ('ja_on','ja_kun')"):
    v=hira(v).strip('-').replace('-',''); a=RD[l][0 if t=='ja_on' else 1]
    if t=='ja_on': a.append(v)
    else:
        a.append(v.split('.')[0]); 
        if '.' in v: a.append(v.replace('.',''))
YO=defaultdict(set)
for f in('yomi-2','yomix-1'):
    for l in gzip.open(f'../kokugo-app/{f}.bin').read().decode().split('\n'):
        p=l.split('|') if '|' in l else l.split('\t')
        if len(p)>1: YO[p[0]]|={x for x in p[1].split('\t')[0].split(',')}
DAK=dict(zip('かきくけこさしすせそたちつてとはひふへほ','がぎぐげござじずぜぞだぢづでどばびぶべぼ')); HAN=dict(zip('はひふへほ','ぱぴぷぺぽ')); DZ={'ち':'じ','つ':'ず'}
def forms(k,first,last):
    o=set()
    for x in RD[k][0]+RD[k][1]:
        if not x: continue
        S={x}
        if not first:
            if x[0] in DAK: S.add(DAK[x[0]]+x[1:])
            if x[0] in DZ: S.add(DZ[x[0]]+x[1:])
            if x[0] in HAN: S.add(HAN[x[0]]+x[1:])
            if x[0] in 'あいうえおやゆよ' : S|={ {'あ':'な','い':'に','う':'ぬ','え':'ね','お':'の'}.get(x[0],x[0])+x[1:]}
        if not last:
            for y in list(S):
                if len(y)>1 and y[-1] in 'つくちき': S.add(y[:-1]+'っ')
        o|=S
    return o
def align(w,r):
    n=len(w); out=[]
    def go(i,p,a):
        if out: return
        if i==n:
            if p==len(r): out.append(a)
            return
        ch=w[i]
        if ch=='々': fs=forms(w[i-1],False,i==n-1) if i else set()
        elif not '㐀'<=ch<='鿿': fs={hira(ch)}
        else: fs=forms(ch,i==0,i==n-1)
        for f in sorted(fs,key=len,reverse=True):
            if r.startswith(f,p): go(i+1,p+len(f),a+[f])
    go(0,0,[]); return out[0] if out else None
try:
    from wordfreq import get_frequency_dict; FQ=get_frequency_dict('ja','large')
except Exception as e: print('fq',e); FQ={}
if __name__=='__main__':
    print(len(FQ)); print(align('憂鬱','ゆううつ'),align('学校','がっこう'),align('海鼠','なまこ'),align('三宝','さんぽう'))
    P=Counter(); ex=defaultdict(list); mis=Counter()
    for w,v in W.items():
        if v['odd'] or v['y'] or v['pv'] or len(w)>5 or not re.fullmatch('[㐀-鿿々ぁ-ん]+',w) or not re.search('[㐀-鿿]',w): continue
        for m in v['mi']: mis[m]+=1
        L=v['lv']; m=get(w)
        P[(L,bool(v['p']),bool(m),len(v['r'])==1,bool(align(w,v['r'][0])) if v['r'] else 0)]+=1
        if L==9 and m and len(v['r'])==1 and not align(w,v['r'][0]): ex['g9'].append(w+v['r'][0])
        if L==7 and m and v['p'] and len(v['r'])==1 and not align(w,v['r'][0]): ex['g7'].append(w+v['r'][0])
        if L==9 and m and len(v['r'])==1 and align(w,v['r'][0]): ex['w9'].append((w,v['r'][0],m[:30],round(FQ.get(w,0)*1e8)))
    for k in sorted(P): print(k,P[k])
    print(mis.most_common(40)); random.seed(1)
    for k in ex: print(k,len(ex[k]),random.sample(ex[k],min(60,len(ex[k]))))
