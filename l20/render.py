# Render da cena HTML quadro a quadro (Playwright/Chromium), em paralelo. Uso: python render.py segs.json duracao out_dir
import json, sys, os, math
from multiprocessing import Process
from playwright.sync_api import sync_playwright

SEGS = json.load(open(sys.argv[1]))
DUR = float(sys.argv[2])
OUT = sys.argv[3]
FPS = 30
W = int(os.environ.get("WORKERS", "8"))
HTML = "file://" + os.path.abspath(os.path.join(os.path.dirname(__file__), "scene.html"))
N = int(math.ceil(DUR * FPS))
os.makedirs(OUT, exist_ok=True)

def work(k):
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-gpu"])
        pg = b.new_page(viewport={"width": int(os.environ.get("VW", 1920)), "height": int(os.environ.get("VH", 1080))})
        pg.goto(HTML)
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        inj = f"window.SEGS={json.dumps(SEGS)}"
        if os.environ.get("BEATS"):
            inj += f";window.BEATS={open(os.environ['BEATS']).read()};window.FALAS={open(os.environ['FALAS_TELA']).read()}"
        if os.environ.get("FILL"):
            inj += f";window.FILL={os.environ['FILL']}"
        if os.environ.get("INJ_JS"):
            inj = open(os.environ["INJ_JS"]).read() + inj
        pg.evaluate(inj)
        pg.evaluate("window.preload ? window.preload() : 0")  # mede tudo antes do 1º quadro (10/12: fim do logo pulando)
        for i in range(k, N, W):
            pg.evaluate(f"frame({i / FPS})")
            pg.screenshot(path=f"{OUT}/{i:05d}.jpg", type="jpeg", quality=88)
        b.close()

if __name__ == "__main__":
    ps = [Process(target=work, args=(k,)) for k in range(W)]
    [x.start() for x in ps]
    [x.join() for x in ps]
    print("frames", N)
