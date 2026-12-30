import sys,librosa,numpy as np
from faster_whisper import WhisperModel
p=sys.argv[1];y,s=librosa.load(p,sr=16000)
r=librosa.amplitude_to_db(librosa.feature.rms(y=y,frame_length=320,hop_length=160)[0]+1e-9);th=np.percentile(r,95)-24
q=r<th;out=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)*.01>=.12: out.append((i*.01,j*.01))
        i=j
    else:i+=1
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
W=[w for g in m.transcribe(y.astype(np.float32),beam_size=2,word_timestamps=True)[0] for w in g.words]
line='';print('==',p,'total %.1f words %d pauses %d sum %.1f'%(len(y)/s,len(W),len(out),sum(b-a for a,b in out)))
k=0;st=W[0].start;n=0
for w in W:
    while k<len(out) and out[k][1]<=w.end-0.02 and (out[k][0]+out[k][1])/2<(w.start+w.end)/2:
        a,b=out[k]
        if n: print('%5.2f-%5.2f %.1f w/s | %s  [pause %.2f]'%(st,a,n/max(a-st,.1),line.strip(),b-a));line='';n=0
        st=b;k+=1
    line+=w.word;n+=1
print('%5.2f-%5.2f %.1f w/s | %s'%(st,W[-1].end,n/max(W[-1].end-st,.1),line.strip()))
