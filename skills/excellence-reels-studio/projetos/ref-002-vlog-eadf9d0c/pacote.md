# ref-002-vlog-eadf9d0c · "chat, clareia essa foto" (escalada de pedidos) → estilo para LigDoctor Nutri

| Campo | Definição |
|---|---|
| Referência | arquivo enviado pela Dra. Carol em 2026-12-03 (modelo do CapCut, com marca d'água) · duração: 18.09 s |
| Perfil de destino | LigDoctor Nutri (melhor encaixe: IA do app) · Dra. Carol (humor) |
| Modalidade | meme / publicidade criativa |
| Técnicas da biblioteca | T-002 (proposta) · C9, C10, E5 |
| Status | diagnóstico pronto · técnica proposta aguardando aprovação · itens 2-10 aguardam o seu material (vídeo/roteiro próprio, Modo B) |

> Referência de **estilo** (vlog/receita/humor), não de conteúdo: os itens 2-10 são feitos quando
> chegar o material real. Nada desta referência é copiado (texto, fotos, modelo do CapCut, música).

---

## 1. Diagnóstico da referência

Medido (`analise/metricas.json`): 18.09 s · 4 planos detectados · 10.0 cortes/min · primeiro corte em 4.21 s · volume -14.2 LUFS. Transcrição local (Whisper): sem fala (só música, com letra).

| Dimensão | Observado | Mecanismo | Força 1-5 |
|---|---|---|---|
| Gancho verbal | legenda-pedido entre aspas (a "fala" é texto) | hábito reconhecível | 4 |
| Gancho visual | selfie comum + texto central | simplicidade | 3 |
| Estrutura | regra de três + volta ao início | expectativa → exagero → reversão | 5 |
| Ritmo | 18 s, 4 planos, 10 cortes/min; sincronia com a batida 0,67 | troca a cada ~1,5 s no ciclo | 3 |
| Cor como narrativa | a exposição muda a cada pedido | a correção de cor é a própria piada | 5 |
| Legendas | branco com sombra, aspas, centro | leitura instantânea | 4 |
| Som | música com letra ("vou viver pra sempre assim…"); sem efeitos | — | 2 |
| Humor | escalada + trocadilho visual | violação de expectativa | 5 |
| Autoridade | nenhuma | — | 1 |
| CTA | nenhum | — | 1 |

**Mapa de batidas** (inteligência criativa, `fluxos/inteligencia-criativa.md`):

| Tempo | O que acontece | Função narrativa | Emoção-alvo | Por que neste momento | Como adaptar (recurso nosso) |
|---|---|---|---|---|---|
| 0,0-1,5 s | selfie de amigas + legenda entre aspas "chat, clareia essa foto" | gancho | reconhecimento + curiosidade | o pedido à IA é um hábito atual; a pessoa quer ver o resultado | pedido real ao "chat" ligado ao produto (ex.: marmita) |
| 1,5-3,0 s | a foto clareia de verdade; novo pedido "clareou demais, escurece um pouco" | humor / virada | riso | a imagem obedece literalmente; o exagero cria a piada | `efeitos: brilho` com valor +0,3 e depois -0,4 |
| 3,0-4,2 s | escurece demais; "meu Deus, volta ao início" | virada | riso | regra de três: o terceiro passo quebra a lógica | retorno ao início com `pb` ou corte seco + som de erro |
| 4,2-5,5 s | foto de infância das duas (a "volta ao início" literal) | virada final | ternura + surpresa | o trocadilho visual ("início" = infância) recompensa quem ficou | na nossa versão: "volta ao início" = prato original da família |
| 5,5-18 s | loop dos mesmos pedidos com a música | encerramento / loop | — | repetição favorece replay, mas cansa | encurtar para 8-10 s e fechar na virada |

**O que funciona:** Piada clara em 4 s, sem fala, com a imagem como punchline; virada final afetiva.

**Pontos fracos da referência** (o que faremos melhor): Repete o ciclo 3 vezes (18 s para uma piada de 5 s); pessoas geradas por IA; marca d'água. A nossa versão termina na virada e liga a piada ao produto.

**Técnica candidata à biblioteca:** T-002 (proposta) (ficha completa: `python3 motor/tecnicas.py ficha T-002`)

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
