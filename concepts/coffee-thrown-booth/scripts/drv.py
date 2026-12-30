import cv2,numpy as np,subprocess
v=cv2.VideoCapture('../cf2/drvA.mp4');F=[]
while 1:
    r,f=v.read()
    if not r:break
    F.append(f[:,::-1].copy())
S=F[44:89];S=[S[0]]*6+S;S=S+[S[-1]]*(76-len(S));M=np.float32([[.9,0,125],[0,.9,146]])
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 704x1248 -r 24 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p drv.mp4',shell=True,stdin=subprocess.PIPE)
for f in S:p.stdin.write(cv2.warpAffine(f,M,(704,1248),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).tobytes())
p.communicate();print(len(S))
