# ref-001-vlog-307eefcd · Caderno-colagem "Coisas que eu acho chique" → estilo para Dra. Carol

| Campo | Definição |
|---|---|
| Referência | arquivo enviado pela Dra. Carol em 2026-12-03 (modelo do CapCut, com marca d'água) · duração: 25.0 s |
| Perfil de destino | Dra. Carol (vlog, lista) · LigDoctor Nutri (lista de hábitos) |
| Modalidade | lista estética / vlog |
| Técnicas da biblioteca | T-001 (proposta) · F8, F2, C9, I9 |
| Status | diagnóstico pronto · técnica proposta aguardando aprovação · itens 2-10 aguardam o seu material (vídeo/roteiro próprio, Modo B) |

> Referência de **estilo** (vlog/receita/humor), não de conteúdo: os itens 2-10 são feitos quando
> chegar o material real. Nada desta referência é copiado (texto, fotos, modelo do CapCut, música).

---

## 1. Diagnóstico da referência

Medido (`analise/metricas.json`): 25.0 s · 4 planos detectados · 7.2 cortes/min · primeiro corte em 4.07 s · volume -10.4 LUFS. Transcrição local (Whisper): sem fala (só música).

| Dimensão | Observado | Mecanismo | Força 1-5 |
|---|---|---|---|
| Gancho verbal (0-3 s) | não há fala (só música) | — | 2 |
| Gancho visual | título sendo digitado + figurinha | lacuna (frase incompleta) | 3 |
| Estrutura | lista de valores pessoais em loop | progresso + identificação | 4 |
| Ritmo | 25 s; o detector vê 4 planos porque o fundo é fixo; na prática a pose muda a cada ~2 s | troca regular sem cansar | 4 |
| Grafismos | scrapbook: papel quadriculado, fita, clipes, coração, flor, sol | estética de diário = intimidade | 5 |
| Legendas | rosa claro sobre papel branco, pouco contraste | — | 2 |
| Som | só música (Whisper: "[Música]"); os "efeitos" medidos são transientes da música | — | 2 |
| Humor/identificação | identificação aspiracional | "eu também quero ser assim" | 3 |
| Autoridade | nenhuma | — | 1 |
| CTA | nenhum | — | 1 |

**Mapa de batidas** (inteligência criativa, `fluxos/inteligencia-criativa.md`):

| Tempo | O que acontece | Função narrativa | Emoção-alvo | Por que neste momento | Como adaptar (recurso nosso) |
|---|---|---|---|---|---|
| 0,0-1,0 s | título digitado letra a letra no papel quadriculado; pessoa recortada com borda branca entra | gancho | curiosidade (qual é a lista?) | o título incompleto ("COISAS QUE EU ACH…") obriga a esperar a frase terminar | título digitado (`digitar --estilo nota`) + figurinha da Dra. Carol (`visao.py recortar --contorno`) |
| 1,0-4,0 s | troca de pose a cada item; fundo fixo (scrapbook rosa com coração, flor, sol) | lista | progresso | fundo fixo + item novo = micro-recompensa sem esforço de leitura | itens de rotina saudável, uma pose real por item |
| ~4,1 s | transição glitch/ondulada colorida e tela preta curta | virada | surpresa | quebra a monotonia do fundo fixo no ponto em que a lista ficaria previsível | `efeitos: glitch` 0,3 s ou `transicao: circleopen` |
| 4,5-25 s | itens com frase curta ("Orar antes de tomar decisões!", "Ter hobbies!", "Fotografar momentos") | lista / identificação | identificação, aspiração | cada item é um valor pessoal: a pessoa concorda ("eu também") e fica até o fim | itens que mostram como ela vive a nutrição na prática, sem prescrever |
| fim | volta ao título (loop) | encerramento | memória | o fim que encaixa no início aumenta replays | fechar com o título + assinatura discreta |

**O que funciona:** Estética coesa (paleta rosa, papel, rabiscos), troca constante de pose, texto curto.

**Pontos fracos da referência** (o que faremos melhor): Fotos de banco/IA (sem verdade pessoal), marca d'água do CapCut, texto pequeno e às vezes cortado, nenhuma informação útil. A nossa versão ganha com pessoa real, item com micro-dica de nutrição e legenda legível.

**Técnica candidata à biblioteca:** T-001 (proposta) (ficha completa: `python3 motor/tecnicas.py ficha T-001`)

## 2. Proposta de adaptação estratégica

- **Mecanismos que vamos usar:** «» · **o que descartamos e por quê:** «»
- **Tema e ângulo próprios:** «»
- **Por que este perfil:** «» · **objetivo:** alcance / autoridade / conversão
- **Como superar a referência:** «gancho mais forte, prova científica, design, som…»
- **Riscos de compliance e como resolvemos:** «»

## 3. Roteiro completo
«texto marcado com tempos aproximados [0,0]; 2,6-3,2 palavras/s; referências ligadas às afirmações»

## 4. Teleprompter
«o mesmo texto em blocos curtos, uma ideia por linha, com indicações de pausa e intenção em
itálico. Gerar PDF: `python3 motor/documento.py teleprompter pacote.md teleprompter.pdf`»

## 5. Storyboard com planejamento visual

| # | Tempo (s) | Visual e enquadramento | Texto na tela / legenda | Som | Técnica (código) e função |
|---|---|---|---|---|---|

## 6. Guia de gravação por cenário
«cenário → enquadramento, posição, gestos para grafismos, tomadas, figurino, luz. Modelo:
`projetos/001-perdeu-peso-ou-musculo/guia-gravacao.md`»

## 7. Mapa de edição com indicação temporal

| Tempo (s) | Fonte (bruto/b-roll/IA/grafismo) | Corte e transição | Zoom/movimento | Grafismo e texto | SFX/trilha |
|---|---|---|---|---|---|

Projeto de montagem: `projeto.json` (motor/montar.py) com os mesmos tempos.

## 8. Prompts de imagem, vídeo complementar e animação
«um prompt por cena; vertical 9:16; sem texto, sem logo, sem marcas; estética do perfil;
evitar pele plástica e mãos deformadas»

## 9. Checklist de qualidade e compliance
- Automático: `python3 motor/compliance.py pacote.md --perfil «perfil»` e, após o render,
  `python3 motor/qc.py saida/reel.mp4 trabalho`
- Revisão crítica: 13 itens de `references/checklist-qualidade.md`

## 10. Legenda e CTA para publicação
«legenda pronta na voz do perfil, CTA, 3-6 hashtags, texto da capa»
