import json,unicodedata
A=json.load(open('hd/ans.json'))['imgs']; Y={}
for f in('jm','jr'):
  for o in json.load(open(f'/home/claude/sensei/{f}.json')): Y.setdefault(o['k'],set()).update(o['a']+o['b'])
def H(s): return ''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in unicodedata.normalize('NFKC',s or ''))
for n in('old','new'):
  R=json.load(open(f'hd/res_{n}.json')); ok=rd=t=0; bad=[]
  for im in A:
    L=R[im['img']]['log']; k=R[im['img']]['W']/800
    for i,w in enumerate(im['w']):
      x=(60+190*(i%4))*k; y=(60+56*(i//4))*k; s=''; r=''
      for e in sorted(L,key=lambda e:e['x0']+e['a']):
        cx=e['x0']+(e['a']+e['z'])/2; cy=e['y0']+e['h']/2
        if x-10*k<=cx<=x+150*k and abs(cy-y)<25*k: s+=e['t']; r+=''.join((b or a) for a,b in e['rs'])
      t+=1; ok+=s==w; g=H(r) in {H(z) for z in Y.get(w,())}; rd+=g
      if not g: bad.append((w,s,r,'/'.join(map(str,Y.get(w,())))))
  print(n,'字',ok,'読み',rd,'/',t); 
print(*[' '.join(b) for b in bad],sep=' | ')
