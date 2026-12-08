# Clipe de teste de 90 s (08/12): Claude "Instalar como app". Uso: python3 r90.py <pasta_saida>
import json, re, sys
from collections import Counter
P = "PEDIDO AO CLAUDE · APP|Cria um app que lê meus e-mails, separa por urgência e escreve o rascunho da resposta"
R = [
("O Claude acabou de ganhar um botão que transforma uma conversa num app de verdade no seu computador.", ["dock:Triagem de e-mails|abre"]),
("Sem programar, sem chave de API e sem pagar nada a mais.", ["cut:clawd-pulando.png|sem código"]),
("E hoje a Intuit colocou o QuickBooks dentro do Claude. Ele virou central de apps.", ["nodes:Claude;QuickBooks;Seu trabalho", "icon:claude.png|central de apps|"]),
("Fica até o final, que eu te mostro o passo a passo em cinco minutos.", ["num:5|min|pro seu primeiro app|"]),
("Passo um. Abre o Claude no computador, o app de desktop. Se não tem, baixa no site oficial.", ["download:"]),
("Passo dois. Descreve o app que você quer, do jeito que você fala.", [f"prompt:{P}"]),
("Por exemplo: um app que lê seus e-mails, separa por urgência e já escreve o rascunho da resposta.", ["slots:O APP FAZ|lê os e-mails;separa por urgência;escreve o rascunho"]),
("Esse é o exemplo que a própria Anthropic mostra.", ["icon:anthropic.png|o exemplo oficial|"]),
("Passo três. O Claude monta o app ali do lado da conversa. Você testa, clica, vê se faz o que pediu.", ["artifact:Triagem de e-mails|teste"]),
("Não gostou de alguma coisa? Pede pra mudar. Botão maior, outra cor, um filtro por cliente.", ["chat:Deixa o botão maior e acrescenta um filtro por cliente|Pronto. Atualizei o app com o filtro ✓"]),
("Passo quatro, o pulo do gato. Clica nos três pontinhos do artefato e escolhe instalar como app.", ["artifact:Triagem de e-mails|instalar"]),
("Pronto. O app aparece no Dock do Mac, ou no menu iniciar do Windows, com ícone e janela próprios.", ["dock:Triagem de e-mails|instala"]),
("E ele faz coisa que site não faz: Notificação, barra de menu e atalho de teclado.", ["perms:Notificações;Barra de menu;Atalho de teclado"]),
("Cada permissão você aprova uma por uma. Pra mexer nos seus arquivos, ele pede de novo.", ["perms:Acesso aos seus arquivos|Pede de novo a cada atualização"]),
("E quando você melhora o artefato, o app atualiza sozinho.", ["nodes:Artefato;Atualiza;App", "chat:Muda a cor do botão pra laranja|Atualizei o artefato ✓ O app instalado já mudou"]),
("Agora, três detalhes antes de você sair correndo.", ["stamp:3 DETALHES|lime"]),
("Um. Está em beta e libera nos planos de assinatura do Claude.", ["plans:todos"]),
("Dois. Só funciona no Mac e no Windows. Celular e Linux, ainda não.", ["choice:celular e Linux|Mac e Windows"]),
("Três. O uso conta no limite do seu plano.", ["sticker:moedas.png|conta no limite", "model:Opus 5.5"]),
("Resumindo: descreve, testa, ajusta e instala.", ["slots:4 PASSOS|descreve;testa;ajusta;instala"]),
("Comenta aqui qual app você vai criar primeiro. O melhor vira vídeo.", ["chat:Vou criar um app que…|Comenta aqui embaixo 👇"]),
("E se inscreve, porque aqui sai um tutorial de IA todo santo dia.", ["sub:"]),
]
if __name__ == "__main__":
    out = sys.argv[1]
    falas = [f for f, _ in R]; beats = [b for _, b in R]
    json.dump(falas, open(f"{out}/falas90_tela.json", "w"), ensure_ascii=False, indent=0)
    json.dump(beats, open(f"{out}/beats90.json", "w"), ensure_ascii=False, indent=0)
    voz = [f.replace("QuickBooks", "Quick Books").replace("API", "A P I") for f in falas]
    json.dump(voz, open(f"{out}/falas90.json", "w"), ensure_ascii=False, indent=0)
    w = sum(len(f.split()) for f in falas); print(len(falas), "falas", w, "palavras", f"~{w/3.36:.0f} s a 1.2")
    flat = [b for bs in beats for b in bs]
    rep = [b for b, n in Counter(flat).items() if n > 1]
    print("repetidos:", rep)
    RICOS = {"chat","prompt","model","download","dialog","term","folder","menu","toggle","pin","catalog","grid","icon","circle","film","maze","plans","fan","phones","layers","docassets","nodes","choice","slots","pic","photo","duo","cut","sticker","strip","sub","like","curve","palette","num","table","bars","flip","buy","artifact","dock","perms"}
    ts = [b.split(":")[0] for b in flat]
    for m in range(0, 2):
        part = ts[m*len(ts)//2:(m+1)*len(ts)//2]; ric = [x for x in part if x in RICOS]
        print(f"bloco {m}: ricos {len(ric)/len(part):.0%}, tipos {len(set(ric))}, big {part.count('big')}, stamp {part.count('stamp')}")
