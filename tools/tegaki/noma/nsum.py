import json,sys
a,b=[json.load(open(f))[0] for f in sys.argv[1:3]]
from collections import Counter
c=Counter();ex=[]
for x,y in zip(a,b):
    k=x[0]
    if k=='々': c['々1番']+=y[1][0]=='々'; c['々4つ']+='々' in y[1][:4]; c['々数']+=1; continue
    c['ほか']+=1; c['前1番']+=x[1][0]==k; c['後1番']+=y[1][0]==k; c['前8つ']+=k in x[1]; c['後8つ']+=k in y[1]; c['々が混じる']+='々' in y[1]
    if (x[1][0]==k)!=(y[1][0]==k): ex.append((k,x[1],y[1]))
print(dict(c)); print(ex[:12])
