#!/bin/bash
# Baixa as 5 trilhas padrão (troca sozinho quando o musicas.json muda) (Pixabay Content License) para o volume e corta os clipes de 10 s. Uso: bash musicas.sh
set -e; V=$(cd "$(dirname "$0")" && pwd); M=/workspace/musicas; mkdir -p $M/clipes
python3 - "$V/musicas.json" "$M" <<'PY'
import json,sys,subprocess,os
L=json.load(open(sys.argv[1])); M=sys.argv[2]
for m in L:
    f=f"{M}/{m['n']:02d}.mp3"
    u=f+".url"
    if not os.path.exists(f) or os.path.getsize(f)<50000 or not os.path.exists(u) or open(u).read()!=m["mp3"]:
        subprocess.run(["curl","-sSL","-A","Mozilla/5.0","-e","https://pixabay.com/","-o",f,m["mp3"]],check=True); open(u,"w").write(m["mp3"])
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
    st=round(min(max(d*0.3,8),d-12),1)
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(st),"-t","10","-i",f,"-af","afade=t=in:d=0.4,afade=t=out:st=9.2:d=0.8,loudnorm=I=-16:TP=-1.5",
                    "-ar","44100","-b:a","192k",f"{M}/clipes/{m['n']:02d}.mp3"],check=True)
    print(m["n"],round(d,1),"s · clipe a partir de",st,"s")
PY
echo MUSICAS-OK
