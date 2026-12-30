# subtract the song (from reference B, same recording) out of reference A: per-bin complex gain learned on song-only parts
import soundfile as sf,numpy as np
from scipy.signal import stft,istft,resample
from scipy.signal import fftconvolve
A,sr=sf.read('AA.wav');B,_=sf.read('BB.wav');A=A.mean(1);B=B.mean(1)
def off(a,b):
    s=A[int(a*sr):int(b*sr)];lo=int((a-.5565)*sr)-400;w=B[lo:lo+len(s)+800];c=fftconvolve(w,s[::-1],'valid');i=np.abs(c).argmax()
    y0,y1,y2=c[i-1:i+2];return lo+i+.5*(y0-y2)/(y0-2*y1+y2)-int(a*sr)
print('drift',[round(off(t,t+1.0),2) for t in(1,2,3,4,5,6,7,8,9,10)])
o=off(6.2,8.5);n=int(np.floor(o));fr=o-n
N=len(A);idx=np.arange(N)+n;s=np.zeros(N);ok=(idx>=0)&(idx<len(B)-1);s[ok]=B[idx[ok]]*(1-fr)+B[idx[ok]+1]*fr
W=4096;h=512
f,t,SA=stft(A,sr,nperseg=W,noverlap=W-h);_,_,SB=stft(s,sr,nperseg=W,noverlap=W-h)
m=((t>5.95)&(t<11.4))
G=(SA[:,m]*SB[:,m].conj()).sum(1)/((np.abs(SB[:,m])**2).sum(1)+1e-9)
R=SA-G[:,None]*SB
res=lambda X,m:10*np.log10((np.abs(X[:,m])**2).sum())
print('song before/after dB on 6-11.4',round(res(SA,m),1),round(res(R,m),1))
# residual gate: remaining song residue ~ proportional to |G SB|
k=np.median(np.abs(R[:,m])/(np.abs(G[:,None]*SB[:,m])+1e-6),1);P=np.abs(R)**2;Q=(1.6*k[:,None]*np.abs(G[:,None]*SB))**2
M=np.clip((P-Q)/(P+1e-12),.02,1);from scipy.ndimage import uniform_filter;M=uniform_filter(M,(3,3))
_,y=istft(R*M,sr,nperseg=W,noverlap=W-h);y=y[:N];_,r=istft(R,sr,nperseg=W,noverlap=W-h)
sf.write('mom_raw.wav',r[:int(7*sr)],sr);sf.write('mom_clean.wav',y[:int(7*sr)],sr)
e=lambda z:[round(20*np.log10(np.sqrt((z[i:i+sr//4]**2).mean())+1e-6)) for i in range(0,7*sr,sr//4)]
print(e(r));print(e(y))
