# $1 = topaz file
cd /tmp/claude-0/s/658211672407/scratchpad; D=/home/user/Ai-Dropship-/deliverables/struggle-concept; mkdir -p $D
R=/home/user/Ai-Dropship-/concepts/struggle-concept/Struggle_concept_BLUEPRINT_ref.mp4; O=$D/Struggle_V1_crucifixion_FINAL_1080p.mp4
ffmpeg -v error -y -i $1 -loop 1 -framerate 24 -i cap/struggle.png -loop 1 -framerate 24 -i cap/savior.png -i $R -filter_complex "[0:v]fps=24,scale=1080:1920:flags=lanczos,setsar=1,unsharp=5:5:0.3[b];[b][1:v]overlay=0:0:format=auto:enable='lt(n,168)':shortest=0[c];[c][2:v]overlay=0:0:format=auto:enable='gte(n,168)',format=yuv420p[v]" -map "[v]" -map 3:a -frames:v 274 -c:v libx264 -profile:v high -crf 15 -preset medium -c:a copy -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 $O; ls -la $O
ffmpeg -hide_banner -i $O -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
