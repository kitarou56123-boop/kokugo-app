import sys,subprocess,re,ast,collections
v=sys.argv[1]; F=sys.argv[2:]; o=subprocess.run(['python3','gjrun.py',v]+F,capture_output=True,text=True).stdout
T=['新食感','辛子明太','辛子明太子','辛く','濃厚','風味','食感と','旨味','一層','引き立て','謹製']
cur=None; bad=collections.Counter(); n=0
for l in o.split('\n'):
    if l.startswith(v): cur=l.split()[1]; n+=1; L=[]
    elif l.startswith("  ("):
        t=ast.literal_eval(l.strip()); s=t[0]
        ok=any(s==x for x in('辛子明太','謹製')) or (s.startswith('辛子明太子の') and '食感と' in s) or (s.startswith('ピリ') and '辛く濃厚な風味' in s and ['辛く','からく'] in t[1]) or ('旨味を一層引き立て' in s) or (s.rstrip('。').endswith('さ新食感'))
        if not ok: print(cur,s,t[1],t[3]); bad[s]+=1
    elif 'GAP' in l and '[]' not in l: print(l)
print(v,n,'枚',sum(bad.values()),'個 おかしい')
