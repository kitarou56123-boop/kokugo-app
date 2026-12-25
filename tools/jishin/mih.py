from dbl import *
U=2; W,H=1100,820; im=np.zeros((H*U,W*U),np.float32)
def put(t,x,y,T,b,font):
    global im
    p=Image.new('L',(W*U,H*U),0); ImageDraw.Draw(p).text((x*U,y*U),t,font=ImageFont.truetype(F[font],T*U),fill=255); im=np.maximum(im,cv2.GaussianBlur(np.asarray(p,np.float32),(0,0),max(.01,b*T*U)))
put('本日のおすすめ',70,60,64,.02,'shi')
for i,(n,x,b) in enumerate([('鮎','塩焼き',.02),('鮨','盛り合わせ',.085),('鰻','白焼き',.05),('鰤','照り焼き',.085),('蛸','酢の物',.03)]):
    put(n,90,200+i*115,72,b,'shi'); put(x,330,205+i*115,58,.02 if b<.08 else .055,'shi')
a=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)/255; a=238-190*a; a*=np.linspace(.9,1,W)[None]; a+=np.random.default_rng(1).normal(0,4,a.shape); a=np.clip(a,0,255); cv2.imwrite('mih.jpg',np.dstack([a*.87,a*.95,a]).astype(np.uint8),[1,92])
