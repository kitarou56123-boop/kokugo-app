from PIL import Image,ImageDraw,ImageFont
import json
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'; B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
P=["「びらん」を漢字の医学用語（*糜爛*または","別の語、ここでは見た目が変わりやすく読","みがいのある*瘢痕*（はんこん））に入れ替え","た4列（各5行）・計20語です。文字の大きさ","はそのままにしてあります。"]
T=["喀血 黄疸 倦怠 悪寒","発疹 腫脹 掻破 痂皮","水疱 膿疱 瘢痕 潰瘍","亀裂 鱗屑 紫斑 紅斑","丘疹 結節 膨疹 萎縮"]
E=["必要であれば、次のような形でも用意でき","ます。"]
def mk(n,k,dx,dy,q):
  W,H,S=720,1100,4; im=Image.new('RGB',(W*S,H*S),'white'); d=ImageDraw.Draw(im); K=496/720
  def X(x): return ((x-112)/K+dx)*S
  def Y(y): return ((y-270)/K+dy)*S
  f=ImageFont.truetype(F,int(22.6/K*S*k),index=0); b=ImageFont.truetype(B,int(22.6/K*S*k),index=0); s=ImageFont.truetype(F,int(18.8/K*S*k),index=0); c=(32,33,36)
  def ln(t,y):
    x=X(135)
    for i,p in enumerate(t.split('*')): g=b if i%2 else f; d.text((x,Y(y)),p,font=g,fill=c,anchor='lm'); x+=g.getlength(p)
  for i,t in enumerate(P): ln(t,320+34*i)
  for i,t in enumerate(T):
    for j,w in enumerate(t.split()): d.text((X(135+94.7*j),Y(513+41*i)),w,font=s,fill=c,anchor='lm')
  for i,t in enumerate(E): ln(t,740+34*i)
  im=im.resize((W,H),Image.BOX); im.save(n,quality=q) if n.endswith('jpg') else im.save(n)
i=0; I=[]
for k in (1,.97,1.03):
  for a in range(8):
    n=f'p{i:02}.'+('png' if i%2 else 'jpg'); mk(n,k,a*.125,(a*3%8)*.125,88); I.append({'img':n}); i+=1
json.dump({'imgs':I},open('ans.json','w'))
