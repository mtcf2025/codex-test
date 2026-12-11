# Teste do motor no pod: 1 quadro por beat de demonstração (todos os tipos) + folha. Uso: python teste_motor.py out.jpg
import json, os, sys, subprocess
from playwright.sync_api import sync_playwright
D = [
 ("A Anthropic mandou parar de criar agentes.", ["prompt:PEDIDO AO CLAUDE · SKILL|Claude, estuda esse vídeo viral quadro a quadro e cria a biblioteca de estilo"]),
 ("Escolhe o modelo certo.", ["model:Opus 5.5"]),
 ("Baixa o app do Claude.", ["download:"]),
 ("Cria a pasta nova.", ["dialog:nova|clonar-estilo-de-video"]),
 ("Confia na pasta.", ["dialog:confiar|~/.claude/skills/clonar-estilo-de-video"]),
 ("O Claude conecta com a voz.", ["nodes:Claude;Skill;YouTube"]),
 ("Você só precisa do plano Pro.", ["plans:Pro"]),
 ("O documento vira resultado.", ["docassets:ESTILO.md|fundo preto;fonte Montserrat;cor lime|thumbs/t1.jpg;thumbs/t2.jpg;thumbs/t3.jpg"]),
 ("Cinco capas de referência.", ["fan:thumbs/t4.jpg;thumbs/t5.jpg;thumbs/t6.jpg;thumbs/t7.jpg;thumbs/t8.jpg"]),
 ("Quadro a quadro.", ["film:labs.jpg|MOVIMENTO PICADO"]),
 ("O caminho exato.", ["maze:labs.jpg"]),
 ("No computador ou na nuvem.", ["choice:no seu computador|na nuvem"]),
 ("A fórmula desses canais.", ["slots:A FÓRMULA DESSES CANAIS|um absurdo;ano e lugar;virada;pergunta"]),
 ("Referência, animatic e final.", ["phones:thumbs/t9.jpg;thumbs/t10.jpg;thumbs/t11.jpg|referência;animatic;final"]),
 ("A IA separa as camadas.", ["layers:dario.png"]),
 ("A biblioteca de personagens.", ["catalog:personagens"]),
 ("Esse é o outlier.", ["circle:labs.jpg|o outlier da semana"]),
 ("Configurações, capacidades, skills.", ["menu:Configurações;Capacidades;Skills"]),
 ("O canal de referência.", ["grid:labs.jpg;maestros.jpg;fabiano.jpg;talk.jpg"]),
 ("Baixa do GitHub.", ["icon:github.png|GitHub|baixar a pasta"]),
 ("No Claude Code.", ["icon:claude-code.png|Claude Code|"]),
 ("Rótulo de IA no Instagram.", ["toggle:Rótulo de IA"]),
 ("Trezentas e quarenta mil views.", ["num:340|MIL|views em 6 dias|"]),
 ("Os engenheiros da Anthropic.", ["duo:barry.jpg|Barry Zhang|mahesh.jpg|Mahesh Murag"]),
 ("Capítulo três.", ["step:3|A skill grátis"]),
 ("A lista.", ["list:A SKILL|escolhe a referência;estuda quadro a quadro;monta a biblioteca"]),
 ("O comentário fixado.", ["pin:"]),
 ("Se inscreve no canal.", ["sub:"]),
 ("O arquivo de estilo.", ["palette:"]),
 ("O movimento.", ["curve:"]),
]
_d = os.path.dirname(os.path.abspath(__file__))
if os.environ.get("DIA"):  # 30 beats do dia, espalhados pelo roteiro (09/12)
    _B = json.load(open(os.path.join(_d, "beats.json"))); _F = json.load(open(os.path.join(_d, "falas_tela.json")))
    _ix = [round(i * (len(_B) - 1) / 29) for i in range(30)]
    _st = int(os.environ.get("DIA_OFF", "0"))
    _ix = [min(len(_B) - 1, i + _st) for i in _ix]
    D = [(_F[i], _B[i]) for i in _ix]
B = [b for _, b in D]; F = [f for f, _ in D]
S = [[i * 6.0, i * 6.0 + 5.6] for i in range(len(D))]
out = sys.argv[1]; OFF = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0; os.makedirs("/tmp/tm", exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"]); pg = b.new_page(viewport={"width": 1920, "height": 1080})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("file://" + os.path.abspath(os.path.join(os.path.dirname(__file__), "scene.html"))); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
    pg.evaluate(f"window.BEATS={json.dumps(B, ensure_ascii=False)};window.FALAS={json.dumps(F, ensure_ascii=False)};window.SEGS={json.dumps(S)}")
    print("takes", pg.evaluate("NTAKES()")); print(pg.evaluate("TAKELIST()")[:12])
    for i in range(len(D)):
        pg.evaluate(f"frame({i*6.0+OFF})"); pg.screenshot(path=f"/tmp/tm/{i:03d}.jpg", type="jpeg", quality=75)
    print("errs", errs[:5]); b.close()
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-pattern_type", "glob", "-i", "/tmp/tm/*.jpg", "-vf", "scale=480:-1,tile=5x6", "-frames:v", "1", out])
print("ok")
