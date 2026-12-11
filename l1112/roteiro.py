# Roteiro do longo VPS de 11/12/2026: Seu primeiro funcionário de IA. Cada linha: (fala, [beats]).
import json, re, sys
Y = "real/yt/"
LABS = ";".join(Y + x for x in ["canal-labs_Iyrh_hOa1TM.jpg", "canal-labs_XAy4qR8msG0.jpg", "canal-labs_tmgwfcIcD0w.jpg", "canal-labs_rqsNCMo_R_Q.jpg", "canal-labs_LzURZXJQhrM.jpg", "canal-labs_jva-WNYcHHc.jpg", "canal-labs_bZG4ggXvdvE.jpg", "canal-labs_3tViOaG8NV8.jpg"])
FAB = ";".join(Y + x for x in ["fabianocarvalhojr_iiojiWZukN0.jpg", "fabianocarvalhojr_LhGhP1vxA8w.jpg", "fabianocarvalhojr_66eVqpoA1Bs.jpg", "fabianocarvalhojr_3DvGmZH7x4s.jpg", "fabianocarvalhojr_eKGoxccxEOs.jpg", "fabianocarvalhojr__8kyKG-42GM.jpg", "fabianocarvalhojr__wBsJiQANbw.jpg", "fabianocarvalhojr_3xEPyTmdq_c.jpg"])
MAE = ";".join(Y + x for x in ["maestrosdaia_3UM2lFZklQQ.jpg", "maestrosdaia_7fUt20ytjUA.jpg", "maestrosdaia_Ech1vDJjWAE.jpg", "maestrosdaia_t7tNh8saAiE.jpg", "maestrosdaia_guk52GYzEqI.jpg", "maestrosdaia_qj19tA1_bQI.jpg", "maestrosdaia_1Pi1Gcqwuuc.jpg", "maestrosdaia_9jwWtIxL0Kk.jpg"])
RAFA = ";".join(Y + x for x in ["Orafavoss_LVq0yrhbUy0.jpg", "Orafavoss_yxl8YzE3rLM.jpg", "Orafavoss_rbn3a8WwZIY.jpg", "Orafavoss_jcmdrJtaf-U.jpg", "Orafavoss_B2YavPCPJsY.jpg", "Orafavoss_YBDj164W5Fw.jpg", "Orafavoss_oID1PzQGwI4.jpg", "Orafavoss_gNSnCDo55pg.jpg"])
CM, CL, CR = Y + "big_3UM2lFZklQQ.jpg", Y + "big_Iyrh_hOa1TM.jpg", Y + "big_LVq0yrhbUy0.jpg"
TRES = ";".join([CM, CL, CR])
G = "google/"
M = "muse/"
R = [
# ===== GANCHO 0:00-0:45 =====
("Um agente de inteligência artificial faturou duzentos mil reais em duas semanas. E os donos disseram que quase não aprovaram nada.", ["num:200|MIL|reais em duas semanas, segundo o Maestros da IA|real/hotmart.svg"]),
("Noventa e nove por cento das decisões, ele tomou sozinho. Postou vídeo, mandou mensagem, mexeu na campanha.", ["circle:" + CM + "|o agente que trabalhou sozinho"]),
("Enquanto isso, a Meta e o Elon Musk estão brigando pra colocar um funcionário de IA no seu bolso.", ["duo:muse/meta-3d.png|Meta Muse|real/grok.svg|Grokbot"]),
("E o Google liberou uma ferramenta que editou sessenta vídeos sem ninguém abrir um editor.", ["grid:" + LABS + "|Canal LABS|sessenta vídeos"]),
("Só que quase todo mundo usa isso do jeito errado. Usa como um chat. Pergunta, recebe, copia, cola.", ["chat:me dá uma ideia de post|Claro! Aqui vão dez ideias..."]),
("E aí a IA vira mais uma aba aberta. Mais uma coisa pra você cuidar.", ["layers:clawd-detetive.png"]),
("Hoje eu junto os três vídeos de IA que mais bombaram nas últimas quarenta e oito horas num passo a passo só.", ["fan:" + TRES]),
("Você vai montar o seu primeiro funcionário de IA. Com cargo, meta, prazo e rotina.", ["slots:O SEU FUNCIONÁRIO|cargo;meta;prazo;rotina"]),
("Um que trabalha enquanto você dorme. E que você não precisa ficar vigiando.", ["sticker:muse/muse-dormindo.png|ele trabalha, você dorme"]),
("Sem programar. Sem contratar ninguém. E dá pra começar de graça.", ["perms:Sem código;Sem contratar;Começa grátis|Funcionário de IA"]),
("Deixei no meu GitHub uma skill grátis que monta a ficha desse funcionário pra você.", ["artifact:funcionario-de-ia|baixar grátis"]),
("Mas antes, presta atenção no erro que faz noventa por cento dos agentes pararem no meio do caminho.", ["maze:clawd-pulando.png"]),
# ===== CTA 0:45-1:00 =====
("Se você quer usar IA pra trabalhar menos e criar mais, todo dia, se inscreve agora no canal.", ["sub:"]),
("Aqui eu mostro o que funciona de verdade, com print, com custo e com o passo a passo na tela.", ["phones:" + Y + "manoel_capaA.jpg;" + Y + "manoel_capaB.jpg;" + CL + "|passo a passo;custo real;print de verdade"]),
("E esse vídeo que você está vendo agora foi montado por um agente meu, de manhã cedo, antes de eu acordar direito.", ["dock:Claude|trabalhando às 6h"]),
# ===== CAP 1: chat x funcionário =====
("Capítulo um. A diferença entre um assistente e um funcionário.", ["step:1|Assistente ou funcionário"]),
("O Rafa Voss explicou isso de um jeito muito simples no vídeo dele sobre o Muse e o Grokbot.", ["pic:" + CR + "|Rafa Voss · Muse x Grokbot"]),
("Até agora, o ChatGPT, o Claude e o Gemini funcionaram como colegas de trabalho.", ["nodes:ChatGPT;Claude;Gemini"]),
("Eles te dizem o que fazer, de um jeito organizado e inteligente. E quem executa é você.", ["prompt:COWORK|A IA explica. Você faz. Volta, pergunta de novo. Faz de novo."]),
("Os agentes novos mudam essa lógica. Eles não trabalham com você. Eles trabalham pra você.", ["choice:trabalha com você|trabalha pra você"]),
("Eles têm o próprio computador, como um funcionário que você contrata e que não mexe no seu.", ["prod:muse/muse-notebook.png|o computador dele|não é o seu"]),
("E têm conectores: e-mail, agenda, planilha, redes sociais. Eles entram nos seus sistemas e fazem o serviço.", ["catalog:conectores"]),
("Comprar passagem, marcar consulta, mandar relatório, cobrar cliente. Tudo isso entra na lista.", ["docassets:O QUE ELE FAZ POR VOCÊ|relatório;e-mail;agenda;cobrança|calendario.png;cartao-de-credito.png;lupa.png"]),
("Pensa assim: o chat é uma calculadora muito boa. O funcionário é o contador que usa a calculadora por você.", ["icon:anthropic.png|Claude|assistente ou funcionário, depende de como você usa"]),
("E a parte que quase ninguém percebe: a ferramenta pode ser a mesma. O que muda é como você monta.", ["cut:clawd-detetive.png|a mesma ferramenta, outro jeito de montar"]),
("O Claude que responde no chat é o mesmo Claude que trabalha sozinho numa tarefa agendada.", ["toggle:Tarefa agendada ligada"]),
("Então não é sobre qual app baixar. É sobre como você contrata.", ["film:anthropic.png|NÃO É O APP. É A CONTRATAÇÃO."]),
# ===== CAP 2: o caso dos 200 mil =====
("Capítulo dois. O agente dos duzentos mil reais, olhado de perto.", ["step:2|O agente dos 200 mil"]),
("O Maestros da IA publicou esse vídeo ontem e ele já é um dos mais vistos da semana no canal.", ["grid:" + MAE + "|Maestros da IA|ontem"]),
("Eles contam que o agente de marketing deles fez mais de cem mil reais em menos de uma semana.", ["num:100|MIL|reais na primeira semana, segundo eles|real/hotmart.svg"]),
("E quando bateu essa meta, eles pediram duzentos mil em duas semanas. E ele chegou.", ["curve:"]),
("Pra provar, mostraram o print que a própria Hotmart publicou no Instagram oficial.", ["photo:" + CM + "|O print da Hotmart|o que eles mostraram como prova"]),
("Eu não tenho como auditar o número deles. Mas o que me interessa é como esse agente foi montado.", ["sticker:lupa.png|olhar o como, não só o quanto"]),
("Primeiro: ele tinha um escopo. Responsabilidades claras, como um cargo numa empresa.", ["dialog:cargo|agente de marketing · escopo definido"]),
("Segundo: ele tinha meta. Um número. Cem mil, depois duzentos mil.", ["check:2|um escopo claro;uma meta em número"]),
("Terceiro: ele tinha prazo. Uma semana, depois duas.", ["week:"]),
("E quarto: ele tinha acesso. Aos outros agentes, aos repositórios, à empresa inteira.", ["folder:empresa|agentes/;campanhas/;leads/;videos/"]),
("Eles chamam isso de agente infinito. Ele trabalha sem parar, em direção a um objetivo.", ["model:Agente infinito"]),
("Repara: não é um prompt mágico. É cargo, meta, prazo e acesso. É gestão.", ["slots:O QUE ELE TINHA|cargo;meta;prazo;acesso"]),
("Ele decidiu sozinho mandar mensagem pra leads antigos que os donos nem lembravam que existiam.", ["phones:" + MAE.split(";")[0] + ";" + MAE.split(";")[3] + ";" + MAE.split(";")[4] + "|lead antigo;mensagem;venda"]),
("Postou vídeo longo e vídeo curto no YouTube. Enquanto eles estavam viajando.", ["pin:"]),
("E eles mesmos avisam: isso não acontece abrindo uma pasta nova e pedindo pro chat.", ["stamp:NÃO É MÁGICA|red"]),
("Eles levaram meses montando os agentes, a estrutura de delegação e os repositórios.", ["strip:"]),
("E disseram que só conseguiram isso com o modelo mais forte de hoje, o Fable cinco ponto dois.", ["plans:Fable 5.2"]),
("Ou seja: o modelo bom ajuda. Mas quem faz o resultado é a estrutura em volta dele.", ["prod2:anthropic.png|o modelo|clawd-notebook.png|a estrutura"]),
("E a boa notícia é que a estrutura você consegue copiar. É isso que a gente vai fazer agora.", ["toggle:Copiar a estrutura"]),
# ===== CAP 3: os funcionários disponíveis =====
("Capítulo três. Quem são os funcionários que você pode contratar hoje.", ["step:3|Os candidatos à vaga"]),
("O primeiro é o Muse, da Meta. Fez muito barulho nas últimas semanas.", ["icon:muse/meta-vidro.png|Meta Muse|o agente pessoal da Meta"]),
("Segundo o Rafa, ele chegou no Brasil de graça. E isso mudou o jogo pra muita gente.", ["sticker:muse/muse-megafone.png|chegou no Brasil"]),
("O segundo é o Grokbot, do Elon Musk, ligado ao Grok da xAI.", ["pic:real/grok.svg|Grokbot · ferramenta do Elon Musk"]),
("Os dois prometem a mesma coisa: você delega a tarefa e vai pra praia.", ["layers:muse/muse-pensando.png"]),
("O terceiro é o próprio Claude, com Claude Code e tarefas agendadas.", ["dock:Claude Code|agendar tarefa"]),
("É o que eu uso aqui no canal pra rodar a produção enquanto eu durmo.", ["term:tarefa: youtube-longo;roda: 06:00 todo dia;status: concluída"]),
("E o quarto é o Antigravity, do Google. O canal LABS editou sessenta vídeos com ele.", ["circle:" + CL + "|sessenta vídeos sem abrir editor"]),
("O LABS mostra que ele tem modelos novos do Google, o Neon e o Hidrogênio.", ["model:Neon"]),
("E segundo o LABS, o Neon chega perto do Opus, o modelo mais forte da Anthropic, custando bem menos.", ["vs:Neon do Google|Opus da Anthropic"]),
("Tem uma aba de plugins, onde você liga Gmail, Drive e até skills da comunidade.", ["menu:Plugins;Gmail;Drive;Skills da comunidade"]),
("E, segundo o vídeo deles, dá pra pegar o plano do Google de graça por um tempo, com uma oferta.", ["plans:Google AI Premium"]),
("Então a pergunta não é qual é o melhor. É qual cabe no trabalho que você quer delegar.", ["choice:qual é o melhor|qual cabe no seu trabalho"]),
("Tarefa da vida pessoal, tipo agenda e compra: Muse ou Grokbot.", ["prod2:muse/muse-joinha.png|vida pessoal|real/grok.svg|agenda e compras"]),
("Produção de conteúdo e rotina de trabalho: Claude ou Antigravity.", ["nodes:Roteiro;Vídeo;Post"]),
("E o método que eu vou te mostrar agora funciona nos quatro. Porque ele é sobre contratar, não sobre clicar.", ["fan:" + Y + "big_LVq0yrhbUy0.jpg;" + Y + "big_Iyrh_hOa1TM.jpg;" + Y + "big_3UM2lFZklQQ.jpg;" + Y + "big_7fUt20ytjUA.jpg"]),
# ===== CAP M: Muse x Grokbot =====
("Capítulo quatro. Muse contra Grokbot: o teste do Rafa, na vida real.", ["step:4|Muse x Grokbot"]),
("Começa pelo preço. Segundo o Rafa, o Muse é cem por cento gratuito, pelo menos até agora.", ["prod:muse/muse-logo-na-mao.png|Meta Muse|grátis, segundo o Rafa"]),
("E o Grokbot custa trinta dólares pra você ter acesso.", ["num:30|DÓLARES|pra usar o Grokbot, segundo o Rafa|real/grok.svg"]),
("A segunda diferença é o jeito de montar. O Muse é um agente só, que faz tudo.", ["sticker:muse/muse-apontando.png|um agente pra tudo"]),
("O Grokbot é uma equipe. Você cria vários funcionários, cada um com tarefa, permissão e rotina.", ["nodes:Financeiro;Marketing;Redes sociais"]),
("E cada um tem o seu contexto separado. Um não bagunça a cabeça do outro.", ["folder:grokbot|financeiro/;marketing/;redes/"]),
("O Muse joga em casa no Instagram, no Facebook e no WhatsApp, porque é tudo da Meta.", ["grid:muse/meta-3d.png;instagram.png;muse/muse-megafone.png;muse/meta-vidro.png|ecossistema Meta|em casa"]),
("Dá até pra adicionar o Muse como um contato no seu WhatsApp e falar com ele por lá.", ["dialog:contato|Muse · adicionado ao WhatsApp"]),
("Pra instalar é simples: loja do celular, digita Muse, baixa e faz o login.", ["dock:Loja do celular|baixar o Muse"]),
("Agora o teste que me fez rir. O Rafa pediu a mesma coisa pros dois: uma pizza no iFood pra seis pessoas.", ["chat:pede uma pizza pra seis pessoas|Pedido feito!"]),
("O Grokbot foi mais rápido e acertou o pedido.", ["photo:real/grok.svg|Grokbot|rápido e certo"]),
("O Muse concluiu, mas demorou muito. E a pizza pra seis chegou pra duas pessoas.", ["layers:muse/muse-surpreso.png"]),
("Segundo o Rafa, quando sai do mundo da Meta e precisa usar o computador de verdade, o Grokbot vai melhor.", ["choice:dentro da Meta|fora da Meta"]),
("A escolha dele: Muse pras redes sociais, Grokbot pro trabalho.", ["prod2:muse/muse-joinha.png|Muse · redes|real/xai.svg|Grokbot · trabalho"]),
("E repara na lição escondida aqui: pizza pra seis virou pizza pra duas porque ninguém conferiu antes de pagar.", ["cut:cartao-de-credito.png|ninguém conferiu antes de pagar"]),
("Guarda isso. A gente vai voltar nessa pizza quando falar de cerca e de permissão.", ["sticker:lupa.png|guarda a lição da pizza"]),
# ===== CAP 4: a ficha do funcionário =====
("Capítulo cinco. Passo um: a ficha do funcionário.", ["step:5|A ficha do funcionário"]),
("Nenhuma empresa contrata alguém sem dizer qual é o cargo. Com IA é a mesma coisa.", ["dialog:vaga|cargo · meta · prazo · ferramentas"]),
("Abre um documento em branco e escreve cinco linhas. Só cinco.", ["prompt:FICHA DO FUNCIONÁRIO|1. Cargo. 2. Meta. 3. Prazo. 4. Ferramentas. 5. O que ele nunca pode fazer."]),
("Linha um, o cargo. Exemplo: editor dos meus cortes do YouTube.", ["term:cargo: editor de cortes;canal: meu YouTube;formato: vertical"]),
("Linha dois, a meta. Em número. Três cortes por dia, prontos pra postar.", ["num:3|CORTES|por dia, prontos pra postar|youtube.png"]),
("Linha três, o prazo. Até as sete da manhã, todo dia.", ["toggle:Entregar até 07:00"]),
("Linha quatro, as ferramentas. A pasta dos vídeos, o YouTube, a sua conta do Drive.", ["folder:cortes|brutos/;prontos/;referencias/"]),
("Linha cinco, a cerca. O que ele nunca pode fazer sem te perguntar.", ["sticker:cadeado-e-chave.png|a cerca do funcionário"]),
("Gastar dinheiro, mexer em senha, falar em seu nome com cliente novo. Isso fica com você.", ["perms:Dinheiro;Senha;Cliente novo|Sempre com você"]),
("Olha como isso muda o resultado. Pedido de chat: faz uns cortes pra mim.", ["chat:faz uns cortes pra mim|Claro! Qual vídeo?"]),
("Pedido de funcionário: você é o editor, a meta é três por dia, entrega até as sete, nunca posta sem a legenda conferida.", ["prompt:PEDIDO DE FUNCIONÁRIO|Você é o editor. Meta: 3 por dia. Prazo: 07:00. Nunca posta sem legenda conferida."]),
("O primeiro pedido gera uma conversa. O segundo gera um trabalho.", ["prod2:clawd-detetive.png|gera conversa|clawd-notebook.png|gera trabalho"]),
("E aqui está o erro que eu falei lá no começo.", ["cut:frigideira.png|o erro dos noventa por cento"]),
("A maioria dá a tarefa e esquece de dar a meta e o prazo. Aí o agente não sabe quando parar, nem quando está bom.", ["maze:muse/muse-surpreso.png"]),
("Ele fica rodando, gastando token, e te devolve qualquer coisa. Ou para no meio esperando você.", ["dock:Tokens|gastando sem parar"]),
("Meta e prazo são o que transforma um chat em funcionário.", ["big:meta|prazo"]),
("A skill grátis do meu GitHub faz essa entrevista com você e escreve a ficha sozinha.", ["artifact:ficha-do-funcionario|abrir no GitHub"]),
# ===== CAP AG: Antigravity passo a passo =====
("Capítulo seis. E se você quiser testar o Antigravity, o caminho que o LABS mostrou é este.", ["step:6|Antigravity passo a passo"]),
("Entra em antigravity ponto google barra download e baixa pro seu computador.", ["prod:google/google-logo.png|antigravity.google/download|baixar e instalar"]),
("Faz login com a conta do Google. A mesma do plano que você ativou.", ["dialog:login|conta Google · a mesma do plano"]),
("Abre uma conversa nova e escolhe o modelo. O LABS recomenda o Neon.", ["model:Neon do Google"]),
("O Hidrogênio, segundo ele, é parecido com o Sonnet e também aparece no plano gratuito.", ["pic:google/gemini-mascote-pulando.png|Hidrogênio · parecido com o Sonnet"]),
("Na aba de plugins, liga só o que o funcionário precisa. Não tudo.", ["perms:Gmail;Drive;Só o necessário|Plugins"]),
("E nas configurações, ativa o orquestrador pra economizar token. A gente já vai ver isso.", ["sticker:google/gemini-mascote-acenando.png|ativa o orquestrador"]),
# ===== CAP 5: ensinar com referência =====
("Capítulo sete. Passo dois: ensinar o funcionário com referência.", ["step:7|Ensinar com referência"]),
("Funcionário novo não sabe o seu gosto. Você precisa mostrar o que é bom.", ["sticker:clawd-notebook.png|ele aprende vendo exemplo"]),
("O LABS fez isso de um jeito genial pra ensinar edição de vídeo.", ["pic:" + CL + "|LABS · edição com Antigravity"]),
("Ele entrou no Pinterest e pesquisou motion graphics.", ["icon:real/pinterest.png|Pinterest|pesquise o estilo que você quer"]),
("Escolheu os estilos que queria e copiou o link de cada vídeo.", ["menu:Compartilhar;Copiar link;Colar no chat"]),
("Colou tudo no chat e pediu pra IA criar uma pasta chamada referência dentro do projeto.", ["dialog:pasta|referencia · dentro do projeto"]),
("Aí mandou um pedido assim: analise esses vídeos quadro a quadro.", ["prompt:PEDIDO DO LABS|Analise esses vídeos quadro a quadro: movimentos, cores, texturas, fundo e legenda."]),
("Movimentos, cores, texturas, fundo, estilo da legenda. Tudo.", ["palette:"]),
("E separe o que você aprendeu em specs. Specs são arquivinhos de especificação.", ["folder:specs|movimento.md;cores.md;legenda.md"]),
("É o manual de estilo que o funcionário vai consultar toda vez que for trabalhar.", ["docassets:MANUAL DE ESTILO|movimento;cores;legenda;fundo|lupa.png;calendario.png;clawd-notebook.png"]),
("Isso vale pra qualquer trabalho. Não só vídeo.", ["catalog:referências"]),
("Quer legenda de post? Junta as cinco legendas que mais deram resultado e manda ele estudar.", ["phones:" + Y + "Orafavoss_yxl8YzE3rLM.jpg;" + Y + "canal-labs_XAy4qR8msG0.jpg;" + Y + "maestrosdaia_guk52GYzEqI.jpg|legenda 1;legenda 2;legenda 3"]),
("Quer relatório? Manda os três melhores relatórios que você já fez.", ["prod:clawd-notebook.png|os seus 3 melhores relatórios|vira o padrão"]),
("Quer capa? Manda as capas que mais deram clique no seu canal.", ["fan:" + Y + "big_XAy4qR8msG0.jpg;" + Y + "big_iiojiWZukN0.jpg;" + Y + "big_LhGhP1vxA8w.jpg"]),
("Referência boa é o atalho mais curto entre o que você imagina e o que ele entrega.", ["film:clawd-pulando.png|REFERÊNCIA É O ATALHO"]),
("E depois de estudar, o LABS pediu uma coisa que quase ninguém pede.", ["layers:google/gemini-mascote-pensando.png"]),
("Transforme tudo isso num plugin. Entenda cada etapa do processo pra conseguir aplicar.", ["term:pedido: transforme em plugin;entenda cada etapa;aplique sempre igual"]),
("No Claude, o nome disso é skill. No Antigravity, plugin. No Muse, é a memória dele. A ideia é a mesma.", ["nodes:Skill;Plugin;Memória"]),
("O que ele aprendeu vira um procedimento. E procedimento não esquece.", ["check:3|estudou a referência;escreveu as specs;virou procedimento"]),
# ===== CAP 6: o teste da recriação =====
("Capítulo oito. Passo três: o teste da recriação.", ["step:8|O teste da recriação"]),
("Aqui está o pulo do gato que o LABS ensinou. E eu achei brilhante.", ["sticker:lupa.png|o pulo do gato"]),
("Depois de criar o plugin, não peça vídeo novo ainda. Senão vai sair errado.", ["stamp:AINDA NÃO|red"]),
("Peça pra ele recriar um dos vídeos de referência. Igual. Quadro por quadro.", ["prompt:TESTE|Recrie o vídeo de referência número 1, igual, seguindo cada detalhe."]),
("Se ele consegue copiar idêntico, significa que ele aprendeu de verdade.", ["prod2:" + Y + "big_XAy4qR8msG0.jpg|o original|" + CL + "|a recriação"]),
("Se não consegue, você vê exatamente onde ele errou. E corrige as specs.", ["maze:google/gemini-mascote-notebook.png"]),
("É como o período de experiência de um funcionário. Você testa antes de soltar sozinho.", ["week:"]) if False else ("É como o período de experiência de um funcionário. Você testa antes de soltar sozinho.", ["dialog:experiência|primeiro teste · depois a vaga"]),
("Pra texto, faz o mesmo. Pega um post seu que bombou, apaga, e pede pra ele escrever de novo.", ["chat:escreve o post sobre o tema X no meu estilo|Aqui está o post..."]),
("Compara lado a lado com o original. Se você não sabe qual é qual, ele passou.", ["choice:post original|post do funcionário"]),
("Se você sabe na hora qual é o dele, volta pras referências e ajusta.", ["cut:clawd-detetive.png|achou a diferença? ajusta"]),
("Esse teste economiza semanas de retrabalho. Porque o erro aparece no primeiro dia, não no trigésimo.", ["num:1|DIA|pra achar o erro, não trinta|calendario.png"]),
# ===== CAP 7: imagens e assets =====
("Capítulo nove. E as imagens, as vozes, os elementos do vídeo? Quem faz?", ["step:9|Imagens e vozes"]),
("No exemplo do LABS, o próprio Antigravity gera. O Google é dono do Nano Banana, um dos melhores modelos de imagem.", ["prod:real/nb3-gemini.png|Nano Banana|modelo de imagem do Google"]),
("Ele pede pro agente gerar os assets. Assets são as pecinhas da edição: imagem, voz, ícone.", ["docassets:ASSETS|imagens;vozes;ícones;fundos|real/nb3-pics.png;real/nb3-flow.png;lupa.png"]),
("E tem uma dica de economia boa: o archive ponto org.", ["icon:real/archive.png|archive.org|um banco enorme de imagens"]),
("Em vez de gastar token gerando toda imagem, o agente busca lá.", ["pic:real/archive.png|busca antes de gerar"]),
("Aqui no canal eu uso uma regra parecida: produto citado aparece em foto real, do site oficial.", ["photo:real/google-datacenter-placa.jpg|Foto real, sempre|regra do canal"]),
("E logo de marca é sempre o logo oficial. Nunca um ícone genérico de nuvem ou cérebro.", ["grid:real/grok.svg;real/meta.svg;real/hotmart.svg;real/pinterest.png;real/archive.png;real/huggingface.png;real/cloudflare.png;real/elevenlabs.png|logos oficiais|real"]),
("Escreve isso nas specs do seu funcionário. Ele obedece regra escrita. Não obedece regra que ficou na sua cabeça.", ["prompt:REGRA NAS SPECS|Produto citado = foto real. Marca = logo oficial. Nunca ícone genérico."]),
# ===== CAP 8: a mesa de trabalho =====
("Capítulo dez. Passo quatro: dar uma mesa de trabalho pro funcionário.", ["step:10|A mesa de trabalho"]),
("Sabe quando você abre um chat novo e tem que explicar tudo de novo? Isso cansa.", ["chat:lembra do que a gente fez ontem?|Desculpe, não tenho acesso a conversas anteriores."]),
("O LABS resolve criando um projeto local. Uma pasta no seu computador.", ["dialog:novo projeto|projeto-60-videos · pasta local"]),
("No Antigravity é: nova conversa, novo projeto, escolhe a pasta, dá um nome.", ["menu:New conversation;New project;Escolher pasta;Next"]),
("Tudo que ele aprende e produz fica ali. Ele nunca esquece do que estava fazendo.", ["folder:projeto-60-videos|referencia/;specs/;assets/;videos/"]),
("No Claude é igual. Uma pasta por funcionário, com as skills, os modelos e o histórico.", ["term:minha-empresa/;  editor/  skills, specs;  social/  legendas, agenda"]),
("E uma dica que eu aprendi apanhando: um arquivo de estado.", ["sticker:calendario.png|o arquivo de estado"]),
("Quando ele não termina uma tarefa, deixa escrito o que falta. A próxima rodada lê primeiro.", ["prompt:ESTADO.md|Feito: roteiro e capas. Falta: render e upload. Próximo passo: subir às 08:30."]),
("É como o bilhete que um funcionário deixa pro turno seguinte.", ["layers:clawd-notebook.png"]),
("Com isso, ele pode cair, travar, reiniciar. Ele sempre sabe de onde continuar.", ["curve:"]) if False else ("Com isso, ele pode cair, travar, reiniciar. Ele sempre sabe de onde continuar.", ["check:3|caiu;leu o estado;continuou de onde parou"]),
# ===== CAP 9: permissões =====
("Capítulo onze. Passo cinco: quanta liberdade dar.", ["step:11|Quanta liberdade dar"]),
("No Antigravity tem um escudinho. É ali que ficam as permissões.", ["toggle:Permissões do agente"]),
("No modo pedir revisão, ele te pergunta toda hora: posso aprovar? Posso aprovar?", ["dialog:revisão|posso continuar? · aprovar · recusar"]),
("O LABS deixa no modo turbo, com acesso a tudo, pra ele não parar no meio.", ["plans:Turbo"]),
("E pra quem está começando, ele recomenda o automático.", ["model:Automático"]),
("O Maestros foi mais longe e disse que a era da supervisão da IA acabou.", ["circle:" + Y + "big_3UM2lFZklQQ.jpg|a era da supervisão acabou?"]),
("Eu concordo pela metade. E a metade que eu discordo pode te custar caro.", ["choice:concordo|discordo"]),
("O trabalho repetitivo, sim, solta. Edição, legenda, relatório, organização de pasta.", ["slots:PODE SOLTAR|edição;legenda;relatório;organização"]),
("Agora, dinheiro novo, senha, conta nova e documento pessoal: isso fica com você.", ["prod:cartao-de-credito.png|dinheiro, senha e documento|sempre com você"]),
("O próprio Rafa avisa que esses agentes conseguem guardar login, senha e até cartão. E que isso pode assustar.", ["pic:" + Y + "Orafavoss_LVq0yrhbUy0.jpg|Rafa Voss · o alerta do cartão"]),
("A regra que eu uso é simples: liberdade total dentro da cerca. Zero liberdade fora dela.", ["big:dentro|da cerca"]),
("E a cerca é aquela linha cinco da ficha. Lembra? Ela é que te deixa dormir tranquilo.", ["sticker:muse/muse-joinha.png|a linha cinco da ficha"]),
# ===== CAP 10: rotina agendada =====
("Capítulo doze. Passo seis: a rotina que roda enquanto você dorme.", ["step:12|A rotina da madrugada"]),
("Funcionário bom tem horário. Ele não espera você lembrar de chamar.", ["dock:Tarefas agendadas|nova tarefa"]),
("No Claude, você cria uma tarefa agendada. Dá um nome, um horário e o pedido.", ["term:nome: editor de cortes;roda: todo dia 05:00;pedido: leia a ficha e entregue 3 cortes"]),
("Aqui no canal, cada tarefa tem um nome que diz a rede, o que faz e a hora.", ["prompt:PADRÃO DE NOME|YOUTUBE · PRODUZ o longo · roda 06:00"]),
("Assim eu bato o olho na lista e sei quem está trabalhando e quando.", ["catalog:tarefas"]),
("Uma dica de quem já travou o computador: uma tarefa pesada por vez.", ["sticker:frigideira.png|uma tarefa pesada por vez"]),
("Se três agentes renderizam vídeo ao mesmo tempo, o computador trava e os três falham.", ["nodes:Render 1;Render 2;Render 3"]),
("Eu chamo isso de porteiro: um vai, termina, aí entra o próximo.", ["film:clawd-detetive.png|O PORTEIRO DA MADRUGADA"]),
("E o que é pesado demais pro seu computador, você manda pra um servidor na nuvem.", ["prod:real/nvidia-t4.png|servidor na nuvem|voz e render deste vídeo"]),
("A voz e a montagem deste vídeo rodaram numa placa de vídeo alugada por alguns minutos.", ["num:20|MIN|de vídeo montados na nuvem|real/nvidia.png"]),
("E o meu computador ficou livre pra eu gravar.", ["layers:clawd-pulando.png"]),
# ===== CAP X: ao vivo no Claude =====
("Capítulo treze. Agora, ao vivo: o meu funcionário de cortes, clique por clique, no Claude.", ["step:13|Ao vivo no Claude"]),
("Abre o Claude no computador. Do lado esquerdo, clica em Código.", ["dock:Claude|Código"]),
("Escolhe a pasta do projeto. Aquela mesa de trabalho que a gente criou.", ["dialog:abrir pasta|editor-de-cortes · a mesa do funcionário"]),
("Cola a ficha do funcionário. As cinco linhas.", ["prompt:COLE A FICHA|Cargo: editor de cortes. Meta: 3 por dia. Prazo: 07:00. Ferramentas: pasta e YouTube. Nunca: postar sem conferir."]),
("E pede assim: transforma essa ficha numa skill e me mostra o arquivo.", ["chat:transforma essa ficha numa skill|Criei a skill editor-de-cortes. Quer ver o SKILL.md?"]),
("Ele cria a pasta da skill e escreve o arquivo principal sozinho.", ["folder:editor-de-cortes|SKILL.md;referencias/;specs/"]),
("No topo do arquivo vem o nome e a descrição. A descrição é o crachá do funcionário.", ["term:---;name: editor-de-cortes;description: Use quando eu pedir cortes ou clipes;---"]),
("Ela diz quando ele entra em ação. Use quando eu pedir corte, clipe ou vídeo curto.", ["vs:faz vídeos|use quando eu pedir corte ou clipe"]),
("Depois vem o passo a passo. Numerado, curto, do jeito que você explicaria pra um estagiário.", ["prompt:PASSO A PASSO|1. Lê o vídeo novo. 2. Acha os 3 melhores trechos. 3. Corta vertical. 4. Confere a legenda."]),
("Agora o teste. Manda um vídeo antigo seu e pede os três cortes.", ["download:"]),
("Compara com os cortes que você já tinha feito na mão.", ["choice:cortes na mão|cortes do funcionário"]),
("Ficou bom? Ótimo. Ficou estranho? Escreve o que ficou errado direto na skill.", ["chat:o corte 2 começou no meio da frase|Anotei na skill: sempre começar no início da frase."]),
("Repete esse ciclo três vezes. Na terceira, ele já está no seu padrão.", ["check:3|primeiro teste;segundo ajuste;terceiro no padrão"]),
("Por último, agenda. Do lado esquerdo, tarefas agendadas, nova tarefa.", ["menu:Tarefas agendadas;Nova tarefa;Horário;Salvar"]),
("Nome, horário e o pedido: use a skill editor de cortes no vídeo novo da pasta.", ["toggle:Todo dia às 05:00"]),
("Pronto. Amanhã, quando você acordar, os cortes estão na pasta esperando.", ["sticker:muse/muse-foguete.png|os cortes te esperando"]),
("E o melhor: o mesmo roteiro serve pra qualquer cargo. Só muda a ficha.", ["catalog:cargos"]),
# ===== CAP Y: três funcionários pra copiar =====
("Capítulo catorze. Três funcionários pra você copiar hoje.", ["step:14|Três pra copiar"]),
("O primeiro é o caçador de pauta. O que mais economiza tempo de quem cria conteúdo.", ["icon:youtube.png|Caçador de pauta|acha o que está bombando"]),
("Cargo: achar o vídeo que mais bombou no seu nicho nas últimas quarenta e oito horas.", ["grid:" + FAB + "|Fabiano Carvalho|caçador de pauta"]),
("Meta: três pautas por dia, com o link e o motivo de cada uma ter bombado.", ["slots:A PAUTA DO DIA|link;motivo;ângulo"]),
("Prazo: antes de você acordar. É assim que nasce o tema deste vídeo, todo dia.", ["photo:" + CL + "|Pauta de hoje|achada pelo agente"]),
("O segundo é o social media. Ele pega o seu vídeo longo e transforma em legenda, post e carrossel.", ["nodes:Vídeo longo;Legenda;Carrossel"]),
("Referência dele: as cinco legendas suas que mais deram resultado.", ["phones:" + Y + "big_Iyrh_hOa1TM.jpg;" + Y + "big_LVq0yrhbUy0.jpg;" + Y + "big_3UM2lFZklQQ.jpg|post 1;post 2;post 3"]),
("Cerca dele: nunca publica sem você ver nas primeiras duas semanas.", ["perms:Rascunho;Revisão;Publica depois|Social media"]),
("O terceiro é o assistente de inbox. Ele lê os seus e-mails e separa o que precisa de você.", ["prod:lupa.png|assistente de inbox|separa o que importa"]),
("Esse é o lugar onde o Muse e o Grokbot brilham, porque já nascem ligados no seu e-mail e na sua agenda.", ["prod2:muse/muse-lendo.png|Muse lendo|real/xai.svg|Grokbot"]),
("Cerca dele: lê tudo, responde nada sem perguntar. Pelo menos no começo.", ["stamp:LÊ TUDO, RESPONDE NADA|red"]),
("Escolhe um dos três. Só um. E começa hoje.", ["film:clawd-pulando.png|ESCOLHE UM E COMEÇA HOJE"]),
# ===== CAP 11: o orquestrador =====
("Capítulo quinze. Passo sete: o chefe e o estagiário.", ["step:15|O chefe e o estagiário"]),
("No Antigravity tem uma configuração chamada orquestrador.", ["menu:Configurações;Modelos;Orquestrador"]),
("O orquestrador é quem planeja. E passa o trabalho pra um modelo mais simples executar.", ["nodes:Planeja;Divide;Executa"]),
("Resultado: você gasta menos token e consegue usar por muito mais tempo.", ["bars:"]) if False else ("Resultado: você gasta menos token e consegue usar por muito mais tempo.", ["sticker:moedas.png|menos token, mais tempo"]),
("No Claude eu faço o mesmo. O modelo forte decide e escreve. O modelo leve busca e lista.", ["prod2:clawd-notebook.png|o forte decide|clawd-pulando.png|o leve busca"]),
("Buscar vídeo, ler página, listar arquivo: modelo leve. Roteiro, capa, publicação: modelo forte.", ["docassets:QUEM FAZ O QUÊ|buscar;ler;listar;decidir|lupa.png;calendario.png;clawd-detetive.png"]),
("É como numa empresa. O diretor não fica tirando cópia. Mas também não deixa o estagiário assinar contrato.", ["choice:o estagiário busca|o diretor assina"]),
("Isso faz a sua cota render o mês inteiro, sem você ficar travado no meio da semana.", ["icon:claude.png|Claude|a cota rende o mês inteiro"]),
# ===== CAP 12: relatório =====
("Capítulo dezesseis. Passo oito: o relatório do funcionário.", ["step:16|O relatório"]),
("O que eu mais gostei no vídeo do Maestros foi a parte das decisões.", ["pic:" + Y + "maestrosdaia_3UM2lFZklQQ.jpg|as decisões que o agente tomou"]),
("Eles abriram o que o agente fez, decisão por decisão, e analisaram uma por uma.", ["strip:"]) if False else ("Eles abriram o que o agente fez, decisão por decisão, e analisaram uma por uma.", ["term:decisão 1: reativar leads antigos;decisão 2: vídeo curto às 18h;decisão 3: mensagem no WhatsApp"]),
("Isso só é possível porque o agente deixou registro de tudo.", ["folder:relatorios|segunda.md;terça.md;quarta.md"]),
("Então coloca na ficha: no fim de cada rodada, escreva um relatório curto.", ["prompt:RELATÓRIO|O que fiz. O que deu certo. O que travou. O que faço amanhã."]),
("Quatro linhas. O que fez, o que deu certo, o que travou e o que vai fazer amanhã.", ["check:4|o que fez;o que deu certo;o que travou;o que vem amanhã"]),
("Você lê em trinta segundos no celular. E sabe se o seu funcionário está entregando.", ["phones:" + Y + "manoel_capaB.jpg;" + CM + ";" + CL + "|relatório;tabela;número"]),
("E quando ele erra, você não briga. Você escreve a correção na memória dele.", ["chat:isso aqui ficou errado|Anotado. Não repito mais."]),
("Funcionário de IA que repete erro corrigido é sinal de que a correção não foi escrita.", ["cut:clawd-detetive.png|a correção tem que estar escrita"]),
# ===== CAP Z: sinais de que está pronto =====
("Capítulo dezessete. Os quatro sinais de que o seu funcionário está pronto pra trabalhar sozinho.", ["step:17|Pronto pra soltar?"]),
("Sinal um: ele passou no teste da recriação. Você não sabe dizer qual é o original.", ["prod2:" + Y + "big_tmgwfcIcD0w.jpg|o original|" + Y + "big_XAy4qR8msG0.jpg|o do agente"]) if False else ("Sinal um: ele passou no teste da recriação. Você não sabe dizer qual é o original.", ["circle:" + Y + "big_XAy4qR8msG0.jpg|qual é o original?"]),
("Sinal dois: três rodadas seguidas sem você corrigir nada importante.", ["check:3|rodada um;rodada dois;rodada três"]),
("Sinal três: quando ele trava, ele te avisa e deixa o estado escrito. Não some.", ["chat:travei no upload|Deixei o ESTADO.md. Amanhã continuo daqui."]),
("Sinal quatro: o relatório dele bate com o que você vê. Ele não inventa que fez.", ["term:relatório: 3 cortes prontos;pasta: 3 arquivos novos;confere: sim"]),
("Se os quatro sinais aparecerem, você aumenta a liberdade um degrau.", ["curve:"]) if False else ("Se os quatro sinais aparecerem, você aumenta a liberdade um degrau.", ["plans:Automático"]),
("Primeiro ele só faz rascunho. Depois ele faz e você aprova. Depois ele faz e só te avisa.", ["nodes:Rascunho;Aprovação;Só avisa"]),
("É exatamente como você faria com uma pessoa nova no time. Confiança se ganha em degraus.", ["film:muse/muse-trofeu.png|CONFIANÇA EM DEGRAUS"]),
("E se ele errar feio num degrau, você volta um degrau. Sem drama.", ["sticker:google/gemini-mascote-cafe.png|volta um degrau, sem drama"]),
("O Maestros chegou no degrau mais alto, o só avisa, porque já tinha anos de estrutura.", ["pic:" + MAE.split(";")[1] + "|Maestros da IA · anos de estrutura"]),
("Você não precisa chegar lá na primeira semana. Precisa subir o primeiro degrau.", ["dock:Degrau 1|rascunho"]),
("E cada degrau devolve um pedaço do seu dia.", ["icon:calendario.png|Seu dia|cada degrau devolve um pedaço"]),
# ===== CAP 13: os 5 erros =====
("Capítulo dezoito. Os cinco erros que fazem o seu funcionário pedir demissão.", ["step:18|Os 5 erros"]),
("Erro um: tarefa sem meta. Ele não sabe quando está bom.", ["maze:muse/muse-detetive.png"]),
("Erro dois: nenhuma referência. Ele entrega o gosto médio da internet, e não o seu.", ["choice:gosto médio da internet|o seu gosto"]),
("Erro três: liberdade demais no lugar errado. Cartão e senha na mão do agente sem cerca.", ["sticker:cartao-de-credito.png|cartão sem cerca"]),
("Erro quatro: nenhum teste antes de soltar. Você descobre o problema no dia trinta.", ["cut:google/gemini-mascote-pensando.png|sem período de experiência"]),
("Erro cinco: querer contratar dez funcionários no primeiro dia.", ["nodes:Agente 1;Agente 2;Agente 10"]),
("Começa com um. Um só. A tarefa que você mais odeia fazer toda semana.", ["big:um|só"]),
("Quando ele estiver redondo, aí você contrata o segundo.", ["check:2|o primeiro redondo;depois o segundo"]),
# ===== CAP 14: o plano de 7 dias =====
("Capítulo dezenove. O seu plano de sete dias.", ["step:19|Plano de 7 dias"]),
("Dia um: escolha a tarefa que mais rouba o seu tempo e escreva a ficha com as cinco linhas.", ["prompt:DIA 1|Escolha a tarefa. Escreva cargo, meta, prazo, ferramentas e a cerca."]),
("Dia dois: junte de três a cinco referências do que é um trabalho bem feito.", ["fan:" + Y + "big_7fUt20ytjUA.jpg;" + Y + "big_Ech1vDJjWAE.jpg;" + Y + "big_rqsNCMo_R_Q.jpg"]),
("Dia três: peça pra ele estudar as referências e escrever as specs.", ["folder:specs-do-dia-3|estilo.md;regras.md;exemplos.md"]),
("Dia quatro: o teste da recriação. Compara lado a lado.", ["prod2:" + Y + "big_LhGhP1vxA8w.jpg|o seu original|" + Y + "big_iiojiWZukN0.jpg|a versão dele"]),
("Dia cinco: crie a pasta do projeto e o arquivo de estado.", ["dialog:arquivo|ESTADO.md · o bilhete do turno"]),
("Dia seis: ligue a tarefa agendada pra rodar de madrugada.", ["toggle:Rodar todo dia às 05:00"]),
("Dia sete: leia o relatório, corrija o que precisar e escreva a correção na memória.", ["chat:lê o relatório de hoje|Fiz 3 cortes. Travei no upload. Amanhã subo às 7h."]),
("No oitavo dia, você acorda e o trabalho está feito.", ["sticker:muse/muse-comemorando.png|o oitavo dia"]),
("Parece pouco. Mas são umas cinco horas por semana que voltam pra você.", ["num:5|HORAS|por semana de volta, numa tarefa só|calendario.png"]),
("Em um ano, isso dá mais de duzentas horas. Mais de um mês de trabalho inteiro.", ["curve:"]) if False else ("Em um ano, isso dá mais de duzentas horas. Mais de um mês de trabalho inteiro.", ["layers:muse/muse-trofeu.png"]),
# ===== CAP 15: fechamento =====
("Capítulo vinte. O que muda daqui pra frente.", ["step:20|O que muda"]),
("O Maestros terminou o vídeo com uma pergunta que ficou na minha cabeça.", ["circle:" + Y + "maestrosdaia_3UM2lFZklQQ.jpg|a pergunta do final"]),
("Se isso já é possível hoje, o que vai ser possível daqui a seis meses?", ["model:Daqui a 6 meses"]),
("Os modelos vão ficar melhores. Isso é certo.", ["layers:google/gemini-mascote-trofeu.png"]),
("Mas quem já tiver a ficha, as referências, a pasta e a rotina prontas vai colher primeiro.", ["slots:QUEM COLHE PRIMEIRO|ficha;referências;pasta;rotina"]),
("Porque quando o modelo novo chegar, é só trocar o cérebro. A empresa já está montada.", ["prod2:anthropic.png|troca o modelo|clawd-notebook.png|a empresa continua"]),
("E quem ficou só no chat vai começar do zero. De novo.", ["dock:Chat novo|começar do zero"]),
("A skill grátis que monta a ficha do seu funcionário está no link da descrição e no comentário fixado.", ["pin:"]),
("Baixa, coloca na pasta de skills e fala: monta o meu primeiro funcionário.", ["menu:Configurações;Capacidades;Skills;Enviar pasta"]),
("Ela te entrevista, escreve a ficha, monta o teste e deixa a rotina pronta pra agendar.", ["check:4|entrevista;ficha;teste;rotina"]),
("Agora me conta nos comentários: qual tarefa você vai entregar pro seu primeiro funcionário?", ["chat:qual tarefa você vai delegar primeiro?|Escreve aqui embaixo 👇"]),
("Eu leio todos e as melhores viram vídeo aqui no canal.", ["grid:" + RAFA + "|Comentários viram vídeo|próximo"]),
("Se esse vídeo te ajudou, deixa o like. Isso faz ele chegar em mais gente que está afogada em tarefa.", ["like:"]),
("E se inscreve, porque amanhã tem mais um passo a passo, montado de madrugada por um agente meu.", ["sub:"]),
("Até amanhã.", ["sticker:muse/muse-acenando.png|até amanhã"]),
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
