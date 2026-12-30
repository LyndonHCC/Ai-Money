# v1 clips (tz) with 213-341 replaced: Michelle + boy from tz3, Timothy + Marcus from tz2
f="setpts=N/30/TB,format=yuv420p,setsar=1"
ffmpeg -v error -y -i tz.mp4 -i tz2.mp4 -i tz3.mp4 -filter_complex "[0]split[p][q];[1]split[r][s];[2]split[t][u];[p]trim=end_frame=213,$f[a];[t]trim=end_frame=32,$f[b];[r]trim=start_frame=32:end_frame=64,$f[c];[u]trim=start_frame=32:end_frame=64,$f[d];[s]trim=start_frame=96:end_frame=129,$f[e];[q]trim=start_frame=342:end_frame=489,$f[g];[a][b][c][d][e][g]concat=n=6:v=1[o]" -map "[o]" -r 30 -c:v libx264 -crf 12 -preset veryfast all_v2.mp4
