# 字の形のデータ katachi-N.bin を作る（ver.7.8）。画数の多い字を 16×16・16段階に縮めた物。ゴシックと明朝の2つ
# 使う書体：Noto Sans CJK JP Medium・Noto Serif CJK JP Medium（OFL）。使い方：python3 mk.py 出力ファイル
import sys,struct,gzip,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTCollection
N='/usr/share/fonts/opentype/noto/'; S=48
cm=TTCollection(N+'NotoSansCJK-Regular.ttc').fonts[0].getBestCmap()
ALL=[chr(c) for c in cm if 0x3400<=c<=0x9fff or 0x20000<=c<0x33000]
def draw(c,f):
  i=Image.new('L',(int(S*1.4),int(S*1.6)),0); ImageDraw.Draw(i).text((S*.2,0),c,font=f,fill=255); return np.asarray(i,np.float32)/255
def crop(a,t=.3):
  ys=np.where(a.max(1)>t)[0]; xs=np.where(a.max(0)>t)[0]; return a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
def desc(a,n=16):
  a=crop(a); h,w=a.shape
  if w<h*.6 or h<w*.6:
    m=max(h,w); b=np.zeros((m,m),np.float32); b[(m-h)//2:(m-h)//2+h,(m-w)//2:(m-w)//2+w]=a; a=b
  return cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA)
def cross(a):   # 線の込み具合（縦横に線を引いて、墨と地が入れかわる回数の平均）
  b=(cv2.resize(crop(a),(48,48),interpolation=cv2.INTER_AREA)>.5).astype(int); return (np.abs(np.diff(b,axis=0)).sum()+np.abs(np.diff(b,axis=1)).sum())/96
if __name__=='__main__':
  g=ImageFont.truetype(N+'NotoSansCJK-Medium.ttc',S); s=ImageFont.truetype(N+'NotoSerifCJK-Medium.ttc',S)
  K=[c for c in ALL if cross(draw(c,g))>=6.4]; o=struct.pack('<I',len(K))+b''.join(struct.pack('<I',ord(c)) for c in K)
  for f in (g,s):
    for c in K:
      v=np.round(desc(draw(c,f))*15).astype(np.uint8).ravel(); o+=bytes(v[0::2]<<4|v[1::2])
  open(sys.argv[1],'wb').write(gzip.compress(o,9,mtime=0)); print(len(K),len(o))
