M=/home/user/Ai-Dropship-/concepts/making-stupid-lamps/master.mov
D=/home/user/Ai-Dropship-/concepts/making-stupid-lamps/v01_mother_heavyset_red
OUT=$D/v01_mother_heavyset_red_1080p.mp4
ffmpeg -v error -y -i top.mp4 -i $M -i cap.png -filter_complex "[2:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[c];[0:v]scale=1080:1920:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv,setsar=1,fps=24,trim=end_frame=79,setpts=PTS-STARTPTS[a];[a][c]overlay=0:840:format=yuv420,format=yuv420p[t];[1:v]scale=in_range=pc:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,trim=start_frame=79,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[r];[t][r]concat=n=2:v=1[v]" -map "[v]" -an -r 24 -c:v libx264 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -profile:v high -crf 14 -preset medium vid.mp4
ffmpeg -v error -y -i vid.mp4 -i $M -map 0:v -map 1:a -c copy -movflags +faststart $OUT
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration -of csv=p=0 $OUT
cmp <(ffmpeg -v error -i $M -map 0:a -c copy -f adts -) <(ffmpeg -v error -i $OUT -map 0:a -c copy -f adts -) && echo audio identical
ls -la $OUT
