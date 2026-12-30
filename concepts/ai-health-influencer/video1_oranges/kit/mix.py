import subprocess,numpy as np,soundfile as sf
R=48000;N=int(34.5333*R)
def L(f): return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac 1 -ar {R} -f f32le -'.split(),capture_output=True).stdout,np.float32).copy()
v=L('t2.wav');m=np.zeros(N);k=min(N,len(v));m[:k]=v[:k]
vr=np.sqrt((v[np.abs(v)>.02]**2).mean()); print('voice rms',20*np.log10(vr))
def put(f,s,e,at,db,fi=.02,fo=.08,g=1):
  x=L(f'sfx/{f}.mp3')[int(s*R):int(e*R)]; x=x/np.abs(x).max(); 
  a,b=int(fi*R),int(fo*R); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b)
  i=int(at*R); x=x[:N-i]; m[i:i+len(x)]+=x*np.abs(v).max()*10**(db/20)
# events at final-video seconds
put('drop',3.65,4.3,6.85,-13); put('drop',7.6,8.3,7.25,-14); put('drop',0,.4,7.55,-15)
put('lemon',.45,1.3,10.1,-12); 
put('pour',.1,1.45,11.45,-13)
put('blend',.0,2.0,13.05,-15,.1,.25)
put('glass',0,.45,15.62,-13)
sf.write('mix.wav',m,R)
