# Ref «número» · «título curto da referência» → Reel «número/novo título»

| Campo | Definição |
|---|---|
| Referência | «link ou arquivo» · autor/perfil de origem: «» · duração: «» s |
| Perfil de destino | Dr. Fernando · Dra. Carol · Excellence Health · LigDoctor Nutri |
| Modalidade | «de modalidades/modalidades.md» |
| Técnicas da biblioteca | «códigos A1…J6 e T-xxx» (conferir `python3 motor/tecnicas.py repeticao <códigos>`) |
| Status | rascunho · aguardando aprovação · aprovado em «data» |

> Regra: entender o **mecanismo** e recriar com conteúdo, voz e estética próprios. Não copiar
> texto, enquadramento sequência por sequência, trilha, personagens, marcas ou artes da referência.

---

## 1. Diagnóstico da referência

Base medida: `analise/diagnostico-automatico.md` (números). Base visual: `analise/gancho.jpg` e
`analise/frames/`. Separar **o que se vê/mede** de **por que funciona**.

| Dimensão | O que a referência faz (observado) | Por que funciona (mecanismo) | Força 1-5 |
|---|---|---|---|
| Gancho verbal (0-3 s) | | | |
| Gancho visual (0-3 s) | | | |
| Estrutura narrativa | | | |
| Mecanismos de retenção (loops abertos, viradas, promessa) | | | |
| Ritmo: duração, cortes/min, planos | | | |
| Enquadramentos, câmera, perspectiva | | | |
| Grafismos, animações, infográficos, interação | | | |
| Legendas e tipografia | | | |
| Efeitos sonoros e trilha | | | |
| Humor, surpresa, curiosidade, identificação | | | |
| Autoridade | | | |
| Conversão, CTA e encerramento | | | |

**Mapa de batidas** (inteligência criativa, `fluxos/inteligencia-criativa.md`): cada momento com
função, emoção e o porquê. Sem esta tabela o diagnóstico não está completo.

| Tempo | O que acontece | Função narrativa | Emoção-alvo | Por que neste momento | Como adaptar (recurso nosso) |
|---|---|---|---|---|---|
| 0,0-1,5 s | | gancho | | | |

**Pontos fracos da referência** (o que faremos melhor): «»

**Técnicas candidatas à biblioteca** (só entram depois da aprovação): «nome · mecanismo · quando usar»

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
