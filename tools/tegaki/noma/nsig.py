import json,math,sys
from collections import Counter
def load(p):
    o,l=json.load(open(p)); return o,l
tr,lab=load('/tmp/no_tr.json'); te,_=load('/tmp/no_te.json')
def vec(x,k=24): 
    d={i:math.sqrt(p) for i,p in zip(x[2][:k],x[3][:k]) if p>0}; return d
def norm(d,k=12):
    it=sorted(d.items(),key=lambda t:-t[1])[:k]; n=math.sqrt(sum(v*v for _,v in it)); return {i:v/n for i,v in it}
def dot(a,b): return sum(v*b.get(i,0) for i,v in a.items())
P=[vec(x) for x in tr if x[0]=='々']; NEG=[vec(x) for x in tr if x[0]!='々']
# 貪欲に代表を選ぶ：正の中で一番多くを一番高く覆い、ほかの字には近づかない
def cents(K):
    import random; random.seed(1); C=[norm(p) for p in random.sample(P,K)]
    for _ in range(15):
        G=[{} for _ in C]
        for p in P:
            j=max(range(K),key=lambda j:dot(C[j],p))
            for i,v in p.items(): G[j][i]=G[j].get(i,0)+v
        C=[norm(g) if g else c for g,c in zip(G,C)]
    return C
for K in (4,8,14,20):
    C=cents(K); 
    for f in (.85,1):
        n1=n4=0; T=0; bad1=Counter(); bad4=Counter()
        for x in te:
            v=vec(x); s=max(dot(c,v) for c in C)*f; top=[math.sqrt(p) for p in x[3][:4]]; r=sum(t>s for t in top)
            if x[0]=='々': T+=1; n1+=r==0; n4+=r<4
            else: bad1[x[0]]+=r==0; bad4[x[0]]+=r<4 and s>=.4*top[0]
        print(K,f,'々 1番',n1,'4つ',n4,'/',T,'｜ほかの字で々が1番',sum(bad1.values()),{k:v for k,v in bad1.items() if v},'々が混じる',sum(bad4.values()))
    json.dump([[[lab[i],round(v,3)] for i,v in c.items()] for c in C],open(f'/tmp/nsig{K}.json','w'),ensure_ascii=False)
print([''.join(a for a,_ in c) for c in json.load(open('/tmp/nsig8.json'))])
