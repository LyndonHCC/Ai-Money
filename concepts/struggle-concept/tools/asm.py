import subprocess,sys,json
S="/tmp/claude-0/s/658211672407/scratchpad/"
picks=json.load(open(S+"picks.json"))  # take -> [file, offset_s]
n=dict(t1=24,t2=24,t3=24,t4=24,t5=24,t6=49,s1=41,s2=23,s3=22,s4=19)
inp=[];f=""
for i,(k,c) in enumerate(n.items()):
    p,o=picks[k]; inp+=["-ss",str(o),"-i",S+p]
    f+=f"[{i}:v]fps=24,scale=480:854:force_original_aspect_ratio=increase:flags=lanczos,crop=480:854,setsar=1,trim=end_frame={c},setpts=PTS-STARTPTS[v{i}];"
f+="".join(f"[v{i}]" for i in range(10))+"concat=n=10:v=1[o]"
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",f,"-map","[o]","-r","24","-c:v","libx264","-crf","10","-pix_fmt","yuv420p",S+"asm480.mp4"],check=True)
print(subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=nb_frames,width,height","-of","csv=p=0",S+"asm480.mp4"],capture_output=True,text=True).stdout)
