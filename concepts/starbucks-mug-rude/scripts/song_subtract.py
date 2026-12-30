import subprocess,numpy as np,soundfile as sf,sys
from scipy.signal import correlate,stft,istft,resample_poly
sr=44100
L=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
R='/home/user/Ai-Dropship-/concepts/';songs={'orig':L(R+'mom-walks-behind-floor/audio/ordinary_original_drop_at_10.54s.mp3'),'reel':L('Df8vItJBmSp.mp4')}
for k in sys.argv[1:]:
    y=L(k+'.wav');best=None
    for n,s in songs.items():
        a=y.mean(1);b=s.mean(1);c=correlate(a,b,'full',method='fft');i=np.argmax(abs(c));lag=i-(len(b)-1)
        # aligned song
        z=np.zeros_like(y);o=-lag;j0=max(0,-o);src=s[max(0,o):max(0,o)+len(y)-j0];z[j0:j0+len(src)]=src
        out=np.zeros_like(y)
        for ch in(0,1):
            f,t,Y=stft(y[:,ch],sr,nperseg=4096,noverlap=3072);_,_,Z0=stft(z[:,0],sr,nperseg=4096,noverlap=3072);_,_,Z1=stft(z[:,1],sr,nperseg=4096,noverlap=3072)
            E=np.zeros_like(Y)
            for q in range(len(f)):
                A=np.stack([Z0[q],Z1[q]],1);w=np.ones(len(t))
                for _ in range(6):
                    W=A*w[:,None];g=np.linalg.lstsq(W.conj().T@A+1e-9*np.eye(2),W.conj().T@Y[q],rcond=None)[0];r=Y[q]-A@g;w=1/(abs(r)+1e-4)
                E[q]=r
            o_=istft(E,sr,nperseg=4096,noverlap=3072)[1][:len(y)];out[:len(o_),ch]=o_
        red=10*np.log10((y[int(6*sr):int(8*sr)]**2).mean()/(out[int(6*sr):int(8*sr)]**2).mean());print(k,n,'lag',lag/sr,'song down dB',round(red,1))
        if best is None or red>best[0]:best=(red,out)
    sf.write(k+'_sub.wav',best[1],sr)
