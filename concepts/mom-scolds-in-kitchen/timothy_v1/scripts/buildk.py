import cv2,numpy as np,subprocess,sys
def rd(f,n):
    c=cv2.VideoCapture('v/'+f+'.mp4');o=[]
    while len(o)<n:
        k,x=c.read()
        if not k:break
        o.append(x if x.shape[1]==720 else cv2.resize(x,(720,1280),interpolation=cv2.INTER_LANCZOS4))
    return o
fr=rd(sys.argv[1],90)+rd('k2',21)+rd('k3',31)+rd('k4',31)+rd('k5',25);print(len(fr))
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -c:v libx264 -crf 10 -preset fast -pix_fmt yuv420p new_tK.mp4',shell=True,stdin=subprocess.PIPE)
for f in fr:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
