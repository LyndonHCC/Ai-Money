# name url-tail pairs -> v/name.mp4 + jumps + strip rows
B=https://d8j0ntlcm91z4.cloudfront.net/user_3EYXHObfMIvT17U0qxIqus5zwrC/hf_20261227_; mkdir -p v; cd v; L=""
while [ $# -gt 1 ]; do curl -s -o $1.mp4 $B$2.mp4 & L="$L $1"; shift 2; done; wait
python3 ../../cf3/jd.py $(for i in $L; do echo $i.mp4; done) &
for i in $L; do n=$(ffprobe -v error -show_entries stream=nb_frames -select_streams v -of csv=p=0 $i.mp4); s=${STEP:-6}; ffmpeg -v error -y -i $i.mp4 -vf "select='not(mod(n,$s))',scale=210:374,setpts=N/30/TB,tile=${COLS:-10}x${ROWS:-1}" -frames:v 1 $i.png & done; wait
ffmpeg -v error -y $(for i in $L; do echo -i $i.png; done) -filter_complex "vstack=inputs=$(echo $L | wc -w)" ../strip.jpg 2>/dev/null || cp $(echo $L).png ../strip.png
