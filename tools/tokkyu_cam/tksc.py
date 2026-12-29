import json,sys
A={x['img']:x['q'] for x in json.load(open('/tmp/tk/ans.json'))['imgs']}
h=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s).replace('ぢ','じ').replace('づ','ず')
def sc(n):
  R=json.load(open(f'/tmp/tk/res_{n}.json')); ng=[]
  for im,v in R.items():
    q=A[im]; top=[l for l in v['log'] if 90<l['y0']<260 and l['h']>45] if 0 else v['log']
    k=[l for l in top if h(''.join(r[1] or r[0] for r in l['rs']))==h(q[1])]
    if not k: ng.append((im,*q,[(l['t'],h(''.join(r[1] or r[0] for r in l['rs']))) for l in sorted(top,key=lambda l:l['y0'])][:4]))
  return len(R),ng
for n in sys.argv[1:]:
  N,ng=sc(n); print(n,N-len(ng),'/',N)
for x in ng: print(*x[:4],x[4])
