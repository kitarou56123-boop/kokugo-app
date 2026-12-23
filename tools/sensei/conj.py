# 国語辞典の全部の動詞・形容詞・名詞の形 → 読みの集まり（ぶつかりを見つけるため）
import sqlite3,json,re,jamdict_data,pickle
from collections import defaultdict
c=sqlite3.connect(jamdict_data.JAMDICT_DB_PATH); q=lambda s:c.execute(s).fetchall()
P=defaultdict(set); [P[k].add(t) for k,t in q("select s.idseq,p.text from Sense s join pos p on p.sid=s.ID")]
KNR=defaultdict(set); [KNR[k].add(t) for k,t in q("select kid,text from KNR")]
KA=defaultdict(list); [KA[s].append((i,t)) for i,s,t,n in q("select ID,idseq,text,nokanji from Kana") if not n]
hira=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
V={'ku':'かきくけこい','gu':'がぎぐげごい','su':'さしすせそ','tsu':'たちつてとっ','nu':'なにぬねのん','bu':'ばびぶべぼん','mu':'まみむめもん','ru':'らりるれろっ','u':'わいうえおっ'}
F=defaultdict(set); base=set()
for i,s,t in q("select ID,idseq,text from Kanji"):
  if not re.search('[一-龠々]',t): continue
  for k,r in KA[s]:
    if KNR[k] and t not in KNR[k]: continue
    r=hira(r); F[t].add(r); a,b=t[:-1],r[:-1]
    for p in P[s]:
      m=re.match(r"Godan verb with '(\w+)' ending",p)
      if 'Iku/Yuku' in p: row='かきくけこっ'
      elif m and t[-1] in 'うくぐすつぬぶむる': row=V.get(m[1],'')
      elif p.startswith('Ichidan') and t[-1]=='る': F[a].add(b); row='れよ'
      elif p.startswith('adjective (keiyoushi)') and t[-1]=='い': row='くかけさ'
      elif 'aux. verb suru' in p:
        for e in 'さしすせ': F[t+e].add(r+e)
        row=''
      else: row=''
      for e in row: F[a+e].add(b+e)
pickle.dump(dict(F),open('conj.pkl','wb')); print(len(F))
