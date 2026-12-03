# Auditoria técnica: o que a skill realmente executa (v5)

Data: 2026-12-03. Ambiente: sessão na nuvem do Claude Code (Linux, ffmpeg 6, Python 3.13,
Node 22, Chromium do Playwright). Repositório: `caroluchoabernardes-code/edicaovideo`, branch
`claude/install-reverse-video-skill-d5vqz9`.

Critério: **documentação não conta como implementação.** Uma função só é "implementada" se existe
código que a executa; só é "testada" se há teste automatizado em `tests/` (ou execução registrada
com evidência) que passou nesta data.

Legenda: ✅ implementada e testada · 🟡 implementada, sem teste automatizado · 🔌 depende de
integração externa · 👤 depende de pessoa · ⛔ não implementada · 📄 só documentação

## 1. Suíte de testes

`bash tests/rodar.sh` → **28 testes, 28 passaram** (cerca de 40 s). Cobertura:

| Grupo | O que prova |
|---|---|
| Estrutura (7) | SKILL.md válido; todo caminho citado existe; 4 módulos de perfil; regras-chave (CRM-GO 9372, preço do Excellence Health, "Medicina Integrativa"); códigos da biblioteca únicos; modelo com os 10 entregáveis; nenhuma logo não aprovada em `marcas-oficiais/` |
| Motor de produção (6) | Render real de vídeo sintético: corte de pausas, legenda por palavra, texto animado, camada com alfa, efeito sonoro, nivelamento de volume, prévia 540×960, final 1080×1920 30 fps, QC com relatório e folha de contato, alteração pontual |
| Análise de referência (4) | Detecta os cortes exatos de um vídeo com 4 planos conhecidos; ritmo, cortes nos 3 s iniciais, gancho verbal; gera gancho, folhas, diagnóstico e pacote; erro claro para arquivo inexistente |
| Compliance (7) | Reprova promessa, prazo, garantia, marca de medicamento, preço do Excellence Health, especialidade/RQE; alerta CRM ausente, medicamento sem prescrição, nutricionista prescrevendo; não reprova linha que proíbe o termo; o roteiro aprovado do Reel 001 passa |
| Biblioteca de técnicas (3) | Propor, aprovar, gerar o índice; bloqueia nome duplicado e perfil inexistente; acusa código inválido, técnica não aprovada, excesso por grupo F-J e fórmula repetida nos últimos 3 projetos |
| Documentos (1) | PDF do pacote e PDF de teleprompter (letra grande, frase por linha) |

Também passam os testes do motor do edicaovideo (`npm test`: triagem e edição).

**Integração contínua (GitHub Actions):** a cada envio que mexe na skill, o GitHub roda a suíte num
servidor limpo. Primeira execução em 2026-12-03: 27 passaram e 1 foi pulado (PDF, sem Chromium no
servidor), o que prova que a skill funciona fora desta sessão.

## 2. Pipeline de referência → Reel (o que você pediu)

| Etapa | Situação | Quem faz | Evidência e limites |
|---|---|---|---|
| Receber link do Instagram | 🔌 | máquina | yt-dlp instalado e instagram.com liberado, mas **o Instagram redireciona para login** quando o acesso é anônimo a partir desta nuvem (testado agora). Na prática: **envie o arquivo do vídeo** (baixado no celular) ou suba no Drive. TikTok e YouTube: não testados |
| Receber vídeo (arquivo/Drive) | ✅ | máquina | `referencia.py` com arquivo local; leitura do Drive pelo conector já usada nesta sessão |
| Medir ritmo, cortes, planos, gancho, áudio, efeitos sonoros | ✅ | máquina | `motor/referencia.py` (scripts de análise MIT incluídos em `motor/analise/`) |
| Transcrever a fala da referência | 🔌 | máquina | Whisper local do edicaovideo; **huggingface.co bloqueado nesta nuvem** (testado agora). No Mac funciona. Sem isso: transcrição manual ouvindo o vídeo |
| Diagnóstico (gancho, narrativa, retenção, enquadramentos, grafismos, humor, autoridade, CTA) | 🟡 | Claude | Leitura visual dos quadros e folhas que a máquina prepara. Estrutura obrigatória na seção 1 de `templates/pacote-referencia.md`. Não há teste automático de qualidade de interpretação |
| Proposta de adaptação, roteiro, storyboard, guia, mapa de edição, prompts, legenda e CTA | 🟡 | Claude | Modelo dos 10 entregáveis + módulos de perfil + biblioteca. Validado na prática com o Reel 001 (tema, não referência) |
| Teleprompter e guia em PDF | ✅ | máquina | `motor/documento.py` |
| Compliance do texto | ✅ | máquina + 👤 | `motor/compliance.py` pega o que é detectável por texto; a revisão humana continua obrigatória |
| Variedade (não repetir fórmula) | ✅ | máquina | `motor/tecnicas.py repeticao` |
| Incorporar técnica aprovada à biblioteca | ✅ | máquina + 👤 | `tecnicas.py propor` → sua aprovação → `tecnicas.py aprovar`. A biblioteca começa vazia: as técnicas nascem das suas referências |
| Aprovação do pacote | 👤 | Dra. Carol | Sempre. Nada é gravado, renderizado ou publicado antes |
| Gravação | 👤 | Dr. Fernando / equipe | Guia por cenário |
| Gerar b-roll, imagens e animações 3D por IA | 🔌 | máquina, com créditos | Higgsfield e Kairogen conectados nesta conta; **não testados nesta auditoria**; consomem créditos (só com seu OK) |
| Montagem, legendas, grafismos 2D, sons, cor, áudio, MP4, prévia | ✅ | máquina | `motor/montar.py` + `graficos.py` (testes do grupo Motor) |
| QC do vídeo | ✅ | máquina + 👤 | `motor/qc.py` + 13 itens de revisão crítica |
| Publicação | 🔌 | máquina, só com OK | Metricool conectado; nunca usado sem autorização |

## 3. As 14 funções de produção (situação atual)

| # | Função | Situação |
|---|---|---|
| 1 | Receber e analisar vídeos brutos | ✅ |
| 2 | Transcrever com marcação temporal | 🔌 (Mac ✅; nuvem precisa liberar huggingface.co) |
| 3 | Identificar e remover pausas | ✅ |
| 4 | Cortes automáticos | ✅ por silêncio · 🟡 reordenar por lista de trechos (implementado, sem teste) |
| 5 | Zooms e reenquadramentos | ✅ zoom e punch-in · ⛔ reenquadramento que segue o rosto (a instalação da biblioteca de visão foi bloqueada pela permissão desta sessão) |
| 6 | Legendas sincronizadas | ✅ com palavras e tempos · 🔌 sincronia com fala real depende do item 2 |
| 7 | Inserir imagens e vídeos complementares | ✅ camadas · 🔌 origem do b-roll (gravação, banco gratuito ou IA) |
| 8 | Animações e infográficos | ✅ 2D (barra, contador, tipografia cinética, checklist, card) · 🔌 3D por IA, não testado |
| 9 | Efeitos sonoros e trilha | ✅ efeitos próprios e ducking · 🔌 música licenciada (biblioteca gratuita) |
| 10 | Melhorar o áudio | ✅ |
| 11 | Luz e cor | ✅ ajustes · ⛔ LUTs e balanço de branco automático |
| 12 | Renderizar MP4 | ✅ |
| 13 | Prévia para aprovação | ✅ |
| 14 | Alterações pontuais | ✅ (render sempre do vídeo inteiro) |

## 4. Ferramentas efetivamente integradas

| Ferramenta | Estado | Uso |
|---|---|---|
| ffmpeg / ffprobe | ✅ em uso e testado | toda a análise e montagem |
| Python (Pillow, pyspellchecker, numpy) | ✅ | grafismos, QC, ortografia |
| Chromium (Playwright) | ✅ | PDFs |
| yt-dlp | 🔌 | baixa vídeos; Instagram exige login a partir desta nuvem |
| Google Drive (conector) | ✅ usado nesta sessão | receber brutos e referências, buscar arquivos de marca |
| GitHub | ✅ | versionamento (push funcionando desde a reconexão) |
| Motor edicaovideo (Node) | ✅ testes passam · 🔌 Whisper | edição automática e transcrição no Mac |
| PubMed (conector) | ✅ usado no Reel 001 | referências científicas com DOI |
| Higgsfield / Kairogen / Canva | 🔌 conectados, não testados aqui | IA de imagem/vídeo/3D, remoção de fundo (créditos) |
| Metricool | 🔌 conectado, nunca usado | publicação só com OK |
| Apify | 🔌 conectado, não testado | alternativa paga para baixar Reels do Instagram |

## 5. Versionamento e operação

- Versões em `CHANGELOG.md`; backups em ZIP por versão, nunca sobrescritos.
- Cada Reel ou referência tem pasta própria em `projetos/` (pacote, análise, projeto de
  montagem, QC, aprendizado).
- A skill fica registrada em `.claude/skills/excellence-reels-studio` no repositório para carregar
  sozinha em qualquer sessão do Claude Code aberta nele. **Ainda não verificado em uma sessão
  nova** (só dá para confirmar abrindo uma).
- Os scripts de análise estão dentro da skill; o plugin Reverse Any Video deixa de ser
  obrigatório.

## 6. O que ainda falta (em ordem de impacto)

1. **Transcrição na nuvem:** liberar huggingface.co (grátis). Sem isso, sincronia fina e
   gancho verbal de referências dependem do Mac ou de transcrição manual.
2. **Baixar Reels do Instagram por link:** hoje exige enviar o arquivo. Alternativas: arquivo
   pelo celular (grátis) ou Apify (pago, por uso).
3. **Música licenciada** numa pasta da skill (YouTube Audio Library / Pixabay, grátis).
4. **IA generativa testada de ponta a ponta** (um b-roll e uma animação 3D) com orçamento de
   créditos aprovado.
5. Reenquadramento que segue o rosto, LUTs, tracking e máscaras (F5, F6), morph (G5),
   partículas (G3), render incremental.
6. Teste automatizado do fluxo de reordenação de trechos (item 4).
