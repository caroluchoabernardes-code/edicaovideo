# Fluxo: chegou uma referência (Reel, link, vídeo, roteiro ou conteúdo)

Objetivo: entender **por que a referência funciona** e criar um Reel **original e superior** para
um dos quatro perfis. Nunca reproduzir texto, sequência de planos, trilha, personagens, artes ou
marcas da referência.

## 1. Receber e medir (automático)

```bash
python3 motor/referencia.py "<link ou arquivo>" projetos/ref-<NNN>-<nome-curto> [--transcricao palavras.json]
```

- Link do Instagram/TikTok/YouTube: baixa com yt-dlp. Se o Instagram recusar (login exigido),
  pedir o arquivo do vídeo à Dra. Carol. Não tentar contornar login.
- Gera `analise/`: ficha técnica, planos e cortes, ritmo por quarto, gancho (7 quadros de 0 a
  3 s), folhas de contato, áudio, efeitos sonoros e `diagnostico-automatico.md`; cria `pacote.md`
  a partir de `templates/pacote-referencia.md`.
- Transcrição: Whisper (`src/transcribe.js` do edicaovideo) no Mac ou na nuvem com
  huggingface.co liberado. Sem ela, transcrever ouvindo o vídeo e marcar "transcrição manual".
- Referência só em texto (roteiro, post, carrossel): pular a medição e ir ao passo 2.

## 2. Ler (Claude, com os olhos)

Abrir `analise/gancho.jpg` e as folhas de `analise/frames/` e preencher a **seção 1 do pacote**
(diagnóstico), dimensão por dimensão, separando o que se vê/mede de por que funciona. Apontar os
pontos fracos da referência: é por eles que o nosso vídeo fica melhor.

## 3. Adaptar (Claude)

1. Escolher o perfil (`perfis/`) e a modalidade (`modalidades/modalidades.md`). Se a referência
   servir para mais de um perfil, propor o melhor e dizer por quê.
2. Traduzir cada mecanismo para a identidade do perfil: recursos da biblioteca
   (`biblioteca-recursos/recursos.md`) e técnicas aprovadas (`biblioteca-recursos/tecnicas.md`).
3. Conferir variedade: `python3 motor/tecnicas.py repeticao <códigos>` (código inválido, técnica
   não aprovada, excesso por grupo F-J, fórmula repetida nos últimos 3 projetos).
4. Ciência: 3-6 referências verificáveis (PubMed com DOI) ligadas às afirmações.

## 4. Montar o pacote (10 entregáveis em `pacote.md`)

1 diagnóstico · 2 proposta de adaptação · 3 roteiro · 4 teleprompter · 5 storyboard · 6 guia de
gravação por cenário · 7 mapa de edição com tempos · 8 prompts de IA · 9 checklist de qualidade e
compliance · 10 legenda e CTA.

- `python3 motor/compliance.py projetos/ref-<NNN>/pacote.md --perfil <perfil>` precisa sair sem FALHA.
- PDFs para a equipe: `python3 motor/documento.py pdf pacote.md pacote.pdf` e
  `python3 motor/documento.py teleprompter pacote.md teleprompter.pdf`.
- Prévia: animatic com `motor/montar.py --previa` (modelo: `projetos/001-.../previa/`).

## 5. Aprovação e biblioteca

- **Parar para aprovação** da Dra. Carol. Nada é gravado, renderizado ou publicado antes.
- Técnicas novas identificadas viram **propostas**:
  `python3 motor/tecnicas.py propor --nome ... --mecanismo ... --como ... --quando ... --perfis ... --origem ref-<NNN>`
- Só depois do OK explícito: `python3 motor/tecnicas.py aprovar T-<nnn>`. Aí a técnica fica
  disponível para todos os próximos Reels.

## 6. Produção

Gravação (guia da seção 6) → `fluxos/video-bruto.md` → `motor/montar.py` → `motor/qc.py` +
checklist de 13 itens → aprovação final → registro em `projetos/<n>/aprendizado.md`.

## Padrão de qualidade (não negociável)

- Design sofisticado e contemporâneo: hierarquia clara, respiro, alinhamento, no máximo 2 fontes
  por peça, paleta do perfil, movimento com intenção.
- Nada de banco de imagem óbvio, IA com pele plástica, mãos deformadas ou texto ilegível.
- No máximo 2 recursos F, 3 G, 1 H e 1 J por vídeo; nenhum recurso repetido sem função nova.
