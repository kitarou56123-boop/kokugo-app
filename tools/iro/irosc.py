import json,re,sys
A=dict(json.load(open('iro/a.json')))
for v in ('rel','pv'):
  t=open(f'iro_{v}.txt').read(); ok=n=0; bad=[]
  for blk in re.split(r'\n(?=rel|pv)','\n'+t):
    m=re.match(r'\s*(rel|pv) (\S+)',blk)
    if not m or m[2] not in A: continue
    L=[re.match(r"\s*\('(.*?)', \[",l) for l in blk.split('\n')]; L=[l[1] for l in L if l]
    for a in A[m[2]]:
      n+=1
      if a in L: ok+=1
      else: bad.append(a)
    ex=[l for l in L if l not in A[m[2]]]; print(v,m[2],ex)
  print(v,ok,n)
