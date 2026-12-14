#!/bin/bash
# Só a voz do Manel (versão vigente 12/12/2026, regra REGRA-VOZ-ATUAL.md) para falas soltas, no pod. Criado 14/12/2026 para os curtos do Futebol Geral (Voice Studio aposentado).
# Uso: SPEED=1.10 bash vozF.sh /workspace/vozF_NOME/falas.json   -> /workspace/vozF_NOME/narracao.mp3 + log.txt com VOZ-OK
set -e
V=$(cd "$(dirname "$0")" && pwd); PY=/workspace/venv/bin/python
F=$1; W=$(dirname "$F"); cd $W; rm -f log.txt narracao.mp3; exec > >(tee -a $W/log.txt) 2>&1
RB=/workspace/piloto/ref-bruta
# referência + 0,4 s de silêncio (senão o OmniVoice engole o começo das falas, 13/12)
ffmpeg -loglevel error -y -i $RB/ref-bruta-curta.wav -af apad=pad_dur=0.4 -ac 1 $W/ref.wav
export GAP=0.25 FADE=0.04
SPEED=${SPEED:-1.1} $PY $V/tts.py $W/ref.wav $RB/ref-text-curta.txt $F $W/voz
ffmpeg -loglevel error -y -i $W/voz/narracao.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 44100 -b:a 192k $W/narracao.mp3
echo VOZ-OK
