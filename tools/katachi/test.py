# 1字だけの字の試験（ver.7.8）。python3 test.py 作業フォルダ  … 絵と答えを作る（A＝JISの込んだ字、B＝珍しい字、C＝作り物の字）
import sys,os,json,random,numpy as np,cv2
sys.path.insert(0,os.path.dirname(__file__)); import mk
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
O=sys.argv[1]; os.makedirs(O,exist_ok=True); random.seed(7); N=mk.N
F={'med':(N+'NotoSansCJK-Medium.ttc',40,.6),'bold':(N+'NotoSansCJK-Bold.ttc',30,.6),'mincho':(N+'NotoSerifCJK-SemiBold.ttc',44,.7),'ipa':('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',40,.6)}
g=ImageFont.truetype(N+'NotoSansCJK-Medium.ttc',48); ipa=set(TTFont(F['ipa'][0]).getBestCmap())
def jis(c):
  try: return len(c.encode('euc_jp'))==2
  except Exception: return False
C=[c for c in mk.ALL if mk.cross(mk.draw(c,g))>=6.8]; A=[c for c in C if jis(c)]; B=[c for c in C if not jis(c)]
gt={}
def page(n,fk,cells):
  p,s,bl=F[fk]; f=ImageFont.truetype(p,s*3); P=int(s*2.7); im=Image.new('L',(P*6+40,P*7+40),255); d=ImageDraw.Draw(im); o=[]
  for i,c in enumerate(cells):
    x=30+i%6*P; y=30+i//6*P
    def one(ch): t=Image.new('L',(s*4,s*5),255); ImageDraw.Draw(t).text((s*.3,s*.3),ch,font=f,fill=25); return t
    if len(c)==1: t=one(c)
    else:   # 作り物：左半分と右半分（または上下）を別の字から
      a,b=np.asarray(one(c[0])),np.asarray(one(c[1])); m=int(s*1.8) if i%2 else int(s*2.45); q=a.copy()
      if i%2: q[:,m:]=b[:,m:]
      else: q[m:]=b[m:]
      t=Image.fromarray(q)
    t=t.resize((int(s*4/3),int(s*5/3)),Image.LANCZOS); im.paste(t,(x,y)); o.append([x+s*.6,y+s*.7,c])
  im=im.filter(ImageFilter.GaussianBlur(bl)); im=im.resize((im.width*2,im.height*2),Image.BICUBIC); im.convert('RGB').save(f'{O}/{n}.jpg',quality=80); gt[n]=[[a*2,b*2,c] for a,b,c in o]
for fk in F:
  a=[c for c in A if fk!='ipa' or ord(c) in ipa]; b=[c for c in B if fk!='ipa' or ord(c) in ipa]
  for k in range(3): page(f'A_{fk}_{k}',fk,random.sample(a,42))
  if len(b)>=42:
    for k in range(2): page(f'B_{fk}_{k}',fk,random.sample(b,42))
  page(f'C_{fk}_0',fk,[x+y for x,y in zip(random.sample(a,42),random.sample(a,42))])
# D＝写真らしい絵（傾き・影・ざらつき）。WQY は形のデータと別の書体
F['wqy']=('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',40,.6)
w6=set(TTFont(F['wqy'][0],fontNumber=0).getBestCmap()); rs=np.random.RandomState(3)
for fk in ('med','mincho','ipa','wqy'):
  iw=ipa&w6; a=[c for c in A if ord(c) in iw]; n=f'D_{fk}_0'; page(n,fk,random.sample(a,42)); im=cv2.imread(f'{O}/{n}.jpg').astype(np.float32); h,w=im.shape[:2]
  M=cv2.getRotationMatrix2D((w/2,h/2),2.0,1); im=cv2.warpAffine(im,M,(w,h),borderValue=(255,255,255)); im*=np.linspace(.62,.95,w)[None,:,None]; im+=rs.normal(0,7,im.shape); im=cv2.GaussianBlur(im,(0,0),1.6)
  cv2.imwrite(f'{O}/{n}.jpg',np.clip(im,0,255),[1,75]); gt[n]=[[*(M@[x,y,1]).tolist(),c] for x,y,c in gt[n]]
# E＝画数の少ないJISの字、G＝その左右をつなぎかえた作り物（ver.7.9）
E=[c for c in mk.ALL if jis(c) and 3.2<=mk.cross(mk.draw(c,g))<6.3]
ids={l.split('\t')[1]:l.split('\t')[2][:3] for l in open(sys.argv[2],encoding='utf8') if l.count('\t')>1}; LR=[c for c in E if ids.get(c,' ')[0]=='⿰' and ids[c][1] not in '⿰⿱']; known={ids[c][1:3] for c in ids if ids[c][0]=='⿰'}
iw=ipa&w6; LR=[c for c in LR if ord(c) in iw]
F['serif']=(N+'NotoSerifCJK-Regular.ttc',30,.5)
for fk in ('med','mincho','serif','ipa','wqy'):
  a=[c for c in E if ord(c) in iw]
  for k in range(4): page(f'E_{fk}_{k}',fk,random.sample(a,42))
  z=[]
  while len(z)<21:
    x,y=random.sample(LR,2)
    if ids[x][1]+ids[y][2] not in known and ids[x][1]!=ids[y][1] and ids[x][2]!=ids[y][2]: z+=[x+y]
  page(f'G_{fk}_0',fk,[q for y in z for q in (random.choice(a),y)])   # 奇数番目＝左右のつなぎかえ
json.dump(gt,open(O+'/gt.json','w'),ensure_ascii=False); print(len(A),len(B),len(gt))
