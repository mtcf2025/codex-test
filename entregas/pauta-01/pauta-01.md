# Pauta 01: Vídeos na VPS (para validação do Manel)

Data: 08/12/2026, 10:30 UTC. Status: **tema PROVISÓRIO**. As transcrições dos 3 outliers não puderam ser baixadas (ver "Bloqueios"); o tema saiu de título, capa e desempenho, não do conteúdo falado.

## 1. Outliers (feed público do YouTube, 08/12 10:20 UTC)

Métrica: `score = views ÷ mediana de views dos 15 vídeos recentes do próprio canal`. Assim um canal de 86 mil inscritos compete em pé de igualdade com um de 1,75 milhão. Vídeo com poucas horas está subestimado pela métrica.

| Canal | Vídeo (3 mais recentes) | Views | Horas | Score |
|---|---|---|---|---|
| **LABS** | **Esqueça CLAUDE… Essa IA Cria Qualquer ESTILO de VÍDEO (GRÁTIS)** | 340.617 | 137 | **28,7x** |
| LABS | ANTIGRAVITY agora cria MOTIONS melhores que CLAUDE (GRÁTIS) | 26.816 | 12 | 2,3x |
| LABS | Como criar 80 vídeos SEM EDITAR em 20 minutos com CLAUDE | 10.646 | 92 | 0,9x |
| **Maestros da IA** | **Engenheiros da Anthropic Pararam de Construir Agentes de IA** | 44.043 | 33 | **5,4x** |
| Maestros | Não Deixe uma Youtuber IA Nervosa | 4.651 | 58 | 0,6x |
| Maestros | Conselho sincero para quem tem medo de perder o emprego para a IA | 7.613 | 88 | 0,9x |
| **Fabiano Carvalho Jr** | **Como Usar o Claude Ilimitado De Graça (7.4 Bilhões de Tokens GRÁTIS)** | 11.989 | 14 | **5,2x** |
| Fabiano | A reunião de equipe em que os 4 funcionários são agentes do Claude | 1.092 | 12 | 0,5x |
| Fabiano | O Claude agora liga o seu Meta Ads num agente que monta a sua loja | 319 | 11 | 0,1x |
| Rafa Voss | Conheça os APPS no CLAUDE: ATUALIZAÇÃO GIGANTE! | 122.077 | 285 | 1,7x (fora: o menor dos 4) |

**Os 3 escolhidos:** LABS 28,7x · Maestros 5,4x · Fabiano 5,2x.

## 2. Fusão e dores (provisório)

| Canal | O que o outlier vende | Dor do público |
|---|---|---|
| LABS | Vídeo animado em qualquer estilo, **grátis**, sem editar (capa: Antigravity + cartões de motion) | "Não sei editar e não posso pagar editor nem ferramenta cara" |
| Fabiano | Claude/IA **de graça**, sem limite (capa: "7,4 bilhões de tokens de graça") | "A assinatura de IA é cara e o limite acaba no meio do trabalho" |
| Maestros | Agentes "morreram": o que os engenheiros da Anthropic fazem agora (capa: "Os agentes morreram?") | "Estou aprendendo a coisa errada e vou ficar para trás" |

**Comum aos 3:** fazer mais com IA gastando zero (ou quase), do jeito que funciona agora.
**Tema fundido:** *Transformar um texto em vídeo animado sem editar e sem assinatura: um agente de IA desenha as cenas em HTML e renderiza quadro a quadro.* Responde às 3 dores: sem editar (LABS), sem pagar (Fabiano), método atual de skill em vez de "agente mágico" (Maestros).
**Prova real nossa (medida hoje):** clipe de 15 s com voz e render numa GPU alugada, **US$ 0,014**, 4,5 min de máquina.
**Recompensa grátis:** o nosso template de cena (HTML) + script de render, num repositório público, no comentário fixado e na descrição. Repositório a criar, com licença MIT, só com código nosso.

**Notícias de 24 h:** nada confirmado em fonte primária. A busca achou só terceiros: Skills over MCP em beta público no Claude, no fim de novembro/1º de dezembro; tutoriais "Antigravity grátis para motion". Precisa ser confirmado nos sites oficiais antes de citar no vídeo.

## 3. Títulos (10, até 90 caracteres)

1. Me dá 60 Segundos e Eu Te Mostro Como Fazer Vídeo Animado SEM EDITAR *(troca de tempo)*
2. Se Eu Tivesse Que Criar Vídeos Hoje Sem Gastar Nada, Eu Faria ISSO *(condicional)*
3. O Que Eu Faria Se Perdesse Meu Editor Amanhã (A IA Faz Tudo Por Centavos) *(contrafactual)*
4. Pare de Pagar Editor: Texto Vira Vídeo Animado em 3 Passos *(ultimato)*
5. A Verdade Que Ninguém Te Conta Sobre Fazer Vídeo Com IA DE GRAÇA *(verdade brutal)*
6. Por Que a Maioria Desiste de Fazer Vídeo com IA (E o Erro Nº 1) *(erro nº 1)*
7. Faça Vídeos Animados Melhor Que 99% dos Criadores, Sem Abrir Editor *(limiar)*
8. Meu Vídeo Custou US$ 0,01 e Ninguém Editou Nada (Resultado Honesto) *(prova/jornada)*
9. Você Não Precisa Saber Editar. Precisa Desse MÉTODO *(dor ressignificada, GaryVee)*
10. Me Dá 5 Minutos e Seu Próximo Vídeo Sai Pronto Sozinho *(troca de tempo)*

## 4. Capas (3, briefing para o ChatGPT do Manel)

Esta sessão não acessa o ChatGPT do Manel nem a foto âncora. Cada capa abaixo vai pronta para colar numa conversa separada, anexando: foto do Manel de camiseta preta lisa + a capa de referência + o logo oficial.

**Capa A: gramática "ferramenta gigante + cartões" (ref.: LABS, tmgwfcIcD0w)**
- Topo: palavra gigante **SEM EDITAR**, na largura toda.
- Centro: Manel, rosto grande, mãos cruzadas na frente, sério e confiante.
- Laterais: 4 cartões verticais com quadros REAIS do nosso clipe de 15 s (grafite, título branco, número coral).
- Prompt: "Recrie esta capa de referência com o meu rosto (foto anexa, camiseta preta lisa). Mantenha a composição: texto gigante no topo 'SEM EDITAR', eu no centro com as mãos cruzadas, sério e confiante, e 4 cartões verticais nas laterais usando as imagens anexas. Fundo escuro e limpo. 16:9."

**Capa B: gramática "pergunta provocativa + objetos quebrando" (ref.: Maestros, 7fUt20ytjUA)**
- Topo: **O EDITOR MORREU?** em 2 linhas (EDITOR em laranja).
- Centro e esquerda: telas de editor de vídeo caindo em dominó; Manel à direita, braços cruzados.
- Prompt: "Recrie a composição desta capa com o meu rosto: título em 2 linhas 'O EDITOR MORREU?', 'EDITOR' em laranja. Telas de um programa genérico de edição de vídeo caindo em dominó, rachadas. Eu à direita, de braços cruzados, camiseta preta lisa, expressão séria. Fundo escuro com brilho laranja. 16:9."

**Capa C: gramática "valor + de graça + logos na mão" (ref.: Fabiano, LhGhP1vxA8w)**
- Topo esquerdo: **US$ 0,01** · topo direito: **POR VÍDEO**, em selo verde.
- Centro: Manel segurando 2 cartões de app (logo oficial do Claude e um ícone de vídeo), olhando para a câmera.
- Fiscal: "US$ 0,01" é prova real (medimos US$ 0,014 no clipe de 15 s; arredondar para baixo seria inventar, então o texto certo é **"CENTAVOS"** ou "US$ 0,014").
- Prompt: "Recrie esta capa com o meu rosto: eu no centro, camiseta preta lisa, segurando dois cartões de app, um com o logo oficial do Claude (anexo) e outro com um ícone de claquete. Texto no topo: 'CENTAVOS' grande e 'POR VÍDEO' num selo verde. Fundo escuro com brilho verde. 16:9."

**Fiscal (antes de mostrar):** rosto inconfundivelmente do Manel; texto letra por letra; logos oficiais; nenhum número que não seja medido; leitura em 1 segundo.

## 5. Roteiro de 1 minuto ("me ensine algo")

Ensina: **como transformar um texto em vídeo animado sem editar, em 3 passos.**
Cada bloco = 3 s. [TELA] = o que aparece ao mesmo tempo.

| Tempo | Fala (voz Helio) | [TELA] |
|---|---|---|
| 0–3 | "Esse vídeo custou um centavo de dólar." | "US$ 0,014" gigante, número em coral |
| 3–6 | "E ninguém abriu um editor pra fazer ele." | Ícone de editor riscado, selo "SEM EDITAR" |
| 6–9 | "Se você trava porque não sabe editar..." | Kicker "A DOR", timeline de editor confusa |
| 9–12 | "...ou porque toda ferramenta boa é paga..." | Cartões de assinatura com "R$/mês" riscados |
| 12–15 | "...hoje eu te mostro o caminho que eu uso." | Folha de quadros do nosso clipe |
| 15–18 | "Passo um: o texto vira cena." | "1" coral + "TEXTO → CENA" |
| 18–21 | "Você pede pro agente de IA desenhar cada cena em HTML, igual um site." | Código HTML virando a tela grafite |
| 21–24 | "Passo dois: a IA narra." | "2" coral + forma de onda da voz |
| 24–27 | "Uma voz de IA lê o roteiro e marca o tempo de cada frase." | Legenda acendendo palavra por palavra |
| 27–30 | "Passo três: render quadro a quadro." | "3" coral + quadros empilhando |
| 30–33 | "Um navegador tira uma foto de cada quadro..." | Contador de quadros 0 → 352 |
| 33–36 | "...e junta tudo com o áudio num MP4." | Ícone MP4 surgindo, barra de progresso |
| 36–39 | "Numa máquina alugada, isso leva 17 segundos." | "17 s" gigante |
| 39–42 | "E o template que eu uso, eu te dou de graça." | Selo "GRÁTIS" + ícone do GitHub |
| 42–45 | "Está no comentário fixado e na descrição." | Seta para baixo, "COMENTÁRIO FIXADO" |
| 45–60 | "Se você quer produzir conteúdo com IA sem depender de editor nem de assinatura cara, segue o canal: todo dia eu mostro um passo a passo novo de IA e produção de conteúdo, com número medido, não promessa." | Manel, handle @manoelthiago_, botão "SEGUIR" |

Contagem: ~150 palavras. Na voz Helio (ritmo medido hoje: cerca de 2,8 palavras/s), dá cerca de 55 a 60 s.

**Checagem dos fatos do roteiro:** "US$ 0,014" e "17 s de render" são medições de hoje (clipe de 15 s). "Um centavo" no gancho arredonda US$ 0,014 para baixo; a frase honesta é "Esse vídeo custou um centavo e meio de dólar" ou "menos de 2 centavos". **Ajustar antes de gravar.** "Sem assinatura" é verdade para o template e o render, mas a GPU é alugada (paga por segundo).

## Bloqueios
1. **Transcrições:** YouTube 429 para esta máquina; serviços públicos falharam. Rotas: (a) você cola as 3 transcrições; (b) você autoriza a chave de uma API de transcrição; (c) outra rota sua.
2. **Capas:** geração no seu ChatGPT. Ou você roda os 3 briefings, ou autoriza uma chave da OpenAI e me manda a foto âncora para eu gerar e fiscalizar.
3. **Notícias de 24 h:** confirmar em fonte primária antes de gravar.
