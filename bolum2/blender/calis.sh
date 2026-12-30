# bir işin sahnelerini çizer; "tam" kipte parçayı kayıpsıza yakın mp4 yapar
set -o pipefail; IFS=';' read -ra L <<< "$1"; k=0; mkdir -p gonder
for s in "${L[@]}"; do
  set -- $s; ( time python3 ciz.py $s ) 2>&1 | grep -E 'KARE|rror|File|^    |real' || k=1
  if [[ $2 == */* ]]; then i=${2%/*}; ilk=$(ls bl/$1/ | grep png$ | head -1); ffmpeg -loglevel error -y -framerate 24 -start_number $((10#${ilk%.png})) -i bl/$1/%04d.png -c:v libx264 -preset medium -crf 12 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 gonder/$1_$i.mp4 || k=1
  else mkdir -p gonder/$1; cp bl/$1/*.png gonder/$1/ || k=1; fi
done; exit $k
