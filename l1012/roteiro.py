# Roteiro do longo VPS de 10/12/2026: Pare de criar agentes, crie skills. Cada linha: (fala, [beats]).
import json, re, sys
Y = "real/yt/"
LABS = ";".join(Y + x for x in ["canal-labs_rqsNCMo_R_Q.jpg", "canal-labs_XAy4qR8msG0.jpg", "canal-labs_tmgwfcIcD0w.jpg", "canal-labs_LzURZXJQhrM.jpg", "canal-labs_jva-WNYcHHc.jpg", "canal-labs_bZG4ggXvdvE.jpg", "canal-labs_3tViOaG8NV8.jpg", "canal-labs_ih2e18DR7BM.jpg"])
FAB = ";".join(Y + x for x in ["fabianocarvalhojr_iiojiWZukN0.jpg", "fabianocarvalhojr_LhGhP1vxA8w.jpg", "fabianocarvalhojr_66eVqpoA1Bs.jpg", "fabianocarvalhojr_3DvGmZH7x4s.jpg", "fabianocarvalhojr_eKGoxccxEOs.jpg", "fabianocarvalhojr__8kyKG-42GM.jpg", "fabianocarvalhojr__wBsJiQANbw.jpg", "fabianocarvalhojr_3xEPyTmdq_c.jpg"])
MAE = ";".join(Y + x for x in ["maestrosdaia_7fUt20ytjUA.jpg", "maestrosdaia_Ech1vDJjWAE.jpg", "maestrosdaia_t7tNh8saAiE.jpg", "maestrosdaia_guk52GYzEqI.jpg", "maestrosdaia_qj19tA1_bQI.jpg", "maestrosdaia_1Pi1Gcqwuuc.jpg", "maestrosdaia_9jwWtIxL0Kk.jpg", "maestrosdaia_cjZiO-R8mp0.jpg"])
RAFA = ";".join(Y + x for x in ["Orafavoss_yxl8YzE3rLM.jpg", "Orafavoss_rbn3a8WwZIY.jpg", "Orafavoss_jcmdrJtaf-U.jpg", "Orafavoss_LVq0yrhbUy0.jpg", "Orafavoss_B2YavPCPJsY.jpg", "Orafavoss_YBDj164W5Fw.jpg", "Orafavoss_oID1PzQGwI4.jpg", "Orafavoss_gNSnCDo55pg.jpg"])
CM, CF, CL = Y + "big_7fUt20ytjUA.jpg", Y + "big_iiojiWZukN0.jpg", Y + "big_rqsNCMo_R_Q.jpg"
TRES = ";".join([CM, CF, CL])
R = [
# ===== GANCHO 0:00-0:45 =====
("Os engenheiros da Anthropic, a empresa do Claude, subiram num palco e disseram: parem de construir agentes.", ["duo:barry.jpg|Barry Zhang|mahesh.jpg|Mahesh Murag"]),
("A palestra passou de um milhão e seiscentas mil visualizações. E muita gente entendeu tudo errado.", ["num:1,6|MI|views na palestra da Anthropic|talk.jpg"]),
("Porque eles não mandaram ninguém largar a IA. Mandaram colocar a energia em outra coisa.", ["circle:" + CM + "|a frase que assustou todo mundo"]),
("Uma pasta. Com um arquivo de texto dentro. É isso que eles chamam de skill.", ["folder:minha-primeira-skill|SKILL.md;exemplos/;modelos/"]),
("E essa pasta está fazendo gente comum resolver problema que antes custava um programador.", ["fan:" + TRES]),
("Teve gente achando celular perdido com um app que o Claude fez em minutos.", ["pic:" + CF + "|Fabiano Carvalho · 25 casos reais"]),
("Teve canal criando qualquer estilo de vídeo com uma skill grátis.", ["grid:" + LABS + "|Canal LABS|novo"]),
("Hoje eu junto os três vídeos de IA que mais bombaram nas últimas quarenta e oito horas num passo a passo só.", ["slots:O QUE VOCÊ LEVA HOJE|o que é skill;como criar;como testar;quando usar agente"]),
("Você vai sair daqui com a sua primeira skill funcionando. Em dez minutos.", ["check:3|entender a pasta;criar a primeira skill;testar lado a lado"]),
("E sem escrever uma linha de código. Nenhuma.", ["perms:Sem código;Sem programador;Sem API paga|Skill do Claude"]),
("Tem uma skill pronta e grátis no meu GitHub que cria skills por você.", ["artifact:criar-skill|baixar grátis"]),
("Mas antes, presta atenção no erro que faz noventa por cento das skills não funcionarem.", ["sticker:frigideira.png|o erro que quebra a skill"]),
# ===== CTA 0:45-1:00 =====
("Se você quer usar IA pra trabalhar menos e criar mais, todo dia, se inscreve agora no canal.", ["sub:"]),
("Aqui sai um tutorial desses todo santo dia, do zero, sem enrolação. Bora pro passo a passo.", ["week:"]),
# ===== CAP 1: a frase que assustou =====
("Capítulo um. A frase que assustou todo mundo que usa IA.", ["step:1|A frase que assustou"]),
("O título da palestra era uma ordem: não construa agentes, construa skills.", ["photo:talk.jpg|Don't Build Agents, Build Skills Instead|palestra da Anthropic"]),
("Quem falou foram dois engenheiros da Anthropic: Barry Zhang e Mahesh Murag, os criadores das skills do Claude.", ["icon:anthropic.png|Anthropic|a empresa do Claude"]),
("O Maestros da IA, que roda uma empresa com mais de cento e vinte agentes, levou um susto.", ["grid:" + MAE + "|Maestros da IA|5x"]),
("Se a Anthropic estivesse certa, eles teriam construído tudo errado.", ["maze:clawd-pulando.png"]),
("Então eles foram ver a palestra inteira. E o que eles acharam muda como você usa o Claude.", ["cut:clawd-detetive.png|o que ninguém viu"]),
("Antes, o plano da Anthropic era ter um agente pra cada área.", ["nodes:Pesquisa;Finanças;Marketing"]),
("Aí eles criaram o Claude Code, um agente feito pra programar.", ["icon:claude-code.png|Claude Code|o agente que programa"]),
("E veio a surpresa: ele servia pra muito mais coisa que código.", ["sticker:clawd-notebook.png|serve pra tudo"]),
("Escrever relatório, organizar pasta, montar planilha, fazer vídeo. O mesmo agente fazia tudo.", ["docassets:O MESMO AGENTE|relatório;planilha;vídeo;pesquisa|lupa.png;calendario.png;clawd-notebook.png"]),
("Então o que faltava não era outro agente. Era experiência.", ["big:faltava|experiência"]),
("E pra explicar isso, eles fizeram uma pergunta que eu nunca mais esqueci.", ["chat:Quem você quer fazendo o seu imposto de renda?|Um gênio de QI 300 ou um contador experiente?"]),
("O gênio teria que deduzir a lei inteira do zero. O contador já conhece o caminho.", ["choice:gênio de QI 300|contador experiente"]),
("Os agentes de hoje são o gênio. Brilhantes, mas sem experiência no seu trabalho.", ["layers:clawd-detetive.png"]),
("A skill é o jeito de entregar essa experiência pra IA. Uma vez só, e pra sempre.", ["curve:"]),
# ===== CAP 2: o que é uma skill =====
("Capítulo dois. O que é uma skill de verdade, sem tecnês.", ["step:2|O que é uma skill"]),
("Uma skill é uma pasta. Dentro dela tem um arquivo chamado SKILL ponto MD.", ["dialog:pasta|minha-skill · SKILL.md dentro"]),
("Esse arquivo é um texto comum, com o passo a passo de uma tarefa. Do jeito que você explicaria pra um estagiário.", ["prompt:SKILL.md|1. Lê o pedido. 2. Segue o modelo. 3. Confere antes de entregar."]),
("Se precisar, a pasta ainda guarda modelos, exemplos e até pequenos programas prontos.", ["folder:capa-do-youtube|SKILL.md;exemplos/;modelos/;fontes/"]),
("E o truque está no topo do arquivo: duas linhas. Um nome e uma descrição.", ["term:---;name: capa-do-youtube;description: Faz a capa do vídeo quando eu pedir capa;---"]),
("O Claude lê só essas duas linhas de cada skill. E só abre o resto quando a tarefa pede.", ["menu:nome;descrição;abre só quando precisa"]),
("Por isso cabe uma biblioteca inteira no mesmo Claude. Dezenas, centenas de skills, sem pesar.", ["catalog:skills"]),
("Pensa assim: a descrição é a placa na porta. O resto é a sala.", ["sticker:cadeado-e-chave.png|a placa na porta"]),
("Se a placa estiver mal escrita, o Claude nunca entra na sala. E a skill nunca roda.", ["stamp:ESSE É O ERRO|red"]),
("Esse é o erro que eu falei no começo. Descrição vaga do tipo: ajuda com marketing.", ["chat:Faz a capa do vídeo de amanhã|(a skill de capa nem foi aberta)"]),
("Descrição boa diz quando usar, com as palavras que você fala de verdade.", ["vs:ajuda com marketing|use quando eu pedir capa, thumb ou thumbnail"]),
# ===== CAP 3: processador, sistema e aplicativos =====
("Capítulo três. Por que isso é maior do que parece.", ["step:3|Processador, sistema, aplicativos"]),
("Os engenheiros compararam a IA com um computador.", ["prod:real/google-datacenter-placa.jpg|a IA como um computador|processador, sistema, aplicativos"]),
("O modelo, a IA em si, é o processador. Poucas empresas no mundo conseguem fabricar um.", ["model:Opus 5.5"]),
("O agente é o sistema operacional. É ele que organiza o trabalho.", ["dock:Claude|abre"]),
("E as skills são os aplicativos. E aplicativo, qualquer pessoa pode criar.", ["phones:" + CM + ";" + CF + ";" + CL + "|skill de vídeo;skill de capa;skill de relatório"]),
("Pouca gente fabrica processador. Milhões de pessoas criam aplicativo.", ["num:1|pasta|é tudo que você precisa|claude.png"]),
("Essa é a aposta da Anthropic: qualquer pessoa ensinando a IA só colocando arquivos numa pasta.", ["icon:claude.png|Claude|aprende com uma pasta"]),
("E pegou. A Anthropic abriu o formato pra qualquer empresa usar.", ["toggle:Padrão aberto de skills"]),
("Segundo o Maestros, hoje mais de quarenta ferramentas já aceitam skills, entre elas o ChatGPT e o Cursor.", ["num:40|+|ferramentas aceitam skills|anthropic.png"]),
("Ou seja: a skill que você criar hoje não fica presa num lugar só.", ["film:anthropic.png|UMA SKILL, VÁRIAS FERRAMENTAS"]),
# ===== CAP 4: sua primeira skill =====
("Capítulo quatro. A sua primeira skill, em dez minutos. Faz comigo.", ["step:4|Sua primeira skill"]),
("Primeiro passo: escolhe uma tarefa que você repete toda semana.", ["list:TAREFAS QUE SE REPETEM|legenda de post;resumo de reunião;capa de vídeo;relatório semanal"]),
("Se você explica a mesma coisa pra IA mais de duas vezes, isso já devia ser uma skill.", ["chat:De novo: o tom é coloquial, sem travessão...|Entendi! Vou usar tom coloquial."]),
("No meu caso, eu escolhi a capa do YouTube. Eu explicava as mesmas regras todo dia.", ["circle:" + Y + "big_Ech1vDJjWAE.jpg|toda capa, a mesma explicação"]),
("Segundo passo: abre o Claude e liga as skills.", ["download:"]),
("Vai em Configurações, depois Capacidades, e lá embaixo você acha Skills.", ["menu:Configurações;Capacidades;Skills"]),
("Liga a chave. Isso funciona nos planos pagos do Claude, e o Pro já serve.", ["plans:Pro"]),
("Ali tem uma skill oficial da própria Anthropic chamada skill creator. É a skill que cria skills.", ["toggle:skill-creator"]),
("Terceiro passo: abre uma conversa nova e fala o que você quer, do seu jeito.", ["prompt:PEDIDO AO CLAUDE|Quero criar uma skill que faz a capa do meu vídeo do YouTube do jeito que eu gosto"]),
("O Claude vai te entrevistar. Como você faz, o que nunca pode, qual é o resultado bom.", ["chat:Qual é o resultado perfeito pra você?|Rosto grande, 3 palavras, logo real da ferramenta"]),
("Responde como se fosse pra um funcionário novo. Com exemplo de verdade.", ["pic:clawd-notebook.png|explica como pra um funcionário novo"]),
("E aqui vai o segredo: manda um exemplo que deu certo e um que deu errado.", ["vs:exemplo que deu certo|exemplo que deu errado"]),
("Exemplo vale mais que mil instruções. A IA aprende olhando, igual a gente.", ["fan:" + MAE]),
("Quarto passo: o Claude monta a pasta e te entrega pronta pra baixar.", ["artifact:capa-do-youtube|baixar skill"]),
("Você baixa, volta em Skills e clica em enviar. Pronto, ela está instalada.", ["dialog:enviar|capa-do-youtube.zip"]),
("Se você usa o Claude Code no computador, é ainda mais simples.", ["icon:claude-code.png|Claude Code|pasta skills no seu computador"]),
("A skill mora numa pasta chamada skills, dentro da pasta do Claude. Cada skill, uma pastinha.", ["folder:.claude/skills|capa-do-youtube/;roteiro-diario/;corte-viral/;resumo-reuniao/"]),
("E pra usar, você nem precisa chamar pelo nome. Pede a tarefa normal.", ["chat:Faz a capa do vídeo de amanhã sobre skills|Usando a skill capa-do-youtube..."]),
("O Claude lê a placa na porta, percebe que é com ele, e abre a skill sozinho.", ["sticker:clawd-pulando.png|abriu sozinho"]),
("Quinto passo: guarda uma cópia da pasta. No GitHub, no Drive, onde for.", ["icon:github.png|GitHub|cópia da sua skill"]),
("Skill é patrimônio. Se o computador quebrar, a experiência que você ensinou continua lá.", ["photo:github.png|seu patrimônio|guardado fora do computador"]),
# ===== CAP 5: testar lado a lado =====
("Capítulo cinco. Como saber se a sua skill funciona de verdade.", ["step:5|O teste lado a lado"]),
("Aqui é onde quase todo mundo para. Cria a skill e acha que está bom.", ["cut:clawd-detetive.png|achar não é testar"]),
("A própria Anthropic faz diferente. E isso eu achei genial.", ["icon:anthropic.png|o teste da Anthropic|com e sem skill"]),
("A skill oficial que cria skills testa assim: chama dois agentes pra mesma tarefa.", ["nodes:Tarefa;Agente com skill;Agente sem skill"]),
("Um com a skill. Outro sem. E compara os dois resultados lado a lado.", ["choice:com a skill|sem a skill"]),
("Se o com skill não ficou claramente melhor, a skill ainda não está pronta.", ["check:3|mesma tarefa;com e sem skill;comparar lado a lado"]),
("Você pode fazer igual em casa. Abre duas conversas.", ["phones:" + FAB.split(";")[0] + ";" + FAB.split(";")[1] + ";" + FAB.split(";")[2] + "|conversa A;conversa B;comparação"]),
("Numa você pede a tarefa com a skill ligada. Na outra, desliga a skill e pede a mesma coisa.", ["toggle:capa-do-youtube ligada"]),
("Põe um do lado do outro. A diferença tem que saltar aos olhos.", ["strip:"]),
("Se não saltar, volta na skill e acrescenta o que faltou. Geralmente é exemplo.", ["term:teste 1 · igual sem skill;acrescentei 2 exemplos;teste 2 · muito melhor;skill aprovada"]),
("E cada vez que a IA errar, em vez de brigar na conversa, corrige a skill.", ["prompt:CORRIGIR A SKILL|Acrescenta na skill: nunca usar ícone genérico, sempre logo real"]),
("Briga na conversa morre na conversa. Correção na skill vale pra sempre.", ["big:corrige a skill|não a conversa"]),
("Eu faço isso todo dia. Minha skill de capa já tem dezenas de regras que nasceram de erro.", ["docassets:REGRAS QUE NASCERAM DE ERRO|logo real;número do roteiro;rosto sem cortar|lupa.png;calendario.png;clawd-notebook.png"]),
# ===== CAP 6: agente ou skill =====
("Capítulo seis. Então os agentes morreram? Não. E a própria Anthropic prova isso.", ["step:6|Agente ou skill?"]),
("Lembra da frase do começo? No último minuto da palestra, eles trocam uma palavra.", ["film:talk.jpg|O ÚLTIMO MINUTO"]),
("Eles dizem que é hora de parar de refazer agentes. Refazer.", ["stamp:REFAZER|lime"]),
("Não é parar de usar agente. É parar de montar um agente do zero pra cada problema.", ["vs:montar agente do zero|um agente com várias skills"]),
("E no desenho do computador, repara: o agente continua lá no meio. As skills vêm em volta.", ["layers:anthropic.png"]),
("Tem mais prova. A Anthropic publicou um estudo sobre times de agentes trabalhando juntos.", ["prod:real/google-datacenter-iowa.jpg|times de agentes|estudo da Anthropic"]),
("Num teste interno de pesquisa, o time foi cerca de noventa por cento melhor que um agente sozinho.", ["num:90|%|melhor que um agente sozinho|anthropic.png"]),
("Só que custa: um time gasta cerca de quinze vezes mais que uma conversa comum.", ["num:15|x|mais gasto que uma conversa|moedas.png"]),
("Então não é agente contra skill. É saber quando usar cada um.", ["curve:skill-agente"]),
("O Maestros resumiu isso em três regras, e eu uso as três.", ["pic:" + CM + "|Maestros da IA · as três regras"]),
("Regra um: a tarefa se repete? Vira skill.", ["slots:REGRA 1|se repete;vira skill;usa sempre;melhora sempre"]),
("Regra dois: precisa de muito contexto próprio, várias frentes ao mesmo tempo, ou um dono? Aí vale um agente separado.", ["nodes:Contexto próprio;Trabalho em paralelo;Um dono"]),
("Regra três: esse agente já nasce com as skills certas. A skill ensina, o agente trabalha.", ["duo:clawd-notebook.png|a skill ensina|clawd-pulando.png|o agente trabalha"]),
("Na prática: mandar mensagem, converter um PDF, montar uma legenda. É igual pra todo mundo. É skill.", ["list:É SKILL|mandar mensagem;converter PDF;montar legenda;formatar relatório"]),
("Editar um vídeo de vinte minutos com cem regras? Isso pede um agente só pra ele.", ["sticker:clawd-detetive.png|isso pede um agente"]),
# ===== CAP 7: casos reais =====
("Capítulo sete. O que gente comum está fazendo com isso agora.", ["step:7|Casos reais"]),
("O Fabiano Carvalho juntou vinte e cinco casos reais do Claude num vídeo que explodiu em um dia.", ["grid:" + FAB + "|Fabiano Carvalho Jr|3x"]),
("Vou te mostrar os que mais têm a ver com skill. E com a sua rotina.", ["fan:" + FAB]),
("Um cara perdeu o celular no escritório, e o rastreador do iPhone estava bloqueado pela empresa.", ["prod:real/chrome.png|celular perdido no escritório|rastreador bloqueado"]),
("Ele pediu pro Claude um app que mostrava a força do sinal Bluetooth. Foi andando até o número subir.", ["num:30|min|procurando antes do Claude|lupa.png"]),
("Outro tinha a internet lenta. Mandou a foto do roteador pro Claude e pediu ajuda.", ["chat:Minha internet está lenta, olha esse roteador|Achei 6 configurações deixando tudo lento"]),
("Segundo o post dele, a velocidade saiu de doze pra noventa megas.", ["num:12→90|MB|velocidade depois do ajuste|real/cloudflare.png"]),
("Teve um criador chamado Peter Yang, que tem a mãe com câncer.", ["cut:clawd-notebook.png|uma skill feita com carinho"]),
("Ele criou uma skill que lê os laudos e explica em linguagem simples, com os próximos passos, pra família acompanhar.", ["docassets:SKILL DO PETER YANG|lê o laudo;explica simples;próximos passos|lupa.png;calendario.png;clawd-notebook.png"]),
("Isso é uma skill. Uma pasta, um passo a passo, e uma família inteira ajudada.", ["folder:ajuda-com-laudos|SKILL.md;exemplos/;glossario.md"]),
("Tem também a skill grátis chamada Anatomy: você descreve uma máquina, e o Claude monta um modelo em 3D que gira e desmonta.", ["prod2:real/nvidia-t4.png|uma placa de vídeo|real/nvidia-p100.jpg|outra por dentro"]),
("E um cara mandou seis fotos de um buraco na rua pro Claude, fez uma animação do custo e mandou pra prefeitura.", ["num:2|dias|pro buraco ser consertado|calendario.png"]),
("Repara no padrão: nenhum deles é programador. Todos explicaram bem o problema.", ["big:explicar bem|é o novo programar"]),
("E quando o problema se repete, a explicação vira skill. Aí ninguém precisa explicar de novo.", ["check:3|explicou uma vez;virou skill;nunca mais explica"]),
# ===== CAP 8: skill que faz vídeo =====
("Capítulo oito. A skill que faz qualquer estilo de vídeo.", ["step:8|A skill de vídeo"]),
("O canal LABS soltou ontem uma skill grátis pro Claude criar qualquer tipo de vídeo.", ["pic:" + CL + "|LABS · skill grátis de vídeo"]),
("E o passo a passo dele mostra direitinho como uma skill boa nasce.", ["photo:labs.jpg|Canal LABS|o passo a passo"]),
("Passo um: no Claude, aba Code, cria um projeto. O nome pode ser meus vídeos.", ["dialog:nova|meus-videos"]),
("Assim o Claude não esquece mais o que você manda. Fica tudo salvo numa pasta no seu computador.", ["dialog:confiar|~/meus-videos"]),
("Passo dois: escolhe um vídeo de referência. Não pra copiar. Pra ensinar o estilo.", ["circle:" + Y + "canal-labs_tmgwfcIcD0w.jpg|a referência, não a cópia"]),
("E aqui está o pulo do gato: não basta colar o link e pedir um vídeo igual.", ["chat:Faz um vídeo igual a esse|Claro! Aqui está um vídeo genérico."]),
("Você pede pra ele analisar tudo: personagens, textura, luz, movimento de câmera e como cada cena é montada.", ["prompt:ANALISA O ESTILO|Analisa personagens, texturas, iluminação, câmera e como as cenas são construídas"]),
("Passo três: cria os personagens antes do vídeo. Senão a IA fica inventando cara nova em cada cena.", ["catalog:personagens"]),
("Passo quatro: o Claude planeja as cenas como se fosse uma animação: posição, enquadramento, luz.", ["film:" + CL + "|CENA POR CENA"]),
("E esse plano vira prompt muito mais preciso pra ferramenta de vídeo. Mais barato e mais bonito.", ["palette:"]),
("E aí vem a mágica da skill: na próxima vez, você só fala, faz um vídeo nesse estilo.", ["chat:Vamos fazer esse vídeo aqui, no mesmo estilo|Já sei o processo. Começando pelos personagens."]),
("Ele já sabe o processo inteiro. Você não explica mais nada.", ["sticker:clawd-pulando.png|sabe o caminho sozinho"]),
("É exatamente o contador experiente. Ele já conhece o caminho.", ["pic:clawd-detetive.png|o contador experiente"]),
# ===== CAP 9: minha biblioteca =====
("Capítulo nove. Como eu organizo a minha biblioteca de skills.", ["step:9|Minha biblioteca"]),
("Hoje eu tenho skill pra roteiro, capa, corte de vídeo, carrossel e publicação.", ["folder:minhas-skills|roteiro-diario/;capa-youtube/;corte-viral/;carrossel/"]),
("Esse vídeo que você está assistindo foi feito por uma skill. Do tema ao vídeo pronto.", ["photo:claude-code.png|este vídeo|feito por uma skill"]),
("Ela escolhe o tema olhando os vídeos que mais bombaram nos canais de referência.", ["grid:" + RAFA + "|Rafa Voss|1x"]),
("Escreve o roteiro, gera a voz e monta cada cena num computador alugado na nuvem.", ["nodes:Tema;Roteiro;Voz e cena"]),
("Eu não programei nada disso. Eu expliquei, corrigi, e fui guardando as correções na skill.", ["term:dia 1 · capa genérica;regra: logo real;dia 2 · capa melhor;regra: número real"]),
("A regra de ouro: uma skill faz uma coisa bem feita. Não uma skill gigante que faz tudo.", ["vs:uma skill gigante|várias skills pequenas"]),
("Skill pequena é fácil de testar, fácil de corrigir e o Claude entende quando usar.", ["check:3|fácil de testar;fácil de corrigir;fácil de achar"]),
("E quando uma tarefa usa várias, a skill grande só chama as pequenas.", ["layers:claude.png"]),
("É igual uma cozinha. Cada um no seu posto, e um chefe que chama a hora certa.", ["sticker:frigideira.png|cada um no seu posto"]),
# ===== CAP 10b: uma skill por dentro, linha a linha =====
("Capítulo dez. Vamos abrir uma skill de verdade e ler linha por linha. A minha skill de capa.", ["step:10|Uma skill por dentro"]),
("Lá em cima, o nome: capa do YouTube. Curto, sem espaço, fácil de achar.", ["dialog:pasta|capa-do-youtube · o nome da skill"]),
("Depois a descrição. Repara que ela cita as palavras que eu falo: capa, thumb, thumbnail.", ["prompt:DESCRIÇÃO REAL|Use sempre que eu pedir capa, thumb ou thumbnail, mesmo que o pedido venha solto por voz"]),
("Esse mesmo que o pedido venha solto por voz é ouro. Porque eu peço tudo falando, correndo, no celular.", ["phones:" + Y + "big_LhGhP1vxA8w.jpg;" + Y + "big_XAy4qR8msG0.jpg;" + Y + "big_Ech1vDJjWAE.jpg|pedido por voz;skill abre;capa pronta"]),
("Logo depois vem o objetivo em uma frase: capa que gera clique sem mentir.", ["sticker:lupa.png|o objetivo em uma frase"]),
("Aí vem o passo a passo numerado. Primeiro, ler o roteiro e achar o número mais forte.", ["num:7,4|BI|o número que vira capa|" + CF]),
("Segundo, escolher a logo real de cada ferramenta citada. Nada de ícone genérico de nuvem ou cérebro.", ["prod2:real/gemini_logo.png|logo real|real/huggingface.png|marca real"]),
("Terceiro, escrever no máximo três palavras gigantes. Título promete, capa provoca.", ["vs:título promete|capa provoca"]),
("Quarto, gerar três versões diferentes pro teste A B do YouTube.", ["fan:" + Y + "big_LhGhP1vxA8w.jpg;" + Y + "big_XAy4qR8msG0.jpg;" + Y + "big_Ech1vDJjWAE.jpg"]),
("E no fim tem a parte que quase ninguém escreve: o fiscal. A lista do que conferir antes de entregar.", ["check:4|rosto inteiro;texto letra por letra;logo oficial;número real"]),
("Cada linha dessa lista nasceu de um erro. Uma capa com logo errada, uma com o rosto cortado.", ["term:erro · logo genérica;regra nova no fiscal;erro · rosto cortado;regra nova no fiscal"]),
("Embaixo ficam os exemplos: as capas que mais deram clique, guardadas numa pastinha.", ["folder:capa-do-youtube|SKILL.md;exemplos/campeas/;exemplos/reprovadas/"]),
("E repara: tem uma pasta de reprovadas também. A IA aprende tanto com o certo quanto com o errado.", ["choice:pasta de campeãs|pasta de reprovadas"]),
("É isso. Não tem código. É um documento bem organizado, com a experiência de quem já errou e acertou.", ["photo:claude.png|nenhuma linha de código|só experiência organizada"]),
# ===== CAP 11: o presente grátis =====
("Capítulo onze. O presente grátis.", ["step:11|O presente grátis"]),
("Eu deixei no meu GitHub uma skill chamada criar skill. Link no comentário fixado e na descrição.", ["pin:"]),
("Você instala, e ela te entrevista do jeito certo, com as perguntas que eu mostrei hoje.", ["chat:Quero transformar minha legenda de post numa skill|Ótimo. Me mostra 1 exemplo bom e 1 ruim."]),
("Ela já escreve a descrição com as palavras que você fala, pra skill nunca deixar de abrir.", ["term:---;name: legenda-do-post;description: Use quando eu pedir legenda, texto do post ou caption;---"]),
("E no fim ela mesma sugere o teste lado a lado, com e sem a skill.", ["nodes:Entrevista;Escreve a skill;Teste lado a lado"]),
("Pra instalar: baixa a pasta no GitHub, compacta e envia em Configurações, Capacidades, Skills.", ["dialog:enviar|criar-skill.zip"]),
("Ou, se você usa o Claude Code, joga a pasta dentro da pasta skills e pronto.", ["dock:Finder|abre"]),
# ===== CAP 11: os erros =====
("Capítulo doze. Os cinco erros que fazem a skill não funcionar.", ["step:12|Os cinco erros"]),
("Erro um, o que eu já falei: descrição vaga. Se a placa está errada, ninguém entra.", ["cut:cadeado-e-chave.png|erro 1: placa errada"]),
("Erro dois: skill sem exemplo. Instrução sem exemplo vira resultado genérico.", ["vs:só instrução|instrução com exemplo"]),
("Erro três: skill gigante. Se faz tudo, não faz nada direito.", ["sticker:clawd-detetive.png|erro 3: faz tudo"]),
("Erro quatro: nunca testar. Sem o lado a lado, você não sabe se ela ajuda ou atrapalha.", ["choice:achar que funciona|testar lado a lado"]),
("E o erro cinco é o mais perigoso: colocar senha ou chave secreta dentro da skill.", ["perms:Sem senha;Sem chave de API;Sem dado pessoal|dentro da skill"]),
("Skill é pra ser compartilhada. O que é secreto fica fora da pasta, sempre.", ["cut:cadeado-e-chave.png|segredo fica fora da pasta"]),
("E um cuidado: skill de outra pessoa pode rodar programa no seu computador. Só instala de quem você confia.", ["icon:github.png|só de fonte confiável|leia antes de instalar"]),
# ===== CAP 12: três skills pra copiar hoje =====
("Capítulo treze. Três skills pra você copiar hoje, com o que vai dentro de cada uma.", ["step:13|Três skills pra copiar"]),
("A primeira é a skill de legenda de post. É a que mais economiza tempo de quem cria conteúdo.", ["phones:" + Y + "Orafavoss_yxl8YzE3rLM.jpg;" + Y + "canal-labs_XAy4qR8msG0.jpg;" + Y + "maestrosdaia_guk52GYzEqI.jpg|post 1;post 2;post 3"]),
("No nome você põe legenda do post. Na descrição: use quando eu pedir legenda, texto do post ou caption.", ["term:---;name: legenda-do-post;description: Use quando eu pedir legenda ou caption;---;"]),
("No passo a passo: começa com uma frase que prende, depois três linhas curtas, e fecha com uma pergunta.", ["slots:A LEGENDA|frase que prende;três linhas curtas;uma pergunta;três hashtags"]),
("E nos exemplos você cola as cinco legendas suas que mais deram resultado. Essa é a parte que faz a mágica.", ["docassets:EXEMPLOS DA LEGENDA|as 5 que mais deram certo;o seu tom;as suas palavras|lupa.png;clawd-notebook.png;calendario.png"]),
("Resultado: a legenda sai no seu tom, e não naquele tom de robô que todo mundo reconhece.", ["vs:tom de robô|o seu tom"]),
("A segunda é a skill de resumo de reunião. Essa salva quem trabalha em empresa.", ["prod:real/google-datacenter-iowa.jpg|resumo de reunião|pra quem trabalha em empresa"]),
("Descrição: use quando eu colar uma transcrição ou anotações de reunião.", ["prompt:DESCRIÇÃO DA SKILL|Use quando eu colar uma transcrição ou anotações de reunião"]),
("O passo a passo pede três blocos: o que foi decidido, quem faz o quê e até quando, e o que ficou em aberto.", ["check:3|o que foi decidido;quem faz o quê e quando;o que ficou em aberto"]),
("E uma regra de ouro: nunca inventar prazo que ninguém falou. Se não foi dito, escreve: sem prazo.", ["sticker:calendario.png|nunca inventar prazo"]),
("A terceira é a skill de relatório semanal. Toda sexta, o mesmo formato, sem você montar do zero.", ["catalog:relatorios"]),
("Você cola os números da semana, e a skill compara com a semana anterior e escreve o que mudou.", ["curve:relatorio"]),
("Dentro dela vai um modelo do relatório perfeito, aquele que o seu chefe elogiou.", ["folder:relatorio-semanal|SKILL.md;modelo.md;exemplo-elogiado.md"]),
("Repara que as três seguem o mesmo molde: nome, descrição com as suas palavras, passo a passo e exemplos.", ["layers:clawd-notebook.png"]),
("Esse molde serve pra qualquer tarefa do seu trabalho. Jurídico, vendas, conteúdo, atendimento.", ["nodes:Jurídico;Vendas;Atendimento"]),
# ===== CAP 13: perguntas frequentes =====
("Capítulo catorze. As perguntas que mais aparecem quando alguém começa com skills.", ["step:14|Perguntas frequentes"]),
("Precisa pagar? As skills funcionam nos planos pagos do Claude. O Pro já dá pra começar.", ["plans:Pro skills"]),
("Funciona no celular? Depois de instalada no Claude, a skill vale nas suas conversas, inclusive pelo app.", ["download:app"]),
("Skill é a mesma coisa que projeto? Não. Projeto guarda arquivos de um assunto. Skill ensina um jeito de fazer.", ["choice:projeto guarda arquivos|skill ensina o jeito"]),
("E é a mesma coisa que instrução personalizada? Também não. A instrução vale sempre. A skill só entra quando a tarefa pede.", ["vs:instrução vale sempre|skill entra quando precisa"]),
("Quantas skills dá pra ter? Muitas. Como o Claude lê só a placa na porta, a biblioteca não pesa.", ["num:100|+|skills sem pesar o Claude|claude.png"]),
("Dá pra usar skill dos outros? Dá, e tem muita grátis no GitHub. Mas lê antes de instalar, sempre.", ["grid:" + LABS + "|Canal LABS|skill grátis"]),
("E se a skill parar de funcionar? Quase sempre é a descrição. Reescreve com as palavras que você usa no pedido.", ["chat:Por que a skill de capa não abriu?|A descrição não citava a palavra thumb. Vou corrigir."]),
("E a última: skill substitui o meu trabalho? Não. Ela guarda a sua experiência. Quem tem experiência pra ensinar é você.", ["pic:clawd-pulando.png|a experiência é sua"]),
# ===== CAP 14: plano de 7 dias =====
("Capítulo quinze. O plano de sete dias pra você sair daqui com três skills funcionando.", ["step:15|Plano de 7 dias"]),
("Dia um: lista cinco tarefas que você repete toda semana. Só lista.", ["list:DIA 1|5 tarefas repetidas;anota quanto tempo leva;escolhe a mais chata"]),
("Dia dois: cria a primeira skill com o skill creator ou com o meu presente grátis.", ["artifact:skill-numero-1|criar"]),
("Dia três: faz o teste lado a lado e corrige o que faltou.", ["film:github.png|DIA TRÊS: O TESTE"]),
("Dia quatro: guarda uma cópia no GitHub ou no Drive.", ["icon:real/git.png|Git|o histórico da sua skill"]),
("Dias cinco e seis: repete com a segunda e a terceira tarefa.", ["check:3|skill 1;skill 2;skill 3"]),
("Dia sete: olha quanto tempo você economizou. Quase sempre são horas por semana.", ["num:3|skills|em sete dias|calendario.png"]),
("E aí você entendeu o que a Anthropic quis dizer: não é mais sobre ter a IA mais inteligente.", ["photo:anthropic.png|o recado da Anthropic|experiência vence inteligência"]),
("É sobre ensinar a sua experiência pra ela. Uma vez. E usar pra sempre.", ["maze:clawd-notebook.png"]),
# ===== FECHAMENTO =====
("Recapitulando: skill é uma pasta com um passo a passo, um nome e uma descrição bem escrita.", ["slots:RECAPITULANDO|uma pasta;um passo a passo;descrição clara;teste lado a lado"]),
("Tarefa que se repete vira skill. Trabalho que pede dono vira agente. E o agente nasce com as skills certas.", ["duo:claude.png|skill ensina|claude-code.png|agente trabalha"]),
("Créditos pros três vídeos que inspiraram esse aqui: Maestros da IA, Fabiano Carvalho e LABS. Vale assistir os três.", ["fan:" + CM + ";" + CF + ";" + CL + ";" + Y + "maestrosdaia_Ech1vDJjWAE.jpg"]),
("O link da skill grátis está no comentário fixado. Baixa hoje e cria a sua primeira ainda hoje.", ["sticker:maco-de-dinheiro.png|o presente"]),
("E me conta nos comentários: qual tarefa sua vai virar skill primeiro?", ["like:"]),
("Se esse vídeo te ajudou, se inscreve. Amanhã tem mais um tutorial, todo dia.", ["sub:fim"]),
]
if __name__ == "__main__":
    falas = [f for f, _ in R]
    beats = [b for _, b in R]
    out = sys.argv[1]
    json.dump(falas, open(f"{out}/falas_tela.json", "w"), ensure_ascii=False, indent=0)
    voz = [re.sub(r"\bskills\b", "shkills", re.sub(r"\bskill\b", "shkill", f, flags=re.I), flags=re.I) for f in falas]
    json.dump(voz, open(f"{out}/falas.json", "w"), ensure_ascii=False, indent=0)
    json.dump(beats, open(f"{out}/beats.json", "w"), ensure_ascii=False, indent=0)
    w = sum(len(f.split()) for f in falas)
    print(len(falas), "falas", w, "palavras", f"~{w/2.95/60:.1f} min")
    # trava anti-repetição (Manel, 08/12): avisa beat repetido, tipo igual em sequência e excesso de texto
    from collections import Counter
    flat = [b for bs in beats for b in bs]
    rep = [b for b, n in Counter(flat).items() if n > 1 and not b.startswith(("sub:", "pin:", "like:"))]
    seq = [i for i in range(1, len(beats)) if beats[i] and beats[i-1] and beats[i][0].split(":")[0] == beats[i-1][-1].split(":")[0]]
    texto = sum(1 for b in flat if b.split(":")[0] in ("big", "stamp"))
    telas = sum(1 for b in flat if b.split(":")[0] in ("chat", "prompt", "model", "download", "dialog", "term", "folder", "menu", "toggle", "pin", "catalog", "grid", "icon"))
    print(f"TRAVA: {len(rep)} beats repetidos, {len(seq)} tipos iguais em sequência, texto puro {texto} ({texto/len(flat):.0%}), telas reais {telas} ({telas/len(flat):.0%})")
    for b in rep[:15]: print("  repetido:", b)
    for i in seq[:15]: print("  em sequência:", i, beats[i][0][:50])
    if texto / len(flat) > 0.25: print("  ALERTA: mais de 25% dos beats são só texto (big/stamp). Troque por tela real ou ilustração.")
    # PADRÃO DO CLIPE (Manel, 08/12): a qualidade do clipe "08.12.2026 - CLIPE TESTE 15s - motor v2" vale nos 20 min, minuto a minuto
    RICOS = {"chat", "prompt", "model", "download", "dialog", "term", "folder", "menu", "toggle", "pin", "catalog", "grid", "icon",
             "circle", "film", "maze", "plans", "fan", "phones", "layers", "docassets", "nodes", "choice", "slots", "pic", "photo",
             "duo", "cut", "sticker", "strip", "sub", "like", "prod", "prod2", "check", "curve", "palette", "num", "table", "bars", "flip", "buy", "artifact", "dock", "perms"}
    t, mins = 0.0, {}
    for f, bs in zip(falas, beats):
        m = int(t // 60); mins.setdefault(m, []).extend(b.split(":")[0] for b in bs); t += len(f.split()) / 2.95 + 0.12
    ruins = []
    for m, ts in sorted(mins.items()):
        ricos = [x for x in ts if x in RICOS]; big = ts.count("big"); stamp = ts.count("stamp")
        ok = len(ricos) / len(ts) >= 0.7 and big <= 1 and stamp <= 1 and len(set(ricos)) >= 4
        if not ok: ruins.append(m)
        print(f"  min {m:02d}: {len(ts)} beats, ricos {len(ricos)/len(ts):.0%}, tipos {len(set(ricos))}, big {big}, stamp {stamp} {'ok' if ok else 'REPROVADO'}")
    print("PADRÃO DO CLIPE:", "APROVADO" if not ruins else f"REPROVADO nos minutos {ruins} (reescreva esses beats antes da voz)")
