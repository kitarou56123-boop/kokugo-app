# まとめて呼ぶ名前（筑豊・錦江湾・佐賀平野 など、住所や地図のデータに無い物）を chimei-7.bin に足して chimei-8.bin に。sosho.txt＝名前 読み 場所
import gzip,sys
L=gzip.open(sys.argv[1],'rt').read().rstrip('\n').split('\n'); loc=L[0][1:].split('|'); li={x:i for i,x in enumerate(loc)}
D={}; [D.setdefault(x.split('\t')[0],[]).append(x) for x in L[1:]]; n=m=0; miss=[]
for l in open('sosho.txt'):
  w,r,p=l.split(); i=li.get(p)
  if i is None: miss.append((w,p))
  e=D.get(w,[]); same=[x for x in e if x.split('\t')[1]==r]
  if same: continue
  n+=1; D[w]=e+[f"{w}\t{r}\tp\t{'' if i is None else i}"]
# 地図のデータの読みが違う物
D['西彼杵半島']=[x.replace('にしそのきはんとう','にしそのぎはんとう') for x in D['西彼杵半島']][:1]
open(sys.argv[2],'wb').write(gzip.compress(('\n'.join([L[0]]+[x for v in D.values() for x in v])+'\n').encode(),9,mtime=0)); print('足した',n,'場所なし',miss,len(L)-1,sum(map(len,D.values())))
