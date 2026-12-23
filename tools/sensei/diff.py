import json,sys,re
from cmp import kj,hira,nm
from collections import Counter
G=json.load(open('big.json')); A=json.load(open(sys.argv[1])); B=json.load(open(sys.argv[2])); S=json.load(open('big_s.json'))
def cuts(tk): 
  q=0; o=[]
  for s,r in tk: o.append((q,q+len(s),hira(r if kj(s) else s))); q+=len(s)
  return o
C={}; good=bad=new=0
for g,a,b,s in zip(G,A,B,S):
  a,b,s=map(cuts,(a,b,s))
  if not a or not b or a[-1][1]!=b[-1][1] or a[-1][1]!=s[-1][1]: new+=1; continue
  ea,eb,es=[{x[1] for x in z} for z in(a,b,s)]; c=[0]+sorted(ea&eb&es)
  for x,y in zip(c,c[1:]):
    f=lambda z:nm(''.join(r for p,q,r in z if p>=x and q<=y)); fa,fb,fs=f(a),f(b),f(s)
    if fa!=fb:
      if fb==fs: good+=1; k='○'
      elif fa==fs: bad+=1; k='×'
      else: k='△'
      C.setdefault((k,g['t'][x:y],fa,fb,fs),[]).append(g['t'][max(0,x-8):x]+'【'+g['t'][x:y]+'】'+g['t'][y:y+8])
print('変わった所：Sudachiと一致した',good,'／前の方がSudachiと同じ',bad,'／どちらも違う',sum(len(v) for k,v in C.items() if k[0]=='△'),new)
for k,v in sorted(C.items(),key=lambda z:-len(z[1])):
  if k[0]!='○': print(k[0],len(v),k[1],'前',k[2],'今',k[3],'S',k[4],'|',v[0])
