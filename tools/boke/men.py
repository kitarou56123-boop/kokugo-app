# ぼけた1字のお品書き（作り物の写真）
import sys; from dbl import *
def pg(cs,font,b,out,T=84):
    U=2; W,H=1400*U,1000*U; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f=ImageFont.truetype(F[font],T*U)
    P=[]
    for i,c in enumerate(cs): x=(150+(i%5)*275)*U; y=(150+(i//5)*230)*U; d.text((x,y),c,font=f,fill=255,anchor='mm'); P.append((c,x/U,y/U))
    a=cv2.resize(cv2.GaussianBlur(np.asarray(im,np.float32),(0,0),b*T*U),(1400,1000),interpolation=cv2.INTER_AREA)/255; g=np.linspace(0,1,1400)[None]*.5+np.linspace(0,1,1000)[:,None]*.5
    a=(238-190*a)*(.8+.2*g)+np.random.default_rng(1).normal(0,5,a.shape); a=np.clip(a,0,255); cv2.imwrite(out,np.dstack([a*.86,a*.95,a]).astype(np.uint8),[1,90]); return P
J={}
for n,(cs,f,b) in {'m1.jpg':('鮎鮨鮪鰻鯛鰹鯖鮭鱈鰤蛸蟹鮑鯵鰯鱸鱧蕎',"shi",.065),'m2.jpg':('鮎鮨鮪鰻鯛鰹鯖鮭鱈鰤蛸蟹鮑鯵鰯鱸鱧蕎',"biz",.075),'m3.jpg':('祝寿福禄鶴亀梅桜菊蘭藤萩楓柳椿葵蓮薔',"zen",.065),'m4.jpg':('痛薬熱咳喉膝腰肩腕指爪胸腹臍尿便血脈',"kle",.06)}.items(): J[n]=pg(cs,f,b,n)
json.dump(J,open('men.json','w'))
