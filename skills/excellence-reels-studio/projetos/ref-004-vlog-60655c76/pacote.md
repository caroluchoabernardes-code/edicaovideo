# ref-004-vlog-60655c76 · "Você está com medo de quê?" (objeção → resposta) → estilo para Excellence Health

| Campo | Definição |
|---|---|
| Referência | arquivo enviado pela Dra. Carol em 2026-12-03 (modelo do CapCut, com marca d'água) · duração: 23.54 s |
| Perfil de destino | Excellence Health (premium) · Dr. Fernando (objeções ao tratamento) |
| Modalidade | inspiracional premium sem fala |
| Técnicas da biblioteca | T-004 (proposta) · G1, I8, transições |
| Status | diagnóstico pronto · técnica proposta aguardando aprovação · itens 2-10 aguardam o seu material (vídeo/roteiro próprio, Modo B) |

> Referência de **estilo** (vlog/receita/humor), não de conteúdo: os itens 2-10 são feitos quando
> chegar o material real. Nada desta referência é copiado (texto, fotos, modelo do CapCut, música).

---

## 1. Diagnóstico da referência

Medido (`analise/metricas.json`): 23.54 s · 8 planos detectados · 17.8 cortes/min · primeiro corte em 6.29 s · volume -23.2 LUFS. Transcrição local (Whisper): sem fala (só música).

| Dimensão | Observado | Mecanismo | Força 1-5 |
|---|---|---|---|
| Gancho verbal | pergunta direta em caixa | convoca o espectador | 4 |
| Gancho visual | selfie no retrovisor (enquadramento inusitado, J3) | estranhamento | 4 |
| Estrutura | objeção → resposta × 8 + tese + loop | mini-ciclos de curiosidade | 5 |
| Ritmo | 23,5 s, 8 planos (~2,9 s), 17,8 cortes/min, sincronia 0,86 com a batida | ritmo de clipe | 5 |
| Enquadramentos | b-roll de detalhe, céu, rua, flores: estético e sem rosto | premium, universal | 4 |
| Legendas | serifa branca pequena; gancho em caixa amarela | hierarquia: gancho > respostas | 3 |
| Som | música; volume baixo (-23 LUFS, abaixo do padrão de -14) | — | 2 |
| Autoridade/CTA | nenhuma | — | 1 |

**Mapa de batidas** (inteligência criativa, `fluxos/inteligencia-criativa.md`):

| Tempo | O que acontece | Função narrativa | Emoção-alvo | Por que neste momento | Como adaptar (recurso nosso) |
|---|---|---|---|---|---|
| 0,0-1,5 s | pergunta em caixa amarela "Você está com medo de quê?" sobre selfie no retrovisor | gancho | inquietação | pergunta direta ao espectador + caixa de destaque = leitura obrigatória | J6 sem fala: pergunta em caixa (`digitar --estilo caixa`) sobre b-roll real da clínica/rotina |
| 1,5-6,3 s | "Vergonha? Todos esquecem depois de 5 minutos." | tensão → resposta | alívio | cada objeção tem resposta em menos de 3 s: o ciclo curto renova a curiosidade | objeções reais de pacientes (vergonha de começar, medo de perder músculo, falta de tempo) |
| 6,3-18 s | Errar? Julgamentos? Desafios? Inexperiência? Incapacidade? (um b-roll estético por objeção, corte na batida) | lista | coragem | sincronia com a batida (0,86 medida) dá ritmo de clipe | cortes na batida (`transicao` curtas), LUT `premium-quente` |
| ~19 s | "Por isso… ✨ VIVA E CORRA RISCOS! ✨" | virada / tese | impulso | a conclusão junta todas as respostas numa frase | tese própria, sem promessa ("comece acompanhado") |
| 19-23,5 s | volta ao gancho (loop) | encerramento | — | loop para replay | fim que encaixa no início |

**O que funciona:** Ritmo pergunta-resposta, b-roll cinematográfico, tipografia serifada elegante (encaixa no premium).

**Pontos fracos da referência** (o que faremos melhor): "Morte? Nós todos vamos morrer." é mórbido; a tese "corra riscos" não serve para saúde. A nossa versão troca risco por acompanhamento e evita qualquer promessa.

**Técnica candidata à biblioteca:** T-004 (proposta) (ficha completa: `python3 motor/tecnicas.py ficha T-004`)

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
