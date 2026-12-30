import cv2,subprocess
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -c:v libx264 -crf 10 -preset fast -pix_fmt yuv420p new_tN.mp4',shell=True,stdin=subprocess.PIPE);t=0
for f,a,n in [('n1',28,119),('n2',0,65),('k3',40,33),('k2',40,32),('k4',44,33),('k5',50,32)]:
    c=cv2.VideoCapture(f'v/{f}.mp4');i=0
    while i<a+n:
        k,x=c.read();assert k,(f,i)
        if i>=a:p.stdin.write((x if x.shape[1]==720 else cv2.resize(x,(720,1280),interpolation=cv2.INTER_LANCZOS4)).tobytes());t+=1
        i+=1
p.stdin.close();p.wait();print(t)
