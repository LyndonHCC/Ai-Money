#!/usr/bin/env python3
"""Sound helper for reference-video remakes.
  --check MIX.wav --ref REF.mov   : LUFS-free numbers: envelope correlation, peak times, quiet share
  --gate IN.mp3 --thr -31 --out OUT.wav [--hp 90] : gate a separated stem (keeps real shouts/impacts, kills bleed)
Template for a full mix: gate vocals (-31 dB) and drums (-38 dB), layer library hits on the reference
onsets (peak of each library sound on the reference peak), sum, normalise, loudnorm to -16 LUFS.
"""
import argparse,subprocess,wave
import numpy as np
SR=44100
def dec(path,sr=SR,dur=None):
    cmd=['ffmpeg','-v','error','-i',path]+(['-t',str(dur)] if dur else [])+['-ac','1','-ar',str(sr),'-f','s16le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.int16).astype(float)/32768
def env_db(x,sr,hop=0.05):
    h=int(hop*sr);return np.array([20*np.log10(np.sqrt(np.mean(x[i:i+h]**2))+1e-6) for i in range(0,len(x)-h,h)])
def gate(x,thr_db,rng=8,att=0.01,rel=0.12,sr=SR):
    h=int(0.02*sr);e=20*np.log10(np.sqrt(np.convolve(x**2,np.ones(h)/h,'same')+1e-12)+1e-9)
    g=np.clip((e-thr_db)/rng,0,1);a=np.exp(-1/(att*sr));r=np.exp(-1/(rel*sr));o=np.zeros_like(g);s=0
    for i,v in enumerate(g):
        c=a if v>s else r;s=c*s+(1-c)*v;o[i]=s
    return x*o
def hp(x,fc,sr=SR):
    S=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);S[f<fc]=0;return np.fft.irfft(S,len(x))
def save(x,path,sr=SR):
    x=x/max(1e-9,np.max(np.abs(x)))*0.85
    w=wave.open(path,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
    w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
def check(mix,ref):
    m=env_db(dec(mix,16000),16000);r=env_db(dec(ref,16000),16000);k=min(len(m),len(r))
    pk=lambda e:[round(i*0.05,2) for i in range(1,len(e)-1) if e[i]>e[i-1]+6 and e[i]>-30]
    print('envelope correlation vs reference:',round(float(np.corrcoef(m[:k],r[:k])[0,1]),2),'(>=0.7 pass, <0.4 fail)')
    print('mix peaks (s):',pk(m));print('ref peaks (s):',pk(r))
    print('quiet share <-45 dB: mix',round(float(np.mean(m<-45)),2),'ref',round(float(np.mean(r<-45)),2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--check');p.add_argument('--ref');p.add_argument('--gate');p.add_argument('--thr',type=float,default=-31)
    p.add_argument('--hp',type=float,default=0);p.add_argument('--out');a=p.parse_args()
    if a.check:check(a.check,a.ref)
    if a.gate:
        x=gate(dec(a.gate),a.thr);x=hp(x,a.hp) if a.hp else x;save(x,a.out)
