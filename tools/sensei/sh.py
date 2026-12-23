import sys; from cmp import load
from collections import Counter
D=load(sys.argv[1],sys.argv[2],0); C={}
for o,r in D:
  for w in r or []:
    if not w[5]: C.setdefault((w[0],w[1],w[2]),[]).append(w[3]+'【'+w[0]+'】'+w[4])
L=sorted(C.items(),key=lambda x:-len(x[1])); print(len(L),sum(len(v) for v in C.values()))
for (k,g,a),v in L: print(len(v),k,'正',g,'答',a,'|',v[0])
