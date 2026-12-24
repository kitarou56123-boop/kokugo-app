import json,re,collections
F=json.load(open('F.json')); G=json.load(open('jmg.json')); A={}
kan=lambda s:re.sub('[^一-龠々]','',s)
kanaN=collections.Counter(k for a in G for k in set(a[1]))
for ks,rs in G:
    have=[k for k in ks if k in F]
    for k in ks:
        if k in F or len(k)<2: continue
        c=[h for h in have if kan(h)==kan(k)] or have or [r for r in rs if r in F and kanaN[r]==1]
        if c: A[k]=c[0]
    for r in rs:
        if r not in F and kanaN[r]==1 and len(r)>=2 and have: A[r]=have[0]
json.dump(A,open('A.json','w'),ensure_ascii=False)
jm=[j['k'] for j in json.load(open('/home/claude/sensei/jm.json'))]
mis=[k for k in jm if k not in F and k not in A]; one=[k for k in mis if len(k)==1]; print(len(A),'よく使う言葉で意味なし',len(mis),'1字',len(one)); print(' '.join(k for k in mis if len(k)>1)[:3500])
