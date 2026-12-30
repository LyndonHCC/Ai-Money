import cv2,sys,numpy as np,subprocess
from scipy.signal import butter,sosfiltfilt
p=sys.argv[1];v=cv2.VideoCapture(p);l=None;d=[];H=[]
while 1:
    r,f=v.read()
    if not r:break
    if len(d)<97 and len(H)<97:H.append(f[330:560,540:920].astype(int))
    f=cv2.resize(f,(108,192)).astype(float)
    if l is not None:d.append(np.abs(f-l).mean())
    l=f
d=np.array(d);print(len(d)+1,'cuts',[int(i+1) for i in np.where(d>12)[0]]);h=np.array([np.abs(H[i+1]-H[i]).mean() for i in range(len(H)-1)]);print('head motion per frame, biggest jumps',np.round(np.sort(h)[-5:],1),'median',round(np.median(h),1),'at',np.argsort(h)[-5:]+1)
sr=44100;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32);b=sosfiltfilt(butter(4,[30,120],'band',fs=sr,output='sos'),x);q=441;e=np.array([np.sqrt((b[i:i+q]**2).mean()) for i in range(0,len(b)-q,q)]);k=np.where(e[700:760]>e[700:760].max()*.5)[0][0]+700;print('bass drop at',k/100,'s; first lamp at',219/30)
