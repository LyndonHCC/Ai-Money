# builds craft + showcase part, 1080x1920 24fps, from existing clean clips
D=/home/user/Ai-Dropship-/deliverables; V9=$D/marcus-mom-lamp-video/Marcus_mom_lamp_FINAL_1080p_v9_3d_figures.mp4; V10=$D/marcus-mom-lamp-video/Marcus_mom_lamp_FINAL_1080p_v10_girl_Michelle.mp4; V7=$D/christian-lamps-video/Jesus_lamps_kid_FINAL_1080p_v7_higgsfield_stem.mp4; G=$D/../concepts/day-counter-garage/source_garage_no_caption.mp4
mk(){ out=$1; shift; in=""; fc=""; c=""; k=0; for x in "$@"; do IFS=: read f a b <<< "$x"; in="$in -i ${!f}"; fc="$fc[$k:v]trim=start_frame=$a:end_frame=$b,setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[v$k];"; c="$c[v$k]"; k=$((k+1)); done; ffmpeg -v error -y $in -filter_complex "$fc${c}concat=n=$k:v=1[v]" -map "[v]" -r 24 -c:v libx264 -crf 14 -preset fast $out; }
mk body_Marcus.mp4 V7:114:134 V7:135:163 V9:130:155 V9:155:175 G:144:170 G:259:285 G:230:256 V7:211:237 V7:335:361 &
mk body_Michelle.mp4 V10:80:105 V10:105:130 V10:130:155 V10:155:175 V7:277:303 V7:335:361 G:230:256 V7:303:329 G:259:285 &
wait
