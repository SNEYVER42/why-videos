# Filmi Gemini'ye uygun, saatli 3 parçaya böler: gemini_paket.sh film.mp4 cikti_klasoru
set -e; mkdir -p "$2"; k=1
for a in 0:212.25 212.25:423.9167 423.9167:700; do b=${a%:*}
ffmpeg -v error -y -ss $b -to ${a#*:} -i "$1" -vf "scale=960:-2,drawtext=fontfile=../../film/Montserrat.ttf:text='%{pts\:gmtime\:$b\:%M\\\\\:%S}':x=w-tw-14:y=12:fontsize=24:fontcolor=white:box=1:boxcolor=black@.55:boxborderw=6" -c:v libx264 -crf 27 -preset medium -c:a aac -b:a 128k -movflags +faststart "$2/Parca_$k.mp4"; k=$((k+1)); done
