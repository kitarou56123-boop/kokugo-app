import sqlite3,json,re,jamdict_data
from collections import defaultdict
c=sqlite3.connect(jamdict_data.JAMDICT_DB_PATH); q=lambda s:c.execute(s).fetchall()
KJP=defaultdict(set); [KJP[k].add(t) for k,t in q("select kid,text from KJP")]
KNP=defaultdict(set); [KNP[k].add(t) for k,t in q("select kid,text from KNP")]
KJI=defaultdict(set); [KJI[k].add(t) for k,t in q("select kid,text from KJI")]
KNR=defaultdict(set); [KNR[k].add(t) for k,t in q("select kid,text from KNR")]
KA=defaultdict(list); [KA[s].append((i,t,n)) for i,s,t,n in q("select ID,idseq,text,nokanji from Kana order by ID")]
hira=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
W=defaultdict(lambda:[[],[],0])   # よく使う読み, ほかの読み
for i,s,t in q("select ID,idseq,text from Kanji"):
  if not re.search('[一-龠々]',t) or KJI[i]: continue
  pr=bool(KJP[i]&{'ichi1','news1','spec1','gai1','news2','ichi2','spec2'})
  for k,r,n in KA[s]:
    if n or (KNR[k] and t not in KNR[k]): continue
    W[t][0 if KNP[k] else 1].append(hira(r)); W[t][2]|=pr
O=[{'k':k,'a':v[0],'b':v[1]} for k,v in W.items() if v[2] and 1<len(k)<=8 or (v[2] and len(k)==1)]
rest=[{'k':k,'a':v[0],'b':v[1]} for k,v in W.items() if not v[2] and 2<=len(k)<=6]
print(len(O),len(rest),O[:3])
json.dump([{'t':f'「{o["k"]}」と書いた。',**o} for o in O],open('jm.json','w'),ensure_ascii=False); json.dump([{'t':f'「{o["k"]}」と書いた。',**o} for o in rest],open('jr.json','w'),ensure_ascii=False)
