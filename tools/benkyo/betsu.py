# 同じ言葉の別の書き方（脂が乗る・油が乗る）を JMdict から集める
import json,sqlite3
from collections import defaultdict,Counter
c=sqlite3.connect('jam.db'); 
kj=defaultdict(list); rd=defaultdict(set)
bad=defaultdict(set)
for i,t in c.execute("select k.ID,i.text from Kanji k join KJI i on i.kid=k.ID"): bad[i].add(t)
idt={}
for i,s,t in c.execute("select ID,idseq,text from Kanji"): kj[s].append((t,bad.get(i,set())))
for s,t in c.execute("select idseq,text from Kana"): rd[s].add(''.join(chr(ord(x)-96) if 'ァ'<=x<='ヶ' else x for x in t))
W=defaultdict(set)
for s,l in kj.items():
    for t,_ in l: W[t].add(s)
if __name__=='__main__':
    print(Counter(x for b in bad.values() for x in b))
    B=json.load(open('bank2.json')); n=Counter(); out=[]; fl=Counter()
    for b in B:
        k,L,w,r,a,i=b[:6]
        if not i or k=='g': continue
        sp=[int(x) for x in (i.split(',') if ',' in i or k=='p' else i)]
        al=defaultdict(set)
        for s in W.get(w,()):
            if r not in rd[s]: continue
            for t,f in kj[s]:
                if len(t)!=len(w): continue
                d=[j for j in range(len(w)) if t[j]!=w[j]]
                if len(d)==1 and d[0] in sp and '\u3400'<=t[d[0]]<='\u9fff': al[d[0]].add((t[d[0]],','.join(sorted(f))))
        for p,x in al.items(): out.append((k,L,w,r,p,sorted(x),b[7])); n[k,L]+=1
    print(len(out),sorted(n.items()))
    json.dump(out,open('betsu0.json','w'),ensure_ascii=False)
    for o in out:
        if o[0]!='w' or o[1]<=5: print(o[0],o[1],o[2],o[2][o[4]]+'→'+' '.join(x+('('+f[:18]+')' if f else '') for x,f in o[5]))
