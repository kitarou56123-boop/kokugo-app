# ふりがなの試験問題を作る：cases*.txt の「種類|文（/で改行）|正しい読み（ひらがな）|V（縦書きも）」から画像と答えを作る
import json,random,math,sys,glob,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
OUT=sys.argv[1] if len(sys.argv)>1 else '_furi'
os.makedirs(OUT,exist_ok=True)
FONTS={'serif':('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc',0),'sans':('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',0),'mincho':('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',0)}
cases=[]
for fn in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cases*.txt'))):
    for ln in open(fn,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        p=ln.split('|'); 
        if len(p)<3: print('BAD',ln); continue
        cases.append({'cat':p[0].strip(),'lines':p[1].split('/'),'ans':p[2].strip(),'v':len(p)>3 and 'V' in p[3]})
print(len(cases),'cases')
STY=[('s0','serif',0),('s1','sans',1),('v0','serif',0),('s2','mincho',2)]
random.seed(7)
def degrade(im,lv):
    if lv==0: return im
    if lv==2:
        # 写真らしく：小さめの字、影、ざらつき、少し斜め、台形のゆがみ、JPEG を粗く
        a=np.asarray(im).astype(np.float32); h,w=a.shape
        yy,xx=np.mgrid[0:h,0:w]; sh=0.75+0.25*np.clip((xx/w*0.7+yy/h*0.6),0,1)
        a=a*sh+np.random.normal(0,10,a.shape)
        im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
        im=im.transform((w,h),Image.PERSPECTIVE,(1,0.02,-15, -0.006,1,8, 0.00001,0.000005),resample=Image.BICUBIC,fillcolor=200)
        return im.resize((w*2//3,h*2//3),Image.BILINEAR)
    a=np.asarray(im).astype(np.float32)
    h,w=a.shape; g=np.linspace(0,1,w)[None,:]*np.linspace(0.6,1,h)[:,None]
    a=a*(0.82+0.18*g)+np.random.normal(0,7,a.shape)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))
    return im.rotate(0.8,resample=Image.BICUBIC,fillcolor=int(np.median(a)))
ans=[]; img_i=0
for sid,font,lv in STY:
    pool=[c for c in cases if (sid!='v0' or c['v'])]
    fz=46 if lv<2 else 40; F=ImageFont.truetype(FONTS[font][0],fz,index=FONTS[font][1])
    i=0
    while i<len(pool):
        W,H=1500,2000; im=Image.new('L',(W,H),238); d=ImageDraw.Draw(im); blocks=[]
        if sid!='v0':
            y=60
            while i<len(pool):
                c=pool[i]; need=len(c['lines'])*fz*1.5+fz*2.6
                if y+need>H-40: break
                y0=y
                for L in c['lines']:
                    d.text((70,y),L,font=F,fill=25); y+=fz*1.5
                if lv==2: d.rectangle((50,y0-fz*0.3,W-60,y+fz*0.1),outline=40,width=2)
                blocks.append({'idx':cases.index(c),'box':[40,y0-10,W-20,y-fz*0.3]}); y+=fz*2.6; i+=1
        else:
            x=W-90
            while i<len(pool):
                c=pool[i]; need=len(c['lines'])*fz*1.5+fz*2.6
                if x-need<40: break
                x1=x+fz
                for L in c['lines']:
                    yy=60
                    for ch in L:
                        if ch in 'ー－―': 
                            d.text((x+fz*0.5,yy),'｜',font=F,fill=25,anchor='ma')
                        else: d.text((x+fz*0.5,yy),ch,font=F,fill=25,anchor='ma')
                        yy+=fz*1.08
                    x-=fz*1.5
                blocks.append({'idx':cases.index(c),'box':[x+fz*1.5-fz*0.3,40,x1+10,H-20]}); x-=fz*1.1; i+=1
        im=degrade(im,lv); name=f'{sid}_{img_i:03d}.jpg'; img_i+=1
        f=im.size[0]/W
        for bl in blocks: bl['box']=[v*f for v in bl['box']]
        im.save(os.path.join(OUT,name),quality=90 if lv<2 else 70); ans.append({'img':name,'W':im.size[0],'sty':sid,'vert':sid=='v0','blocks':blocks})
json.dump({'cases':cases,'imgs':ans},open(os.path.join(OUT,'ans.json'),'w'),ensure_ascii=False)
print(img_i,'images')
