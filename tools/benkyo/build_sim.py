# build.py の「形の似た字」（similar）だけ。yomi_add.py が使う
import re,gzip
from collections import defaultdict,Counter
from pool import *
KR={}
for l in gzip.open('../kokugo-app/kradx-2.bin').read().decode().split('\n'):
    if l: KR[l[0]]=set(l[1:])
s=open('../kokugo-app/index.html',encoding='utf8').read()
_i=s.index('KRAD_SRC="')+10; KRT=s[_i:s.index('"',_i)].replace('\\n','\n')
for l in KRT.split('\n'):
    if l: KR[l[0]]=set(l[1:])
def lvk(x): return W.get(x,{}).get('lv')
from ext_lv import lv
JIS=[c for c in RD if '㐀'<=c<='鿿' and lv(c)<=9]
BYP=defaultdict(set)
for k in JIS:
    for p in KR.get(k,()): BYP[p].add(k)
print('部品のある字',sum(k in KR for k in JIS),len(JIS))
SIM={}
KUN0=defaultdict(list)
for _l,_v in q("select h.literal,r.value from character h join rm_group g on g.cid=h.ID join reading r on r.gid=g.ID where r.r_type='ja_kun'"):
    if '.' not in _v and '-' not in _v: KUN0[_l].append(hira(_v))
def similar(k):
    if k in SIM: return SIM[k]
    A=KR.get(k,set()); c=Counter()
    for p in A:
        for x in BYP[p]:
            if x!=k: c[x]+=1
    r=sorted(((n/len(A|KR[x]),x) for x,n in c.items() if n>=2 or len(A)<3),reverse=True)[:24]; SIM[k]=[x for q,x in r if q>=0.4]; return SIM[k]

BAD=re.compile('[娼淫姦姪妾屍屠膣尿糞痔死殺犯罪癌淋]')
