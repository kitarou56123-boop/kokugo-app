import csv,gzip,re,json,collections
D={}
for x in gzip.open('/home/claude/kokugo-app/chimei-7.bin','rt').read().split('\n')[1:]:
  p=x.split('\t')
  if len(p)>3: D.setdefault(p[0],set()).add(p[1])
kh=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
import unicodedata
T={};S=collections.Counter();SL={}
for r in csv.reader(open('src/geo.csv')):
  if r[0]=='都道府県コード': continue
  n=re.sub('[一二三四五六七八九十〇百]+丁目$','',r[8]); k=kh(unicodedata.normalize('NFKC',r[9])); k=re.sub(r'\s*\d+$','',k).replace(' ','')
  if re.search('[ァ-ヺ]',n) and re.search('[一-鿿]',n): T.setdefault(n,set()).add((k,r[1]+r[5]))
  z=r[11]
  if z and re.search('[ァ-ヺ]',z) and re.search('[一-鿿]',z): S[z]+=1; SL[z]=r[1]+r[5]
V=lambda w:{w,w.replace('ヶ','ケ'),w.replace('ケ','ヶ'),w.replace('ッ','ツ'),w.replace('ツ','ッ')}
miss=[(n,v) for n,v in T.items() if not any(x in D for x in V(n))]
print('大字',len(T),'辞書に無い',len(miss)); print(miss[:60])
dif=[(n,v,D.get(n)) for n,v in T.items() if any(x in D for x in V(n)) and not {a for a,_ in v if a}&set().union(*[D.get(x,set()) for x in V(n)]) and any(a for a,_ in v)]
print('読みが違う',len(dif),dif[:60])
sm=[z for z in S if not any(x in D for x in V(z)) and not any(x in D for x in V(re.sub('^字','',z)))]
print('小字',len(S),'無い',len(sm)); import random; random.seed(3); print(random.sample(sm,120))
json.dump([miss,dif,[(z,SL[z]) for z in sm]],open('geo.json','w'),ensure_ascii=False,default=list)
