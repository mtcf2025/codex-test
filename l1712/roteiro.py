# Longo de 17/12/2026 (~12 min): Muse Video 2 da Meta, copiar o ritmo de um Reel viral. Uso: python3 roteiro.py <pasta_saida>
import json, re, sys
from collections import Counter
REF1, REF2, REF3 = "m17/ref-je1PIfKceO4.jpg", "m17/ref-bneyafInHyg.jpg", "m17/ref-dBxBgkrTxh8.jpg"
ML = "m17/muse-logo.png"
PR = "PROMPT NO MUSE · VIDEO 2"
R = [
# ===== GANCHO 0:00-0:45 =====
("A Meta acabou de lançar uma IA que copia o ritmo de qualquer Reel viral.", ["icon:"+ML+"|Muse Video 2|acabou de sair"]),
("Um criador refez a edição de um Reel por um dólar e trinta.", ["num:1.3|dólar|o custo da edição|"]),
("Em vez de pagar trezentos dólares pra um editor.", ["vs:US$ 300 no editor|US$ 1,30 na IA"]),
("O vídeo dele teve mais comentário do que curtida.", ["num:758|comentários|mais que as 626 curtidas|"]),
("Quase todo mundo escrevendo uma palavra só, pedindo o passo a passo.", ["phones:muse/muse-megafone.png;muse/muse-surpreso.png;muse/muse-lendo.png|Meta;Meta;Meta"]),
("Hoje eu te entrego esse passo a passo inteiro. Aqui. De graça.", ["slots:HOJE VOCÊ LEVA|o Reel de referência;o prompt pronto;o vídeo no ar"]),
("E essa IA não é qualquer uma.", ["pic:m17/zuck.jpg|Mark Zuckerberg · CEO da Meta"]),
("No ranking da Arena, ela estreou em primeiro lugar em vídeo.", ["num:1|º lugar|texto pra vídeo na Arena|"+ML]),
("Na frente do Gemini, do Google.", ["choice:Gemini Omni 1.2 Flash|Muse Video 2"]),
("Ela cria, estende e edita vídeo com som. Até trinta segundos por cena.", ["nodes:Cria;Estende;Edita;Som junto"]),
("E edita só o que você pedir, sem estragar o resto.", ["layers:"+REF1]),
("Só que tem um detalhe que quase ninguém está falando.", ["stamp:O DETALHE|red"]),
("Usar do jeito errado deixa o vídeo com cara de IA genérica.", ["maze:"+REF2]),
("E o seu Reel morre com cem views.", ["num:100|views|e o Reel morre ali|"]),
("Fica comigo que eu te mostro o jeito certo, em seis passos.", ["menu:Referência;Prompt;Gera;Personagem;Edita;Publica"]),
# ===== CTA 0:45-1:00 =====
("E se você quer aprender a usar IA pra criar conteúdo todo dia, sem depender de editor, se inscreve agora.", ["sub:"]),
("Aqui no canal sai um tutorial desses todo santo dia. Bora pro passo a passo.", ["week:"]),
# ===== CAP 1: o que a Meta lançou =====
("Capítulo um. O que a Meta lançou, sem enrolação.", ["step:1|O que a Meta lançou"]),
("Foram dois modelos de uma vez: o Muse Video 2 e o Muse Image 2.", ["prod2:"+ML+"|Muse Video 2|muse/meta-3d.png|Muse Image 2"]),
("O de vídeo cria clipes de quatro a trinta segundos, em setecentos e vinte pê.", ["num:30|segundos|por clipe, em 720p|"+ML]),
("E o som já nasce junto com a imagem. Fala, música e barulho, sincronizados.", ["film:"+REF3+"|ÁUDIO NASCE JUNTO"]),
("O Zuckerberg falou que é um avanço grande em vídeo mais longo e em edição por conversa.", ["circle:m17/zuck.jpg|Zuckerberg · post no X, 16/12"]),
("E o Alexandr Wang, o chefe de IA da Meta, resumiu numa frase.", ["pic:m17/wang.jpg|Alexandr Wang · chefe de IA da Meta"]),
("O vídeo com IA sai do clipe solto e passa a contar a história inteira.", ["phones:"+REF1+";"+REF2+";"+REF3+"|cena 1;cena 2;cena 3"]),
("Já o Muse Image 2 é o de imagem. Mais realista, e mantém o mesmo rosto em várias edições.", ["prod:muse/muse-notebook.png|Muse Image 2|o mesmo rosto em toda edição"]),
("Os dois trabalham juntos: você cria a imagem, e depois dá movimento e som pra ela.", ["nodes:Muse Image 2;Referências;Muse Video 2;Vídeo com som"]),
("Onde está liberando? No app do Muse, primeiro. Começou ontem e vai chegando aos poucos.", ["muse:resposta|muse/muse-acenando.png"]),
("No Instagram, tem a opção Restyle, que transforma foto em vídeo animado no Story.", ["icon:m17/ig.png|Restyle|foto vira Story animado"]),
("No WhatsApp, a Meta AI do chat ganhou imagem e edição melhores.", ["icon:m17/whatsapp.png|Meta AI no chat|imagem e edição melhores"]),
("E pra quem programa, os dois estão na API da Meta e no Muse Code.", ["term:muse-video-2.0;muse-image-2.0;Meta Model API · Muse Code"]),
# ===== CAP 2: por que isso importa =====
("Capítulo dois. Por que isso muda o jogo pra quem posta todo dia.", ["step:2|Por que muda o jogo"]),
("Seja sincero. Qual é a parte que mais te trava? Gravar, ou editar?", ["choice:gravar|editar"]),
("Pra quase todo criador, a resposta é a mesma. A edição.", ["big:o gargalo|é a edição"]),
("Pensa em quanto tempo você gasta pra editar um Reel de um minuto. Duas, três horas?", ["num:3|horas|pra editar 1 minuto|"]),
("Agora imagina isso caindo pra alguns minutos de conversa.", ["phones:muse/muse-dormindo.png;muse/muse-foguete.png|3 horas;minutos"]),
("E quando a edição demora, você posta menos. E quem posta menos, cresce menos.", ["choice:postar 1 vez por semana|postar todo dia"]),
("É ela que come a sua noite, o seu fim de semana e o seu dinheiro.", ["sticker:moedas.png|noite, fim de semana e dinheiro"]),
("O criador que viralizou ontem mostrou um caminho diferente.", ["phones:muse/muse-apontando.png;"+REF1+";muse/muse-joinha.png|referência;bruto;pronto"]),
("Ele pega um Reel de referência, que já bombou, e o material bruto dele.", ["prod2:"+REF2+"|Reel de referência|"+REF3+"|material bruto"]),
("E pede pra IA reconstruir o mesmo ritmo, o mesmo motion e a mesma energia no bruto.", ["slots:A IA COPIA|o ritmo;o motion;a energia"]),
("A frase da legenda dele resume bem: orçamento grande deixou de ser vantagem.", ["grid:muse/muse-trofeu.png;moedas.png;maco-de-dinheiro.png;muse/muse-foguete.png"]),
("Agora repara numa coisa importante. Copiar o ritmo não é copiar o vídeo do outro.", ["vs:copiar o vídeo do outro|copiar só o ritmo"]),
("A história, a fala e a imagem são suas. O que você pega emprestado é a estrutura que prende.", ["docassets:A SUA PEÇA|sua história;sua fala;seu rosto;ritmo da referência|muse/muse-lendo.png;muse/muse-pensando.png;muse/muse-acenando.png"]),
("E é exatamente isso que eu vou te ensinar agora.", ["cut:muse/muse-apontando.png|bora"]),
# ===== CAP 3: passo 1 referência =====
("Capítulo três. Passo um: achar o Reel de referência certo.", ["step:3|Passo 1 · a referência"]),
("Aqui todo mundo erra. Pega o vídeo que achou bonito e pronto.", ["stamp:ERRO COMUM|red"]),
("Bonito não importa. Importa o que performou muito acima do normal.", ["fan:"+REF1+";"+REF2+";"+REF3]),
("Isso tem nome: outlier. É o vídeo que fez muitas vezes a média do próprio perfil.", ["num:10|x|a média do próprio perfil|"+REF2]),
("Por que isso funciona? Porque o algoritmo já testou aquele formato com milhares de pessoas pra você.", ["nodes:Formato;Milhares de pessoas;Algoritmo aprova;Seu molde"]),
("Como achar? Abre o perfil de três criadores do seu nicho e olha os últimos vinte Reels.", ["phones:muse/muse-detetive.png;muse/muse-lendo.png;muse/muse-pensando.png|perfil 1;perfil 2;perfil 3"]),
("Procura aquele que tem cinco, dez vezes mais views que os vizinhos.", ["strip:"+REF3]),
("E dá preferência pro que saiu nos últimos sete dias. Formato também envelhece.", ["sticker:calendario.png|últimos 7 dias"]),
("Outra dica de ouro: olha os comentários. Se tem mais comentário do que curtida, tem desejo ali.", ["num:758|vs 626|comentários contra curtidas|"+REF1]),
("Salva o link do Reel. Esse é o seu molde.", ["muse:salvos|muse/muse-joinha.png"]),
# ===== CAP 4: passo 2 o prompt =====
("Capítulo quatro. Passo dois: o prompt de referência.", ["step:4|Passo 2 · o prompt"]),
("Esse é o coração do método. Lá fora estão chamando de reference matching prompt.", ["icon:"+ML+"|reference matching|o prompt que copia o ritmo"]),
("Em vez de pedir faz um vídeo legal, você descreve o que a referência faz, em cinco partes.", ["slots:AS 5 PARTES|ritmo;câmera;texto;energia;som"]),
("Parte um, o ritmo. Quanto tempo dura cada corte. Por exemplo: um corte a cada segundo e meio.", ["num:1.5|segundo|por corte, como na referência|"]),
("Parte dois, a câmera. Zoom rápido, câmera na mão, ou travada no tripé.", ["menu:Zoom rápido;Câmera na mão;Tripé"]),
("Parte três, o texto na tela. Onde aparece, de que tamanho, e em que momento entra.", ["phones:"+REF1+";"+REF2+"|texto no topo;texto no meio"]),
("Parte quatro, a energia. Calma e explicativa, ou acelerada e cheia de impacto.", ["choice:calma e explicativa|acelerada e com impacto"]),
("E parte cinco, o som. Trilha baixa por baixo da voz, ou batida marcando cada corte.", ["film:"+REF1+"|A BATIDA MARCA O CORTE"]),
("Repara que nenhuma dessas partes fala do assunto. O assunto é seu. O molde é da referência.", ["vs:o assunto da referência|o seu assunto no molde dela"]),
("Não sabe descrever a referência? Pede pra própria IA. Manda o Reel e pergunta como é o ritmo dele.", ["prompt:"+PR+" · ANÁLISE|Assiste esse Reel e me diz: quanto dura cada corte, como a câmera se mexe e onde entra o texto"]),
("Ela te devolve a descrição pronta, e você só cola no pedido de geração.", ["nodes:Reel viral;Descrição da IA;Seu prompt;Vídeo novo"]),
("Junta as cinco partes num pedido só, em português mesmo.", ["prompt:"+PR+"|Recria o ritmo deste Reel no meu vídeo bruto: corte a cada 1,5 s, zoom rápido na fala, texto grande no topo, energia alta, batida marcando os cortes"]),
("Esse prompt completo vai estar na descrição desse vídeo. É só copiar e trocar pelo seu.", ["muse:roteiro|muse/muse-lendo.png"]),
("E um detalhe que faz muita diferença: anexa a própria referência junto com o pedido.", ["docassets:ANEXOS DO PEDIDO|Reel de referência;seu vídeo bruto;sua foto|"+REF2+";"+REF3+";muse/muse-acenando.png"]),
("A API do Video 2 aceita até vinte imagens e cinco vídeos de referência num pedido.", ["num:20|imagens|e 5 vídeos de referência|"+ML]),
("Ou seja, quanto mais claro o molde, mais perto o resultado fica do que você quer.", ["circle:"+REF2+"|o molde"]),
# ===== CAP 5: passo 3 gerar e estender =====
("Capítulo cinco. Passo três: gerar, estender e juntar as cenas.", ["step:5|Passo 3 · gerar e estender"]),
("Cada geração vai de quatro a trinta segundos. Um Reel de sessenta são duas ou três cenas.", ["slots:REEL DE 60 S|cena de 30 s;cena de 20 s;cena de 10 s"]),
("E aqui entra o recurso que mais me impressionou: estender a partir do último quadro.", ["strip:"+REF1]),
("A IA pega o quadro final da cena e continua dali. Sem pulo, sem trocar o personagem.", ["film:"+REF2+"|CONTINUA DO ÚLTIMO QUADRO"]),
("Depois ela junta os clipes num vídeo só, mais longo.", ["nodes:Cena 1;Cena 2;Cena 3;Vídeo final"]),
("Antes de gerar, escolhe o formato. São seis, do cinema largo até o vertical.", ["menu:21:9;16:9;4:3;1:1;3:4;9:16"]),
("Uma dica: pede cenas curtas primeiro, de oito a dez segundos, e só estende o que ficou bom.", ["num:8|a 10 s|a cena de teste|"+ML]),
("Assim você não perde tempo esperando trinta segundos de um vídeo que vai pro lixo.", ["sticker:lupa.png|só estende o que ficou bom"]),
("Pra Reels, Shorts e TikTok, é sempre o nove por dezesseis.", ["phones:"+REF3+";"+REF1+";"+REF2+"|Reels;Shorts;TikTok"]),
("E não aceita o primeiro resultado. Pede ajuste na mesma conversa.", ["muse:edita|muse/muse-notebook.png"]),
("A Meta chama isso de edição em vários turnos. Você conversa com o vídeo até ficar do seu jeito.", ["icon:muse/meta-3d.png|vários turnos|você conversa com o vídeo"]),
("Corta mais rápido aqui. Aumenta o texto ali. Troca a música do final.", ["slots:AJUSTES NA CONVERSA|corta mais rápido;texto maior;troca a música"]),
# ===== CAP 6: passo 4 personagem =====
("Capítulo seis. Passo quatro: o personagem que não muda de cara.", ["step:6|Passo 4 · o personagem"]),
("Esse era o maior defeito de vídeo com IA. Em cada cena, a pessoa vinha com um rosto diferente.", ["maze:"+REF3]),
("O Muse Image 2 foi feito justamente pra isso: manter o mesmo rosto em todas as edições.", ["prod:muse/muse-joinha.png|Muse Image 2|mesmo rosto, edição por edição"]),
("O caminho é simples. Primeiro cria o personagem numa imagem, com uma ou mais referências.", ["grid:muse/muse-acenando.png;muse/muse-pensando.png;muse/muse-surpreso.png;muse/muse-comemorando.png"]),
("Pode ser você, um mascote da sua marca, ou o seu produto.", ["slots:O PERSONAGEM|você;seu mascote;seu produto"]),
("Depois manda essa imagem pro Video 2 dar movimento e som.", ["nodes:Foto do personagem;Muse Video 2;Cena com som"]),
("A Meta diz que o Video 2 mantém personagem, produto e estilo de acordo com as referências.", ["layers:muse/muse-notebook.png"]),
("E na imagem, a edição fica só no que você pediu. O resto continua intacto.", ["vs:refazer tudo do zero|mudar só o que pediu"]),
("Isso vale ouro pra capa. Você troca o fundo e o texto, e o seu rosto continua o seu rosto.", ["circle:"+REF1+"|capa: muda o fundo, o rosto fica"]),
# ===== CAP 7: passo 5 editar o bruto =====
("Capítulo sete. Passo cinco: editar o vídeo bruto que você já gravou.", ["step:7|Passo 5 · editar o bruto"]),
("Esse é o uso que viralizou. Você não precisa gerar nada do zero.", ["big:nada do zero|o seu bruto já serve"]),
("Você manda o vídeo que gravou no celular e descreve a mudança.", ["prompt:"+PR+" · EDIÇÃO|Deixa a câmera mais dinâmica, troca o fundo por um escritório à noite e mantém a minha fala igual"]),
("O Video 2 muda o visual, a câmera, o movimento ou o som.", ["menu:Visual;Câmera;Movimento;Som"]),
("E mantém o resto da cena, incluindo a duração e o tempo de cada fala.", ["num:0|segundos|de fala fora do lugar|"+REF3]),
("Segundo o Alexandr Wang, a edição muda só o que você descreveu.", ["sticker:m17/wang.jpg|muda só o que você descreveu"]),
("Ou seja, a sua voz continua sincronizada com a sua boca. Isso é o que separa amador de profissional.", ["choice:voz fora da boca|voz sincronizada"]),
("Teste prático. Grava trinta segundos falando, sem cenário, sem luz especial.", ["prod:muse/muse-foguete.png|30 s de bruto|celular, sem cenário"]),
("Manda junto o Reel de referência, e pede o mesmo ritmo e o mesmo motion.", ["docassets:O TESTE|bruto de 30 s;Reel de referência;prompt das 5 partes|"+REF3+";"+REF2+";"+ML]),
("Em poucos minutos você tem uma versão no estilo que já provou que funciona.", ["phones:"+REF2+";muse/muse-comemorando.png|antes;depois"]),
("Agora compara lado a lado. Abre a referência e o seu vídeo e assiste os dois juntos, sem som.", ["prod2:"+REF2+"|a referência|"+REF1+"|o seu vídeo"]),
("Sem som você enxerga o ritmo de verdade. Se os cortes batem, passou.", ["film:"+REF1+"|SEM SOM, SÓ O RITMO"]),
("E se não ficou bom, não começa de novo. Fala o que mudar, na mesma conversa.", ["prompt:"+PR+" · AJUSTE|Mantém tudo, só deixa os cortes mais rápidos no começo e o texto maior"]),
# ===== CAP 8: passo 6 voz, som e publicar =====
("Capítulo oito. Passo seis: voz, som e publicação.", ["step:8|Passo 6 · som e publicação"]),
("Se você usa a API, dá pra mandar até cinco áudios de referência, de voz ou de música.", ["num:5|áudios|de voz ou música de referência|"]),
("Assim a mesma voz se mantém em todas as cenas, sem mudar de timbre no meio.", ["film:"+REF3+"|A MESMA VOZ EM TODA CENA"]),
("E tem uma coisa que você precisa saber antes de postar.", ["cut:muse/muse-detetive.png|antes de postar"]),
("Tudo que sai do Muse e da Meta AI vem com uma marca d'água invisível, chamada Content Seal.", ["icon:muse/meta-vidro.png|Content Seal|marca d'água invisível"]),
("Você não vê, mas as plataformas conseguem ler.", ["layers:"+REF2]),
("Então faz do jeito certo. Quando o vídeo tiver imagem realista feita por IA, marca o rótulo de IA.", ["icon:instagram.png|rótulo de IA|marca antes de publicar"]),
("Esconder não compensa. Post sem rótulo pode perder alcance, e aí todo o trabalho foi à toa.", ["stamp:NÃO ESCONDE|lime"]),
# ===== CAP 9: limites =====
("Capítulo nove. Onde ela ainda perde pro editor humano. Porque eu não vou te vender milagre.", ["step:9|Os limites, sem milagre"]),
("Primeiro limite. A resolução é setecentos e vinte pê. Pra Reels serve, pra cinema não.", ["choice:cinema em 4K|Reels em 720p"]),
("Segundo. Cada geração vai até trinta segundos. Vídeo longo você monta em pedaços.", ["slots:VÍDEO LONGO|pedaço 1;pedaço 2;pedaço 3;emenda"]),
("Terceiro. Está liberando aos poucos. Se ainda não apareceu pra você, aparece nos próximos dias.", ["muse:gratis|muse/muse-pensando.png"]),
("Quarto. A Meta ainda não divulgou preço nem limite de uso no aplicativo.", ["grid:moedas.png;cartao-de-credito.png;cadeado-e-chave.png;muse/muse-surpreso.png"]),
("Então aquele um dólar e trinta é o custo que um criador mostrou. Não é tabela oficial.", ["docassets:O QUE É OFICIAL|720p;até 30 s;liberando aos poucos;preço não divulgado|"+ML+";muse/meta-3d.png;muse/muse-pensando.png"]),
("E nos óculos Ray-Ban da Meta, o Muse está chegando primeiro só pra quem mora nos Estados Unidos.", ["icon:m17/meta-logo.png|Ray-Ban Meta|só nos EUA por enquanto"]),
("E quinto, o mais importante. A ideia continua sendo sua.", ["cut:muse/muse-pensando.png|a ideia é sua"]),
("A IA copia ritmo, não copia ideia boa. Gancho fraco com motion bonito continua gancho fraco.", ["choice:motion bonito|gancho forte"]),
# ===== CAP 10: contraponto Adobe =====
("Capítulo dez. Enquanto isso, do outro lado, tem criador revoltado.", ["step:10|O outro lado"]),
("Segundo o Gizmodo, a Adobe vai deixar o usuário desligar os recursos de IA.", ["icon:m17/adobe.png|botão de desligar|segundo o Gizmodo"]),
("A publicação passou de mil e quatrocentas reações, a maioria comemorando.", ["num:1417|reações|no post do Gizmodo|m17/adobe.png"]),
("A queixa é assinatura cara e IA empurrada sem pedir.", ["slots:A QUEIXA|assinatura cara;IA sem pedir;treino em arte alheia"]),
("E olha a ironia. A própria Adobe disse que vai levar os modelos do Muse pro Firefly.", ["prod2:"+ML+"|Muse Video 2|m17/adobe.png|Adobe Firefly · em breve"]),
("E a Runway já colocou os dois modelos pra rodar na plataforma dela.", ["nodes:Muse Video 2;Runway;Seu projeto"]),
("A lição é clara. Ninguém quer IA empurrada. Todo mundo quer IA que obedece.", ["big:IA que obedece|não IA empurrada"]),
("E é exatamente isso que esse método faz: você manda, ela executa o seu molde.", ["prod:muse/muse-joinha.png|você manda|ela executa o seu molde"]),
# ===== CAP 11: novidades =====
("Capítulo onze. Três novidades das últimas horas que te ajudam nesse processo.", ["step:11|Novidades das últimas horas"]),
("Novidade um. Um dia antes do Muse, o Google lançou o Google Flow.", ["pic:real/nb3-flow.png|Google Flow · Google"]),
("Ou seja, a briga do vídeo com IA está esquentando, e quem ganha é você, com ferramenta melhor.", ["choice:Google Flow|Muse Video 2|0"]),
("Novidade dois. O Google lançou o Gemini Live, uma voz que vê, ouve e fala ao mesmo tempo.", ["icon:real/gemini_logo.png|Gemini Live|vê, ouve e fala junto"]),
("Ela não espera você terminar de falar. Ela interrompe, como gente.", ["num:70|idiomas|no Gemini Live 1|real/gemini_logo.png"]),
("Pra criador, isso vira parceiro de brainstorm que olha a sua tela enquanto você roteiriza.", ["nodes:Sua tela;Gemini Live;Ideia de roteiro"]),
("Novidade três. A OpenAI lançou o Skydive, o ChatGPT controlando o seu Mac por voz.", ["icon:real/openai-logo.png|Skydive|o ChatGPT no seu Mac"]),
("A empresa diz que ficou mais de dez vezes mais rápido que o modelo anterior.", ["num:10|x|mais rápido, segundo a OpenAI|"]),
("Mas a imprensa já levantou dúvida sobre custo e privacidade. Vai com calma antes de liberar o computador inteiro.", ["stamp:VAI COM CALMA|red"]),
# ===== CAP 12: resumo + checklist =====
("Capítulo doze. O checklist pra fazer hoje. Tira print.", ["step:12|Checklist de hoje"]),
("Um: acha um Reel outlier do seu nicho, dos últimos sete dias.", ["check:1-6|Reel outlier de 7 dias;prompt das 5 partes;formato 9:16;personagem fixo;edição no bruto;rótulo de IA"]),
("Dois: escreve o prompt das cinco partes. Ritmo, câmera, texto, energia e som.", ["prompt:"+PR+" · SEU|Ritmo: corte a cada 1,5 s. Câmera: zoom na fala. Texto: grande no topo. Energia: alta. Som: batida nos cortes"]),
("Três: gera no formato nove por dezesseis e estende a partir do último quadro.", ["phones:muse/muse-foguete.png;muse/muse-comemorando.png;muse/muse-trofeu.png|gera;estende;junta"]),
("Quatro: mantém o mesmo personagem com o Image 2.", ["prod:muse/muse-surpreso.png|o seu personagem|fixo em toda cena"]),
("Cinco: edita o seu bruto em vez de gerar tudo do zero.", ["layers:"+REF3]),
("E seis: marca o rótulo de IA e publica.", ["icon:youtube.png|publica|com rótulo de IA"]),
("E um bônus: testa pelo menos três versões do mesmo Reel. Quase sempre uma sai muito melhor que as outras.", ["slots:3 VERSÕES|versão A;versão B;versão C"]),
("Fez os seis? Você tem um Reel no ritmo do viral, com a sua cara, gastando quase nada.", ["num:6|passos|e o Reel no ar|"]),
("Quem testa hoje sai na frente. Quem espera, vai ver todo mundo usando daqui a um mês.", ["vs:esperar um mês|testar hoje"]),
# ===== FECHAMENTO =====
("E lembra: o prompt completo está na descrição, pronto pra copiar.", ["docassets:NA DESCRIÇÃO|o prompt das 5 partes;as fontes;os capítulos|"+ML+";muse/muse-lendo.png;muse/muse-joinha.png"]),
("Agora me conta aqui nos comentários: qual Reel viral você vai usar de molde primeiro?", ["muse:dm|muse/muse-megafone.png"]),
("Eu leio e respondo todos.", ["circle:muse/muse-lendo.png|eu leio todos"]),
("Se esse vídeo te ajudou, deixa o like. Isso faz ele chegar em mais gente igual a você.", ["like:"]),
("E se inscreve, porque aqui sai um tutorial de IA e produção de conteúdo todo santo dia.", ["sub:2"]),
("O próximo vai ser ainda mais absurdo. Te vejo lá.", ["cut:muse/muse-acenando.png|até amanhã"]),
]
VOZ = {"Muse Video 2": "Miúz Vídeo dois", "Muse Image 2": "Miúz Ímidj dois", "Muse Code": "Miúz Côude", "Muse": "Miúz",
       "Video 2": "Vídeo dois", "Image 2": "Ímidj dois", "Reels": "Ríls", "Reel": "Ríl", "Zuckerberg": "Zâkerberg",
       "Alexandr Wang": "Alécsander Uâng", "Wang": "Uâng", "Gemini": "Djémini", "Google": "Gúgol", "OpenAI": "Ôupen Ei Ai",
       "ChatGPT": "Chat GPT", "Skydive": "Scáidaiv", "Gizmodo": "Guizmôdo", "Firefly": "Fáierflai", "Runway": "Rânuei",
       "Adobe": "Adóbi", "Restyle": "Ri-stáil", "Content Seal": "Cóntent Síl", "reference matching prompt": "réferens métching prômpt",
       "prompt": "prômpt", "Shorts": "Chórts", "TikTok": "Tíquetóc", "WhatsApp": "Uótsap", "Story": "Stóri", "API": "A P I",
       "Arena": "Arêna", "motion": "môuchon", "outlier": "áutlaier", "Mac": "Méc", "Flow": "Flôu", "Live": "Láiv", "IA": "I A"}
if __name__ == "__main__":
    out = sys.argv[1]
    falas = [f for f, _ in R]; beats = [b for _, b in R]
    voz = []
    for f in falas:
        for a, b in VOZ.items(): f = re.sub(r"\b" + re.escape(a) + r"\b", b, f)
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
    RICOS = {"chat","prompt","model","download","dialog","term","folder","menu","toggle","pin","catalog","grid","icon","circle","film","maze","plans","fan","phones","layers","docassets","nodes","choice","slots","pic","photo","duo","cut","sticker","strip","sub","like","curve","palette","num","table","artifact","dock","perms","muse","prod","prod2","check"}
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
