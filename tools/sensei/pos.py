import sqlite3,json,jamdict_data
from collections import defaultdict
c=sqlite3.connect(jamdict_data.JAMDICT_DB_PATH); q=lambda s:c.execute(s).fetchall()
P=defaultdict(set); [P[k].add(t) for k,t in q("select s.idseq,p.text from Sense s join pos p on p.sid=s.ID")]
M=defaultdict(set); [M[k].add(t) for k,t in q("select s.idseq,p.text from Sense s join misc p on p.sid=s.ID")]
W=defaultdict(set); X=defaultdict(set)
for s,t in q("select idseq,text from Kanji"): W[t]|=P[s]; X[t]|=M[s]
N=defaultdict(set); [N[a].add(b) for a,b in q("select k.text,r.text from NEKanji k join NEKana r on k.idseq=r.idseq")]
B=json.load(open('jb0.json'))+json.load(open('jrb0.json')); print({t:sum(t in W[b[0]] for b in B) for t in {y for b in B for y in W[b[0]]}}); print({t:sum(t in X[b[0]] for b in B) for t in {y for b in B for y in X[b[0]]}})
json.dump({b[0]:[sorted(W[b[0]]),sorted(X[b[0]]),sorted(N.get(b[0],[]))[:40]] for b in B},open('pos.json','w'),ensure_ascii=False)
