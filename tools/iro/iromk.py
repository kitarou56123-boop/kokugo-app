import json,random,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda n,s:ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}',n]).decode(),s)
W="まず相談を 薬の説明書 処方箋の期限 健康診断の結果 予約の確認 訪問看護の記録 保険証の提示 糖尿病の治療 食事の指導 注射の後に 検査の説明 駐車場の案内 運動の計画 診察の順番 歯科の相談 休診日の案内 体調の変化 評価の記録 呼吸の練習 評判の料理".split()
C=[((170,215,220),(205,85,115)),((175,215,190),(225,110,60)),((250,225,170),(215,120,90)),((235,205,220),(150,110,170)),((200,220,240),(110,140,200)),((225,235,170),(110,160,90))]
rng=np.random.default_rng(3);A=[]
for i,(bg,fg) in enumerate(C):
  for j,fn in enumerate(['Noto Sans CJK JP:bold','Noto Serif CJK JP']):
    im=Image.new('RGB',(1000,1300),bg);d=ImageDraw.Draw(im);ans=[]
    ws=[W[(k+i*7+j*3)%20] for k in range(10)]
    for k,t in enumerate(ws):
      d.text((90+(k%3)*60,40+k*122),t,font=F(fn,62),fill=fg,stroke_width=0)
      ans.append(t)
    a=cv2.cvtColor(np.array(im.rotate(1.0,fillcolor=bg).filter(ImageFilter.GaussianBlur(2.2))),cv2.COLOR_RGB2BGR).astype(float)*.8
    a=np.clip(a+rng.normal(0,3,a.shape),0,255).astype(np.uint8);n=f'iro/{i}_{j}.jpg';cv2.imwrite(n,a,[1,85]);A.append([n,ans])
json.dump(A,open('iro/a.json','w'),ensure_ascii=False)
