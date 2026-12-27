# 和英（waei-1.bin）と医学（med-2.bin）を作る。a.py → build.py の順
import json,re,gzip,collections
R='/home/claude/kokugo-app/'
J=json.load(open('jm.json')); W=json.load(open('w.json'))['W']
hi=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
gz=lambda f:gzip.decompress(open(R+f,'rb').read()).decode().split('\n')
med=[l.split('|') for l in gz('med-1.bin') if l.count('|')>=3]
# --- 医学
mine=[]
for f in('igaku1.txt','igaku2.txt'):
    for l in open(f):
        a=l.strip().split('|')
        if len(a)==2: mine.append((a[0],W[a[0]],a[1]))
        elif len(a)==3: mine.append(tuple(a))
D={}
for k,r,g in mine: D[k]=(r,g)   # 後の方（igaku2）を使う
at=collections.defaultdict(list)
for i,x in enumerate(med):
    for k in x[0].split(','): at[k].append(i)
nm=lambda t:re.sub(r'\([^)]*\)','',t).strip().lower()
add=0; mg=0; drop=set(); new=[]
for k,(r,g) in D.items():
    old=[i for i in at.get(k,[]) if hi(r) in [hi(y) for y in med[i][1].split(',')] or med[i][2]=='1']
    gs=g.split('; ')
    keep=[]; ks=[k]; ka=[r]
    for i in old:
        x=med[i]
        for y in x[0].split(','):
            if y not in ks: ks.append(y)
        for y in x[1].split(','):
            if hi(y) not in ka: ka.append(hi(y))
        have={nm(t) for t in gs}
        s=[ '; '.join(t for t in sn.split('; ') if nm(t) not in have) for sn in x[3].split(' / ')]; keep+= [t for t in s if t]
        drop.add(i)
    if old: mg+=1
    else: add+=1
    new.append([','.join(ks),','.join(ka),'1',' / '.join([g]+keep)])
M={'medicine','anatomy','physiology','pharmacy','biochemistry','genetics','psychology, psychiatry'}
allk=set(D)|set(at); jm=0
for e in J.values():
    s=[x for x in e['s'] if set(x[0])&M]; ks=e['k'] or e['n']
    if s and not any(k in allk for k in ks): new.append([','.join(ks[:4]),','.join(e['n'][:3]),'1',' / '.join('; '.join(x[2]) for x in s)]); jm+=1
out=[x for i,x in enumerate(med) if i not in drop]+new
for x in out: assert not any('|' in t for t in x),x
open('igaku-1.bin','wb').write(gzip.compress('\n'.join('|'.join([x[0],x[1],x[3]]) for x in new).encode(),9,mtime=0))
print('医学：新しく',add,'英語を足した',mg,'JMdictから',jm,'全部',len(out),'医学印',sum(x[2]=='1' for x in out))
# --- ふつうの和英
ym=set()
for f in('yomi-2.bin',):
    for l in gz(f): ym.add(re.split(r'[\t|,=]',l)[0])
print('yomi',len(ym),list(ym)[:5])
NG=re.compile(r'fuck|cunt|shit\b|have sex|orgasm|masturbat|blowjob|porn|slut|whore|prostitut|brothel|ejaculat|erotic',re.I)   # 子どもも使うので
BAD={'archaism','obsolete term','obscure term','vulgar expression or word','rude or X-rated term (not displayed in educational software)','derogatory','slang','Internet slang','manga slang','sensitive','dated term','rare'}
mk=set(k for x in out for k in x[0].split(',')); w=[]; n=collections.Counter()
for e in J.values():
    s=[[x[0],x[1],[g for g in x[2] if not NG.search(g)]] for x in e['s'] if not set(x[1])&BAD]; s=[x for x in s if x[2]]
    if not s: n['除いた']+=1; continue
    ks=e['k'] or e['n']; c=e['p'] or any(k in ym for k in e['k'])
    if not c: n['珍しい']+=1; continue
    if any(k in mk for k in ks) and e['k']: n['もうある']+=1; continue
    kana=sum('word usually written using kana alone' in x[1] for x in e['s'])
    k2=(e['n'][:1]+ks[:3]) if kana==len(e['s']) and e['k'] else ks[:4]
    w.append(','.join(k2)+'|'+','.join(e['n'][:3])+'|'+('1' if e['p'] else '0')+'|'+' / '.join('; '.join(x[2][:5]).replace('|','/') for x in s[:4]))
b='\n'.join(w).encode(); open('waei-1.bin','wb').write(gzip.compress(b,9,mtime=0)); import os
print(n,len(w),len(b)/1e6,os.path.getsize('waei-1.bin')/1e6,'med',os.path.getsize('igaku-1.bin')/1e6,len(new))
q=sorted({l.split('\t')[2] for l in gz('benkyo-8.bin') if l[:2]=='w\t'}); have=mk|{k for l in w for k in l.split('|')[0].split(',')}
print('問題の言葉',len(q),sum(x in have for x in q),[x for x in q if x not in have][:20])
