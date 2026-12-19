# Longo de 20/12/2026 (~12 min): o monge de IA sem rosto que faturou US$ 213 mil em 90 dias, e o método MONKS em português.
# Fontes: vídeo "How This AI Influencer Made $213k in 90 Days" (Sabrina Ramonov, YouTube, 13/12/2026) e Reel dela de 19/12/2026
# (instagram.com/reel/DhJHAnFPVk0: 143 curtidas, 155 comentários; amostra de 38 comentários, ~97% "HEYGEN"). Pauta do Muse 19/12.
# Uso: python3 roteiro.py <pasta_saida>
import json, re, sys
from collections import Counter
HG = "c20/heygen-card.png"
GPT = "real/chatgpt-logo.svg"
IG = "instagram.png"
YT = "youtube.png"
CC = "real/capcut-logo.png"
EL = "real/elevenlabs.png"
R1, R2, R3, R4 = "c20/ref-OBdj83WWOvM.jpg", "c20/ref-UDmHUTI9PHw.jpg", "c20/ref-PKOxh9Kv2Hk.jpg", "c20/ref-8dVv8jCAO2k.jpg"
R = [
# ===== GANCHO 0:00-0:45 =====
("Esse monge tem dois milhões e meio de seguidores no Instagram. E ele não existe.", ["circle:"+R1+"|ele não é real"]),
("É um personagem feito com inteligência artificial. Sem câmera, sem estúdio, sem ninguém aparecendo.", ["igp:@monge.exemplo|2,5 mi|personagem de IA · uma frase calma por dia"]),
("E o criador por trás dele faturou duzentos e treze mil dólares brutos em noventa dias.", ["num:213|mil dólares|brutos em 90 dias, segundo Sabrina Ramonov|"+HG]),
("Em real, isso passa de um milhão de reais num trimestre.", ["sticker:maco-de-dinheiro.png|mais de R$ 1 milhão no trimestre"]),
("Quem destrinchou o método foi a Sabrina Ramonov, que tem mais de um milhão de seguidores.", ["pic:"+R1+"|Sabrina Ramonov · YouTube, 13/12"]),
("Ela postou o passo a passo ontem. E olha o que aconteceu nos comentários.", ["igc:8"]),
("Quase todo mundo escreveu uma palavra só: HeyGen. Pedindo o tutorial.", ["num:97|%|dos comentários lidos pediam o tutorial|"+IG]),
("Mais comentário do que curtida. Isso é gente querendo fazer, não só assistindo.", ["bench:o Reel da Sabrina · 19/12|curtidas|143|comentários|155|170|"]),
("E eu entendo. Porque a maior dor de quem quer crescer na internet é ter que aparecer.", ["maze:"+HG]),
("Vergonha, falta de tempo, medo do chefe ver. O personagem resolve as três.", ["slots:A DOR|vergonha;falta de tempo;medo do chefe ver"]),
("Hoje eu te mostro os cinco passos do método, com tela, do zero.", ["check:1-5|Mensagem;Rosto e voz originais;Roteiro simples;Movimento;Agendar"]),
("O erro número um que faz quase todo iniciante desistir.", ["stamp:ERRO NÚMERO 1|red"]),
("E a conta honesta: o que desses duzentos e treze mil é replicável, e o que é vitrine.", ["choice:o que é vitrine|o que dá pra copiar"]),
("No fim tem um roteiro pronto em português pra você copiar, de graça.", ["prod:"+GPT+"|roteiro pronto|grátis na descrição"]),
# ===== CTA 0:45-1:00 =====
("Se você quer usar IA pra ter um projeto paralelo que trabalha sem você aparecer, se inscreve agora.", ["sub:"]),
("Todo dia sai um vídeo desses, com o passo a passo. Bora pro primeiro.", ["week:"]),
# ===== CAP 1: o erro =====
("Capítulo um. O erro que trava todo mundo.", ["step:1|O erro número um"]),
("A Sabrina conta que perguntaram pro criador do monge o que ele queria ter sabido no começo.", ["photo:"+R1+"|a pergunta|o que você queria ter sabido?"]),
("A resposta dele coube em quatro palavras: roteiro simples performa melhor.", ["prompt:A LIÇÃO DO CRIADOR|Simple scripts perform best. Roteiro simples performa melhor."]),
("Só isso. O iniciante faz o contrário.", ["cut:"+HG+"|simples"]),
("Roteiro gigante, dez ideias no mesmo vídeo, e um visual novo todo dia.", ["phones:"+R2+";"+R3+";"+R4+"|roteiro gigante;dez ideias;visual novo"]),
("Aí ninguém lembra de quem é o perfil. E o algoritmo também não.", ["nodes:Visual muda;Ninguém reconhece;Ninguém volta;Perfil morre"]),
("Então a regra que você vai levar daqui é: um personagem, uma ideia, um roteiro simples.", ["docassets:A REGRA|um personagem;uma ideia;um roteiro simples|"+HG+";"+IG+";"+GPT]),
("Toda vez que travar, volta nessa regra.", ["sticker:cadeado-e-chave.png|volta na regra"]),
("E agora o mapa. Cinco letras: M, O, N, K, S. O método MONKS, monge em inglês.", ["menu:M de mensagem;O de original;N de roteiro;K de movimento;S de agendar"]),
# ===== CAP 2: M = mensagem =====
("Capítulo dois. M de mensagem.", ["step:2|M · Mensagem"]),
("Antes de rosto, antes de voz, antes de ferramenta, o personagem precisa de uma mensagem.", ["layers:"+R1]),
("O monge tem uma só. Calma. Uma frase sábia, curta, que acalma quem está ansioso.", ["photo:"+R1+"|a mensagem do monge|calma, em uma frase"]),
("Repara que não é um assunto. É um sentimento que a pessoa quer sentir de novo.", ["vs:um assunto|um sentimento"]),
("Por isso ela volta todo dia. E por isso ela segue.", ["igp:@monge.do.escritorio|0 → 1.000|a mesma frase calma, todo dia"]),
("Pra achar a sua, responde três perguntas.", ["slots:3 PERGUNTAS|quem eu ajudo?;o que essa pessoa sente?;o que ela quer sentir?"]),
("Exemplo: eu ajudo quem trabalha em escritório. Ela sente que está atrasada. Ela quer sentir que ainda dá tempo.", ["nodes:CLT cansado;Se sente atrasado;Quer sentir que dá tempo;Mensagem pronta"]),
("Pronto. Essa é a mensagem do personagem. Ele só fala disso.", ["stamp:SÓ FALA DISSO|lime"]),
("Agora pede ajuda pro ChatGPT pra lapidar.", ["gpt:Eu quero criar um personagem de IA para Instagram. Ele ajuda quem trabalha em escritório e se sente atrasado. Me dá 5 ideias de personagem com uma mensagem de uma frase cada.|1. O Monge do Escritório: \"Você não está atrasado. Está cansado.\"\n2. A Avó Sábia: \"Ninguém lembra do seu prazo daqui a um ano.\"\n3. O Velho Pescador: \"Peixe grande não morde com pressa.\"\n…"]),
("Olha que ele já devolve personagens com cara de algo que você reconhece. Avó, monge, pescador.", ["grid:"+GPT+";"+HG+";"+IG+";"+YT]),
("O truque é esse: personagem que parece alguém que você já conhece, falando uma coisa que você precisa ouvir.", ["choice:personagem esquisito|alguém que você já conhece"]),
("Escolhe um. Só um. Os outros você guarda.", ["folder:personagens|01-monge-do-escritorio.md;02-avo-sabia.md;03-pescador.md"]),
("Quer ver como isso muda de nicho pra nicho? Três exemplos rápidos.", ["slots:MESMA REGRA, OUTRO NICHO|finanças;fitness;carreira"]),
("Finanças: um avô que fala de dinheiro sem economês. A mensagem é: guardar pouco já é guardar.", ["prod:"+GPT+"|avô das finanças|guardar pouco já é guardar"]),
("Fitness: uma treinadora durona e carinhosa. A mensagem é: dez minutos hoje vale mais que uma hora nunca.", ["num:10|minutos|hoje valem mais que uma hora nunca|"+IG]),
("Carreira: um ex-chefe arrependido, contando o que ninguém te conta na empresa.", ["photo:"+R4+"|o ex-chefe arrependido|o que ninguém te conta"]),
# ===== CAP 3: O = original =====
("Capítulo três. O de rosto e voz originais.", ["step:3|O · Rosto e voz"]),
("Avatar é um rosto que fala o seu roteiro. A Sabrina compara com fantasia de mascote de time.", ["icon:"+HG+"|avatar|um rosto que fala o seu roteiro"]),
("É sempre a mesma fantasia, jogo após jogo. Mesmo se a pessoa dentro mudar, você sabe quem é.", ["film:"+R1+"|SEMPRE A MESMA FANTASIA"]),
("Então: mesmo rosto, mesma voz, mesmo visual. Sempre.", ["check:1-3|Mesmo rosto;Mesma voz;Mesmo visual"]),
("No HeyGen, você clica em criar avatar. E tem três caminhos.", ["hg:avatar"]),
("Pode ser uma foto, um vídeo seu, ou um rosto criado do zero por descrição.", ["hg:avatar|Foto"]),
("Pra personagem, o caminho é o da descrição. Você escreve como ele é.", ["hg:rosto"]),
("Monge sereno, setenta anos, manto laranja, luz suave. E ele te dá opções.", ["hg:rosto|Monge sereno de 70 anos, manto laranja, luz suave de templo, olhar acolhedor, sorriso leve."]),
("Escolhe a que passa a sensação da mensagem. Não a mais bonita. A mais certa.", ["choice:a mais bonita|a que passa a mensagem"]),
("Dica que pouca gente dá: salva essa imagem e a descrição num arquivo. Esse é o documento do personagem.", ["prompt:FICHA DO PERSONAGEM|Nome, idade, roupa, luz, cenário, jeito de falar. Copia igual toda vez. É isso que mantém o rosto o mesmo."]),
("Agora a voz. Robótica mata o personagem em dois segundos.", ["hg:voz"]),
("Escuta umas cinco vozes com o mesmo texto e escolhe a que combina com a idade e o jeito dele.", ["hg:voz|Narrador · quente"]),
("Um teste rápido pra escolher: fecha o olho e escuta. A voz parece de alguém que diria essa frase na vida real?", ["sticker:lupa.png|fecha o olho e escuta"]),
("E se quiser, dá pra usar uma voz clonada, até a sua, desde que você tenha o direito sobre ela.", ["prod2:"+HG+"|voz pronta do HeyGen|"+EL+"|voz clonada"]),
("E o medo de todo mundo: e se o público odiar que é IA?", ["maze:"+IG]),
("A Sabrina passou por isso. Ela perdeu a voz e ficou uma semana sem gravar.", ["photo:"+R1+"|uma semana sem voz|ela testou o próprio avatar"]),
("Usou o avatar dela, com chapéu, e com a etiqueta de IA ligada.", ["toggle:IA"]),
("Em uma semana, os vídeos de avatar passaram de dois milhões de visualizações. Um deles, mais de setecentas mil.", ["bench:visualizações em 1 semana (Sabrina)|um vídeo|700|a semana|2000|2200| mil"]),
("E segundo ela, a etiqueta de IA não mudou nada nas views.", ["stamp:ETIQUETA NÃO DERRUBOU|red"]),
("Então marca como IA. É honesto, a plataforma pede, e não te pune.", ["docassets:MARQUE COMO IA|Instagram;YouTube;TikTok|"+IG+";"+YT+";"+CC]),
# ===== CAP 4: N = roteiro =====
("Capítulo quatro. N de roteiro na mosca.", ["step:4|N · Roteiro"]),
("É aqui que a maioria trava. E é aqui que o monge ganha.", ["cut:"+GPT+"|roteiro"]),
("Roteiro é só o texto que o avatar vai falar. E ele tem que parecer mensagem pra um amigo, não discurso.", ["vs:discurso de formatura|mensagem pra um amigo"]),
("Frase curta, palavra simples, direto ao ponto.", ["slots:O ROTEIRO|frase curta;palavra simples;direto ao ponto"]),
("A Sabrina dá uma estrutura de três partes que eu achei perfeita.", ["nodes:Gancho na 1ª linha;Uma ideia só;Uma pergunta no fim"]),
("Primeira linha é gancho. Se não prender ali, o resto não existe.", ["num:1|linha|pra prender ou perder a pessoa|"+IG]),
("Depois, uma ideia só. Não duas.", ["sticker:lupa.png|uma ideia só"]),
("E no fim, uma pergunta. Porque pergunta vira comentário, e comentário vira alcance.", ["nodes:Pergunta no fim;Comentário;Alcance;Seguidor novo"]),
("Olha um exemplo pro nosso monge do escritório.", ["hg:roteiro"]),
("Você não está atrasado. Está cansado. Respira e faz uma coisa só hoje. Qual vai ser?", ["prompt:ROTEIRO DE 4 FRASES|Você não está atrasado. Está cansado. Respira e faz uma coisa só hoje. Qual vai ser?"]),
("Quatro frases. Gancho, ideia, pergunta. Doze segundos de vídeo.", ["num:12|segundos|de vídeo, com 4 frases|"+HG]),
("E o teste que ela ensina: lê em voz alta. Se faltar fôlego, está longo. Corta.", ["check:1-3|Leu em voz alta?;Faltou fôlego? Corta;Sobrou uma ideia só?"]),
("Os três erros de roteiro que eu mais vejo: começar com bom dia, explicar demais e terminar sem pergunta.", ["check:1-3|Começar com bom dia;Explicar demais;Terminar sem pergunta"]),
("Bom dia não é gancho. Gancho é uma frase que a pessoa sente que foi escrita pra ela.", ["vs:Bom dia, pessoal!|Você não está atrasado."]),
("Pra não travar nunca mais, usa o ChatGPT com um pedido fixo.", ["gpt:Escreve 10 roteiros para o Monge do Escritório. Cada um com: gancho na primeira linha, uma ideia só, uma pergunta no fim. Máximo 4 frases. Linguagem de mensagem para um amigo.|1. \"Seu chefe não lembra do erro de ontem. Por que você ainda lembra?\"\n2. \"Descansar também é produzir. Quando foi a última vez?\"\n…"]),
("Dez roteiros de uma vez. É uma semana e meia de personagem com um pedido só.", ["lista:10 roteiros|Seu chefe não lembra do erro de ontem…;Descansar também é produzir…;Você não está atrasado…;Ninguém lembra do seu prazo daqui a um ano…;Fazer pouco todo dia ainda é fazer…;…"]),
("Esse pedido completo, em português, está no link da descrição. É só copiar.", ["pin:"]),
("Volta no HeyGen, cola o roteiro, escolhe a voz e clica em gerar.", ["hg:roteiro|Seu chefe não lembra do erro de ontem. Por que você ainda lembra?"]),
("Em poucos minutos o vídeo está pronto.", ["hg:gerando|72"]),
# ===== CAP 5: K = movimento =====
("Capítulo cinco. K de manter em movimento.", ["step:5|K · Movimento"]),
("Encarar o mesmo rosto falando por um minuto cansa.", ["photo:"+HG+"|rosto parado|cansa em segundos"]),
("Pensa no jornal da TV. Eles cortam do apresentador pra imagem e voltam. É isso que segura você.", ["pic:"+R2+"|o corte para a imagem segura a atenção"]),
("Essas imagens extras têm nome: B-roll.", ["hg:broll"]),
("Templo, chuva na janela, uma vela acesa. Dois ou três cortes por vídeo bastam.", ["fan:"+R1+";"+R3+";"+R4]),
("E de onde vêm essas imagens? Você pode gerar no próprio ChatGPT, com o mesmo clima do personagem.", ["gpt:Gera uma imagem vertical de chuva na janela de um templo, luz de vela, tons laranja, sem pessoas.|Pronto. Imagem vertical 9:16 gerada, tons laranja e luz de vela, sem pessoas, combinando com o monge."]),
("Regra simples: o B-roll repete as cores do personagem. Laranja do manto, luz de vela, madeira.", ["cores:"]),
("Mas tem uma pegadinha. Movimento não é deixar o vídeo poluído.", ["choice:vídeo poluído|movimento com calma"]),
("O monge é um rosto, uma voz e uma mensagem simples. Só isso. E bombou.", ["duo:"+R1+"|o monge|"+HG+"|rosto, voz e mensagem"]),
("O criador diz que vídeo de mensagem primeiro é o que conecta.", ["prompt:MENSAGEM PRIMEIRO|A tecnologia serve a mensagem. Nunca distrai dela."]),
("Então, se você quiser editar no CapCut, legal. Mas não precisa pra começar.", ["prod2:"+CC+"|CapCut: opcional|"+HG+"|HeyGen: o suficiente"]),
("Baixa o vídeo pronto e vamos para o último passo, que é o que faz ele trabalhar sozinho.", ["hg:baixar"]),
# ===== CAP 6: S = agendar =====
("Capítulo seis. S de agendar.", ["step:6|S · Agendar"]),
("Aqui o personagem passa a postar enquanto você dorme.", ["agenda:08:00;18:00"]),
("A regra é aparecer todo dia, no mesmo horário. Consistência é o que transforma estranho em seguidor.", ["week:7"]),
("Você grava dez de uma vez no domingo e deixa a semana inteira agendada.", ["conta:O domingo do personagem|roteiros no ChatGPT=10;vídeos no HeyGen=10;posts agendados=2 por dia;sua semana=livre"]),
("A Sabrina usa uma ferramenta de agendamento ligada ao ChatGPT. Eu uso o meu próprio agendador. Tanto faz.", ["dialog:Agendar|Postar no Instagram, no TikTok e no YouTube Shorts às 08:00"]),
("O importante é: o vídeo sai sem você abrir o celular.", ["phones:"+IG+";"+YT+";"+CC+"|Instagram;Shorts;TikTok"]),
("E a legenda? Também sai do ChatGPT, com a mesma pergunta do fim do vídeo.", ["gpt:Escreve a legenda desse vídeo do Monge do Escritório em 2 linhas, terminando com a mesma pergunta do vídeo, e 3 hashtags.|Seu chefe não lembra do erro de ontem.\nPor que você ainda lembra? 🙏\n#carreira #ansiedade #calma"]),
("Horário: escolhe dois por dia e não muda mais. O seguidor aprende quando o personagem aparece.", ["agenda:12:00;20:00"]),
("E tem uma segunda camada de dinheiro que ela mostra.", ["sticker:moedas.png|a segunda camada"]),
("Automação de mensagem direta. A pessoa comenta uma palavra e recebe o link sozinha.", ["nodes:Comenta a palavra;Recebe o link na DM;Vira lista;Vira venda"]),
("É exatamente o que você viu nos comentários dela: a palavra HeyGen, repetida, virando fila.", ["igc:6"]),
("Ela diz que um único Reel com essa automação trouxe cento e vinte mil dólares de receita recorrente por ano.", ["num:120|mil dólares|por ano, de 1 Reel com automação de DM|"+IG]),
# ===== CAP 7: a conta honesta =====
("Capítulo sete. A conta honesta.", ["step:7|A conta honesta"]),
("Duzentos e treze mil dólares é bruto. Não é lucro.", ["vs:faturamento bruto|lucro no bolso"]),
("E é o número do melhor caso, de um perfil com dois milhões e meio de seguidores.", ["bench:seguidores (o monge x um perfil novo)|perfil novo|0|o monge|2.5|2.8| mi"]),
("A Sabrina não detalha de onde vem cada dólar. Então não dá pra prometer esse número pra ninguém.", ["sticker:lupa.png|ninguém detalhou a origem"]),
("O que é replicável? O método. Mensagem, rosto, roteiro, movimento e agenda.", ["menu:Mensagem;Rosto e voz;Roteiro;Movimento;Agenda"]),
("O que é vitrine? O número. Ele mostra que dá, não que vai dar pra você em noventa dias.", ["choice:o número é promessa|o número é prova de que dá"]),
("Pensa assim: dois milhões e meio de seguidores não nasceram em noventa dias. O faturamento veio em cima de um público que já existia.", ["nodes:Público construído;Confiança;Produto;Faturamento"]),
("Pra você, a meta dos primeiros noventa dias não é dinheiro. É achar a mensagem que faz as pessoas voltarem.", ["choice:meta: faturar em 90 dias|meta: achar a mensagem que prende"]),
("E tem custo. Ferramenta de avatar cobra por minuto de vídeo nos planos maiores.", ["custo:"]),
("Por isso começa pequeno: um vídeo por dia, doze segundos, mesma fantasia.", ["slots:COMEÇA ASSIM|1 vídeo por dia;12 segundos;mesmo personagem"]),
("E o risco de plataforma: perfil novo postando muito, link repetido e conteúdo copiado chamam atenção.", ["check:1-3|Sem rajada de posts;Sem link repetido;Sem copiar viral alheio"]),
("Eu aprendi isso na prática: perfil que posta demais de uma vez parece robô pra plataforma.", ["dialog:Atenção|Sua conta está com atividade fora do comum. Confirme que você é humano."]),
("Então cresce o volume aos poucos. Um por dia na primeira semana, dois depois.", ["cresce:"]),
("Personagem original, mensagem sua, e etiqueta de IA ligada. Assim você joga o jogo limpo.", ["toggle:IA ligado"]),
("E uma coisa que pouca gente fala: o personagem é seu ativo. Se um dia você quiser, ele vira produto, vira curso, vira parceria.", ["docassets:O PERSONAGEM VIRA|produto;curso;parceria|"+HG+";"+GPT+";"+IG]),
("Mas só depois que ele tiver público. Nunca antes.", ["vs:vender antes do público|vender depois da confiança"]),
# ===== CAP 8: versão brasileira =====
("Capítulo oito. Como eu faria isso no Brasil, começando amanhã.", ["step:8|A versão brasileira"]),
("O monge funciona lá fora porque é universal. Aqui, eu iria num personagem com sotaque de casa.", ["vs:monge universal|personagem com cara de Brasil"]),
("A avó mineira que dá conselho de dinheiro. O porteiro filósofo. O técnico de futebol que fala de carreira.", ["trio:avó mineira=conselho de dinheiro;porteiro filósofo=calma no caos;técnico de futebol=carreira"]),
("Cada um com uma mensagem só, e um público que se reconhece nele.", ["docassets:3 PERSONAGENS BR|avó mineira: dinheiro;porteiro filósofo: calma;técnico: carreira|"+HG+";"+IG+";"+GPT]),
("Dia um: mensagem e personagem no ChatGPT. Uma hora.", ["gpt:Cria a ficha de uma avó mineira que dá conselho de dinheiro. Nome, idade, roupa, cenário, jeito de falar e 3 frases típicas.|Dona Cida, 74 anos, avental florido, cozinha de fogão a lenha.\nFala devagar, chama todo mundo de \"meu filho\".\n\"Meu filho, dinheiro que não tem nome some.\""]),
("Dia dois: rosto e voz no HeyGen, e os dez primeiros roteiros.", ["hg:voz|Calma · grave"]),
("Dia três: gera os vídeos e agenda a semana.", ["agenda:07:30;19:30"]),
("Do dia quatro ao dia dez, você só responde comentário. É aí que você descobre o que o público quer ouvir.", ["comment:seguidora|Monge, hoje eu precisava muito ouvir isso. Faz um sobre medo de pedir demissão?|exemplo de comentário · dia 5"]),
("Cada comentário desses é o roteiro de amanhã. O público escreve a pauta pra você.", ["nodes:Comentário;Vira pergunta;Vira roteiro;Vira vídeo"]),
("E aí entra o critério dos sete dias.", ["num:7|dias|pra saber se o personagem tem futuro|"+HG]),
("Depois de uma semana postando, olha um número só: quantas pessoas comentaram ou mandaram salvar.", ["metrica:"]),
("Se tem gente respondendo a pergunta do fim, o personagem pegou. Continua.", ["stamp:PEGOU, CONTINUA|lime"]),
("Se ninguém respondeu, não muda o rosto. Muda a mensagem. E testa mais sete dias.", ["nodes:Ninguém respondeu;Mantém o rosto;Troca a mensagem;Mais 7 dias"]),
("Por que não muda o rosto? Porque o rosto é a fantasia. Se trocar, você zera o reconhecimento que já construiu.", ["film:"+R4+"|NÃO TROCA A FANTASIA"]),
("E não desiste quando as views estão baixas. A Sabrina fala isso com todas as letras: é aí que quase todo mundo larga.", ["photo:"+R1+"|views baixas|é quando quase todo mundo desiste"]),
("O primeiro vídeo vai sair meio tosco. Posta mesmo assim. O próximo sai melhor.", ["fan:"+R2+";"+R4+";"+R1]),
# ===== FECHAMENTO =====
("Então, resumindo o método do monge.", ["monks:"]),
("Mensagem: um sentimento, numa frase.", ["icon:"+GPT+"|M · mensagem|um sentimento numa frase"]),
("Original: mesmo rosto, mesma voz, mesmo visual.", ["icon:"+HG+"|O · original|a mesma fantasia sempre"]),
("Roteiro: gancho, uma ideia e uma pergunta.", ["term:gancho na 1ª linha;uma ideia só;pergunta no fim;máximo 4 frases"]),
("Movimento: dois ou três cortes, sem poluir.", ["film:"+R3+"|DOIS OU TRÊS CORTES"]),
("E agenda: todo dia, mesmo horário, postando enquanto você dorme.", ["sticker:calendario.png|posta enquanto você dorme"]),
("O roteiro pronto e a ficha do personagem estão no link da descrição e no comentário fixado. De graça.", ["prod:"+HG+"|ficha + 10 roteiros|link na descrição"]),
("Me conta aqui embaixo: que personagem você criaria pro seu nicho?", ["like:"]),
("Se esse vídeo te deu a ideia do seu projeto paralelo, deixa o like e se inscreve.", ["sub:2"]),
("Amanhã tem mais. Valeu, e até lá.", ["icon:"+IG+"|até amanhã|todo dia um vídeo novo"]),
]
VOZ = {"HeyGen": "Rei Djen", "Instagram": "Ínstagram", "MONKS": "Mónks", "Sabrina Ramonov": "Sabrína Ramônov", "Sabrina": "Sabrína",
       "ChatGPT": "Chat G P T", "B-roll": "Bi Ról", "CapCut": "Quép Cât", "TikTok": "Tic Tóc", "YouTube": "Iutúbi", "Shorts": "Chórts",
       "Reel": "Ríl", "IA": "I A", "DM": "D M", "views": "viús", "like": "láique", "link": "línk", "K": "Kei", "S": "Ésse", "M": "Ême", "N": "Ene",
       "O de": "Ó de", "Pro": "Pró"}
RICOS_EXTRA = {"cores", "cresce", "metrica", "monks", "lista", "trio", "custo", "hg", "igp", "igc", "gpt", "agenda", "bench", "conta", "comment"}
if __name__ == "__main__":
    out = sys.argv[1]
    falas = [f for f, _ in R]; beats = [b for _, b in R]
    voz = []
    for f in falas:
        for a, b in VOZ.items(): f = re.sub(r"(?<![\wÀ-ú])" + re.escape(a) + r"(?![\wÀ-ú])", b, f)
        voz.append(f)
    json.dump(falas, open(f"{out}/falas_tela.json", "w"), ensure_ascii=False)
    json.dump(voz, open(f"{out}/falas.json", "w"), ensure_ascii=False)
    json.dump(beats, open(f"{out}/beats.json", "w"), ensure_ascii=False)
    w = sum(len(f.split()) for f in falas)
    print(len(falas), "falas", w, "palavras", f"~{w/2.95/60:.1f} min")
    flat = [b for bs in beats for b in bs]
    rep = [b for b, n in Counter(flat).items() if n > 1]
    texto = sum(1 for b in flat if b.split(":")[0] in ("big", "stamp"))
    print(f"TRAVA: {len(rep)} beats repetidos, texto puro {texto} ({texto/len(flat):.0%})")
    for b in rep: print("  repetido:", b)
    RICOS = {"chat","prompt","model","download","dialog","term","folder","menu","toggle","pin","catalog","grid","icon","circle","film","maze","plans","fan","phones","layers","docassets","nodes","choice","slots","pic","photo","duo","cut","sticker","strip","sub","like","curve","palette","num","table","artifact","dock","perms","muse","prod","prod2","check"} | RICOS_EXTRA
    t, mins = 0.0, {}
    for f, bs in zip(falas, beats):
        m = int(t // 60); mins.setdefault(m, []).extend(b.split(":")[0] for b in bs); t += len(f.split()) / 2.95 + 0.12
    ruins = []
    for m, ts in sorted(mins.items()):
        ricos = [x for x in ts if x in RICOS]; big = ts.count("big"); stamp = ts.count("stamp"); cut = ts.count("cut")
        ok = len(ricos) / len(ts) >= 0.7 and big <= 1 and stamp <= 1 and len(set(ricos)) >= 4
        if not ok: ruins.append(m)
        print(f"  min {m:02d}: {len(ts)} beats, ricos {len(ricos)/len(ts):.0%}, tipos {len(set(ricos))}, big {big}, stamp {stamp}, cut {cut} {'ok' if ok else 'REPROVADO'}")
    print("PADRÃO DO CLIPE:", "APROVADO" if not ruins and not rep else f"REPROVADO nos minutos {ruins} / repetidos {len(rep)}")
