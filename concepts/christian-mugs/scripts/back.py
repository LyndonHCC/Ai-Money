import cv2,numpy as np,subprocess
P=np.load('path.npy');S=360;a=cv2.VideoCapture('hup.mp4');b=cv2.VideoCapture('fs.mp4');o=cv2.VideoCapture('face.mp4')
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 10 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 hook.mp4',shell=True,stdin=subprocess.PIPE)
al=np.zeros((S,S),np.float32);al[14:-14,14:-14]=1;d=[]
for f in range(99):
    im=a.read()[1];q=b.read()[1].astype(np.float32);k=o.read()[1].astype(np.float32);x,y=P[f]
    w=1 if f<11 or 33<=f<63 else 0
    if w:
        m=al.copy();
        if y==0:m[:14,14:-14]=1
        m=cv2.GaussianBlur(m,(0,0),5,borderType=cv2.BORDER_REPLICATE)[...,None]
        df=q-k;low=cv2.GaussianBlur(cv2.resize(np.median(df.reshape(27,40,27,40,3).transpose(0,2,1,3,4).reshape(27,27,1600,3),2),(27,27)),(0,0),5);off=np.median(df.reshape(-1,3),0)
        c=cv2.resize(q-off,(S,S),interpolation=cv2.INTER_AREA);r=im[y:y+S,x:x+S].astype(np.float32);im[y:y+S,x:x+S]=np.clip(c*m+r*(1-m),0,255)
    p.stdin.write(im.tobytes())
p.stdin.close();p.wait()
