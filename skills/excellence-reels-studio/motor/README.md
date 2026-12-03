# Motor de produção (v6)

Três programas que fazem a skill **produzir vídeo**, e não só roteiro:

| Arquivo | Para quê |
|---|---|
| `montar.py` | Renderiza o Reel a partir de um projeto JSON (final ou prévia) |
| `graficos.py` | Cria grafismos animados com transparência e efeitos sonoros próprios |
| `qc.py` | Controle de qualidade automático + folha de contato |
| `fontes/` | DM Sans e Cormorant Garamond (licença OFL, uso livre) |
| `dicionario-extra.txt` | Termos e marcas que o corretor ortográfico deve aceitar |

## Instalação

- **Nuvem (Claude Code):** já funciona. Rode `pip install pillow pyspellchecker` se faltar algo.
- **Mac:** `brew install ffmpeg python` e depois `pip3 install pillow pyspellchecker`.

## Fluxo de um vídeo bruto

```bash
# 1. ver os cortes de pausa que serão feitos (não renderiza)
python3 motor/montar.py projetos/002-x/projeto.json --so-cortes
# 2. prévia leve para aprovação (540x960, marca PRÉVIA)
python3 motor/montar.py projetos/002-x/projeto.json --previa
# 3. depois do OK: vídeo final 1080x1920
python3 motor/montar.py projetos/002-x/projeto.json
# 4. controle de qualidade obrigatório
python3 motor/qc.py projetos/002-x/saida/reel.mp4 projetos/002-x/trabalho
```

Para fazer uma alteração pontual, edite só o campo desejado no `projeto.json` (texto,
tempo, camada, volume) e rode o passo 2 ou 3 de novo.

## Campos do projeto.json

| Campo | Exemplo | O que faz |
|---|---|---|
| `fonte` | `"bruto.mov"` | Vídeo bruto. Sem ele, usa `duracao` + `fundo` (animatic ou vídeo só de grafismos) |
| `cortar_pausas` | `{"limiar_db": -32, "min": 0.35, "folga": 0.08}` | Remove silêncios maiores que `min` segundos |
| `trechos` | `[{"in": 3.2, "out": 7.9, "zoom": [1.0, 1.05], "foco_y": 0.4}]` | Cortes manuais na ordem desejada (tempos do bruto). Substitui `cortar_pausas` |
| `zoom_auto` | `true` | Alterna enquadramento aberto e fechado entre os trechos (jump cut com punch-in) |
| `palavras_arquivo` | `"transcricao.json"` | Palavras com tempo (`{w, start, end}`), no formato do edicaovideo/Whisper |
| `palavras_no_tempo_do_bruto` | `true` | Remapeia as legendas para depois dos cortes |
| `destaques` | `["músculo", "gordura"]` | Palavras sempre na cor de destaque |
| `estilo_legenda` | `{"fonte": "DM Sans 9pt", "tamanho": 74, "cor": "#FFFFFF", "destaque": "#C4A060", "y": 1340, "palavras_por_tela": 3, "maiusculas": false}` | Visual da legenda |
| `textos` | `[{"texto": "−10 kg", "inicio": 0.2, "fim": 1.6, "y": 820, "tamanho": 190, "animacao": "slam", "cor": "#C4A060"}]` | Textos grandes animados (`pop`, `fade`, `slam`); `caixa` põe fundo colorido |
| `camadas` | `[{"arquivo": "recursos/b1.mov", "inicio": 8, "fim": 11, "fade": 0.15, "largura": 1080, "x": "(W-w)/2", "y": "(H-h)/2"}]` | Imagens, vídeos e grafismos por cima |
| `sfx` | `[{"arquivo": "recursos/impacto.wav", "t": 16.8, "vol": 0.6}]` | Efeitos sonoros no tempo exato |
| `trilha` | `{"arquivo": "music/x.mp3", "vol": 0.25, "ducking": true}` | Música que abaixa quando há fala |
| `audio` | `{"limpeza": true, "lufs": -14}` | Redução de ruído e nivelamento |
| `cor` | `{"contraste": 1.05, "saturacao": 1.07, "gama": 1.0, "brilho": 0, "quente": true}` | Correção de luz e cor |
| `saida` | `"saida/reel.mp4"` | Arquivo final (a prévia ganha `-PREVIA`) |

Os arquivos gerados ficam em `trabalho/` (`legendas.ass`, `linha-do-tempo.json`,
`filtro.txt`). Eles servem para auditoria e para o `qc.py`.

## Grafismos

```bash
python3 motor/graficos.py barra    recursos/b1.mov --rotulo "−10 kg" --pct 0.62
python3 motor/graficos.py contador recursos/b5.mov --de 0 --ate 15 --sufixo "%" --legenda "linha 1|linha 2" --fonte "Fonte: ..."
python3 motor/graficos.py cinetico recursos/g1.mov --texto "NÃO É PERDER VOCÊ" --destaque "VOCÊ"
python3 motor/graficos.py checklist recursos/g6.mov --itens "Proteína|Treino de força|Composição corporal" --dur 8
python3 motor/graficos.py card     recursos/card.mp4 --marca "Excellence Health" --nome "Dr. Fernando Bernardes" --registro "CRM-GO 9372"
python3 motor/graficos.py sfx      recursos/
```

As cores podem ser trocadas com `--cor-fundo`, `--cor-a`, `--cor-b` e `--cor-texto`, conforme
o módulo do perfil. Logo só entra com `--logo`, e somente um arquivo de `marcas-oficiais/`.

## Limites conhecidos

Veja `references/auditoria-tecnica.md`. Ainda não há: tracking de objeto pequeno/mão,
segmentação de vídeo em tempo real (o recorte de vídeo é quadro a quadro, lento), render
incremental e música licenciada na biblioteca.

## Novos na v5

| Arquivo | Para quê |
|---|---|
| `referencia.py` | Engenharia reversa medida de um Reel de referência (ver `fluxos/referencia.md`) |
| `analise/` | Scripts de análise (origem Reverse Any Video, MIT) usados pelo `referencia.py` |
| `tecnicas.py` | Biblioteca de técnicas aprovadas e controle de repetição |
| `compliance.py` | Verificação automática de compliance em roteiros e pacotes |
| `documento.py` | PDF de pacotes e de teleprompter |

Testes: `bash tests/rodar.sh` (rodar depois de qualquer mudança no motor).

## Novos na v6

| Arquivo | Para quê |
|---|---|
| `transcrever.py` | Transcrição local palavra a palavra (Whisper small ONNX; nada sai da máquina) |
| `visao.py` + `visao.mjs` | Rastreio de pessoa (YOLOS-tiny) e recorte com transparência (MODNet), locais, licença Apache-2.0 |
| `keyframes.py` | Keyframes suaves → expressões do ffmpeg (zoom, posição, escala, rastreio) |
| `luts.py` | Gera a biblioteca de LUTs própria em `biblioteca-recursos/luts/` |
| `criativo.py` | Modo B: plano criativo a partir de roteiro próprio (função, emoção, recurso, porquê) |
| `fontes/NotoColorEmoji.ttf` | Emojis coloridos (OFL), usados por `graficos.py emoji` |

Campos novos do `projeto.json`:

```json
{
  "trechos": [
    {"in": 0, "out": 2.5, "rastreio": "rastreio.json", "transicao": {"tipo": "circleopen", "dur": 0.4}},
    {"in": 3, "out": 6, "zoom_keys": [[0, 1.0], [0.5, 1.3], [2.5, 1.05]]}
  ],
  "efeitos": [
    {"tipo": "soco", "inicio": 0.5, "fim": 0.8, "intensidade": 0.18},
    {"tipo": "tremor", "inicio": 1.2, "fim": 1.6, "intensidade": 16},
    {"tipo": "flash", "inicio": 2.0, "fim": 2.3},
    {"tipo": "brilho", "inicio": 3.0, "fim": 3.5, "valor": 0.3},
    {"tipo": "glitch", "inicio": 3.6, "fim": 3.9},
    {"tipo": "pb", "inicio": 4.0, "fim": 4.5}
  ],
  "cor": {"lut": "vlog-luminoso", "balanco_auto": true, "vibracao": 0.2},
  "camadas": [
    {"arquivo": "rec/emoji.mov", "inicio": 0.3, "fim": 1.8, "x_keys": [[0.3, -300], [0.8, 0]], "y": 0},
    {"arquivo": "rec/titulo.mov", "inicio": 2.6, "fim": 4.6, "mascara": {"tipo": "circulo", "dur": 0.5},
     "escala_keys": [[2.6, 0.6], [3.2, 1.0]]}
  ]
}
```

- `rastreio`: gerado por `python3 motor/visao.py rastrear bruto.mov rastreio.json`. Em vídeo
  horizontal, a janela 9:16 acompanha a pessoa; em vertical com zoom, o recorte acompanha.
- `transicao` (entre um trecho e o próximo): qualquer transição do `xfade` do ffmpeg (fade,
  slideleft, circleopen, wipeup, smoothleft, …). A duração encurta o vídeo.
- `efeitos`: na linha do tempo já editada (segundos do vídeo final).
- `lut`: nome curto da biblioteca ou caminho de um `.cube`.
- Camadas: `x_keys`/`y_keys`/`escala_keys` em segundos do vídeo final; `mascara` revela a camada
  (círculo que abre, cortina horizontal ou vertical).

Grafismos novos:

```bash
python3 motor/graficos.py emoji   rec/emoji.mov --emoji "😂" --anim pop --x 800 --y 600 --tamanho 240 --dur 1.5
python3 motor/graficos.py emoji   rec/chuva.mov --emoji "🍌|🥚|🌾" --anim chuva --tamanho 140 --dur 3
python3 motor/graficos.py digitar rec/meme.mov  --texto "eu às 6h da manhã" --estilo meme --tamanho 80
python3 motor/visao.py recortar foto.jpg rec/figurinha.png --contorno 14
```

Sons novos (`graficos.py sfx`): boing, ding, brilho, arranhao, apito-sobe, apito-desce, grave,
erro, tcharam, digitacao, pulo. Todos sintetizados pelo próprio motor: uso comercial livre.
