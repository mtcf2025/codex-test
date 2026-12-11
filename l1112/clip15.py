# Clipe de teste de ~15 s do motor v2, reaproveitando a voz do longo de 08/12. Uso: python clip15.py /workspace/l20/voz out_dir
import json, os, sys, math, subprocess
from multiprocessing import Process
from playwright.sync_api import sync_playwright

VOZ, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
FALAS = json.load(open(os.path.join(HERE, "falas_tela.json")))
PROMPT = "PEDIDO AO CLAUDE · SKILL|Claude, estuda esse vídeo viral quadro a quadro e cria a biblioteca de estilo"
TH = ";".join(f"thumbs/t{i}.jpg" for i in range(12))
PICK = [
    (0, ["circle:labs.jpg|340 mil views em 6 dias"]),
    (1, [f"grid:{TH}", "film:labs.jpg|QUADRO A QUADRO"]),
    (2, ["maze:labs.jpg"]),
    (3, ["plans:Pro", "fan:thumbs/t4.jpg;thumbs/t5.jpg;thumbs/t6.jpg;thumbs/t7.jpg;thumbs/t8.jpg"]),
    (9, [f"prompt:{PROMPT}"]),
]
GAP, FPS, W = 0.12, 30, int(os.environ.get("WORKERS", "8"))
os.makedirs(OUT, exist_ok=True)
segs, t, lst = [], 0.25, []
for i, _ in PICK:
    w = f"{VOZ}/{i:03d}.wav"
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", w]))
    segs.append([round(t, 3), round(t + d, 3)]); lst.append((w, t)); t += d + GAP
DUR = t + 0.6
N = int(math.ceil(DUR * FPS))
B = [b for _, b in PICK]; F = [FALAS[i] for i, _ in PICK]
INJ = f"window.BEATS={json.dumps(B, ensure_ascii=False)};window.FALAS={json.dumps(F, ensure_ascii=False)};window.SEGS={json.dumps(segs)}"

def work(k):
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-gpu"])
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto("file://" + os.path.join(HERE, "scene.html")); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
        pg.evaluate(INJ)
        for i in range(k, N, W):
            pg.evaluate(f"frame({i / FPS})"); pg.screenshot(path=f"{OUT}/f/{i:05d}.jpg", type="jpeg", quality=90)
        b.close()

if __name__ == "__main__":
    os.makedirs(f"{OUT}/f", exist_ok=True)
    print("dur", round(DUR, 2), "frames", N, flush=True)
    ps = [Process(target=work, args=(k,)) for k in range(W)]; [x.start() for x in ps]; [x.join() for x in ps]
    # áudio: cada fala no seu tempo
    inp, flt = [], []
    for j, (w, st) in enumerate(lst):
        inp += ["-i", w]; flt.append(f"[{j}:a]adelay={int(st*1000)}|{int(st*1000)}[a{j}]")
    mix = "".join(f"[a{j}]" for j in range(len(lst))) + f"amix=inputs={len(lst)}:normalize=0,apad,atrim=0:{DUR}[a]"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inp, "-filter_complex", ";".join(flt) + ";" + mix, "-map", "[a]", "-ar", "48000", f"{OUT}/a.wav"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", f"{OUT}/f/%05d.jpg", "-i", f"{OUT}/a.wav",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "-movflags", "+faststart", f"{OUT}/clipe.mp4"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{OUT}/clipe.mp4", "-vf", "fps=2,scale=384:-1,tile=6x5", "-frames:v", "1", f"{OUT}/folha.jpg"])
    print("CLIPE-OK", os.path.getsize(f"{OUT}/clipe.mp4"), flush=True)
