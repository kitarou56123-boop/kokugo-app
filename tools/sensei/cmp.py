# 人の付けたふりがなと比べる。言葉（ふりがなの付いた漢字のつながり）ごと
import json,re,sys
def hira(s): return ''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
def nm(s): return re.sub(r'[^ぁ-んa-z0-9]','',hira(s).lower().replace('ー','')).replace('ぢ','じ').replace('づ','ず')
def kj(s): return re.search('[一-龠々〆ヶヵ㐀-䶿豈-﫿0-9０-９]',s)
def judge(o,tk):
  """文を、token と ふりがな の両方の切れ目がそろう所で区切って比べる。戻り：[(字,正解,答え,前,後)]"""
  t=o['t']; g=[]; p=0
  for s,k,r in o['w']:
    if s>p: g+=[(i,i+1,t[i]) for i in range(p,s)]
    g.append((s,s+len(k),r)); p=s+len(k)
  g+=[(i,i+1,t[i]) for i in range(p,len(t))]
  a=[]; q=0
  for sf,rd in tk: a.append((q,q+len(sf),rd if kj(sf) else sf)); q+=len(sf)
  if q!=len(t): return None
  i=j=0; out=[]
  while i<len(g) and j<len(a):
    x0=g[i][0]; ge=g[i][1]; ae=a[j][1]; G=g[i][2]; A=a[j][2]; i+=1; j+=1
    while ge!=ae:
      if ge<ae: ge=g[i][1]; G+=g[i][2]; i+=1
      else: ae=a[j][1]; A+=a[j][2]; j+=1
    if kj(t[x0:ge]): out.append((t[x0:ge],hira(G),hira(A),t[max(0,x0-8):x0],t[ge:ge+8],nm(G)==nm(A)))
  return out
def load(gf,rf,half=None):
  G=json.load(open(gf)); R=json.load(open(rf)); return [(o,judge(o,r)) for n,(o,r) in enumerate(zip(G,R)) if half is None or n%2==half]
if __name__=='__main__':
  for h,nmx in((0,'直す用'),(1,'本番の試験')):
    D=load(sys.argv[1],sys.argv[2],h); b=sum(r is None for _,r in D); W=[w for _,r in D if r for w in r]; S=sum(all(w[5] for w in r) for _,r in D if r is not None)
    print(nmx,f'言葉 {sum(w[5] for w in W)}/{len(W)} {100*sum(w[5] for w in W)/len(W):.2f}%  文 {S}/{len(D)}  ずれ {b}')
