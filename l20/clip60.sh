#!/bin/bash
# Teste de 1 min no modelo do longo (16:9, motor v2) com a VOZ DO MANEL 12/12, no pod. Criado 16/12/2026 para o Manel validar antes do longo.
# Uso: N=13 OUT=/tmp bash clip60.sh  -> $OUT/c60/clipe.mp4 + folha.jpg + log com CLIP60-OK
set -e
T0=$(date +%s); W=${OUT:-/tmp}/c60; V=$(cd "$(dirname "$0")" && pwd); PY=/workspace/venv/bin/python; N=${N:-13}
mkdir -p $W; cd $W; rm -f $W/clipe.mp4 $W/folha.jpg $W/log.txt; exec > >(tee -a $W/log.txt) 2>&1
( $PY -m playwright install-deps chromium > /tmp/deps.log 2>&1; echo deps-ok >> /tmp/deps.log ) &
$PY -c "
import json
for a,b in (('falas90.json','falas.json'),('beats90.json','beats.json'),('falas90_tela.json','tela.json')):
    json.dump(json.load(open('$V/'+a))[:$N],open('$W/'+b,'w'),ensure_ascii=False)"
RB=/workspace/piloto/ref-bruta
[ -f $RB/ref-bruta-curta.wav ] || { echo "VOZ-ERRO: referencia do Manel nao achada"; exit 1; }
ffmpeg -loglevel error -y -i $RB/ref-bruta-curta.wav -af apad=pad_dur=0.4 -ac 1 $W/ref.wav
export GAP=0.25 FADE=0.04 HF_HUB_OFFLINE=1
[ -f $W/voz/segs.json ] || SPEED=${SPEED:-1.1} $PY $V/tts.py $W/ref.wav $RB/ref-text-curta.txt $W/falas.json $W/voz
T1=$(date +%s); echo "voz $((T1-T0)) s"
while ! grep -q deps-ok /tmp/deps.log; do sleep 2; done
export PLAYWRIGHT_BROWSERS_PATH=/workspace/ms-playwright
DUR=$($PY -c "import json;s=json.load(open('$W/voz/segs.json'));print(s[-1][1]+1.0)")
rm -rf $W/f; FILL='["wall","char","dashed","download","model","plans"]' BEATS=$W/beats.json FALAS_TELA=$W/tela.json WORKERS=${WORKERS:-12} $PY $V/render.py $W/voz/segs.json $DUR $W/f
T2=$(date +%s); echo "render $((T2-T1)) s"
ffmpeg -loglevel error -y -framerate 30 -i $W/f/%05d.jpg -i $W/voz/narracao.wav -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $W/clipe.mp4
ffmpeg -loglevel error -y -i $W/clipe.mp4 -vf "fps=1/3,scale=384:-1,tile=5x4" -frames:v 1 $W/folha.jpg
rm -rf $W/f; T3=$(date +%s); echo "mux $((T3-T2)) s · total $((T3-T0)) s"; ls -la $W/clipe.mp4; echo CLIP60-OK
