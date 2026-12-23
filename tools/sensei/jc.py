import json,sys,re
from cmp import hira,nm
G=json.load(open(sys.argv[1])); R=json.load(open(sys.argv[2])); n=ok=0; B=[]
for o,r in zip(G,R):
  s=''; q=0; e=1+len(o['k'])
  for sf,rd in r:
    if q>=1 and q+len(sf)<=e: s+=rd if re.search('[一-龠々]',sf) else sf
    elif q<e and q+len(sf)>1: s+='？'+sf+rd
    q+=len(sf)
  n+=1; g=nm(s) in {nm(x) for x in o['a']+o['b']}; ok+=g
  if not g: B.append((o['k'],'/'.join((o['a']+o['b'])[:3]),hira(s)))
print(ok,n,f'{100*ok/n:.2f}%')
if len(sys.argv)>3: json.dump(B,open(sys.argv[3],'w'),ensure_ascii=False)
