# Reel vertical do motor v2 (rotina das 08:00 do canal de IA, desde 08/12/2026). Molde: Reel do Muse de 08/12.
# Uso: python3 reel_vps.py reels/DDMM/roteiro.json   -> grava falas.json, falas_tela.json, beats.json, inj.js na mesma pasta e roda o lint.
# roteiro.json = {"falas": [[fala, [beats], "titulo linha 1|linha 2"], ...], "mascotes": [...], "chars": [...], "voz": {"Muse": "Miúz"}}
import json, os, sys
from collections import Counter
CTA = "Se quiser aprender a fazer vídeos como esse, cem por cento com inteligência artificial e postados no piloto automático, comenta DORME que eu te mando o link."
p = sys.argv[1]; d = os.path.dirname(os.path.abspath(p)); R = json.load(open(p))
falas = [f for f, _, _ in R["falas"]]; beats = [b for _, b, _ in R["falas"]]; tit = [t for _, _, t in R["falas"]]
voz = []
for f in falas:
    for a, b in {"ChatGPT": "Chat GPT", "Reels": "Ríls", "Reel": "Ríl", **R.get("voz", {})}.items(): f = f.replace(a, b)
    voz.append(f)
json.dump(falas, open(f"{d}/falas_tela.json", "w"), ensure_ascii=False)
json.dump(voz, open(f"{d}/falas.json", "w"), ensure_ascii=False)
json.dump(beats, open(f"{d}/beats.json", "w"), ensure_ascii=False)
js = ("window.VERT=true;window.TITLES=" + json.dumps(tit, ensure_ascii=False) +
      ";window.MASCOTS=" + json.dumps(R.get("mascotes", ["clawd-pulando.png"])) +
      ";window.CHARS=" + json.dumps(R.get("chars", ["clawd-detetive.png", "clawd-notebook.png"])) +
      ";window.FILL=['char','dashed'];window.NOWALL=true;"
      # 11/12/2026 (Manel, teste): J-cut de 0,25 s e câmera nova (punch-in na metade de cada take) só nos Reels
      "window.JCUT=0.25;window.REELCAM=true;")
open(f"{d}/inj.js", "w").write(js)
w = sum(len(f.split()) for f in falas); s = w / 3.36 + 0.22 * len(falas)
flat = [b for bs in beats for b in bs]; ts = [b.split(":")[0] for b in flat]
rep = [b for b, n in Counter(flat).items() if n > 1]
erros = []
if not 60 <= s <= 90: erros.append(f"duração estimada {s:.0f} s (tem que ficar entre 60 e 90)")
# CTA DORME no MEIO do vídeo (Manel, 09/12/2026): fala exata, 1 vez só, começando entre 35% e 65% das palavras, nunca a última.
if falas.count(CTA) != 1: erros.append("CTA DORME exato tem que aparecer 1 vez")
else:
    i = falas.index(CTA); pos = sum(len(f.split()) for f in falas[:i]) / w
    if i == len(falas) - 1 or not 0.35 <= pos <= 0.65: erros.append(f"CTA DORME tem que ficar no MEIO (começa em {pos:.0%}; vale 35% a 65%)")
if rep: erros.append(f"beats repetidos {rep}")
if ts.count("big") > 1 or ts.count("stamp") > 1: erros.append("no máximo 1 big e 1 stamp")
if len(set(ts)) < 6: erros.append("pelo menos 6 tipos de beat")
if any(not t or "|" not in t for t in tit): erros.append("todo take tem título em 2 linhas (linha1|linha2)")
print(len(falas), "falas", w, "palavras", f"~{s:.0f} s")
print("REEL: APROVADO" if not erros else "REEL: REPROVADO\n- " + "\n- ".join(erros))
