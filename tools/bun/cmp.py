import json,sys,unicodedata,re
D={}
for f in sys.argv[2:]:
    for k,v in json.load(open(f)).items(): D.setdefault(k,[]).extend(v)
N=lambda s:re.sub(r'\s','',unicodedata.normalize('NFKC',s)).replace('ヘ','へ').replace('ケ','ヶ').replace('ッ','ツ').replace('―','ー').replace('ベ','べ').replace('ペ','ぺ')
for k,v in D.items():
    a=[N(x[1])==N(x[0]) for x in v]; b=[N(x[2])==N(x[0]) for x in v]
    print(k,len(v),sum(a),'→',sum(b),'直',sum(q and not p for p,q in zip(a,b)),'壊',sum(p and not q for p,q in zip(a,b)),'ms',round(sum(x[3] for x in v)/len(v)))
    for x,p,q in zip(v,a,b):
        if p and not q and int(sys.argv[1]): print('   ',x[0],'→',x[2])
