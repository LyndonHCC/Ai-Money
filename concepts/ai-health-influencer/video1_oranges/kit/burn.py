import cv2,subprocess,sys,numpy as np
from PIL import Image
import caps
LU=np.array([min(255,round(255*(i/255)**.9)) for i in range(256)],np.uint8)
src,dst,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
def cy(f): return 985 if f<180 else 1010 if f<301 else 1030 if f<342 else 1010 if f<555 else 1015
_c=cv2.VideoCapture('preT.mp4');PRE=[_c.read()[1] for _ in range(20)]
c=cv2.VideoCapture(src);c.set(1,a)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709 -c:v libx264 -profile:v high -crf 16 -preset medium -pix_fmt yuv420p {dst}'.split(),stdin=subprocess.PIPE)
from PIL import ImageChops
for f in range(a,b):
  ok,x=c.read()
  if not ok: break
  if 180<=f<190: x=PRE[f-180+7]
  if x.shape[:2]!=(1920,1080): x=cv2.resize(x,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
  if 454<=f<555: x=cv2.LUT(x,LU)
  off=cy(f)-caps.CY; im=Image.fromarray(x[:,:,::-1])
  caps.OFF=off; im=caps.apply(im,f/30); p.stdin.write(np.array(im)[:,:,::-1].tobytes())
p.stdin.close();p.wait()
