---
name: reel-explicativo-karaoke-roxo
description: >
  Cria vídeos no estilo "reel-explicativo-karaoke-roxo": Reel vertical de saúde que abre com
  identificação, vira para a explicação científica com b-roll de laboratório e cards de papel,
  e fecha com autoridade em talking head; legenda karaokê branca em caixa alta com caixa roxa
  palavra a palavra. Use com a skill create-video. Spec: style-spec.json nesta pasta.
  Bom para: explicar um mecanismo do corpo (energia celular, intestino, inflamação, sono,
  hormônios) e posicionar o acompanhamento profissional.
---

# Reel explicativo karaokê roxo: skill de estilo

Reel de 60-75 s, 9:16, cortado a cada ~2 s no ritmo da voz. Começa com uma cena do dia a dia
da espectadora, troca para imagens de ciência (laboratório, DNA, lousa, papel rasgado) para
explicar o "porquê", e termina com a especialista falando para a câmera. A legenda é o fio
condutor visual: sempre no mesmo lugar, branca, caixa alta, com a palavra falada destacada em
uma caixa roxa.

Gerada com [Reverse Any Video](https://github.com/rahul-kumbhar0/Reverse-any-video) em
2026-12-03. Spec legível por máquina: `style-spec.json`. Dados de ritmo: `assets/pacing.json`.

## As 5 regras que definem o estilo (obrigatórias)

1. **Corte a cada 1,7 s (mediana), entre 0,6 e 3 s no b-roll**, sempre no pico do áudio. Só o
   talking head pode segurar até 6 s.
2. **Legenda karaokê**: frase em MAIÚSCULAS, Poppins/Montserrat ExtraBold branca com contorno
   preto, no máximo 5 palavras e 2 linhas, centralizada entre 72% e 82% da altura. A palavra
   falada ganha uma caixa roxa `#7200EC` que salta palavra a palavra, sem animação.
3. **Três blocos visuais nesta ordem**: identificação (rotina real) → ciência (laboratório com
   grade azul, DNA/células 3D, lousa, papel) → autoridade (especialista em plano médio).
4. **Recursos de papel**: pelo menos uma transição de papel rasgado na diagonal (~0,5 s) que
   termina em card de papel azul `#295CB4`, e uma nota de papel presa por tachinha numa lousa
   escura com a definição curta do termo técnico.
5. **Fechamento em callback**: a última cena retoma o cenário ou a frase do hook (por exemplo
   a mesma selfie de espelho) e termina em "protocolo/acompanhamento personalizado".

## Formato e ritmo

- 1080×1920, 30 fps, 60-75 s. Margens seguras: topo 12%, base 16%, laterais 7%.
- Mediana de tomada de 1,7 s, cerca de 30 cortes/min, constante do início ao fim.
- Perto de 40% do vídeo, uma rajada de 5-6 micro-cortes de 0,07-0,1 s marca a entrada no
  bloco científico.
- O hook (texto + voz) aparece em até 2 s. Não deixar silêncio maior que 0,6 s.

## Sistema visual

- **Paleta:** texto `#FFFFFF`, contorno `#000000`, destaque `#7200EC` (só na caixa da
  legenda), card de papel azul `#295CB4`, lousa `#2B2B28`, papel envelhecido `#E8DFCC`,
  grade fria de laboratório puxando para `#1E6FC0`.
- **Tipografia:** sans geométrica extra-bold (o projeto já tem `fonts/Poppins-Bold.ttf`),
  caixa alta, cerca de 3,6% da altura por linha, entrelinha ~1,0, contorno de 2-3 px.
  Nos cards de papel, fonte de máquina de escrever ou manuscrita, minúscula, preta, 1,5-2%.
- **Legendas:** a frase entra inteira junto com o corte. A caixa roxa (raio 4 px, folga
  ~0,4% da altura) acompanha a palavra falada. Acentos sempre em maiúscula (É, Ã, Ç, Ú).
- **Layout:** tudo em tela cheia, sem tela dividida. Exceção: uma faixa de papel rasgado
  horizontal pode empilhar duas imagens (ciência em cima, cena em baixo) por 1-2 s.
- **Movimento:** push-in lento (~2%/s) em b-roll e imagens paradas; nota de papel cai do topo
  em ~0,3 s com leve balanço; células/moléculas 3D flutuam sobre o b-roll de laboratório.

## Sistema de áudio

- Voz contínua, cerca de 3,2 palavras/s, frases curtas.
- Trilha discreta por baixo da voz.
- Efeitos: impacto grave curto nas trocas de bloco, "pop" nas entradas de card, swell de
  ~0,5 s na abertura.

## Fórmula de roteiro

1. **Hook (0-8 s):** pergunta de identificação em 2ª pessoa listando a rotina dela.
2. **Virada (8-12 s):** "não é falta de X, é Y".
3. **Mecanismo (12-30 s):** um conceito do corpo em linguagem simples; o termo técnico
   aparece definido no card da lousa.
4. **Sintomas (30-40 s):** 3-4 consequências que ela sente, em sequência rápida.
5. **Autoridade (40-45 s):** o que a ciência estuda sobre isso, sem promessa de resultado.
6. **Como trabalhamos (45-65 s):** avaliação, acompanhamento, olhar integrativo.
7. **Callback + fechamento (65-72 s):** volta ao problema do hook; "um plano personalizado
   para você".

Exemplo de hook novo (não vem do vídeo original): "Você come bem, bebe água, treina... e
mesmo assim termina o dia inchada?"

## Receita tomada a tomada: exemplo de 30 s (tema: inchaço e intestino)

| # | t | Dur | Visual | Texto na tela | Áudio |
|---|-----|-----|--------|----------------|-------|
| 1 | 0,0 | 1,8 s | Selfie de espelho, roupa de trabalho | VOCÊ COME BEM | swell + voz |
| 2 | 1,8 | 1,6 s | B-roll: prato colorido na mesa | BEBE ÁGUA | thump no corte |
| 3 | 3,4 | 1,6 s | B-roll: mulher treinando | TREINA | voz |
| 4 | 5,0 | 2,0 s | B-roll: mulher apertando a barriga, sofá | E TERMINA O DIA INCHADA? | thump |
| 5 | 7,0 | 1,8 s | Pôr do sol sobre a cidade | NÃO É FALTA DE CUIDADO | voz |
| 6 | 8,8 | 0,4 s | Rajada de 5 micro-cortes de laboratório | (mantém a frase) | 5 ticks |
| 7 | 9,2 | 2,0 s | Laboratório com grade azul, push-in | É O SEU INTESTINO | voz |
| 8 | 11,2 | 2,2 s | Lousa escura; nota de papel cai com "microbiota: bactérias que vivem no intestino" | A MICROBIOTA | pop na nota |
| 9 | 13,4 | 1,8 s | Células/bactérias 3D em roxo e azul | QUANDO ELA DESEQUILIBRA | voz |
| 10 | 15,2 | 1,6 s | B-roll: cansaço na academia | VEM O INCHAÇO | thump |
| 11 | 16,8 | 0,5 s | Papel rasgado varre na diagonal | — | whoosh de papel |
| 12 | 17,3 | 1,6 s | Card de papel azul `#295CB4` | A FADIGA | voz |
| 13 | 18,9 | 2,4 s | Especialista em plano médio, consultório | POR ISSO A GENTE AVALIA | voz |
| 14 | 21,3 | 1,8 s | B-roll consultório: prancheta, conversa | ALIMENTAÇÃO, SONO | voz |
| 15 | 23,1 | 2,2 s | Especialista falando, gesto de mãos | E INFLAMAÇÃO | voz |
| 16 | 25,3 | 2,5 s | Dupla de especialistas lado a lado | COM ACOMPANHAMENTO | voz |
| 17 | 27,8 | 2,2 s | Mesma selfie de espelho do início (callback) | UM PLANO FEITO PRA VOCÊ | voz + trilha sobe |

## Checklist de fidelidade (o renderizador confere sozinho)

- [ ] Mediana das tomadas entre 1,3 e 2,1 s; nenhuma tomada de b-roll acima de 3 s.
- [ ] Texto do hook na tela até 2,0 s.
- [ ] Legenda sempre entre 72% e 82% da altura; nada fora das margens seguras.
- [ ] Máximo de 5 palavras e 2 linhas por tela; caixa alta; acentos em maiúscula.
- [ ] Caixa roxa `#7200EC` em exatamente uma palavra por vez, sincronizada com a voz.
- [ ] Pelo menos 1 transição de papel rasgado e 1 card de lousa com nota.
- [ ] A última tomada retoma o cenário ou a ideia do hook.
- [ ] Nenhum silêncio acima de 0,6 s.
- [ ] Sem tela final de editor (CapCut ou outro), sem marca d'água de terceiros.
- [ ] Revisão ortográfica da legenda feita (termos técnicos conferidos).

## Não fazer

- Copiar rostos, falas, logos, @ ou marcas d'água do vídeo de referência.
- Usar transições de deslizar, zoom giratório ou efeitos de "slide": aqui é corte seco,
  papel rasgado ou micro-cortes.
- Usar o roxo fora da caixa da legenda.
- Prometer resultado, cura ou tempo de melhora. Mostrar procedimentos (injeções, aplicações)
  só se o profissional que aparece for habilitado para eles e a peça seguir as normas de
  publicidade do CFN/CFM.
- Usar imagem de banco ou de evento com marca d'água de terceiros.
