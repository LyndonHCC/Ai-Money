# v2 clips with Michelle (213-244) replaced by the natural wipe
f="setpts=N/30/TB,format=yuv420p,setsar=1"
ffmpeg -v error -y -i all_v2.mp4 -i tz4.mp4 -filter_complex "[0]split[p][q];[p]trim=end_frame=213,$f[a];[1]trim=end_frame=32,$f[b];[q]trim=start_frame=245:end_frame=489,$f[c];[a][b][c]concat=n=3:v=1[o]" -map "[o]" -r 30 -c:v libx264 -crf 11 -preset veryfast all_v3.mp4
