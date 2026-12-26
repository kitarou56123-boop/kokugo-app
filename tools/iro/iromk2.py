import json,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda n,s:ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}',n]).decode(),s)
W="まず相談を 薬の説明書 処方箋の期限 予約の確認 保険証の提示 糖尿病の治療 食事の指導 注射の後に 検査の説明 診察の順番 歯科の相談 体調の変化 評価の記録 評判の料理".split()
C=[((190,150,175),(245,235,240)),((150,190,160),(235,245,235)),((225,190,110),(250,250,240))]
rng=np.random.default_rng(4);A=[]
def sv(im,bg,n,ans):
  a=cv2.cvtColor(np.array(im.rotate(.7,fillcolor=bg).filter(ImageFilter.GaussianBlur(1.8))),cv2.COLOR_RGB2BGR).astype(float)*.85
  cv2.imwrite(n,np.clip(a+rng.normal(0,3,a.shape),0,255).astype(np.uint8),[1,85]);A.append([n,ans])
for i,(bg,fg) in enumerate(C):   # 薄い白抜き
  im=Image.new('RGB',(1000,1300),bg);d=ImageDraw.Draw(im);ws=[W[(k+i*4)%14] for k in range(10)]
  for k,t in enumerate(ws): d.text((90+(k%3)*60,40+k*122),t,font=F('Noto Sans CJK JP:bold',62),fill=fg)
  sv(im,bg,f'iro2/s{i}.jpg',ws)
for i,(bg,fg) in enumerate([((170,215,220),(205,85,115)),((250,225,170),(215,120,90)),((225,235,170),(110,160,90))]):  # 縦書き
  im=Image.new('RGB',(1100,800),bg);d=ImageDraw.Draw(im);ws=[W[(k+i*4)%14] for k in range(7)]
  for k,t in enumerate(ws):
    for j,ch in enumerate(t): d.text((960-k*145,60+j*72),ch,font=F('Noto Sans CJK JP:bold',62),fill=fg)
  sv(im,bg,f'iro2/t{i}.jpg',ws)
json.dump(A,open('iro2/a.json','w'),ensure_ascii=False)
