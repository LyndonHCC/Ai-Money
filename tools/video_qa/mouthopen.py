import cv2,numpy as np,mediapipe as mp,sys
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
det=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'models','face_landmarker.task')),num_faces=1))
c=cv2.VideoCapture(sys.argv[1]);out=[]
while True:
  ok,f=c.read()
  if not ok:break
  f=cv2.resize(f,(480,854));big=cv2.resize(f,None,fx=2,fy=2)
  r=det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(big,cv2.COLOR_BGR2RGB)))
  if not r.face_landmarks: out.append(np.nan);continue
  L=np.array([[p.x,p.y] for p in r.face_landmarks[0]])
  out.append(np.linalg.norm(L[13]-L[14])/np.linalg.norm(L[61]-L[291]))
np.save(sys.argv[2],np.array(out))

det.close()
