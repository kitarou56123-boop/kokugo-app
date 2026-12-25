# 言葉ごとに、自信と正しいかを並べる
import json,sys,difflib,unicodedata,re
D,N=sys.argv[1:3]; A=json.load(open(D+'/ans.json')); R=json.load(open(f'{D}/res_{N}.json')); n=lambda s:unicodedata.normalize('NFKC',s); W=[]
H=re.compile('[㐀-鿿々]')
for im in [i for i in A['imgs'] if not i['vert']]:
    k=R[im['img']]['W']/im['W']
    for bl in im['blocks']:
        x0,y0,x1,y1=[v*k for v in bl['box']]; es=[e for e in R[im['img']]['log'] if y0<=e['y0']+e['h']/2<=y1]
        es.sort(key=lambda e:(round(e['y0']/(40*k)),e['x0']+e['a'])); g=n(''.join(A['cases'][bl['idx']]['lines']))
        t=''; ch=[]
        for e in [e for e in es if 'cf' in e]:
            i=0; c=list(e['t']); ps=e.get('ps') or [e['cf']]*len(c)
            for sf,rd in e['rs']:
                L=len(sf); p=ps[i:i+L]; ch.append((len(t),L,sf,rd,p)); t+=sf; i+=L
        ok=[0]*len(t); u=[n(c)[:1] for c in t]
        for m in difflib.SequenceMatcher(None,''.join(u),g,autojunk=False).get_matching_blocks():
            for j in range(m.size): ok[m.a+j]=1
        for a,L,sf,rd,p in ch:
            if H.search(sf) and rd and p: W.append((all(ok[a:a+L]),min(abs(x) for x in p),any(x<0 for x in p),sf,rd,g))
bad=[w for w in W if not w[0]]; print('言葉',len(W),'間違い',len(bad))

print('書き換えあり：正',sum(w[2] for w in W if w[0]),'誤',sum(w[2] for w in bad))

for a in (.3,.4,.5,.6,.7):
  for b in (.6,.7,.8,.9):
    f=lambda w:w[1]<(a if len(w[3])>1 and not w[2] else b)
    print('2字以上<',a,'1字<',b,' 間違いに印',sum(map(f,bad)),'/',len(bad),' 正しいのに印',sum(f(w) for w in W if w[0]),'/',len(W)-len(bad))
print([(w[3],round(w[1],2)) for w in bad if not f(w)][:20])
