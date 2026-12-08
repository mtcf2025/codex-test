# Canal Manoel Thiago (IA): padrão de produção de vídeo na VPS (RunPod)

Aprovado pelo Manel em 08/12/2026 (clipe `entregas/teste15-helio/`). Este é o caminho padrão: seguir sem reinventar.

## Regras fixas
- **Tudo roda na VPS (pod RunPod)**: voz, cena e render. Nada no Mac. Nada de Higgsfield/ElevenLabs para voz (gasta crédito à toa).
- **Voz padrão: Helio** (Voz 1, "suave e amigável"). Clonada no OmniVoice a partir de:
  - áudio: `/workspace/piloto/voz-helio/voz-01-helio.wav` (cópia em `entregas/voz-helio/voz-01-helio.mp3`)
  - texto exato: "Em cinco dias, ele virou minha equipe inteira. Um agente de inteligência artificial montou vídeos de vinte minutos com a minha voz, produziu carrosséis, escreveu posts e cuidou de todas as tarefas agendadas, trabalhando sozinho."
  - Plano B: voz 8 (`/workspace/vozes-masc/voz08.wav`, idoso, grave).
- **Estética do canal** (referência: youtube.com/watch?v=6oyCs5clXag). Nunca usar o fundo azul quadriculado do primeiro teste.
  - fundo grafite (#09090A a #202022, radial) com grão leve; tudo centralizado
  - kicker pequeno cinza em caixa alta e espaçado
  - título branco Montserrat ExtraBold em caixa alta; número/destaque em Playfair Display itálico coral (#E2553F)
  - barra vermelha curta abaixo do título; subtítulo cinza pequeno
  - `@manoelthiago_` no canto superior esquerdo; selo vermelho inclinado (-8°) no canto inferior direito
  - legenda palavra a palavra embaixo, centralizada
  - Template: `entregas/teste15-helio/index.html` + `dados15.js` (no volume: `/workspace/teste15/`)

## Infra (RunPod, API v2 `https://api.runpod.io/v2`, chave injetada pelo proxy)
- Pod padrão: RTX 4090, SECURE, EU-RO-1, disco 20 GB, imagem `runpod/pytorch:2.2.0-cu1320-torch280-ubuntu2404`, volume `ianhx2kwmz` em `/workspace`.
- Sempre: ler saldo + listar pods antes; encerrar pod e confirmar lista vazia no fim; declarar custo medido pelo saldo.
- Exec: `POST /v2/pods/{id}/exec`, até 25 s por chamada e **4.096 caracteres por comando**. Upload em pedaços base64 de 4.000; download em pedaços de 600 KB (stdout até 1 MiB).
- A cada pod novo: `playwright install-deps chromium` (~10 s). Chromium fica no volume (`PLAYWRIGHT_BROWSERS_PATH=/workspace/ms-playwright`).
- Síntese: `sint15.py` (melhor de até 3 takes por cena, conferência por Whisper; Whisper em CPU, pois o cuBLAS falha na GPU). Render: `longo_render.py --partes 6-8`.
- Medido em 08/12: modelo carrega em ~73 s; síntese ~0,4 s por segundo de áudio; render ~20 quadros/s com 6 a 8 processos; clipe de 15 s ≈ 4,5 min de pod ≈ US$ 0,02 a 0,07.

## Pendências conhecidas
- Selo sobrepõe o fim da legenda: subir o selo ou estreitar a legenda.
- Roteiro de "15 s" na voz Helio precisa de ~38 a 40 palavras (o teste com 29 palavras deu 12,4 s).
