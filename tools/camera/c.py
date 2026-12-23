import re
s=open('b.py').read().split("if __name__")[0].replace("('mobile','/home/claude/ocrtest/v5rec.onnx'),('server','srv.onnx')","('mobile','/home/claude/ocrtest/v5rec.onnx'),")
exec(s)
def one(t,f,h,seed,dx=0,dy=0,q=88,nz=5,blur=.55):
  r=np.random.default_rng(seed); k=4; ft=ImageFont.truetype(f,h*k); w=int(ft.getlength(t))+h*k; im=Image.new('L',(w+8,int(h*k*1.5)),235); ImageDraw.Draw(im).text((h*k//2+dx,int(h*k*.12)+dy),t,font=ft,fill=40)
  a=np.array(im)[:, :(w//k)*k]; a=a[:(a.shape[0]//k)*k]; a=cv2.GaussianBlur(a,(0,0),k*blur); a=cv2.resize(a,(a.shape[1]//k,a.shape[0]//k),interpolation=cv2.INTER_AREA)
  a=np.clip(a+r.normal(0,nz,a.shape),0,255).astype('uint8'); return cv2.imdecode(cv2.imencode('.jpg',a,[1,q])[1],1)
def sharp(im,a=1.0,sg=1.0): b=cv2.GaussianBlur(im,(0,0),sg); return cv2.addWeighted(im,1+a,b,-a,0)
def up(im,z=3): return cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_LANCZOS4)
def fuse(t,f,h,i,n=8,z=3):
  R=np.random.default_rng(1000+i); acc=None
  for j in range(n):
    dx,dy=int(R.integers(0,8)),int(R.integers(0,6)); u=up(one(t,f,h,i*50+j,dx,dy),z).astype('float32')
    if acc is None: ref=u; acc=u.copy(); continue
    (sx,sy),_=cv2.phaseCorrelate(cv2.cvtColor(ref,6),cv2.cvtColor(u,6)); u=cv2.warpAffine(u,np.float32([[1,0,-sx],[0,1,-sy]]),(ref.shape[1],ref.shape[0]),borderMode=cv2.BORDER_REPLICATE); acc+=u
  return (acc/n).clip(0,255).astype('uint8')
V={'そのまま':lambda t,f,h,i:one(t,f,h,i),'くっきり':lambda t,f,h,i:sharp(up(one(t,f,h,i)),1,3),'8枚重ね':fuse,'8枚重ね+くっきり':lambda t,f,h,i:sharp(fuse(t,f,h,i),1.2,3)}
for h in (7,9,11,13,15,18,22,28):
  o=[]
  for k,g in V.items():
    if h>13 and k!='そのまま': continue
    e=n=ok=0
    for i,t in enumerate(L):
      x=N(rec('mobile',g(t,S[i%len(S)],h,i))); e+=ed(x,N(t)); n+=len(N(t)); ok+=x==N(t)
    o.append(f'{k} 行{ok} 字{100*(1-e/n):.1f}%')
  print(h,' | '.join(o),flush=True)
