import numpy as np,cv2,random
random.seed(3)
im=cv2.imread('/mnt/user-data/uploads/f33b43be-image.jpg'); H,W=im.shape[:2]
F=(1476,2617); big=cv2.copyMakeBorder(im,0,200,75,161,cv2.BORDER_REPLICATE)[70:70+F[1],:F[0]]   # 画面写真と同じ写り方
for i in range(24):
    s=random.choice([.55,.73,.9,1.1,1.3]); M=np.float32([[1,random.uniform(-.02,.02),random.uniform(-12,12)],[random.uniform(-.015,.015),1,random.uniform(-12,12)]])
    a=cv2.warpAffine(big,M,F,borderMode=cv2.BORDER_REPLICATE); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(a,(0,0),random.choice([.4,.8,1.2])*max(s,.7)); a=cv2.convertScaleAbs(a,alpha=random.uniform(.85,1.1),beta=random.uniform(-15,10)); cv2.imwrite(f'fs{i}.jpg',a,[1,random.choice([80,92])])
