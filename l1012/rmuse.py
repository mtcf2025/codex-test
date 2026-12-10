# Reel vertical de teste (08/12): Muse da Meta, 3 coisas de graça + por que a Meta libera. Uso: python3 rmuse.py <pasta>
# Outlier: "+ Money" (YuOEGJ7D7Kk), 8 mil views com 93 inscritos (86x). Referência de modelagem: Reel DgpvBO5C74S (Rafael Mello).
import json, sys
from collections import Counter
R = [
("Três coisas que o Muse consegue fazer de graça, e que talvez você ainda não saiba.",
 ["cut:muse/muse-acenando.png|de graça", "muse:gratis|muse/muse-joinha.png"], "3 coisas que o Muse|faz de graça"),
("E no final eu te conto por que a Meta está liberando isso sem cobrar nada.",
 ["icon:muse/meta-3d.png|Meta|liberou de graça"], "Por que a Meta|está dando de graça?"),
("Primeiro, ele edita. Você manda os takes brutos, do jeito que gravou.",
 ["muse:edita|muse/muse-notebook.png"], "1. Ele edita|seus takes brutos"),
("E ele devolve o vídeo pronto, com cortes, legenda, música e inserções.",
 ["slots:O VÍDEO VOLTA COM|cortes;legenda;música;inserções"], "Cortes, legenda,|música e inserções"),
("Segundo, ele analisa os Reels que você salvou.",
 ["muse:salvos|muse/muse-detetive.png"], "2. Ele analisa|seus salvos"),
("E transforma tudo em ideias e num roteiro completo, pronto pra gravar.",
 ["muse:roteiro|muse/muse-lendo.png"], "E cria o roteiro|completo"),
("Terceiro, e esse é o melhor: ele funciona dentro do próprio Instagram.",
 ["muse:dm"], "3. Dentro do próprio|Instagram"),
("Achou um Reel que viralizou? Manda direto pro Muse, pelo direct.",
 ["nodes:Instagram;Direct;Muse"], "Manda direto|pro Muse"),
("É só tocar em compartilhar, escolher o Muse na lista e enviar.",
 ["slots:3 TOQUES|compartilhar;escolher o Muse;enviar"], "Compartilhar,|Muse, enviar"),
("E pede uma versão com o seu estilo. Ele estuda o gancho, o ritmo e a trilha.",
 ["muse:resposta|muse/muse-pensando.png"], "E ele adapta|pro seu estilo"),
("Agora, por que a Meta está dando tudo isso de graça?",
 ["cut:muse/muse-surpreso.png|por quê?"], "Por que|de graça?"),
("Primeiro motivo: tirar você do ChatGPT e do Claude.",
 ["choice:ChatGPT e Claude|Muse da Meta"], "1. Tirar você do|ChatGPT e do Claude"),
("Segundo: criar o hábito. Quanto mais você usa, mais difícil fica sair.",
 ["slots:O HÁBITO|testa;usa todo dia;não sai mais"], "2. Criar|o hábito"),
("Terceiro: você gosta, indica pros amigos, e o Muse cresce no boca a boca.",
 ["cut:muse/muse-megafone.png|boca a boca"], "3. Você|indica"),
("Só fica de olho: o grátis tem limite de uso, e pra usar mais tem assinatura.",
 ["sticker:moedas.png|tem limite"], "O grátis|tem limite"),
("Então testa agora, enquanto o uso grátis está generoso.",
 ["muse:gratis|muse/muse-foguete.png"], "Testa agora,|enquanto é grátis"),
("Se quiser aprender a fazer vídeos como esse, cem por cento com inteligência artificial e postados no piloto automático, comenta DORME que eu te mando o link.",
 ["cut:muse/muse-dormindo.png|comenta DORME", "muse:dorme|muse/muse-trofeu.png"], "Comenta|DORME"),
]
if __name__ == "__main__":
    out = sys.argv[1]
    falas = [f for f, _, _ in R]; beats = [b for _, b, _ in R]; tit = [t for _, _, t in R]
    voz = [f.replace("Muse", "Miúz").replace("ChatGPT", "Chat GPT").replace("Reels", "Ríls").replace("Reel", "Ríl") for f in falas]
    json.dump(falas, open(f"{out}/falasM_tela.json", "w"), ensure_ascii=False)
    json.dump(voz, open(f"{out}/falasM.json", "w"), ensure_ascii=False)
    json.dump(beats, open(f"{out}/beatsM.json", "w"), ensure_ascii=False)
    js = ("window.VERT=true;window.TITLES=" + json.dumps(tit, ensure_ascii=False) +
          ";window.MASCOTS=['muse/muse-acenando.png','muse/muse-pensando.png','muse/muse-comemorando.png']"
          ";window.CHARS=['muse/muse-apontando.png','muse/muse-foguete.png','muse/muse-comemorando.png']"
          ";window.FILL=['char','dashed'];window.NOWALL=true;")
    open(f"{out}/injM.js", "w").write(js)
    w = sum(len(f.split()) for f in falas); print(len(falas), "falas", w, "palavras", f"~{w/3.36:.0f} s a 1.2")
    flat = [b for bs in beats for b in bs]; print("repetidos:", [b for b, n in Counter(flat).items() if n > 1])
    ts = [b.split(":")[0] for b in flat]; print("big", ts.count("big"), "stamp", ts.count("stamp"), "tipos", len(set(ts)))
