# 作り手の画面写真と同じ表。大きさ・ずれを変えて多数
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import sys,json
L=[("譫妄","嗄声"),("嚥下","嗜眠"),("褥瘡","眩暈"),("咀嚼","疼痛"),("弛緩","寛解"),("痙攣","増悪"),("喀痰","播種"),("溢流","鬱血"),("穿刺","壊死"),("瘙痒","吻合")]
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
import os
def mk(n,fs,dx,dy,q,W=720,H=1496):
  k=fs/28; S=4; im=Image.new('RGB',(W*S,H*S),'white'); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,int(fs*S))
  for i,(a,b) in enumerate(L):
    y=60+i*97*k*0.99
    if y+80>H: break
    for x,t in((34+dx,a),(34+342*k+dx,b)): d.text((x*S,(y+dy)*S),t,font=f,fill=(32,33,36))
    d.line([(34*S,(y+68*k)*S),((W-34)*S,(y+68*k)*S)],fill=(218,220,235),width=S*2)
  im=im.resize((W,H),Image.BOX); im.save(n,quality=q) if n.endswith('jpg') else im.save(n)
i=0
for fs in (26,28,30,33):
  for dx in (0,.25,.5,.75):
    mk(f'p{i}.png' if i%2 else f'p{i}.jpg',fs,dx,dx*.7,85); i+=1
print(i)
