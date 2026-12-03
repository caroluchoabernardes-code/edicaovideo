# Motor de produção (v4)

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

Veja `references/auditoria-tecnica.md`. Ainda não há: reenquadramento que segue o rosto,
tracking, máscaras animadas, LUTs e render incremental. A transcrição depende do Whisper
(no Mac, ou na nuvem com huggingface.co liberado).

## Novos na v5

| Arquivo | Para quê |
|---|---|
| `referencia.py` | Engenharia reversa medida de um Reel de referência (ver `fluxos/referencia.md`) |
| `analise/` | Scripts de análise (origem Reverse Any Video, MIT) usados pelo `referencia.py` |
| `tecnicas.py` | Biblioteca de técnicas aprovadas e controle de repetição |
| `compliance.py` | Verificação automática de compliance em roteiros e pacotes |
| `documento.py` | PDF de pacotes e de teleprompter |

Testes: `bash tests/rodar.sh` (rodar depois de qualquer mudança no motor).
