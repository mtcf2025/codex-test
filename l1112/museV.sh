#!/bin/bash
# Reel vertical do Muse no pod: voz Helio 1.2 + render vertical 1080x1920 + mux. Uso: bash museV.sh
set -e
T0=$(date +%s); W=/workspace/muv; V=$(cd "$(dirname "$0")" && pwd); R=$V/..; PY=/workspace/venv/bin/python
mkdir -p $W; cd $W; rm -f $W/reel.mp4 $W/folha.jpg; exec > >(tee -a $W/log.txt) 2>&1
( $PY -m playwright install-deps chromium > /tmp/deps.log 2>&1; echo deps-ok >> /tmp/deps.log ) &
ffmpeg -loglevel error -y -i $R/vozes/helio-15s.mp3 -ac 1 -ar 24000 $W/ref.wav
[ -f $W/voz/segs.json ] || SPEED=1.2 $PY $V/tts.py $W/ref.wav $R/vozes/helio-15s.txt $V/falasM.json $W/voz
T1=$(date +%s); echo "voz $((T1-T0)) s"
while ! grep -q deps-ok /tmp/deps.log; do sleep 2; done
export PLAYWRIGHT_BROWSERS_PATH=/workspace/ms-playwright
DUR=$($PY -c "import json;s=json.load(open('$W/voz/segs.json'));print(s[-1][1]+0.8)")
rm -rf $W/f; VW=1080 VH=1920 INJ_JS=$V/injM.js BEATS=$V/beatsM.json FALAS_TELA=$V/falasM_tela.json WORKERS=${WORKERS:-12} $PY $V/render.py $W/voz/segs.json $DUR $W/f
T2=$(date +%s); echo "render $((T2-T1)) s"
ffmpeg -loglevel error -y -framerate 30 -i $W/f/%05d.jpg -i $W/voz/narracao.wav -c:v libx264 -preset slow -crf 25 -maxrate 900k -bufsize 1800k -pix_fmt yuv420p -c:a aac -b:a 96k -shortest -movflags +faststart $W/reel.mp4
ffmpeg -loglevel error -y -i $W/reel.mp4 -vf "fps=1/2.5,scale=216:-1,tile=10x4" -frames:v 1 $W/folha.jpg
T3=$(date +%s); echo "mux $((T3-T2)) s · total $((T3-T0)) s"; ls -la $W/reel.mp4; echo MUSE-OK
