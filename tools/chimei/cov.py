import csv,gzip,re,collections,random
D={}
for x in gzip.open('/home/claude/kokugo-app/chimei-7.bin','rt').read().split('\n')[1:]:
  p=x.split('\t')
  if len(p)>2: D.setdefault(p[0],[]).append((p[1],p[2]))
V=lambda w:{w,w.replace('ヶ','ケ'),w.replace('ケ','ヶ'),re.sub('^(字|大字)','',w)}
KJ=re.compile('[一-鿿]')
T={};S={};pref=collections.Counter();pt=collections.Counter(); hd=None
for r in csv.reader(open('src/geo.csv')):
  if hd is None: hd=r; print(r); continue
  n=re.sub('[一二三四五六七八九十〇百]+丁目$','',r[8]); 
  if KJ.search(n): T.setdefault(n,[r[1]+r[5],r[9]])
  z=re.sub(r'^字','',r[11])
  if z and KJ.search(z): S.setdefault(z,[]).append((r[1],r[5],r[8]))
mt=[n for n in T if not any(x in D for x in V(n))]
print('大字・町',len(T),'そのままでは無い',len(mt),random.Random(1).sample(mt,min(50,len(mt))))
ms=[z for z in S if not any(x in D for x in V(z))]
gs=[z for z in S if any(x in D for x in V(z)) and all(k=='g' for x in V(z) if x in D for _,k in D[x])]
print('小字 種類',len(S),'無い',len(ms),'推定のみ',len(gs))
print(random.Random(2).sample(ms,60))
c=collections.Counter(S[z][0][0] for z in ms); a=collections.Counter(v[0][0] for v in S.values())
print([(k,c[k],a[k]) for k in sorted(a,key=lambda k:-c[k])][:47])
print('長崎',[ (z,S[z][0][1:]) for z in ms if S[z][0][0]=='長崎県'][:40])
import json,unicodedata
kh=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in unicodedata.normalize('NFKC',s))
json.dump([[n,[kh(T[n][1]).replace(' ','')]] for n in mt if T[n][1]],open('mt.json','w'),ensure_ascii=False)
