# ref-005-vlog-7e00ca34 · "Acordei igual um boleto: pronta pra vencer" (trocadilho) → estilo para Dra. Carol

| Campo | Definição |
|---|---|
| Referência | arquivo enviado pela Dra. Carol em 2026-12-03 (modelo do CapCut, com marca d'água) · duração: 12.29 s |
| Perfil de destino | Dra. Carol (vlog matinal) · LigDoctor Nutri (rotina) |
| Modalidade | meme de identificação |
| Técnicas da biblioteca | T-005 (proposta) · C9, C7 |
| Status | diagnóstico pronto · técnica proposta aguardando aprovação · itens 2-10 aguardam o seu material (vídeo/roteiro próprio, Modo B) |

> Referência de **estilo** (vlog/receita/humor), não de conteúdo: os itens 2-10 são feitos quando
> chegar o material real. Nada desta referência é copiado (texto, fotos, modelo do CapCut, música).

---

## 1. Diagnóstico da referência

Medido (`analise/metricas.json`): 12.29 s · 2 planos detectados · 4.9 cortes/min · primeiro corte em 11.46 s · volume -13.3 LUFS. Transcrição local (Whisper): sem fala (só música).

| Dimensão | Observado | Mecanismo | Força 1-5 |
|---|---|---|---|
| Gancho verbal | trocadilho em 1ª pessoa | humor verbal | 4 |
| Gancho visual | selfie de manhã | identificação | 3 |
| Estrutura | piada única + subtítulo | consumo rápido | 3 |
| Ritmo | 12 s, 2 planos (o 2º é a mesma imagem) | — | 2 |
| Grafismos | estrelas, caixas rosa, figurinhas | estética fofa coerente | 4 |
| Som | só música | — | 2 |
| Autoridade/CTA | nenhum | — | 1 |

**Mapa de batidas** (inteligência criativa, `fluxos/inteligencia-criativa.md`):

| Tempo | O que acontece | Função narrativa | Emoção-alvo | Por que neste momento | Como adaptar (recurso nosso) |
|---|---|---|---|---|---|
| 0,0-0,5 s | selfie com caneca de morango e toalha no cabelo; texto já cheio | gancho | reconhecimento | a cena de manhã é universal; o texto grande é lido antes da imagem | selfie real dela no café da manhã |
| 0,5-3,0 s | texto digitado letra a letra com cursor; estrelinhas | humor | riso | o trocadilho só se completa no fim ("…pra vencer"): lacuna curta | `digitar --estilo meme` + emoji `flutuar` (estrelas) |
| 3,0-12 s | caixas rosa "Booom diaa / Bora vencer" entram; imagem parada | identificação | ânimo | fixa a frase para print/compartilhamento | trocadilho próprio ligado a nutrição sem prescrever |

**O que funciona:** Produção mínima, trocadilho forte, estética coerente (rosa, morango, bolinhas).

**Pontos fracos da referência** (o que faremos melhor): Imagem parada por 12 s; rosto escondido (genérico); texto do trocadilho com fonte muito condensada. A nossa versão usa vídeo curto real (2-3 planos) e trocadilho original.

**Técnica candidata à biblioteca:** T-005 (proposta) (ficha completa: `python3 motor/tecnicas.py ficha T-005`)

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
