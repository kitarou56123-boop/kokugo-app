import json,sqlite3
d=sqlite3.connect('jam.db'); en={}
for k,v in d.execute("select c.literal,m.value from character c join rm_group g on g.cid=c.ID join meaning m on m.gid=g.ID where m.m_lang='' or m.m_lang='en' or m.m_lang is null"): en.setdefault(k,[]).append(v)
r=json.load(open('db.json')); o=[]
for x in r:
    if x[4]: continue
    try: b=x[0].encode('euc_jp')
    except: continue
    if len(b)!=2: continue
    kun=[]; 
    for q in x[3]:
        q=q.replace('.','').replace('-','')
        if q not in kun: kun.append(q)
    e=''
    for v in en.get(x[0],[]):
        if len(e)+len(v)>38 and e: break
        e+=(',' if e else '')+v
    o.append((b,x[0]+(x[7] and '='+x[7])+' '+'・'.join(kun[:3])+'/'+e[:50]))
o.sort(); open('list.txt','w').write('\n'.join(a[1] for a in o)); print(len(o))
json.dump(en,open('en.json','w'),ensure_ascii=False)
