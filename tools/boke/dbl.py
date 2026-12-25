import cv2,numpy as np,onnxruntime as ort,json,gzip,random,sys
from PIL import Image,ImageDraw,ImageFont
D=['']+gzip.open('/home/claude/kokugo-app/v5dict-1.bin').read().decode().split('\n')+[' ']
so=ort.SessionOptions(); so.intra_op_num_threads=2
S=ort.InferenceSession('/home/claude/ocrtest/v5rec.onnx',so); IN=S.get_inputs()[0].name
F={n:'/home/claude/fonts/'+p for n,p in dict(shi='ShipporiMincho-Regular.ttf',biz='BIZUDPGothic-Regular.ttf',zen='ZenOldMincho-Regular.ttf',mru='MPLUSRounded1c-Medium.ttf',kle='KleeOne-Regular.ttf',yuj='YujiSyuku-Regular.ttf').items()}
def make(c,font,T,b,rng,U=4):
    f=ImageFont.truetype(F[font],T*U); W=int(T*1.6)*U; im=Image.new('L',(W,W),0); ImageDraw.Draw(im).text((W/2+rng.uniform(-2,2),W/2+rng.uniform(-2,2)),c,font=f,fill=255,anchor='mm')
    a=cv2.GaussianBlur(np.asarray(im,np.float32),(0,0),b*T*U); a=cv2.resize(a,(W//U,W//U),interpolation=cv2.INTER_AREA)/255
    a=232-182*a+rng.normal(0,5,a.shape); a=np.clip(a,0,255).astype(np.uint8)
    return cv2.imdecode(cv2.imencode('.jpg',a,[1,90])[1],0)
def run(ims):
    x=np.stack([np.repeat(((cv2.resize(i,(48,48),interpolation=cv2.INTER_AREA if i.shape[0]>48 else cv2.INTER_LINEAR).astype(np.float32))/127.5-1)[None],3,0) for i in ims])
    return S.run(None,{IN:x})[0]
def dec(P):   # P: T×C → 文字, 1字ならその確率分布
    k=P.argmax(1); s='';prev=-1;at=[]
    for t,b in enumerate(k):
        if b!=prev and b!=0: s+=D[b]; at.append(t)
        prev=b
    return s,at
