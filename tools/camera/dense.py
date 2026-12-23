import cv2,numpy as np,random
exec(open('c.py').read().split("def sharp")[0].replace("s=open('b.py')","s=open('b.py')",1)) if 0 else None
from PIL import Image,ImageDraw,ImageFont
import re,json
L=[]
for f in range(1,10):
  for l in open(f'/home/claude/kokugo-app/tools/furi/cases{f}.txt'):
    p=l.rstrip('\n').split('|'); t=re.sub(r'[\[\]{}]','',p[1] if len(p)>1 else '').strip()
    if 6<=len(t)<=16 and not re.search(r'[/／↵\\ 　]',t): L.append(t)
random.seed(9); L=random.sample(sorted(set(L)),105)
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
W,H=3120,4160; im=Image.new('L',(W,H),232); d=ImageDraw.Draw(im); v0=(W-H*9/16)/2
pos=[]
for i,t in enumerate(L):   # 写真で28ドット＝動画のコマで約13ドット
  x=v0+140+(i%3)*690; y=900+int((i//3)*int(__import__("sys").argv[1])*1.75); d.text((x,y),t,font=ImageFont.truetype(F,int(__import__("sys").argv[1])),fill=45)
a=np.array(im); rng=np.random.default_rng(1)
def fin(a,b,n,s,q=90):
  if s: a=cv2.resize(a,s,interpolation=cv2.INTER_AREA)
  a=cv2.GaussianBlur(a,(0,0),b); return cv2.cvtColor(np.clip(a+rng.normal(0,n,a.shape),0,255).astype('uint8'),8)
cv2.imwrite('good.jpg',fin(a,.9,5,None),[1,92])
k=np.zeros((25,25),'f4'); k[12,:]=1/25
cv2.imwrite('blur.jpg',fin(cv2.filter2D(a,-1,k),2,5,None),[1,92])
cv2.imwrite('other.jpg',fin(np.roll(cv2.rotate(a,1),(900,1300),(0,1)) ,.9,5,None),[1,92])
c=a[:,int(v0):int(W-v0)]; cv2.imwrite('frame.png',fin(c,.6,5,(1080,1920)))
json.dump(L,open('L.json','w'))
