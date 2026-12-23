import json,re,pickle,sys
src=open('diff.py').read().split('C={}')[0].replace('sys.argv[1]','sys.argv[1]').replace('sys.argv[2]','sys.argv[1]'); exec(src)
F=pickle.load(open('conj.pkl','rb')); C={}
for g,b,s in zip(G,B,S):
  b,s=cuts(b),cuts(s)
  if not b or b[-1][1]!=s[-1][1]: continue
  c=[0]+sorted({x[1] for x in b}&{x[1] for x in s})
  for x,y in zip(c,c[1:]):
    t=g['t'][x:y]
    if not re.search('[一-龠々]',t) or re.search('[0-9]',t): continue
    f=lambda z:nm(''.join(r for p,q,r in z if p>=x and q<=y)); fb,fs=f(b),f(s)
    if fb!=fs and t in F and fs in {nm(v) for v in F[t]} and fb not in {nm(v) for v in F[t]}: C.setdefault((t,fb,fs),[]).append(g['t'][max(0,x-7):x]+'【'+t+'】'+g['t'][y:y+7])
print(len(C)); print('\n'.join(f'{len(v)} {k[0]} {k[1]} S{k[2]} {v[0]}' for k,v in sorted(C.items(),key=lambda z:-len(z[1]))))
