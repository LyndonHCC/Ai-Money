# file out x y w h (1080 or native coords) f0 f1 : labelled mouth strip with voice level
import cv2,sys,subprocess,numpy as np,io,soundfile as sf
f,o=sys.argv[1:3];x,y,w,h,a,b=map(int,sys.argv[3:9])
r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','wav','-'],capture_output=True).stdout
s=sf.read(io.BytesIO(r))[0] if len(r)>100 else np.zeros(160000)
c=cv2.VideoCapture(f);T=[];n=0
while 1:
    k,i=c.read()
    if not k or n>b:break
    if n>=a and (n-a)%2==0:
        t=cv2.resize(i[y:y+h,x:x+w],(190,190),interpolation=cv2.INTER_CUBIC);e=s[int(n/24*16000):int((n+2)/24*16000)]
        d=20*np.log10(np.sqrt((e**2).mean())+1e-6);cv2.putText(t,f'{n} {d:.0f}',(4,16),0,.5,(0,255,255),1);cv2.rectangle(t,(0,186),(int(max(0,(d+45)*5)),190),(0,255,0),-1);T.append(t)
    n+=1
while len(T)%10:T.append(np.zeros((190,190,3),'uint8'))
cv2.imwrite(o,np.vstack([np.hstack(T[k:k+10]) for k in range(0,len(T),10)]))
