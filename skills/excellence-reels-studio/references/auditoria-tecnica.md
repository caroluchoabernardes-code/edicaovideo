# Auditoria técnica: o que a skill realmente executa (v6)

Data: 2026-12-03. Ambiente: sessão na nuvem do Claude Code (Linux, ffmpeg 6, Python 3.13,
Node 22, Chromium do Playwright). Repositório: `caroluchoabernardes-code/edicaovideo`, branch
`claude/install-reverse-video-skill-d5vqz9`.

Critério: **documentação não conta como implementação.** Uma função só é "implementada" se existe
código que a executa; só é "testada" se há teste automatizado em `tests/` (ou execução registrada
com evidência) que passou nesta data.

Legenda: ✅ implementada e testada · 🟡 implementada, sem teste automatizado · 🔌 depende de
integração externa · 👤 depende de pessoa · ⛔ não implementada · 📄 só documentação

## 1. Suíte de testes

`bash tests/rodar.sh` → **54 testes, 54 passaram** (cerca de 107 s nesta nuvem, com os modelos
locais em cache). Os 28 da v5 continuam passando; 26 são novos (`tests/test_v6.py`):

| Grupo novo | O que prova |
|---|---|
| Keyframes (2) | interpolação suave e linear com valores conferidos; efeito desconhecido dá erro claro |
| LUTs (2) | as 7 LUTs `.cube` 17³ são válidas (tamanho, faixa 0-1); a biblioteca da skill existe |
| Grafismos v6 (4) | emoji colorido renderiza; emoji inexistente dá erro; texto digitado; 16 sons gerados e audíveis |
| Motor v6 (4) | render real: reenquadramento segue o rastreio (luma +60), transição encurta a duração (5,1 s), LUT + balanço + vibração + glitch + máscara + flash + P&B aparecem no filtro e **no vídeo** (P&B tira saturação, flash clareia), LUT inexistente dá erro claro |
| Visão local (3) | escolha do sujeito e suavização; contorno de figurinha; recorte real com modelo local |
| Transcrição local (2) | Whisper local no formato do motor; arquivo inexistente |
| Técnicas v2 (5) | ficha completa e ciclo proposta → aprovada → uso → desempenho; migração da v1; validações; propostas reais das referências; análise de referência não conta como uso |
| Modo B (5) | 13 funções narrativas; lista anunciada e seção Teleprompter; limites e só técnica aprovada; sem técnica aprovada sugere ideia nova; perfil inválido |

Os testes que precisam dos modelos de IA locais são **pulados** quando os modelos não estão em
cache (caso do GitHub Actions); os demais rodam em qualquer máquina.

## 2. Pendências técnicas pedidas na v6

| Pendência | Situação | Evidência e limites |
|---|---|---|
| Transcrição local / sem custo | ✅ | `motor/transcrever.py` → Whisper small com marcação por palavra, rodando **nesta nuvem** (huggingface.co liberado). Custo zero. Testado nas 5 referências |
| Reenquadramento inteligente com rastreio | ✅ pessoa · ⛔ rosto fino/mãos | `motor/visao.py rastrear` (detector de pessoas YOLOS local) + `"rastreio"` no `montar.py`. Segue a **pessoa**, com estimativa da altura do rosto; não detecta landmarks faciais. A instalação de OpenCV/MediaPipe foi **negada duas vezes** pela permissão automática desta sessão; não insisti. Alternativa usada: modelos locais via transformers.js (Apache-2.0) |
| Máscaras animadas, recortes, sobreposições e composição | ✅ | máscaras círculo/cortina com borda suave (`"mascara"`), recorte de pessoa com contorno de figurinha (`visao.py recortar --contorno`), vídeo recortado com alfa (`recortar-video`, lento: quadro a quadro) |
| Keyframes, tracking, zooms dinâmicos, transições | ✅ | `motor/keyframes.py` (`zoom_keys`, `x_keys`, `y_keys`, `escala_keys`), transições `xfade` com cruzamento de áudio, efeitos soco/tremor/flash/glitch/P&B. Tracking de **objeto pequeno** não implementado |
| Cor profissional e biblioteca de LUTs | ✅ | 7 LUTs próprias (`biblioteca-recursos/luts/`, sem direitos de terceiros), balanço de branco automático, vibração. Comparativo visual gerado |
| SFX e música com licença comercial | ✅ SFX · ⛔ música | 16 efeitos sonoros **sintetizados pelo motor** (sem direitos de terceiros). **Não há música licenciada na skill**: ver seção 5 |
| Validação Higgsfield / Kairogen | ✅ consulta · sem geração | ver seção 3 |
| Auto-carregamento da skill em sessão nova | ✅ | testado numa sessão nova (seção 4) |
| Logos oficiais | 👤 | `marcas-oficiais/` continua **sem nenhuma logo aprovada**. Nada foi baixado, recriado ou substituído; encerramentos seguem em tipografia |

## 3. Higgsfield e Kairogen (somente consultas que não gastam crédito)

| Teste | Resultado |
|---|---|
| Higgsfield, saldo | conectado; plano **ultra**, **2.899 créditos**, 2 gerações grátis de "cameo" |
| Higgsfield, orçamento de vídeo (Seedance 2.0, 5 s, 9:16) | **22,5 créditos**; nenhum trabalho enviado |
| Kairogen, saldo | conectado; **0 créditos** (15 usados, 8 imagens geradas antes) |
| Kairogen, catálogo de vídeo | responde (Seedance 2.0 / 2.5 / Mini / V1 Pro) |
| Kairogen, orçamento de vídeo | **recusado: "modelo de vídeo não disponível no seu plano"** (plano bloqueia vídeo) |

Conclusão: Higgsfield está pronto para b-roll e animação por IA (cada geração só com seu OK e
orçamento). Kairogen hoje **não gera vídeo** nesta conta (plano + saldo zero). Nenhuma geração foi
feita.

## 4. Auto-carregamento em sessão nova ✅

Testado em 2026-12-03 abrindo uma **sessão nova do Claude Code** nesta branch (sem nenhuma
instrução sobre a skill): a skill apareceu na lista de skills com a descrição da v6, carregou pela
ferramenta Skill (primeira seção "# Excellence Reels Studio") e `.claude/skills/` mostrou o link
para `skills/excellence-reels-studio`. Na integração contínua (GitHub Actions), o commit v6 rodou
54 testes: todos passaram, 3 pulados (PDF e modelos de IA locais, ausentes no servidor).

## 5. Bloqueios reais

1. **Música licenciada:** nenhuma faixa na skill. Opções: (a) você baixa faixas da YouTube Audio
   Library ou Pixabay Music (grátis, uso comercial) e eu organizo em `biblioteca-recursos/musica/`
   com a licença de cada uma; (b) geração de música por IA paga, só com seu OK.
2. **Instagram por link:** continua exigindo login; envie o arquivo.
3. **Rastreio de rosto fino, mãos e objetos pequenos:** depende de OpenCV/MediaPipe, cuja
   instalação foi negada pela permissão desta sessão. No Mac pode ser instalado.
4. **Recorte de vídeo** é lento (quadro a quadro, CPU). Usar em trechos curtos.
5. **Logos oficiais:** aguardando os arquivos aprovados.
6. **Rabiscos à mão (T-003):** exigem arte desenhada; não há gerador próprio.
7. **Kairogen:** plano sem vídeo e saldo zero.

## 6. Privacidade das crianças (LGPD)

Vídeos com os filhos são analisados **só localmente** (transcrição, rastreio e recorte rodam nesta
máquina). Os arquivos de análise (`projetos/*/analise/`) ficam fora do GitHub. Nada foi enviado
a Higgsfield, Kairogen, Canva ou outro serviço externo.
