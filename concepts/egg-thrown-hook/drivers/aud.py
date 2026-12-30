import numpy as np, soundfile as sf, librosa
sr=44100
def ld(p):
    y,s=sf.read(p,always_2d=True); y=y.mean(1)
    return librosa.resample(y,orig_sr=s,target_sr=sr) if s!=sr else y
D='stm/out/htdemucs/ref/'
mix=ld('stm/ref.wav'); vox=ld(D+'vocals.wav')
ins=ld(D+'drums.wav')+ld(D+'bass.wav')+ld(D+'other.wav')
n=len(mix)
w1=ld('rd/w1.wav') if False else ld('aud/W1_boy_voice_from_video_model.mp3')
sob=ld('rd/sob2_44.wav')
def rms(x): return float(np.sqrt(np.mean(x**2)+1e-12))
# man's vocal level in reference 0-1.1s
mv=rms(vox[:int(1.1*sr)]); print('man vox rms',mv)
line=w1[:int(1.25*sr)].copy(); line*=np.linspace(1,1,len(line)); line[-int(.05*sr):]*=np.linspace(1,0,int(.05*sr))
line*= mv/rms(line[:int(1.2*sr)])*0.9
# sob level: compare to man's sob vocal 3.1-4.4 in ref
sv=rms(vox[int(3.1*sr):int(4.4*sr)]); print('man sob rms',sv)
s=sob[:int(2.8*sr)].copy(); s*=sv/rms(s)*0.9
s[:int(.08*sr)]*=np.linspace(0,1,int(.08*sr)); s[-int(.15*sr):]*=np.linspace(1,0,int(.15*sr))
out=mix.copy()
def win(a,b,fade=0.06):
    ia,ib=int(a*sr),int(b*sr); f=int(fade*sr)
    m=np.ones(ib-ia); m[:f]=np.linspace(0,1,f); m[-f:]=np.linspace(1,0,f)
    return ia,ib,m
# instrumental windows
for a,b in [(0,1.10),(3.05,4.75)]:
    ia,ib,m=win(a,b)
    if a==0: m[:int(.02*sr)]=1  # no fade-in at very start
    out[ia:ib]=out[ia:ib]*(1-m)+ins[ia:ib]*m
out[:len(line)]+=line
st=int(3.2*sr); out[st:st+len(s)]+=s
sf.write('v2/mix_pre.wav',out,sr)
print('done',len(out)/sr)
