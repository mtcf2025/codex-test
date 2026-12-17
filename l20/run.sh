#!/bin/bash
# Longo 20 min no pod: voz do Manel (12/12) + render + mux. Uso: bash run.sh [voz|render]
set -e
T0=$(date +%s); W=/workspace/l20; R=$(cd "$(dirname "$0")/.." && pwd); V=$R/l20
mkdir -p $W; cd $W; exec > >(tee -a $W/log.txt) 2>&1
echo "inicio $1 $(date -u +%T)"
PY=/workspace/venv/bin/python
( $PY -m playwright install-deps chromium > /tmp/deps.log 2>&1; echo deps-ok >> /tmp/deps.log ) &
if [ "$1" != render ]; then
  # 16/12/2026 (Manel): longo com a voz DO MANEL, versao 12/12 (igual ao reelV.sh), feita no pod. VOZ=helio volta a antiga.
  RB=/workspace/piloto/ref-bruta
  if [ "${VOZ:-manel}" = manel ] && [ -f $RB/ref-bruta-curta.wav ]; then
    ffmpeg -loglevel error -y -i $RB/ref-bruta-curta.wav -af apad=pad_dur=0.4 -ac 1 $W/ref.wav; RT=$RB/ref-text-curta.txt; export GAP=0.25 FADE=0.04; SP=${SPEED:-1.1}; echo "voz: manel bruta-curta"
  else
    [ "${VOZ:-manel}" = manel ] && { echo "VOZ-ERRO: referencia do Manel nao achada em $RB"; exit 1; }
    ffmpeg -loglevel error -y -i $R/vozes/helio-15s.mp3 -ac 1 -ar 24000 $W/ref.wav; RT=$R/vozes/helio-15s.txt; SP=${SPEED:-1.2}; echo "voz: helio"
  fi
  OLD_FALAS=$W/falas_old.json OLD_DIR=$W/voz_old SPEED=$SP $PY $V/tts.py $W/ref.wav $RT $V/falas.json $W/voz
  T1=$(date +%s); echo "voz $((T1-T0)) s"; echo VOZ-OK
  [ "$1" = voz ] && exit 0
fi
T1=$(date +%s)
while ! grep -q deps-ok /tmp/deps.log; do sleep 2; done
export PLAYWRIGHT_BROWSERS_PATH=/workspace/ms-playwright
DUR=$($PY -c "import json;s=json.load(open('$W/voz/segs.json'));print(s[-1][1]+1.0)")
rm -rf $W/frames; WORKERS=${WORKERS:-16} $PY $V/render.py $W/voz/segs.json $DUR $W/frames
T2=$(date +%s); echo "render $((T2-T1)) s"
ffmpeg -loglevel error -y -framerate 30 -i $W/frames/%05d.jpg -i $W/voz/narracao.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $W/final.mp4
ffmpeg -loglevel error -y -i $W/final.mp4 -vf "fps=1/20,scale=320:-1,tile=8x8" -frames:v 1 $W/folha.jpg
T3=$(date +%s); echo "mux $((T3-T2)) s · total $((T3-T0)) s"; ls -la $W/final.mp4; echo FIM
