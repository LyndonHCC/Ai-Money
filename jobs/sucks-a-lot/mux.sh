D=/home/user/Ai-Money/deliverables/sucks-a-lot; mkdir -p $D
j(){ ffmpeg -v error -y -framerate 15 -i f_$1/%04d.jpg -i $1.m.wav -af "volume=$3dB,alimiter=limit=0.84:level=0" -vf "fps=30,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -profile:v high -crf 17 -preset fast -c:a aac -b:a 192k -shortest -movflags +faststart $D/$2.mp4; }
j revenge 1-revenge 1.4 & j box 2-shaking-box 0.4 & j rescue 3-rescue 0.5 & wait
for f in $D/*.mp4; do ffprobe -v error -show_entries format=duration,size:stream=width,height,nb_frames,codec_name -of csv=p=0 $f | tr '\n' ' '; ffmpeg -hide_banner -i $f -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E " I:|Peak:" | tr '\n' ' '; echo; done
