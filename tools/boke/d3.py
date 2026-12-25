import pickle,gzip,struct,json,numpy as np,cv2,sys
R,chs=pickle.load(open('d2.pkl','rb')); ix={c:i for i,c in enumerate(chs)}
u=gzip.open('/home/claude/kokugo-app/bushu-1.bin').read(); L=struct.unpack('<I',u[:4])[0]; J=json.loads(u[4:4+L]); K=J['k']; n=len(K); v=np.frombuffer(u[4+L:],np.uint8); 
B=np.zeros((2*n,576),np.float32); v=v.reshape(2*n,288); B[:,0::2]=v>>4; B[:,1::2]=v&15
def nz(M): M=M-M.mean(1,keepdims=True); return M/(np.linalg.norm(M,axis=1,keepdims=True)+1e-6)
TB={s:nz(np.stack([cv2.GaussianBlur(b.reshape(24,24),(0,0),s).ravel() for b in B]) if s else B) for s in (0,.8,1.4)}
def wien(a,s,nsr):
    f=a.astype(np.float32); bg=np.median(f); f=bg-f; h,w=f.shape; fy=np.fft.fftfreq(h)[:,None]; fx=np.fft.fftfreq(w)[None]
    H=np.exp(-2*np.pi**2*s*s*(fx*fx+fy*fy)); g=np.fft.ifft2(np.fft.fft2(f)*H/(H*H+nsr)).real; return g
def desc(f):
    f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LINEAR); mx=np.sort(f.ravel())[int(f.size*.97)]; f=np.clip(f/mx,0,1); m=f>.35; ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]
    x0,x1,y0,y1=xs[0],xs[-1]+1,ys[0],ys[-1]+1; w,h=x1-x0,y1-y0
    if w<h*.6 or h<w*.6:
        q=max(w,h); cx,cy=(x0+x1)//2,(y0+y1)//2; x0,y0=max(0,cx-q//2),max(0,cy-q//2); x1,y1=x0+q,y0+q
    return cv2.resize(f[y0:y1,x0:x1],(24,24),interpolation=cv2.INTER_AREA)
def sims(d,T):
    best=None
    for dx,dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]:
        q=nz(np.roll(d,(dy,dx),(0,1)).ravel()[None])[0]; s=T@q; s=np.maximum(s[:n],s[n:]); best=s if best is None else np.maximum(best,s)
    return best
kc=np.array([ix.get(c,-1) for c in K])
for T,b,im,res,y in R:
    out=[]; S={}
    for nm,ds,tb in [('w/0',lambda a:desc(wien(a,T*.06,.03)),0),('w/.8',lambda a:desc(cv2.GaussianBlur(wien(a,T*.06,.03),(0,0),T*.025)),.8),('raw/1.4',lambda a:desc(np.median(a)-a.astype(np.float32)),1.4)]:
        s=np.stack([sims(ds(a),TB[tb]) for _,a in im]); S[nm]=s; out.append(f"形{nm} {np.mean([K[i]==c for i,c in zip(s.argmax(1),y)])*100:.0f}")
    has=np.mean([c in K for c in y]); eng={'元':res['元横'],'w横':res['w横'],'元+w':(res['元横']+res['w横'])/2,'3':(res['元']+res['w']+res['w横'])/3}
    for nm,s in S.items():
        A=np.full((len(y),len(chs)),np.nan); A[:,kc[kc>=0]]=s[:,kc>=0]; mx=s.max(1)[:,None]; A=np.where(np.isnan(A),mx-.12,A)-mx
        for en,e in eng.items():
            out.append(f"{en}+形{nm} "+'/'.join(f"{np.mean([chs[i]==c for i,c in zip((e+l*A).argmax(1),y)])*100:.0f}" for l in (0,15,30,60)))
    print(T,b,f'表にある{has*100:.0f}%',out,flush=True)
