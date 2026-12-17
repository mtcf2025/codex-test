#!/bin/bash
# Longo 18/12/2026 (Claude apagou as provas) no pod: voz do Manel 12/12 (1.1x, blocos 2 frases, fade 40 ms, pausa 0,25 s) + render + mux.
# Uso: bash l1812/run.sh [voz|render|teste]
set -e
T0=$(date +%s); R=$(cd "$(dirname "$0")/.." && pwd); V=$R/l20; D=$R/l1812; W=/workspace/l1812
mkdir -p $W; cd $W; exec > >(tee -a $W/log.txt) 2>&1
echo "inicio $1 $(date -u +%T)"; PY=/workspace/venv/bin/python; export HF_HUB_OFFLINE=1
( $PY -m playwright install-deps chromium > /tmp/deps.log 2>&1; echo deps-ok >> /tmp/deps.log ) &
cp $D/falas.json $D/falas_tela.json $D/beats.json $W/
if [ "$1" != render ] && [ "$1" != teste ]; then
  RB=/workspace/piloto/ref-bruta
  [ -f $RB/ref-bruta-curta.wav ] || { echo "VOZ-ERRO: referencia do Manel nao achada em $RB"; exit 1; }
  ffmpeg -loglevel error -y -i $RB/ref-bruta-curta.wav -af apad=pad_dur=0.4 -ac 1 $W/ref.wav
  GAP=0.25 FADE=0.04 SPEED=${SPEED:-1.1} $PY $V/tts.py $W/ref.wav $RB/ref-text-curta.txt $W/falas.json $W/voz
  ffmpeg -loglevel error -y -i $W/voz/narracao.wav -c:a libmp3lame -b:a 128k $W/narracao.mp3
  T1=$(date +%s); echo "voz $((T1-T0)) s"; echo VOZ-OK
  [ "$1" = voz ] && exit 0
fi
T1=$(date +%s)
while ! grep -q deps-ok /tmp/deps.log; do sleep 2; done
export PLAYWRIGHT_BROWSERS_PATH=/workspace/ms-playwright
export BEATS=$W/beats.json FALAS_TELA=$W/falas_tela.json INJ_JS=$D/inj.js FILL='["wall","char","dashed"]'
DUR=$($PY -c "import json;s=json.load(open('$W/voz/segs.json'));print(s[-1][1]+1.0)")
if [ "$1" = teste ]; then rm -rf $W/ft; DUR=40 WORKERS=8 $PY $V/render.py $W/voz/segs.json 40 $W/ft; ffmpeg -loglevel error -y -framerate 30 -i $W/ft/%05d.jpg -vf "fps=1/1,scale=384:-1,tile=8x5" -frames:v 1 $W/teste.jpg; echo TESTE-OK; exit 0; fi
rm -rf $W/frames; WORKERS=${WORKERS:-16} $PY $V/render.py $W/voz/segs.json $DUR $W/frames
T2=$(date +%s); echo "render $((T2-T1)) s"
ffmpeg -loglevel error -y -framerate 30 -i $W/frames/%05d.jpg -i $W/voz/narracao.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $W/final.mp4
ffmpeg -loglevel error -y -i $W/final.mp4 -vf "fps=1/10,scale=320:-1,tile=8x9" -frames:v 1 $W/folha.jpg
T3=$(date +%s); echo "mux $((T3-T2)) s · total $((T3-T0)) s"; ls -la $W/final.mp4; echo FIM
