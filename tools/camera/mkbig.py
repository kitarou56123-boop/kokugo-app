import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
T="""骨粗鬆症の治療について説明します
転倒の予防には筋力の維持が大切です
毎日少しずつ歩く習慣をつけましょう
痛みが強い時は無理をしないでください
装具は起きている間だけ使用します
皮膚に赤みが出たら外来へ連絡します
次回の診察は一月十五日の午前です
薬は食後に水で飲んでください
長崎市田上の病院までお越しください
血圧の記録を忘れずにお持ちください
入浴の時は装具を外してかまいません
重い荷物を持つことは避けてください
家族の方にも説明を聞いてもらいます
腰椎圧迫骨折の固定期間は約三か月
骨密度の検査を半年ごとに行います
不明な点は看護師にお尋ねください
牛乳や小魚を積極的に食べましょう
日光に当たることも骨に良いです
階段では必ず手すりを使います
夜間の転倒に注意してください
理学療法士と一緒に練習をします
退院後も運動を続けてください""".split()
im=Image.new('L',(3024,4032),236); d=ImageDraw.Draw(im); F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc',88,index=0)
for i,l in enumerate(T): d.text((190,120+i*172-20),l,font=F,fill=35)
a=np.asarray(im); a=cv2.GaussianBlur(a,(0,0),1.3).astype(np.float32); h,w=a.shape
yy,xx=np.mgrid[0:h,0:w]; a*=(0.82+0.18*(xx/w*.6+yy/h*.4)); rng=np.random.default_rng(1); a+=rng.normal(0,5,a.shape)
a=np.clip(a,0,255).astype(np.uint8); cv2.imwrite('big.jpg',cv2.merge([cv2.convertScaleAbs(a,alpha=.94),cv2.convertScaleAbs(a,alpha=.98),a]),[1,92])
