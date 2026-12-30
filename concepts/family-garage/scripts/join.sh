i=0;a="";f="";c=""
for p in oa:0:86 saw:20:32 paint:5:32 pour:15:32 sand:12:31 ka:0:129 l1:0:33 l2:0:32 l3:0:33 ea:6:49; do IFS=: read n s l <<< $p; a="$a -i v/$n.mp4"; f="$f[$i:v]trim=start_frame=$s:end_frame=$((s+l)),setpts=N/30/TB,scale=720:1280:flags=lanczos:force_original_aspect_ratio=increase,crop=720:1280,setsar=1,format=yuv420p[c$i];"; c="$c[c$i]"; i=$((i+1)); done
ffmpeg -v error -y $a -filter_complex "$f${c}concat=n=$i:v=1[o]" -map "[o]" -r 30 -c:v libx264 -crf 10 -preset fast join.mp4
