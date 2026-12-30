# name hook_a hook_b bodyfile drop end
cd /tmp/claude-0/s/837646516652/scratchpad/zi; . ./body2.sh
n=$1; ffmpeg -v error -y -i h/hooks1080.mp4 -i $4 -i cap/c1.png -i cap/c2.png -i mx_$n.wav -filter_complex "[0]trim=start_frame=$2:end_frame=$3,setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,unsharp=5:5:0.3,format=yuv420p[h];[1]setpts=PTS-STARTPTS,setsar=1,format=yuv420p[b];[h][b]concat=n=2:v=1[v];[v][2]overlay=enable='lt(n,$5)'[w];[w][3]overlay=enable='gte(n,$5)'[o]" -map "[o]" -map 4:a -r 24 -frames:v $6 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 17 -preset fast -c:a aac -b:a 192k -movflags +faststart out_$n.mp4
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv=p=0 out_$n.mp4
