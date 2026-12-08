#!/bin/bash
# Clipe v2 no pod: voz Helio 1.15 + render + mux. Saída em /workspace/vps1min2/
set -e
T0=$(date +%s); W=/workspace/vps1min${OUT:-2}; R=$(cd "$(dirname "$0")/.." && pwd); V=$R/vps2
mkdir -p $W; cd $W; exec > >(tee -a $W/log.txt) 2>&1
echo "inicio $(date -u +%T)"
PY=/workspace/venv/bin/python
( $PY -m playwright install-deps chromium > /tmp/deps.log 2>&1; echo deps-ok >> /tmp/deps.log ) &
ffmpeg -loglevel error -y -i $R/vozes/helio-15s.mp3 -ac 1 -ar 24000 $W/ref.wav
[ "$1" = render ] || SPEED=${SPEED:-1.15} $PY $V/tts.py $W/ref.wav $R/vozes/helio-15s.txt $V/falas.json $W/voz
T1=$(date +%s); echo "voz $((T1-T0)) s"; cat $W/voz/segs.json; echo; echo VOZ-OK
[ "$1" = voz ] && exit 0
while ! grep -q deps-ok /tmp/deps.log; do sleep 2; done
export PLAYWRIGHT_BROWSERS_PATH=/workspace/ms-playwright
DUR=$($PY -c "import json;s=json.load(open('$W/voz/segs.json'));print(s[-1][1]+1.0)")
rm -rf $W/frames; $PY $V/render.py $W/voz/segs.json $DUR $W/frames
T2=$(date +%s); echo "render $((T2-T1)) s"
ffmpeg -loglevel error -y -framerate 30 -i $W/frames/%05d.jpg -i $W/voz/narracao.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $W/final.mp4
ffmpeg -loglevel error -y -i $W/final.mp4 -vf "fps=1/2,scale=384:-1,tile=6x5" -frames:v 1 $W/folha.jpg
T3=$(date +%s); echo "mux $((T3-T2)) s · total $((T3-T0)) s"; ls -la $W/final.mp4; echo FIM
cd $W && nohup python3 -m http.server 8888 >/dev/null 2>&1 &
