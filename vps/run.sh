#!/bin/bash
# Roda no pod: voz Helio + render + mux. Resultado em /workspace/vps1min/final.mp4
set -e
T0=$(date +%s); W=/workspace/vps1min; R=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p $W; cd $W; exec > >(tee -a $W/log.txt) 2>&1
echo "inicio $(date -u +%T)"
PY=""; for p in $(ls -d /workspace/*/bin/python /workspace/*/*/bin/python /usr/bin/python3 /usr/local/bin/python 2>/dev/null); do $p -c "import omnivoice" 2>/dev/null && { PY=$p; break; }; done
if [ -z "$PY" ]; then echo "sem volume: instalando OmniVoice"; PY=$(which python3); $PY -m pip install -q omnivoice playwright soundfile 2>&1 | tail -2; fi
echo "python $PY"
export HF_HOME=${HF_HOME:-$(ls -d /workspace/hf* /workspace/*/hf* /workspace/.cache/huggingface 2>/dev/null | head -1)}
echo "HF_HOME $HF_HOME"
ffmpeg -loglevel error -y -i $R/vozes/helio-15s.mp3 -ac 1 -ar 24000 $W/ref.wav
$PY $R/vps/tts.py $W/ref.wav $R/vozes/helio-15s.txt $R/vps/falas.json $W/voz
T1=$(date +%s); echo "voz $((T1-T0)) s"
export PLAYWRIGHT_BROWSERS_PATH=$(find /workspace -maxdepth 4 -type d -name ms-playwright 2>/dev/null | head -1)
[ -z "$PLAYWRIGHT_BROWSERS_PATH" ] && { unset PLAYWRIGHT_BROWSERS_PATH; $PY -m pip install -q playwright; $PY -m playwright install --with-deps chromium 2>&1 | tail -1; }
RPY=$PY; $RPY -c "import playwright" 2>/dev/null || RPY=$(for p in $(ls -d /workspace/*/bin/python /usr/bin/python3 2>/dev/null); do $p -c "import playwright" 2>/dev/null && echo $p && break; done)
DUR=$($PY -c "import json;s=json.load(open('$W/voz/segs.json'));print(s[-1][1]+1.2)")
rm -rf $W/frames; $RPY $R/vps/render.py $W/voz/segs.json $DUR $W/frames
T2=$(date +%s); echo "render $((T2-T1)) s"
ffmpeg -loglevel error -y -framerate 30 -i $W/frames/%05d.jpg -i $W/voz/narracao.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $W/final.mp4
ffmpeg -loglevel error -y -i $W/final.mp4 -vf "fps=1/5,scale=480:-1,tile=4x3" -frames:v 1 $W/folha.jpg
T3=$(date +%s); echo "mux $((T3-T2)) s · total $((T3-T0)) s"; ls -la $W/final.mp4; echo FIM
pkill -f jupyter || true; sleep 1; cd $W && nohup python3 -m http.server 8888 >/dev/null 2>&1 &
