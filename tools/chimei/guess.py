import json,re,gzip,collections,csv,unicodedata
lines=gzip.open('/home/claude/kokugo-app/chimei-7.bin','rt').read().rstrip('\n').split('\n')
LOC=lines[0][1:].split('|'); D={}
for x in lines[1:]:
  p=x.split('\t'); D.setdefault(p[0],[]).append(p[1])
M='ヶケヵノツッ'; MR={'ヶ':'がか','ケ':'がか','ヵ':'がか','ノ':'の','ツ':'つっ','ッ':'つっ'}
def cl(m): return 'が' if m in 'ヶケヵ' else 'の' if m=='ノ' else 'つ'
Kj='[一-鿿々㐀-䶿ぁ-ゖ]'
L=collections.defaultdict(collections.Counter);R=collections.defaultdict(collections.Counter);W=collections.defaultdict(collections.Counter)
mid=[]
for w,rs in D.items():
  m=re.fullmatch(f'({Kj}+)([{M}])({Kj}+)',w)
  if not m: 
    if re.fullmatch('[一-鿿々㐀-䶿]{1,6}',w): W[w][rs[0]]+=1
    continue
  a,c,b=m.groups()
  for r in rs:
    ps=[i for i in range(1,len(r)-1) if r[i] in MR[c]]
    mid.append((w,a,c,b,r,ps))
    if len(ps)==1: L[a,cl(c)][r[:ps[0]]]+=1; R[cl(c),b][r[ps[0]+1:]]+=1
# 2つ以上ある時は、分かっている側で決める
for w,a,c,b,r,ps in mid:
  if len(ps)>1:
    q=[i for i in ps if r[:i] in L[a,cl(c)] or r[i+1:] in R[cl(c),b]]
    if len(q)>=1: i=max(q,key=lambda i:L[a,cl(c)][r[:i]]+R[cl(c),b][r[i+1:]]); L[a,cl(c)][r[:i]]+=1; R[cl(c),b][r[i+1:]]+=1
Lall=collections.defaultdict(collections.Counter)
for (a,c),v in L.items(): Lall[a].update(v)
Rall=collections.defaultdict(collections.Counter)
for (c,b),v in R.items(): Rall[b].update(v)
def pick(cs,ex=None):
  for c in cs:
    d=dict(c)
    if ex in d: d[ex]-=1
    d={k:v for k,v in d.items() if v>0}
    if d: return max(d,key=d.get),sum(d.values())
  return None
def seg(b,c,left,ex=None):
  p=pick([L.get((b,c),{}),Lall.get(b,{})] if left else [R.get((c,b),{}),Rall.get(b,{})],ex)
  if p: return p[0]
  p=pick([W.get(b,{})]); 
  if p: return p[0]
  # 前後に分ける
  for i in range(len(b)-1,0,-1):
    x,y=b[:i],b[i:]
    X=pick([Lall.get(x,{}) if left else {},W.get(x,{}),Rall.get(x,{})]); Y=pick([Rall.get(y,{}),W.get(y,{})])
    if X and Y: return X[0]+Y[0]
  return None
def guess(w):
  s=re.split(f'([{M}])',w)
  if len(s)<3 or not s[0] or not s[-1]: return None
  out=''
  for i,x in enumerate(s):
    if i%2: 
      out+={'が':'が','の':'の','つ':'つ'}[cl(x)] if not(cl(x)=='が' and s[i-1] in '一二三四五六七八九十') else 'か'
    else:
      r=seg(x,cl(s[1] if i==0 else s[i-1]),i==0)
      if not r: return None
      out+=r
  return out
if __name__=='__main__':
  ok=n=0
  for w,a,c,b,r,ps in mid:
    if len(ps)!=1: continue
    i=ps[0]; g1=seg(a,cl(c),True,r[:i]); g2=seg(b,cl(c),False,r[i+1:])
    if not g1 or not g2: continue
    n+=1; ok+= (g1+r[i]+g2)==r
  print('隠して当てる',ok,n,round(ok/n,3),'全',len(mid))
  sm=json.load(open('geo.json'))[2]; got=[(z,guess(re.sub('^字','',z)),l) for z,l in sm]
  print(len([1 for g in got if g[1]]),'/',len(got)); print([(a,b) for a,b,c in got[::40]]); print([a for a,b,c in got if not b][::15])
