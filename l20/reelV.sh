#!/bin/bash
# Reel vertical do motor v2 no pod: voz Helio 1.2 + render 1080x1920 + mux. Uso: bash reelV.sh reels/DDMM
set -e
T0=$(date +%s); V=$(cd "$(dirname "$0")" && pwd); R=$V/..; PY=/workspace/venv/bin/python
D=$V/$1; W=${OUT:-/workspace}/reel_$(basename $1)
mkdir -p $W; cd $W; rm -f $W/reel.mp4 $W/folha.jpg $W/log.txt; exec > >(tee -a $W/log.txt) 2>&1
( $PY -m playwright install-deps chromium > /tmp/deps.log 2>&1; echo deps-ok >> /tmp/deps.log ) &
# 13/12/2026: voz do Manel, versão mais recente (regra 12/12): prompt voz-manel-bruta-curta.pt do volume voz-botafogo. VOZ=helio volta à antiga.
RB=/workspace/piloto/ref-bruta
if [ "${VOZ:-manel}" = manel ] && [ -f $RB/voz-manel-bruta-curta.pt ]; then ffmpeg -loglevel error -y -i $RB/ref-bruta-curta.wav -af apad=pad_dur=0.4 -ac 1 $W/ref.wav; RT=$RB/ref-text-curta.txt; export GAP=0.25 FADE=0.04;  # 13/12: o .pt sem silêncio no fim fazia o modelo engolir o começo de cada fala; referência + 0,4 s de silêncio resolve SP=${SPEED:-1.1}; echo "voz: manel bruta-curta"
else ffmpeg -loglevel error -y -i $R/vozes/helio-15s.mp3 -ac 1 -ar 24000 $W/ref.wav; RT=$R/vozes/helio-15s.txt; SP=${SPEED:-1.2}; echo "voz: helio"; fi
[ -f $W/voz/segs.json ] || SPEED=$SP $PY $V/tts.py $W/ref.wav $RT $D/falas.json $W/voz
T1=$(date +%s); echo "voz $((T1-T0)) s"
while ! grep -q deps-ok /tmp/deps.log; do sleep 2; done
export PLAYWRIGHT_BROWSERS_PATH=/workspace/ms-playwright
DUR=$($PY -c "import json;s=json.load(open('$W/voz/segs.json'));print(s[-1][1]+0.8)")
[ -n "$SO_AUDIO" ] && [ -d $W/f ] || { rm -rf $W/f; VW=1080 VH=1920 INJ_JS=$D/inj.js BEATS=$D/beats.json FALAS_TELA=$D/falas_tela.json WORKERS=${WORKERS:-12} $PY $V/render.py $W/voz/segs.json $DUR $W/f; }
T2=$(date +%s); echo "render $((T2-T1)) s"
# trilha embutida (Manel, 08/12): música padrão baixinha (~10 dB sob a voz), áudio final em -14 LUFS, abaixa mais quando a voz fala, some no fim. MUSICA=1..5 (padrão: dia do ano)
N=1; [ -f /workspace/musicas/0$N.mp3 ] || bash $V/musicas.sh  # trilha única aprovada pelo Manel (08/12); não trocar sem ele pedir
ffmpeg -loglevel error -y -i $W/voz/narracao.wav -stream_loop -1 -i /workspace/musicas/0$N.mp3 -filter_complex "[1:a]loudnorm=I=-16:TP=-1.5,aresample=48000,aformat=channel_layouts=mono,volume=0.22[m];[0:a]aresample=48000,aformat=channel_layouts=mono,asplit[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=3:attack=40:release=600[md];[v][md]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=$(python3 -c "print(round(max(0,$DUR-2.2),2))"):d=2,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -ar 48000 $W/mix.wav
echo "musica $N"
ffmpeg -loglevel error -y -framerate 30 -i $W/f/%05d.jpg -i $W/mix.wav -c:v libx264 -preset slow -crf 25 -maxrate 900k -bufsize 1800k -pix_fmt yuv420p -c:a aac -b:a 96k -shortest -movflags +faststart $W/reel.mp4
$PY $V/check_pulo.py $W/reel.mp4 || true
ffmpeg -loglevel error -y -i $W/reel.mp4 -vf "fps=1/2.5,scale=216:-1,tile=10x4" -frames:v 1 $W/folha.jpg
T3=$(date +%s); echo "mux $((T3-T2)) s · total $((T3-T0)) s"; ls -la $W/reel.mp4; echo REEL-OK
