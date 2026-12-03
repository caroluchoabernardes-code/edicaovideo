# Técnicas aprendidas com referências

> Gerado por `motor/tecnicas.py` a partir de `tecnicas.json`. Não editar à mão.
> Só técnicas **aprovadas** podem entrar em roteiros; propostas aguardam a Dra. Carol.

## Aprovadas

Nenhuma ainda.

## Propostas (aguardando aprovação)

| Código | Técnica | Categoria | Funções | Perfis | Complexidade | Custo | Usos | Desempenho |
|---|---|---|---|---|---|---|---|---|
| T-001 | Caderno-colagem com figurinhas | Vlog, receitas e humor (Dra. Carol pessoal) | lista, identificacao | dra-carol, ligdoctor-nutri | media | R$ 0 (tudo local) | 0 | sem dados publicados ainda |
| T-002 | Diálogo com o "chat" (escalada de pedidos) | Publicidade criativa (LigDoctor Nutri) | gancho, humor, virada | dra-carol, ligdoctor-nutri | baixa | R$ 0 (local) | 0 | sem dados publicados ainda |
| T-003 | Moldura de afeto em loop | Vlog, receitas e humor (Dra. Carol pessoal) | emocao | dra-carol | media | R$ 0 com emoji; rabiscos exigem arte própria | 0 | sem dados publicados ainda |
| T-004 | Objeção → resposta em b-roll | Publicidade premium (Excellence Health) | gancho, tensao, lista, virada | dr-fernando, excellence-health, dra-carol | media | R$ 0 com b-roll próprio; b-roll por IA consome créditos (só com OK) | 0 | sem dados publicados ainda |
| T-005 | Trocadilho-legenda sobre selfie | Nutrição e identificação (Dra. Carol) | gancho, identificacao, humor | dra-carol, ligdoctor-nutri | baixa | R$ 0 (local) | 0 | sem dados publicados ainda |

### T-001 · Caderno-colagem com figurinhas

- **Referência de origem:** ref-001 (modelo CapCut "Coisas que eu acho chique", enviado em 2026-12-03)
- **Categoria:** Vlog, receitas e humor (Dra. Carol pessoal)
- **Objetivo narrativo:** transformar uma lista em diário pessoal visual
- **Funções narrativas:** lista · identificacao · **emoção:** afeto / identificação
- **Momento ideal:** corpo do vídeo, listas de 3 a 5 itens (8-25 s)
- **Mecanismo de retenção:** cada item que entra é uma micro-recompensa (progresso visível) e a estética de diário pessoal cria intimidade; a pessoa recortada "mora" dentro do caderno
- **Como aplicar:** fundo de papel quadriculado com fita e rabiscos na paleta do perfil; a pessoa recortada com borda branca entra com salto (escala 0,9→1,05→1); cada item é digitado no papel; troca de foto/pose a cada item; som de pop ou digitação
- **Perfis compatíveis:** dra-carol, ligdoctor-nutri
- **Complexidade:** media · **Custo estimado:** R$ 0 (tudo local)
- **Ferramentas:** visao.py recortar --contorno 14 · graficos.py digitar --estilo nota · montar.py camadas com escala_keys · graficos.py sfx (pop, digitacao)
- **Exemplos:** 3 coisas que nunca faltam na minha geladeira · o que vai na lancheira das crianças · hábitos que eu acho chique (versão saúde)
- **Quando NÃO usar:** conteúdo técnico denso, perfil Dr. Fernando (tom de autoridade), listas com mais de 5 itens, peças de publicidade premium do Excellence Health
- **Histórico de utilização:** nenhum ainda
- **Desempenho real pós-publicação:** sem dados publicados ainda
- **Status:** proposta (proposta em 2026-12-03)

### T-002 · Diálogo com o "chat" (escalada de pedidos)

- **Referência de origem:** ref-002 (modelo CapCut "chat, clareia essa foto", enviado em 2026-12-03)
- **Categoria:** Publicidade criativa (LigDoctor Nutri)
- **Objetivo narrativo:** humor de reconhecimento que pode virar demonstração do app
- **Funções narrativas:** gancho · humor · virada · **emoção:** riso / reconhecimento
- **Momento ideal:** gancho (0-1,5 s) e todo o vídeo curto de humor
- **Mecanismo de retenção:** regra de três com exagero: cada pedido muda a imagem literalmente, o terceiro passa do ponto e o desfecho volta ao início; reconhece um hábito atual (pedir tudo para a IA) e cria antecipação do próximo pedido
- **Como aplicar:** voz off ou legenda entre aspas com o pedido ("chat, …"); a imagem responde ao pedido com efeito real (brilho, LUT, recorte, emoji); 3 pedidos em 6-12 s; o último reverte tudo; som de "brilho" a cada pedido e "erro" no exagero
- **Perfis compatíveis:** dra-carol, ligdoctor-nutri
- **Complexidade:** baixa · **Custo estimado:** R$ 0 (local)
- **Ferramentas:** montar.py efeitos brilho/pb + cor.lut · graficos.py digitar --estilo meme · graficos.py sfx (brilho, erro)
- **Exemplos:** LigDoctor Nutri: "chat, deixa essa marmita mais equilibrada" → a IA do app analisa a foto (E5) · Dra. Carol: "chat, organiza minha semana de refeições" → caos com as crianças
- **Quando NÃO usar:** qualquer pedido sobre corpo, peso ou aparência ("chat, me deixa mais magra" é vedado); Excellence Health (tom premium); Dr. Fernando falando de medicamento
- **Histórico de utilização:** nenhum ainda
- **Desempenho real pós-publicação:** sem dados publicados ainda
- **Status:** proposta (proposta em 2026-12-03)

### T-003 · Moldura de afeto em loop

- **Referência de origem:** ref-003 (modelo CapCut de foto de criança com rabiscos, enviado em 2026-12-03)
- **Categoria:** Vlog, receitas e humor (Dra. Carol pessoal)
- **Objetivo narrativo:** conexão e memória afetiva da marca pessoal
- **Funções narrativas:** emocao · **emoção:** ternura
- **Momento ideal:** momento de emoção ou fechamento afetivo (até 15 s)
- **Mecanismo de retenção:** close afetivo + rabiscos desenhados à mão (corações, brilhos, palavra em arco) geram ternura; o loop curto de 2-3 imagens incentiva rever
- **Como aplicar:** close real (foto ou vídeo curto), rabiscos animados em volta do rosto/objeto em ciclo de 2-3 quadros, música suave; sem texto ou com uma palavra
- **Perfis compatíveis:** dra-carol
- **Complexidade:** media · **Custo estimado:** R$ 0 com emoji; rabiscos exigem arte própria
- **Ferramentas:** graficos.py emoji --anim pulsar/flutuar (aproximação) · rabiscos desenhados à mão: arte a produzir (não existe gerador automático)
- **Exemplos:** prato preferido das crianças com corações · bastidor do aniversário (sem localizar a família)
- **Quando NÃO usar:** rosto de criança sem decisão expressa dos pais para aquele vídeo; uniforme, escola ou rotina identificável; qualquer peça de venda
- **Histórico de utilização:** nenhum ainda
- **Desempenho real pós-publicação:** sem dados publicados ainda
- **Status:** proposta (proposta em 2026-12-03)

### T-004 · Objeção → resposta em b-roll

- **Referência de origem:** ref-004 (modelo CapCut "Você está com medo de quê?", enviado em 2026-12-03)
- **Categoria:** Publicidade premium (Excellence Health)
- **Objetivo narrativo:** desmontar objeções sem fala, com estética premium
- **Funções narrativas:** gancho · tensao · lista · virada · **emoção:** coragem / alívio
- **Momento ideal:** gancho + corpo de vídeos de 15-25 s sem fala
- **Mecanismo de retenção:** ciclos curtos de pergunta e resposta (2-3 s cada) mantêm a curiosidade renovada; corte na batida reforça o ritmo; o fechamento volta ao gancho e convida a rever
- **Como aplicar:** gancho em caixa de destaque ("Você está com medo de quê?"); cada plano de b-roll estético traz uma objeção de uma palavra + resposta curta; corte na batida; frase final de virada; fim que encaixa no início (loop)
- **Perfis compatíveis:** dr-fernando, excellence-health, dra-carol
- **Complexidade:** media · **Custo estimado:** R$ 0 com b-roll próprio; b-roll por IA consome créditos (só com OK)
- **Ferramentas:** montar.py transicao xfade + cortes na batida · graficos.py digitar --estilo caixa · cor.lut premium-quente ou clinico-limpo · b-roll próprio
- **Exemplos:** Excellence Health: "Medo de perder músculo? Acompanhamos sua composição corporal." · Dr. Fernando: "Vergonha de começar? Todo tratamento começa por uma conversa."
- **Quando NÃO usar:** quando a resposta vira promessa de resultado ("vai emagrecer"), preço ou garantia; temas que exigem explicação científica falada
- **Histórico de utilização:** nenhum ainda
- **Desempenho real pós-publicação:** sem dados publicados ainda
- **Status:** proposta (proposta em 2026-12-03)

### T-005 · Trocadilho-legenda sobre selfie

- **Referência de origem:** ref-005 (modelo CapCut "acordei igual um boleto", enviado em 2026-12-03)
- **Categoria:** Nutrição e identificação (Dra. Carol)
- **Objetivo narrativo:** presença diária leve e humana
- **Funções narrativas:** gancho · identificacao · humor · **emoção:** riso / reconhecimento
- **Momento ideal:** abertura do dia, stories e Reels curtos (5-12 s)
- **Mecanismo de retenção:** humor verbal em primeira pessoa + identificação com o momento (manhã, cansaço) é consumido em 2 s e compartilhado como "sou eu"; custo de produção mínimo
- **Como aplicar:** selfie/vídeo parado do momento real; legenda-trocadilho digitada (2-3 linhas) com figurinhas pequenas; subtítulo curto em caixa ("Bom dia / Bora vencer")
- **Perfis compatíveis:** dra-carol, ligdoctor-nutri
- **Complexidade:** baixa · **Custo estimado:** R$ 0 (local)
- **Ferramentas:** graficos.py digitar --estilo meme ou caixa · graficos.py emoji --anim flutuar · cor.lut vlog-luminoso
- **Exemplos:** "acordei no modo marmita: pronta e organizada" · "meu café da manhã tem mais fibra que meu sono tem horas"
- **Quando NÃO usar:** Dr. Fernando e Excellence Health; trocadilho que banalize doença, corpo ou medicamento
- **Histórico de utilização:** nenhum ainda
- **Desempenho real pós-publicação:** sem dados publicados ainda
- **Status:** proposta (proposta em 2026-12-03)
