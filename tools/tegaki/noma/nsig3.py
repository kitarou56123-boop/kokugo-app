import json,math,random
from collections import Counter
exec(open('/home/claude/waku/nsig.py').read().split("P=[vec")[0].replace("/tmp/no_tr.json","/tmp/s3_tr.json").replace("/tmp/no_te.json","/tmp/s3_te.json"))
out={}
for ch in '〆〃':
    P=[vec(x) for x in tr if x[0]==ch]; random.seed(1); K=5; C=[norm(p) for p in random.sample(P,K)]
    for _ in range(15):
        G=[{} for _ in C]
        for p in P:
            j=max(range(K),key=lambda j:dot(C[j],p))
            for i,v in p.items(): G[j][i]=G[j].get(i,0)+v
        C=[norm(g) if g else c for g,c in zip(G,C)]
    r1=r4=n=0; mix=Counter(); one=Counter()
    for x in te:
        v=vec(x); s=max(dot(c,v) for c in C)*.85; top=[math.sqrt(p) for p in x[3][:4]]; r=sum(t>s for t in top)
        if x[0]==ch: n+=1; r1+=r==0; r4+=r<4 and s>=.6*top[0]
        elif s>=.6*top[0]: mix[x[0]]+=1; one[x[0]]+=r==0
    print(ch,'1番',r1,'4つ',r4,'/',n,'混じる',dict(mix),'1番を取る',{k:v for k,v in one.items() if v})
    C=[[(lab[i],v) for i,v in c.items() if lab[i] and len(lab[i])==1] for c in C]; assert all(len(c)==12 for c in C),[len(c) for c in C]
    out[ch]=";".join("".join(k for k,_ in c)+"".join(f"{min(99,round(v*100)):02d}" for _,v in c) for c in C)
json.dump(out,open('/tmp/sig3.json','w'),ensure_ascii=False); print(out)
