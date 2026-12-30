import cv2,sys,numpy as np,subprocess as S
p=sys.argv[1];v=cv2.VideoCapture(p);l=None;d=[]
while 1:
    r,f=v.read()
    if not r:break
    f=cv2.resize(f,(108,192)).astype(float)
    if l is not None:d.append(np.abs(f-l).mean())
    l=f
d=np.array(d);print(p,len(d)+1,'cuts',[int(i+1) for i in np.where(d>12)[0]],'hook max',round(d[:96].max(),1),'frozen',int((d<.02).sum()))
print(S.run(f'ffmpeg -nostats -hide_banner -i {p} -af silencedetect=n=-45dB:d=0.15,ebur128=peak=true -f null - 2>&1 | grep -E "silence_|  I:|LRA:|Peak:" | tail -8; ffprobe -v error -show_entries stream=codec_name,profile,width,height,pix_fmt,start_time,duration,color_space -of csv=p=0 {p}',shell=True,capture_output=True,text=True).stdout)
