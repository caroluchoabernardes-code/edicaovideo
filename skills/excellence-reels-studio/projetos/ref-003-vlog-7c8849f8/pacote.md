# ref-003-vlog-7c8849f8 · Foto de criança com rabiscos de afeto (loop) → estilo para Dra. Carol

| Campo | Definição |
|---|---|
| Referência | arquivo enviado pela Dra. Carol em 2026-12-03 (modelo do CapCut, com marca d'água) · duração: 14.17 s |
| Perfil de destino | Dra. Carol (momento afetivo com os filhos, com cautela) |
| Modalidade | emocional curto |
| Técnicas da biblioteca | T-003 (proposta) · C8, D5 |
| Status | diagnóstico pronto · técnica proposta aguardando aprovação · itens 2-10 aguardam o seu material (vídeo/roteiro próprio, Modo B) |

> Referência de **estilo** (vlog/receita/humor), não de conteúdo: os itens 2-10 são feitos quando
> chegar o material real. Nada desta referência é copiado (texto, fotos, modelo do CapCut, música).

---

## 1. Diagnóstico da referência

Medido (`analise/metricas.json`): 14.17 s · 1 planos detectados · 0.0 cortes/min · primeiro corte em None s · volume -7.7 LUFS. Transcrição local (Whisper): sem fala (só música).

| Dimensão | Observado | Mecanismo | Força 1-5 |
|---|---|---|---|
| Gancho | close fofo + rabiscos | afeto imediato | 4 |
| Estrutura | loop de 3 fotos | replay | 3 |
| Ritmo | 14 s, 1 plano contínuo (as fotos trocam por quadro) | — | 2 |
| Grafismos | rabiscos desenhados à mão animados em 2-3 quadros | textura humana | 5 |
| Som | só música | — | 2 |
| Humor | não; afeto | — | — |
| Autoridade/CTA | nenhum | — | 1 |

**Mapa de batidas** (inteligência criativa, `fluxos/inteligencia-criativa.md`):

| Tempo | O que acontece | Função narrativa | Emoção-alvo | Por que neste momento | Como adaptar (recurso nosso) |
|---|---|---|---|---|---|
| 0-14 s | 3 fotos da mesma criança alternando em ciclo; rabiscos animados (corações, laço, "LOVE" em arco, bolo) | emoção | ternura | sem narrativa: o vídeo é um "carinho" visual curto que se assiste de novo | close real + emoji `pulsar`/`flutuar` (corações) + LUT `vlog-luminoso` |

**O que funciona:** Ternura imediata, rabiscos com cara de feito à mão, loop perfeito.

**Pontos fracos da referência** (o que faremos melhor): Sem história nem informação; expõe o rosto de uma criança em close (justamente o cuidado que precisamos ter). Para os seus filhos: usar só com decisão expressa sua para aquele vídeo, sem escola/uniforme, e de preferência com o rosto parcial ou em ação (comendo, cozinhando).

**Técnica candidata à biblioteca:** T-003 (proposta) (ficha completa: `python3 motor/tecnicas.py ficha T-003`)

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
