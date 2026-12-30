import cv2,subprocess
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -c:v libx264 -crf 10 -preset fast -pix_fmt yuv420p new.mp4',shell=True,stdin=subprocess.PIPE);t=0
for f,a,n in [('1a',0,44),('2',36,82),('3',14,54),('4',0,47),('5',5,57),('6',14,49),('7',30,49),('8',26,62)]:
    c=cv2.VideoCapture(f'v/{f}.mp4');i=0;print(f,t)
    while i<a+n:
        k,x=c.read();assert k,(f,i)
        if i>=a:
            if x.shape[1]!=720:x=cv2.resize(x,(720,1292),interpolation=cv2.INTER_LANCZOS4)[6:1286]
            p.stdin.write(x.tobytes());t+=1
        i+=1
p.stdin.close();p.wait();print(t)
