from dbl import *
import pickle
so.log_severity_level=3
W=json.load(open('one_w.json')); random.seed(int(sys.argv[1])); W=random.sample(W,int(sys.argv[2])); rng=np.random.default_rng(3); fonts=sys.argv[3].split(',')
def wien(a,s,nsr):
    f=a.astype(np.float32); bg=np.median(f); f=bg-f; h,w=f.shape; fy=np.fft.fftfreq(h)[:,None]; fx=np.fft.fftfreq(w)[None]
    H=np.exp(-2*np.pi**2*s*s*(fx*fx+fy*fy)); g=np.fft.ifft2(np.fft.fft2(f)*H/(H*H+nsr)).real; return np.clip(bg-g,0,255).astype(np.uint8)
def pad(a,l,r,t=0):
    bg=int(np.median(a)); return cv2.copyMakeBorder(a,t,t,l,r,cv2.BORDER_CONSTANT,value=bg)
def crop(a,T,m):  # 字の外の余白を m*T に
    c=a.shape[0]//2; k=int(T*(.5+m)); return a[c-k:c+k,c-k:c+k]
def runW(ims,w):
    x=np.stack([np.repeat(((cv2.resize(i,(w,48),interpolation=cv2.INTER_AREA if i.shape[0]>48 else cv2.INTER_LINEAR).astype(np.float32))/127.5-1)[None],3,0) for i in ims]); return S.run(None,{IN:x})[0]
DBK=set(open('db.txt').read()); ID={c:i for i,c in enumerate(D) if c in DBK}; idx=np.array(list(ID.values())); chs=list(ID)
V={'元':(lambda a,T:a,48),'元細':(lambda a,T:crop(a,T,.12),48),'元横':(lambda a,T:pad(crop(a,T,.12),T//2,T//2),86),
 'w':(lambda a,T:wien(a,T*.06,.03),48),'w細':(lambda a,T:crop(wien(a,T*.06,.03),T,.12),48),'w横':(lambda a,T:pad(crop(wien(a,T*.06,.03),T,.12),T//2,T//2),86),'w2字':(lambda a,T:np.hstack([crop(wien(a,T*.06,.03),T,.1)]*2),96),'w小':(lambda a,T:pad(crop(wien(a,T*.06,.03),T,.12),T//4,T//4,T//4),58)}
R=[]
for T,b in [(40,0),(40,.03),(40,.045),(40,.065),(24,.06),(56,.08)]:
  im=[(c,make(c,f,T,b,rng) if b else make(c,f,T,.001,rng)) for f in fonts for c in W]; res={}; r=[]
  for n,(v,w) in V.items():
    L=[];ok=0;ok2=0
    for i in range(0,len(im),40):
      P=runW([v(a,T) for _,a in im[i:i+40]],w)
      for p,(c,_) in zip(P,im[i:i+40]): 
        ok+=dec(p)[0].strip() in (c,c+c); q=np.log(p[:,idx].max(0)+1e-6); ok2+=chs[q.argmax()]==c; L.append(q)
    res[n]=np.array(L); r.append(f'{n} {ok*100//len(im)}/{ok2*100//len(im)}')
  y=[c for c,_ in im]; acc=lambda q:sum(chs[i]==c for i,c in zip(q.argmax(1),y))*100/len(y)
  for m in (['元','w'],['w','w細'],['w細','w横'],['w','w細','w横'],['元','元細','w','w細','w横'],['元','w','w小','w横','w2字']): r.append('+'.join(m)+f' {acc(sum(res[k] for k in m)):.0f}')
  print(T,b,r,flush=True); R.append((T,b,im,{k:res[k] for k in res},y))
pickle.dump((R,chs),open('d2.pkl','wb'))
