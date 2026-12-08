---
name: videos-na-vps
description: Produz vídeos do canal Manoel Thiago (IA) de ponta a ponta, com voz e render na VPS (RunPod). Cobre tema por outliers dos 4 canais de referência, 10 títulos (método Hormozi/GaryVee), 3 capas para teste A/B e roteiro com ganchos a cada 3 s. Use SEMPRE que o Manel pedir "Vídeos na VPS", tema, pauta, título, capa, roteiro ou vídeo para o canal de IA.
---

# Vídeos na VPS — canal Manoel Thiago (IA)

Infra, voz (Helio) e estética de vídeo estão em `CLAUDE.md` na raiz do repositório: siga-os sem reinventar.
Ordem fixa: TEMA → TÍTULOS → CAPAS → ROTEIRO → VOZ/RENDER NA VPS → mostrar ao Manel para validar.
Antes de qualquer entrega técnica: confiança 1–10, tese e uma contraposição (preferência do Manel).

## 1. TEMA
1. Só estes 4 canais: Rafa Voss (@Orafavoss, UCbSAFcj6mhbAfREWVC5o6PQ), LABS (@canal-labs, UC71-YIjjuj6TeVj_cRqQMGQ), Maestros da IA (@maestrosdaia, UCEojuEA0eCL267t_G_cc0Fg), Fabiano Carvalho Jr (@fabianocarvalhojr, UCk6J-38bBJ2Lw9bDaUYFONA).
2. Dados: feed público `https://www.youtube.com/feeds/videos.xml?channel_id=<ID>` (últimos 15 vídeos com views). Pegue os 3 mais recentes de cada canal (12 candidatos).
3. **Métrica de outlier (normaliza o tamanho do canal):** `score = views do vídeo ÷ mediana de views dos 15 vídeos recentes do mesmo canal`. Compara cada vídeo com o desempenho normal do próprio canal, e não com o número de inscritos. Vídeo novo tem menos horas acumuladas, então a métrica o subestima: um score alto num vídeo de poucas horas é prova ainda mais forte. Registre as horas desde a publicação ao lado do score.
4. Pegue o melhor score de cada canal (4) e, desses, os 3 maiores. Mostre a tabela.
5. Transcrição completa dos 3 (ver Bloqueios).
6. Funda os 3 num tema único: o que têm em comum + o que cada um traz de diferente.
7. Nomeie a maior dor do público de cada canal; o tema precisa responder às 3.
8. Reforce com notícias das últimas 24 h, confirmadas em fonte primária (site oficial, blog, repositório, changelog). Se algo de hoje muda o tema, o tema incorpora.
9. Guarda: o vídeo é **tutorial/passo a passo de ferramenta**, nunca giro de notícia velha.

## 2. TÍTULO (Hormozi + GaryVee)
Gramáticas: condicional com valor e prazo ("Se eu tivesse que..., faria isso"); troca de tempo ("Me dá X minutos e eu..."); contrafactual de recomeço ("O que eu faria se..."); ultimato; verdade brutal; erro nº 1 ("Por que a maioria..."); limiar ("na frente de 99%").
Regras: transformação na frente, a ferramenta é o meio; conversar com a maior dor e prometer resolvê-la; clickbait honesto, entregue no vídeo; número como limiar ou prazo; frase falada; CAIXA ALTA em 1 a 3 palavras; até 90 caracteres; sem emoji de sirene. Gerar **10**, variando as gramáticas.

## 3. CAPA
1. Sempre parte de uma capa que já funcionou: as capas dos 3 outliers ou uma que o Manel passar. Nunca compor do zero.
2. Foto âncora única: Manel de camiseta preta lisa.
3. Geração no ChatGPT do Manel: anexar a foto dele + a capa de referência + o logo/personagem oficial; pedir a recriação com o rosto dele. Uma capa por conversa.
4. Composição: rosto dele gigante no centro (sério e confiante); palavra ou logo gigante no topo, na largura toda; cartões verticais de resultado nas laterais; fundo limpo.
5. Texto: 1 a 3 palavras gigantes que provocam sem repetir o título. Título promete, capa provoca.
6. **Fiscal antes de mostrar**: rosto inconfundivelmente dele (senão refaz sem mostrar); texto conferido letra por letra; logo e personagem oficiais; nenhum número inventado nos cartões, só prova real; leitura em 1 segundo.
7. Sempre **3 capas** com gramáticas diferentes (teste A/B do YouTube).

## 4. ROTEIRO
1. As 3 transcrições outlier viram um roteiro único.
2. Ganchos em sequência: 0–3 s, 3–6 s, ..., até 45 s. O teaser precisa prender.
3. Temperatura 9/10 para: clickbait honesto; nomear a dor; promessas fortes que resolvem a dor; gatilhos de novidade, surpresa e escassez. Aos 30 s a pessoa precisa estar convencida de que o vídeo conhece a dor dela, tem a solução e vai ensinar o passo a passo.
4. Recompensa grátis sempre que possível: skill ou automação do GitHub (confira a licença antes de distribuir) ou uma criada por nós, no comentário fixado e na descrição. Avisar logo no começo. Se o tema não permitir, pule.
5. 45 s a 1:00: CTA natural que funde tema, dor e solução num convite a seguir o canal ("IA e produção de conteúdo todos os dias").
6. 1:00 até o fim: loop de entrega de valor com storytelling, passo a passo "para leigos", objetivo.
7. Tudo que é dito aparece na tela no mesmo instante: logos e plataformas oficiais, telas, mouse clicando nas opções.
8. (Passo a passo detalhado do roteiro: o Manel ainda vai completar.)
Formato curto (1 min): 0–15 s gancho e teaser; 15–45 s o passo a passo comprimido; 45–60 s CTA.

## Bloqueios conhecidos (08/12/2026)
- **Transcrições**: o YouTube responde 429 para esta máquina, e serviços públicos de transcrição falharam. Não contornar o bloqueio. Pedir ao Manel uma das rotas: (a) ele cola as transcrições; (b) chave de uma API de transcrição (via request_credential); (c) outra rota que ele autorizar.
- **Capas**: geradas no ChatGPT dele, que esta sessão não acessa. Entregar o briefing pronto (referência + prompt + texto + fiscal). Para automatizar: chave da OpenAI (via request_credential) + a foto âncora.
