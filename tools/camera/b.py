import cv2,numpy as np,onnxruntime as ort,gzip,random,sys,time,re,unicodedata
from PIL import Image,ImageDraw,ImageFont
import subprocess
fs=subprocess.run("fc-list :lang=ja file | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.split('\n')
S=[f for f in fs if 'Serif' in f and 'CJK' in f][:1]+[f for f in fs if 'Sans' in f and 'CJK' in f][:1]+[f for f in fs if 'ipa' in f.lower()][:1]; print(S)
d=gzip.open('/home/claude/kokugo-app/v5dict-1.bin','rt').read(); D=d.split('\n') if '\n' in d else list(d); print(len(D),repr(D[:5]))
so=ort.SessionOptions(); so.intra_op_num_threads=2
M={n:ort.InferenceSession(p,so) for n,p in(('mobile','/home/claude/ocrtest/v5rec.onnx'),('server','srv.onnx'))}
L=[]
for f in range(1,10):
  for l in open(f'/home/claude/kokugo-app/tools/furi/cases{f}.txt'):
    p=l.rstrip('\n').split('|')
    t=re.sub(r'[\[\]{}]','',p[1] if len(p)>1 else '').strip()
    if 5<=len(t)<=20 and not re.search(r'[/／↵\\]',t): L.append(t)
random.seed(5); L=random.sample(L,160); print(L[:4])
def rnd(t,f,h,seed):
  r=np.random.default_rng(seed); k=4; ft=ImageFont.truetype(f,h*k); w=int(ft.getlength(t))+h*k; im=Image.new('L',(w,int(h*k*1.5)),235); ImageDraw.Draw(im).text((h*k//2,int(h*k*.12)),t,font=ft,fill=40)
  a=np.array(im); a=cv2.GaussianBlur(a,(0,0),k*0.55); a=cv2.resize(a,(w//k,a.shape[0]//k),interpolation=cv2.INTER_AREA)   # レンズのぼけ 0.55ドット
  a=np.clip(a+r.normal(0,5,a.shape),0,255).astype('uint8'); return cv2.imdecode(cv2.imencode('.jpg',a,[1,88])[1],1)
N=lambda s:re.sub(r'\s','',unicodedata.normalize('NFKC',s))
def rec(m,im):
  h,w=im.shape[:2]; W=max(48,round(48*w/h)); x=cv2.resize(im,(W,48),interpolation=cv2.INTER_CUBIC).astype('float32')/127.5-1
  o=M[m].run(None,{M[m].get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0]; i=o.argmax(1); return ''.join(D[c-1] if c-1<len(D) else ' ' for k,c in enumerate(i) if c and (k==0 or i[k-1]!=c))
def ed(a,b):
  p=list(range(len(b)+1))
  for i,x in enumerate(a):
    q=[i+1]
    for j,y in enumerate(b): q.append(min(p[j+1]+1,q[j]+1,p[j]+(x!=y)))
    p=q
  return p[-1]
if __name__=='__main__':
  for h in (9,11,13,15,18,22,28):
    out=[]
    for m in M:
      ok=e=n=0;t0=time.time()
      for i,t in enumerate(L):
        g=N(rec(m,rnd(t,S[i%len(S)],h,i))); ok+=g==N(t); e+=ed(g,N(t)); n+=len(N(t))
      out.append(f'{m}: 行 {ok}/{len(L)} 字 {100*(1-e/n):.1f}% {1000*(time.time()-t0)/len(L):.0f}ms')
    print('字の高さ',h,' | '.join(out),flush=True)
