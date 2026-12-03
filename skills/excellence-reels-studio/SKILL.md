---
name: excellence-reels-studio
description: >
  Sistema interno de produção e edição de Reels profissionais (9:16, 1080×1920) para o
  ecossistema Excellence/LigDoctor: Dra. Carol Uchoa, Dr. Fernando Bernardes, Excellence
  Health, LigDoctor Nutri, LigDoctor Prevent e Excellence Educação. Use quando pedirem um
  Reel, roteiro, storyboard, edição, legenda, capa ou plano de produção de vídeo curto para
  qualquer um desses perfis. Entrega roteiro, storyboard cronometrado, legendas com destaques,
  prompts de imagem/vídeo, sound design, orientações de edição, capa, legenda de publicação e
  referências científicas verificadas, e só renderiza depois da aprovação.
---

# Excellence Reels Studio

Padrão interno de produção audiovisual. O objetivo de todo Reel é **parar o scroll, prender
até o fim e deixar uma ideia clara**, com rigor científico e dentro das normas de publicidade
em saúde. A edição conta a história; ela não decora a fala.

## Arquivos desta skill

| Caminho | Para que serve |
|---|---|
| `brands/brands.json` | Perfis e marcas: paleta, fontes, logos, tom, regras. **Ler antes de qualquer Reel.** |
| `brands/README.md` | O que foi confirmado, de onde veio e o que ainda falta de cada marca |
| `references/padrao-edicao.md` | Padrão obrigatório de edição (gancho, legendas, zoom, b-roll, infográficos, som, cor, áudio, humor) |
| `references/compliance-saude.md` | Regras de publicidade em saúde (CFM, CFN) e checagem científica |
| `references/prompts-ia.md` | Como escrever prompts de imagem e vídeo que não pareçam artificiais |
| `templates/briefing.md` | Perguntas de entrada de cada Reel |
| `templates/roteiro-storyboard.md` | Modelo do pacote de entrega |
| `styles/` | Estilos extraídos de vídeos de referência (ex.: `reel-explicativo-karaoke-roxo`). São referência técnica, não limite criativo |
| `projetos/` | Um diretório por Reel produzido, com o pacote aprovado |

## Fluxo de trabalho (sempre nesta ordem)

1. **Briefing.** Preencher `templates/briefing.md` com o que o pedido traz. Buscar o que faltar
   nos arquivos, no Drive e nos projetos antes de perguntar. Só perguntar o que for
   indispensável e não localizável.
2. **Marca.** Carregar o perfil em `brands/brands.json`. Usar só cores, fontes e logos
   registrados como `confirmado`. Nunca inventar ou redesenhar logo. Se o perfil estiver
   `pendente`, usar o neutro do sistema e avisar.
3. **Ciência.** Levantar 3-6 referências verificáveis (PubMed, diretrizes). Cada afirmação
   do roteiro precisa apontar para uma delas. Números só com fonte na tela.
4. **Roteiro.** Na voz do perfil (ver `voz` em `brands.json`). Gancho verbal + visual em até
   3 s. Uma ideia por frase. 2,6-3,2 palavras/s.
5. **Storyboard cronometrado.** Seguir `references/padrao-edicao.md`. Cada cena diz o que se
   vê, o que se lê, o que se ouve e por que ela existe na história.
6. **Pacote completo** (modelo em `templates/roteiro-storyboard.md`): legendas e destaques,
   prompts de IA, efeitos sonoros, orientações de edição, capa, legenda de publicação,
   referências e checklist de compliance.
7. **Aprovação.** Apresentar o pacote e **parar**. Nada é renderizado, publicado ou enviado
   sem o OK explícito.
8. **Produção** (após OK). Gravação ou captação, geração de b-roll, montagem com o motor do
   edicaovideo (`src/editor.js`, `src/captions.js`) ou Remotion, e checagem final pelo
   checklist de qualidade.
9. **Aprendizado.** Registrar no `projetos/<n>/` o que foi aprovado e o desempenho, quando
   houver, para evoluir o padrão.

## Padrão mínimo (resumo; detalhes em `references/padrao-edicao.md`)

- 9:16, 1080×1920 ou mais, 30 fps, áudio −14 LUFS integrado, voz limpa sem eco.
- Gancho verbal e visual nos primeiros 3 s; primeira imagem já em movimento.
- Legenda dinâmica sincronizada à fala, 2-5 palavras por tela, palavra-chave destacada na cor
  de destaque da marca; acentos corretos; revisão ortográfica obrigatória.
- Troca de enquadramento ou estímulo visual a cada 1,5-3 s; zoom só quando reforça uma ideia.
- B-roll sempre ligado ao que está sendo dito naquele segundo; nada de imagem genérica
  repetida.
- Infográfico animado sempre que houver número, proporção, processo ou comparação.
- Transições discretas (corte seco, match cut, whip curto); nada de efeito de apresentação.
- Sound design com função: whoosh em transição, pop em destaque, impacto em virada, silêncio
  curto antes da frase mais importante.
- Humor inteligente só se o tema permitir e sem ridicularizar pacientes ou corpos.

## Regras inegociáveis

- Nunca inventar dado, estudo, preço, resultado, logo ou credencial.
- Proporções ilustrativas são marcadas como "ilustrativo" na tela.
- Sem antes e depois, sem promessa de resultado, sem prazo de melhora.
- Excellence Health: **preço nunca aparece** em conteúdo público.
- LigDoctor B2B/Prevent corporativo: compliance CFM obrigatório em todas as peças.
- Peças médicas: nome do médico + CRM (e RQE, se citar especialidade) na tela ou legenda.
- Medicamento: só pelo princípio ativo, sem incentivar uso sem prescrição.
- Não misturar paleta, público ou preço entre marcas.
- Não copiar rostos, falas, logos ou marcas d'água de vídeos de referência.
- Nenhum vídeo final com tela de encerramento do editor (CapCut etc.) ou marca d'água de
  terceiros.

## Checklist final de qualidade (o renderizador confere antes de entregar)

- [ ] Gancho verbal e visual até 3,0 s
- [ ] Nenhuma tomada parada por mais de 3 s sem movimento, zoom ou elemento novo
- [ ] Legenda sincronizada (desvio ≤ 0,15 s), ortografia revisada, termos técnicos conferidos
- [ ] Só cores e fontes da marca escolhida; logo original, sem distorção
- [ ] Cada número na tela tem fonte; ilustrativos marcados
- [ ] Áudio: −14 LUFS, picos ≤ −1 dBTP, trilha −18 a −22 dB abaixo da voz
- [ ] Texto dentro das margens seguras (topo 12%, base 18%, laterais 6%)
- [ ] CRM/RQE quando houver médico; nenhuma promessa; sem preço (Excellence Health)
- [ ] Sem marca d'água de terceiros, sem tela final de editor
- [ ] Exportado em 1080×1920 ou mais, H.264/H.265, ≥ 10 Mbps
