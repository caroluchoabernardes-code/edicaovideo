# Biblioteca de recursos visuais

Grupos: A animações científicas · B infográficos · C humor e montagens · D b-roll ·
E aplicativos · F efeitos e composição · G motion design · H storytelling visual ·
I sound design · J ganchos visuais.

O Claude escolhe os recursos **por trecho do roteiro**, conforme assunto, público e
objetivo, e varia entre vídeos. Cada recurso tem código para ser citado no storyboard
(ex.: "A3 + B1").

## A. Animações científicas

| Código | Recurso | Quando usar | Como produzir |
|---|---|---|---|
| A1 | Metabolismo energético (glicose, gordura e ATP fluindo entre órgãos) | gasto calórico, metabolismo "lento", jejum | 3D estilo atlas médico ou 2D animado |
| A2 | Fibras musculares (contração, hipertrofia, perda de massa) | treino de força, proteína, sarcopenia | 3D corte transversal, rotação lenta |
| A3 | Tecido adiposo (adipócitos crescendo/encolhendo, gordura visceral vs subcutânea) | emagrecimento, gordura abdominal | 3D ou 2D, cores da marca |
| A4 | Hormônios (insulina, GLP-1, cortisol, leptina, grelina) como mensageiros | fome, saciedade, medicamentos, estresse | partículas em trajetos entre órgãos |
| A5 | Mecanismo de medicamento (receptor, efeito no estômago e no cérebro) | semaglutida, tirzepatida | 2D esquemático, sem marca comercial |
| A6 | Intestino e microbiota | microbiota, inchaço, inflamação | 3D estilizado de vilosidades e bactérias |
| A7 | Célula e mitocôndria | energia, envelhecimento, NAD+ | 3D com rótulos |

Regras: anatomia correta, rótulos em português, fundo na cor da marca, sem brilho "sci-fi".

## B. Infográficos animados

| Código | Recurso | Quando usar |
|---|---|---|
| B1 | Barra que se divide (peso → gordura × massa magra) | composição corporal |
| B2 | Silhueta em camadas (gordura, músculo, água, osso) | explicar o que é o peso |
| B3 | Comparação A × B (duas pessoas, dois cenários) | mostrar variação ou escolha |
| B4 | Linha do tempo de um estudo (semanas no eixo) | resultado de ensaio clínico |
| B5 | Contador grande de número com fonte | dado de impacto |
| B6 | Checklist animado 1-2-3 | passos práticos |
| B7 | Gráfico de exame do app (composição corporal real) | acompanhamento |

Regras: fonte no rodapé; "ilustrativo" quando não for dado real; paleta da marca.

## C. Humor visual e montagens

| Código | Recurso | Quando usar |
|---|---|---|
| C1 | Objeto "com vida" (balança comemorando, fita métrica desmaiando) | quebrar a tensão de um tema |
| C2 | Super-herói original com o rosto do Dr. Fernando (uniforme e símbolo criados para a marca) | "salvar" o músculo, combater mitos |
| C3 | Colagem estilo revista (recortes, setas, rabiscos) | listar mitos, comparar ideias |
| C4 | Exagero intencional (zoom dramático, câmera lenta, trilha épica num prato de arroz) | ironia leve |
| C5 | Reação curta do apresentador (olhar para a câmera, pausa) | após uma frase absurda de mito |
| C6 | Referência cultural genérica (formato de trailer, telejornal, documentário de natureza) | enquadrar o tema com leveza |
| C7 | Emoji-figurinha que reage à fala (pop, balanço, pulsar; `graficos.py emoji`) | vlog do dia a dia e receitas: comentar o que acontece sem precisar de texto |
| C8 | Chuva ou estouro de emojis (`emoji --anim chuva/explosao`) | celebração, "deu certo", ingrediente final da receita, momento fofo com as crianças |
| C9 | Legenda-meme digitada (topo, branco com contorno; `graficos.py digitar --estilo meme`) | situação do dia a dia contada como piada ("eu às 6h da manhã…") |
| C10 | Zoom-soco + tremor (`efeitos`: soco, tremor) com som de meme | reação exagerada, flagra das crianças, "plot twist" doméstico |
| C11 | Expectativa × realidade (mesma situação em dois planos, virada no corte) | receita que deu errado, rotina real × rotina de Instagram |
| C12 | Flashback/nostalgia (LUT `nostalgia-filme` ou `pb-contraste` por 0,5-2 s) | "eu antigamente", lembrança, pausa dramática de brincadeira |

Regras: autorização de quem aparece; sem personagens, uniformes, músicas ou logos
protegidos; sem humor com corpo, peso, doença ou paciente. **Crianças (C7-C12 em vídeos com
Maria Júlia e João Vitor):** humor sempre a favor delas (nunca rir delas, nunca expor choro,
birra, banho, uniforme/nome da escola ou rotina que localize a família); vídeos de crianças
não vão para serviços externos (recorte e rastreio rodam localmente em `motor/visao.py`).

## D. B-roll cinematográfico

| Código | Cena | Quando usar |
|---|---|---|
| D1 | Treino de força (agachamento, remada, halteres), técnica correta | hipertrofia, preservação muscular |
| D2 | Alimentação (prato montado, preparo, feira) | proteína, rotina alimentar |
| D3 | Laboratório e exames (coleta, bioimpedância, análise) | ciência, avaliação |
| D4 | Consultório Excellence (atendimento, conversa, equipe) | autoridade, acompanhamento |
| D5 | Cotidiano real (subir escada, brincar com filhos, trabalho) | sentido humano da saúde |
| D6 | Rotina corrida (trânsito, notebook, delivery à noite) | dor do público LigDoctor Nutri |

Prioridade: material próprio > banco licenciado > IA (ver `references/prompts-ia.md`).

## E. Animações de aplicativos

| Código | Recurso | App | Quando usar |
|---|---|---|---|
| E1 | Tela real em moldura de celular com toque visível | ambos | demonstrar uma função |
| E2 | Zoom guiado num elemento da tela | ambos | destacar um dado ou botão |
| E3 | Transição celular → vida real (match cut) | ambos | mostrar benefício |
| E4 | Composição corporal e relatórios evolutivos | Excellence Health | acompanhamento médico e nutricional |
| E5 | Foto da refeição → análise da IA | LigDoctor Nutri | praticidade, "fim da dieta solitária" |
| E6 | Chat com profissional | LigDoctor Nutri | suporte humano |

Regras: gravar telas reais com perfil de demonstração; nunca dados de paciente; telas
atualizadas.

## Regra de uso dos grupos F a J

Estes recursos **não são enfeite**. Cada um entra só se responder "sim" a uma destas
perguntas: ajuda a entender? ajuda a lembrar? segura a atenção num ponto onde ela cairia?
Limites por vídeo de 30-55 s: no máximo 2 recursos F, 3 de G (sem contar a legenda), 1
dramatização H, 1 gancho J. Registrar no storyboard o porquê de cada escolha.

## F. Efeitos visuais e composição

| Código | Recurso | Quando usar | Como produzir | Situação no motor |
|---|---|---|---|---|
| F1 | Recorte do apresentador (fundo trocado ou texto atrás da pessoa) | dar profundidade; texto "atrás" do Dr. Fernando no gancho | `visao.py recortar` (foto) ou `recortar-video` (vídeo com alfa), local | implementado (v6) |
| F2 | Colagem animada (recortes, fita, papel, setas) | listar mitos, comparar ideias | PNG com transparência como camada + animação de entrada | camada pronta; arte a produzir |
| F3 | Sobreposição de elementos (ícones, órgãos, números ao lado do rosto) | ilustrar o que está sendo dito | camadas com posição e tempo no projeto JSON | implementado |
| F4 | Objeto em movimento atravessando a cena | transição com sentido (prato passa, vira infográfico) | clipe com alfa + camada | implementado (precisa do clipe) |
| F5 | Máscara / revelação (wipe pelo contorno, círculo que abre) | revelar dado ou cena | camada com `"mascara": {"tipo": "circulo"/"cortina"/"cortina_v"}`; transição `xfade` entre trechos | implementado (v6) |
| F6 | Tracking (elemento preso a mão, objeto ou rosto) | rótulo seguindo o objeto | pessoa: `visao.py rastrear` + keyframes da camada (`x_keys`/`y_keys`); mão/objeto pequeno: CapCut | parcial (v6): pessoa sim, objeto pequeno não |
| F8 | Figurinha recortada (pessoa ou prato com borda branca, estilo scrapbook) | vlog, lista, receita, capa | `visao.py recortar --contorno 14` + camada com `escala_keys` | implementado (v6) |
| F7 | Interação apresentador × grafismo (ele "empurra", aponta, segura o gráfico) | momento de virada, humor | gravar o gesto sabendo o tempo do grafismo + camada sincronizada | implementado se o gesto for gravado no tempo certo |

## G. Motion design

| Código | Recurso | Quando usar | Situação no motor |
|---|---|---|---|
| G1 | Tipografia cinética (palavras entrando no ritmo da fala) | gancho, frase-tese, fechamento | implementado (`graficos.py cinetico`) |
| G2 | Gráficos tridimensionais (barras/órgãos 3D girando) | dado central, anatomia | depende de integração (Blender/IA de vídeo) |
| G3 | Elementos flutuantes (partículas, ícones em parallax) | respiro elegante, institucional | não implementado (só via clipe externo) |
| G4 | Animação de números (contador, barra que cresce, divisão) | dado de impacto | implementado (`graficos.py contador`, `barra`) |
| G5 | Transição contextualizada (o elemento da cena vira a próxima cena) | trocar de assunto sem corte seco | parcial: corte e fusão sim; morph não |
| G6 | Checklist/lista animada | passos práticos | implementado (`graficos.py checklist`) |

## H. Storytelling visual

| Código | Recurso | Quando usar |
|---|---|---|
| H1 | Pequena dramatização (5-8 s) encenada pelo próprio apresentador ou equipe | mostrar a situação que o público vive |
| H2 | Situação cotidiana reconhecível (balança no banheiro, provador, escada) | identificação imediata |
| H3 | Metáfora visual (casa sem tijolos = corpo sem músculo; tanque de combustível = glicogênio) | explicar mecanismo sem jargão |
| H4 | Contraste (dois caminhos lado a lado, antes da decisão × depois da decisão; nunca antes/depois de corpo) | escolha, consequência |
| H5 | Quebra de expectativa (a cena parece ir para um lado e vira) | gancho e virada no meio |

Regras: sem antes e depois de corpo, sem paciente real, sem atuação que ridicularize
alguém. Dramatização precisa de quem atua e de autorização de imagem.

## I. Sound design

| Código | Recurso | Uso | Situação no motor |
|---|---|---|---|
| I1 | Impacto grave | gancho, palavra-tese, número | implementado (`graficos.py sfx` → impacto.wav) |
| I2 | Whoosh | troca de cena, entrada de grafismo | implementado |
| I3 | Pop / tique | legenda de destaque, item de checklist | implementado |
| I4 | Riser (subida) | antes da virada ou da revelação | implementado |
| I5 | Ambiência (rua, academia, cozinha, consultório) | b-roll e dramatização | depende de biblioteca licenciada |
| I6 | Trilha com ducking (abaixa quando há fala) | o vídeo todo | implementado (precisa da música licenciada) |
| I7 | Pausa estratégica (0,3-0,6 s de silêncio total) | antes da frase mais importante | implementado (trecho de silêncio no projeto) |
| I8 | Sincronia audiovisual (corte e grafismo na batida) | ritmo esportivo e provocativo | manual: tempos no projeto JSON |
| I9 | Sons de humor (boing, arranhão de disco, apito sobe/desce, erro, tcharam, pulo, brilho, ding, digitação, grave) | vlog, receita, momentos com as crianças, memes | implementado (v6, `graficos.py sfx`, sintetizados: uso comercial livre) |

Regra: som sustenta, não compete. Voz sempre inteligível; efeitos −12 a −18 dB abaixo da
voz; no máximo 1 efeito a cada 2-3 s.

## J. Ganchos visuais (primeiros 1,5 s)

| Código | Recurso | Exemplo |
|---|---|---|
| J1 | Elemento inesperado em quadro | objeto absurdo na mesa do consultório |
| J2 | Movimento de câmera brusco (push-in, whip pan, dolly) | câmera avança até o rosto na primeira palavra |
| J3 | Composição inusitada (plano de cima, câmera no chão, rosto muito perto) | Dr. Fernando visto de dentro da balança |
| J4 | Texto que contradiz a imagem | imagem de balança comemorando + "isso pode ser uma má notícia" |
| J5 | Ação já em andamento (começar no meio do gesto) | jogando a fita métrica na mesa |
| J6 | Pergunta direta em tela cheia + olhar para a câmera | "Você perdeu peso ou perdeu músculo?" |

Regra: o gancho precisa ser cumprido pelo vídeo (sem clickbait).

## Matriz de seleção rápida

| Assunto | Recursos sugeridos |
|---|---|
| Emagrecimento com medicamentos | A4, A5, B1, B3, D1, D2, E4, H3, J6 |
| Hipertrofia e treino | A2, B5, D1, C2, G4, I8 (estética esportiva) |
| Composição corporal | B1, B2, B7, E4, D3 |
| Metabolismo e hormônios | A1, A4, B4 |
| Gordura abdominal | A3, B3, D1, D2 |
| Microbiota e intestino | A6, B2, D2 |
| Energia e cansaço | A7, D5, C1 |
| Mitos de dieta | C3, C4, C5, B5, F2, H5, J4 |
| Assinatura do app | E1, E5, E6, D6, C1 |
| Institucional | D4, D5, E4 |
| Vlog do dia a dia (Dra. Carol) | D5, C7, C9, C11, F8, I9 · LUT `vlog-luminoso` |
| Receita (Dra. Carol, LigDoctor Nutri) | D2, C7, C8, G6, I9 · LUT `receita-apetitosa` |
| Momento com as crianças (humor) | D5, C8, C10, C12, I9 · regras de crianças em C |
