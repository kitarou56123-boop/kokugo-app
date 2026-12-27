import sqlite3,json,re,struct,gzip
from collections import defaultdict
c=sqlite3.connect('jam.db'); q=lambda s:c.execute(s).fetchall()
hira=lambda s:''.join(chr(ord(x)-96) if 'ァ'<=x<='ヶ' else x for x in s)
G=dict(q("select literal,cast(grade as int) from character where grade is not null and grade!=''"))
def dd(s,k=set):
    d=defaultdict(k)
    for a,b in q(s): (d[a].add if k is set else d[a].append)(b)
    return d
KJP=dd("select kid,text from KJP");KNP=dd("select kid,text from KNP");KJI=dd("select kid,text from KJI");KNI=dd("select kid,text from KNI");KNR=dd("select kid,text from KNR")
KA=defaultdict(list)
for i,s,t,n in q("select ID,idseq,text,nokanji from Kana order by ID"): KA[s].append((i,t,n))
S=dd("select idseq,ID from Sense",list); MI=dd("select sid,text from misc"); PO=dd("select sid,text from pos"); AN=dd("select sid,text from antonym"); GL=defaultdict(list)
for a,l,b in q("select sid,lang,text from SenseGloss"): GL[a].append(b)
W={}
for i,s,t in q("select ID,idseq,text from Kanji order by ID"):
    o=W.setdefault(t,{'r':[],'p':0,'y':0,'pv':0,'an':set(),'pos':set(),'mi':set(),'g':[],'odd':0})
    if KJI[i]: o['odd']=1
    if KJP[i]: o['p']=1
    for k,r,n in KA[s]:
        if n or (KNR[k] and t not in KNR[k]): continue
        h=hira(r)
        if h not in o['r']: o['r'].append(h)
    for sid in S[s]:
        m=' '.join(MI[sid]); o['mi']|=MI[sid]; o['pos']|=PO[sid]; o['an']|=AN[sid]; o['g']+=GL[sid][:2]
        if 'yojijukugo' in m or 'yoji' in m: o['y']=1
        if 'proverb' in m: o['pv']=1
def lv(w):
    m=0
    for x in w:
        if not '㐀'<=x<='鿿': continue
        g=G.get(x)
        try: b=x.encode('euc_jp'); ku=b[0]-0xa0 if len(b)==2 else 99
        except: ku=99
        m=max(m, g if g and g<=6 else 7 if g==8 else 8 if ku<48 else 9 if ku<85 else 10)
    return m
def imi():
    b=open('/home/claude/kokugo-app/imi-1.bin','rb').read(); return b
json.dump({k:{**v,'an':sorted(v['an']),'pos':sorted(v['pos']),'mi':sorted(v['mi']),'lv':lv(k)} for k,v in W.items()},open('W.json','w'),ensure_ascii=False)
from collections import Counter
print('yoji',Counter(lv(k) for k,v in W.items() if v['y']),'prov',Counter(lv(k) for k,v in W.items() if v['pv']))
print('common',Counter(lv(k) for k,v in W.items() if v['p'] and not v['odd']))
print('2字',Counter(lv(k) for k,v in W.items() if len(k)==2 and not v['odd'] and re.fullmatch('[㐀-鿿]+',k)))
print('ant',sum(bool(v['an']) for v in W.values()),[(k,v['an']) for k,v in W.items() if v['an']][:8])
