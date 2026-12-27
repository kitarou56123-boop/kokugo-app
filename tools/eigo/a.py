import gzip,re,sqlite3,json,collections
R='/home/claude/kokugo-app/'
med=[l.split('|') for l in gzip.decompress(open(R+'med-1.bin','rb').read()).decode().split('\n') if l.count('|')>=3]
ja=set(k for x in med for k in x[0].split(','))
c=sqlite3.connect('/home/claude/benkyo/jam.db')
K=collections.defaultdict(list); 
for i,s,t in c.execute('select ID,idseq,text from Kanji'): K[s].append((i,t))
N=collections.defaultdict(list)
for i,s,t in c.execute('select ID,idseq,text from Kana'): N[s].append((i,t))
pri=set(r[0] for r in c.execute('select kid from KJP'))
prn=set(r[0] for r in c.execute('select kid from KNP'))
S=collections.defaultdict(list); sg=collections.defaultdict(list)
for sid,lang,g,t in c.execute('select sid,lang,gend,text from SenseGloss'): 
    if lang=='eng': sg[sid].append(t)
fl=collections.defaultdict(set)
for sid,t in c.execute('select sid,text from field'): fl[sid].add(t)
ms=collections.defaultdict(set)
for sid,t in c.execute('select sid,text from misc'): ms[sid].add(t)
for sid,s in c.execute('select ID,idseq from Sense'): S[s].append(sid)
json.dump({s:dict(k=[t for _,t in K[s]],n=[t for _,t in N[s]],p=int(any(i in pri for i,_ in K[s]) or any(i in prn for i,_ in N[s])),s=[[sorted(fl[x]),sorted(ms[x]),sg[x]] for x in S[s]]) for s in N},open('jm.json','w'),ensure_ascii=False)
J=json.load(open('jm.json')); idx=collections.defaultdict(list)
for s,e in J.items():
    for k in e['k']+e['n']: idx[k].append(s)
W={}
for f in('iryo','iryo2','iryo3','iryo4','iryo5'):
    for l in open(R+f'tools/furi/{f}.txt'):
        a=re.split(r'[\t= ]+',l.strip())
        if len(a)>1 and a[0] and a[0][0]!='#': W[a[0]]=a[1]
no=[w for w in W if w not in ja]; injm=[w for w in no if w in idx]; rest=[w for w in no if w not in idx]
print(len(W),len(no),'JMdictにある',len(injm),'無い',len(rest))
M={'medicine','anatomy','physiology','pharmacy','biochemistry','genetics','psychology, psychiatry'}
mm=[s for s,e in J.items() if any(set(x[0])&M for x in e['s'])]; print('JMの医学',len(mm),'うち今ない',sum(not any(k in ja for k in(J[s]['k'] or J[s]['n'])) for s in mm))
co=[s for s,e in J.items() if e['p']]; mis=[s for s in co if not any(k in ja for k in(J[s]['k'] or J[s]['n']))]; print('よく使う',len(co),'今ない',len(mis))
json.dump(dict(W=W,injm=injm,rest=rest),open('w.json','w'),ensure_ascii=False)
print(' '.join(rest))
