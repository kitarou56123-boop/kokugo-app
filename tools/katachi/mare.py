import json,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import sys
sys.path.insert(0,'.')
random.seed(7)
L=[]
for ku in range(48,84):
    for ten in range(1,95):
        try: L.append(bytes([ku+0xa0,ten+0xa0]).decode('euc_jp'))
        except: pass
S=random.sample(L,200); A={}
for k in range(5):
    f='NotoSerifCJK-Regular.ttc' if k in(1,3) else 'NotoSansCJK-Medium.ttc'
    F=ImageFont.truetype('/usr/share/fonts/opentype/noto/'+f,46,index=0)
    im=Image.new('RGB',(900,1080),'white'); d=ImageDraw.Draw(im); a=[]
    for i,c in enumerate(S[k*40:k*40+40]):
        x,y=70+(i%5)*165,40+(i//5)*128; d.text((x,y),c,font=F,fill='#333'); a.append([c,x+23,y+34])
    if k>=2: im=im.filter(ImageFilter.GaussianBlur(0.9))
    im.save(f'mare{k}.png'); A[f'mare{k}.png']=a
json.dump(A,open('mare.json','w'),ensure_ascii=False)
