import json,sys; from ext_lv import lv
L=int(sys.argv[1]); R=[l.rstrip('\n').split('|') for l in open(f'imi_ko{L}.txt') if l.strip()]; D=dict(R)
B=json.load(open('bank2.json')); W=[b[2] for b in B if b[0]=='w' and b[1]==L]
print(len(R),len(D),'無い',[w for w in W if w not in D],'余り',[w for w in D if w not in W])
for w,m in D.items():
    x=[c for c in m if '㐀'<=c<='鿿' and lv(c)>L]
    if x: print(w,m,x)
