import cv2,numpy as np
c=cv2.VideoCapture('h.mp4');F=[c.read()[1] for _ in range(62)]
g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F]
# frame 25 face centre by eye: strip tile (n=25): crop origin 230,220; row3 col5 -> approx x=230+125,y=220+110
def tr(i0,cx,cy,rng):
    P={i0:(cx,cy)};p=(cx,cy)
    for a,b in zip(rng[:-1],rng[1:]):
        x,y=map(int,p);T=g[a][y-42:y+42,x-34:x+34]
        X,Y=max(0,x-62),max(0,y-62);S=g[b][Y:y+62,X:x+62]
        r=cv2.matchTemplate(S,T,cv2.TM_CCOEFF_NORMED);_,m,_,l=cv2.minMaxLoc(r)
        p=(X+l[0]+34,Y+l[1]+42);P[b]=p;print(b,p,round(m,2),end=' | ')
    return P
P=tr(25,352,330,list(range(25,4,-1)));P.update(tr(25,352,330,list(range(25,41))))
np.save('trk.npy',np.array([[k,*P[k]] for k in sorted(P)]))
t=[cv2.resize(F[k][P[k][1]-85:P[k][1]+85,P[k][0]-85:P[k][0]+85],(200,200)) if P[k][0]>85 else np.zeros((200,200,3),np.uint8) for k in sorted(P)]
while len(t)%9:t.append(t[0]*0)
cv2.imwrite('trk.jpg',np.vstack([np.hstack(t[i:i+9]) for i in range(0,len(t),9)]))
