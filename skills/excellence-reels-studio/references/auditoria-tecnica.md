# Auditoria técnica: o que a skill realmente executa

Data: 2026-12-03. Ambiente do teste: sessão na nuvem do Claude Code (Linux, ffmpeg 6 com
libass/libx264, Python 3, Node 22). Vídeo de teste: o Reel do NAD+ enviado pela Dra. Carol
(.mov, 576×1024, 73,8 s, já editado e com legenda própria).

## Resumo

Até a v3, a skill **planejava** a edição (roteiro, storyboard, instruções). A partir da v4 ela
tem um **motor que produz o vídeo**:

| Peça | O que faz |
|---|---|
| `motor/montar.py` | Lê um projeto em JSON e renderiza o MP4 final ou uma prévia. Corta pausas, aplica zoom, legenda por palavra, camadas, textos animados, cor, limpeza e nivelamento de áudio, trilha com ducking e efeitos sonoros |
| `motor/graficos.py` | Gera grafismos animados com transparência (barra que se divide, contador, tipografia cinética, checklist, card de encerramento), efeitos sonoros próprios e uma trilha sintética de teste |
| `motor/qc.py` | Controle de qualidade automático: resolução, fps, taxa de bits, volume, picos, pausas, tela preta, plano parado, imagens repetidas, área segura, tamanho da legenda e ortografia. Gera relatório e folha de contato |
| Motor do repositório `edicaovideo` (`src/editor.js`) | Edição automática de ponta a ponta: transcrição, tom, legendas, zoom, luz, música e MP4. Usado pelo painel no Mac |

## Classificação das 14 funções

Legenda: ✅ implementada e testada · 🟡 implementada, mas não testada · 🔌 dependente de
integração externa · ⛔ ainda não implementada

| # | Função | Situação | Evidência e limites |
|---|---|---|---|
| 1 | Receber e analisar vídeos brutos | ✅ | ffprobe + scripts do reverse-video (cenas, quadros, áudio, movimento) rodados no vídeo do NAD+. Também lê arquivos do Google Drive pelo conector |
| 2 | Transcrever a fala com marcação temporal | 🔌 | Código pronto (`src/transcribe.js`, Whisper local, palavra por palavra), mas o modelo é baixado de huggingface.co, **bloqueado nesta nuvem**. No Mac funciona (o modelo é baixado uma vez e fica guardado). Na nuvem, basta liberar huggingface.co na rede do ambiente (gratuito). Sem custo de API |
| 3 | Identificar e remover pausas | ✅ | `cortar_pausas` no montar.py: o bruto de 73,8 s virou 65,4 s (8,4 s de pausa removidos em 10 cortes) e o QC confirmou nenhuma pausa morta acima de 0,7 s. Hesitações faladas ("é...", "né") só saem com a transcrição (item 2) |
| 4 | Cortes automáticos | ✅ / 🟡 | Corte por silêncio testado. Corte e reordenação por lista de trechos (`trechos` com tempos do bruto) estão implementados, mas **a reordenação não foi testada**. Escolher a melhor tomada depende da transcrição e da análise do Claude |
| 5 | Zooms e reenquadramentos | ✅ / ⛔ | Testados: punch-in alternado por trecho (100-104% e 112-114%), zoom progressivo e horizontal para 9:16 com fundo desfocado. ⛔ Reenquadramento que segue o rosto: o enquadramento é fixo (`foco_y`) |
| 6 | Gerar e sincronizar legendas | ✅ / 🔌 | Testado: legenda por palavra (karaokê), destaque de palavras-chave, grupos de 3, maiúsculas, posição na área segura e remapeamento dos tempos depois dos cortes. Neste teste os tempos foram sintéticos; a sincronia com a fala real depende do item 2 |
| 7 | Inserir imagens e vídeos complementares | ✅ / 🔌 | Testado: camadas de imagem e vídeo com transparência, tempo, posição, tamanho e fade (infográficos sobre o vídeo do NAD+). 🔌 O b-roll em si vem de gravação própria, banco gratuito ou IA |
| 8 | Criar animações e infográficos | ✅ / 🔌 | ✅ 2D: barra que se divide, contador, tipografia cinética, checklist 1-2-3, card, comparação A×B. 🔌 3D anatômico e cenas realistas: geração por IA (Higgsfield ou Kairogen, já conectados; consomem créditos) ou Blender. Nada disso foi testado nesta auditoria |
| 9 | Inserir efeitos sonoros e trilhas | ✅ / 🔌 | ✅ Efeitos próprios sem direitos de terceiros (whoosh, impacto, pop, riser, tique) posicionados no tempo; trilha com ducking testada (com trilha sintética). 🔌 Música de verdade precisa vir de biblioteca licenciada gratuita (YouTube Audio Library ou Pixabay Music) ou do áudio do próprio Instagram |
| 10 | Melhorar a qualidade do áudio | ✅ | Passa-alta + redução de ruído (afftdn) + nivelamento EBU R128 + limitador. Medido: −14,7 LUFS e pico de −2,1 dBTP (meta: −14 ± 1 LUFS e ≤ −1 dBTP). Isolamento de voz por IA em áudio muito ruim: não implementado (raramente necessário com lapela) |
| 11 | Corrigir iluminação e cores | ✅ / ⛔ | Contraste, saturação, gama, brilho e aquecimento aplicados e testados. O motor do edicaovideo mede o brilho e corrige vídeo escuro sozinho (testado: brilho 95). ⛔ Balanço de branco automático e LUTs de cinema: o filtro existe no ffmpeg, mas faltam os arquivos de LUT |
| 12 | Renderizar e exportar MP4 | ✅ | 1080×1920, 30 fps, H.264 high, 11,9 Mbps, AAC 192k/48 kHz, faststart. Medido nesta nuvem: cerca de 2 min para 65 s de vídeo |
| 13 | Gerar prévia para aprovação | ✅ | `--previa`: 540×960 com marca "PRÉVIA" (cerca de 1 min 20 s). Para pauta sem gravação: animatic com cartões de plano (ver Reel 001 v2) |
| 14 | Alterações pontuais sem reconstruir o projeto | ✅ | O projeto inteiro é um JSON. Teste: trocar só o texto do gancho e renderizar de novo, sem refazer nada à mão (cerca de 2 min). O render é sempre do vídeo inteiro, não incremental |

Extras testados: QC automático (✅); motor do edicaovideo de ponta a ponta com transcrição
em cache (✅, 43 s para 73 s de vídeo).

## Onde roda

| Etapa | Nuvem (esta sessão) | Mac da Dra. Carol |
|---|---|---|
| Análise, cortes, montagem, grafismos, áudio, cor, render, QC | ✅ | ✅ com Python 3, `pip install pillow pyspellchecker` e ffmpeg do Homebrew (`brew install ffmpeg`) |
| Transcrição (Whisper local) | 🔌 precisa liberar huggingface.co | ✅ pelo painel do edicaovideo (`npm start`) |
| Geração por IA (b-roll, 3D) | 🔌 conectores Higgsfield/Kairogen/Canva (créditos) | igual |

## Ferramentas e integrações (prioridade: o que já temos, sem assinatura nova)

| Prioridade | Necessidade | Solução | Custo |
|---|---|---|---|
| 1 | Transcrição na nuvem | Liberar `huggingface.co` na rede do ambiente (Whisper local, sem API) | Grátis |
| 2 | Música licenciada | YouTube Audio Library / Pixabay Music numa pasta `music/<tom>` do edicaovideo; ou trilha do próprio Instagram ao publicar | Grátis |
| 3 | B-roll real | Gravação própria (prioridade) + Pexels/Pixabay vídeos | Grátis |
| 4 | Recorte do apresentador (F1), remoção de fundo | Canva (conectado; Remove Background é recurso do Canva Pro) ou Higgsfield (conectado) | Plano que já existe; confirmar |
| 5 | Animações 3D e cenas por IA (A, C2, D) | Higgsfield ou Kairogen (conectados). Avaliar o saldo de créditos antes | Créditos do plano atual |
| 6 | Tracking e máscaras (F5, F6) | CapCut no celular ou desktop para o acabamento manual desses 2 recursos | Grátis (Pro opcional) |
| 7 | LUTs de cor | Pacote gratuito de LUTs (.cube) aplicado pelo filtro lut3d | Grátis |
| — | Publicação | Metricool (conectado), **só com o seu OK** em cada post | Plano atual |

Nenhuma assinatura nova é necessária para produzir Reels completos. As duas lacunas que
mais pesam: **transcrição na nuvem** (resolve com a liberação de rede) e **música
licenciada** (resolve com biblioteca gratuita).

## O que ainda não está implementado

1. Reenquadramento que segue o rosto (precisa de detecção facial: mediapipe/opencv).
2. Remoção automática de hesitações faladas, que depende da transcrição.
3. Máscaras animadas e tracking (F5, F6).
4. Morph entre cenas (G5) e partículas flutuantes (G3).
5. LUTs de cor.
6. Render incremental (hoje a alteração pontual renderiza o vídeo inteiro de novo).
