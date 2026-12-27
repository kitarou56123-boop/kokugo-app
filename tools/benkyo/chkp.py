import json; from ext_lv import lv
B=json.load(open('bank2.json')); D=dict(l.rstrip('\n').split('|') for l in open('imi_kop.txt')); P={b[2]:b for b in B if b[0]=='p' and b[1]<=5}
print(len(D),'無い',[w for w in D if w not in P])
for w,b in P.items():
    m=D.get(w,b[7]); x=[c for c in m if '㐀'<=c<='鿿' and lv(c)>b[1]]
    if x: print(b[1],w,m,x)
