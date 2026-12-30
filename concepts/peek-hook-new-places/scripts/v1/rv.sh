# out rev talk NB crop
python3 rev.py $2 $3 h/$1.avi $6 $4; ffmpeg -v error -y -i h/$1.avi -vf "scale=720:-2,crop=720:1280,setsar=1,format=yuv420p" -r 24 -c:v libx264 -crf 10 h/$1.mp4
ffmpeg -v error -y -i h/$1.mp4 -vf "select='between(n,6,45)*not(mod(n,2))',crop=$5,scale=200:-2,tile=10x2" -fps_mode passthrough -frames:v 1 h/$1z.jpg
