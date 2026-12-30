# HOOK SYNCED OUT : put the whole close-up back where it was cut from
ffmpeg -v error -y -i $1 -i $2 -filter_complex "[1:v]scale=360:360:flags=lanczos,setsar=1[c];[0:v]setsar=1[b];[b][c]overlay=580:490,format=yuv420p" -an -r 24 -c:v libx264 -crf 12 $3
