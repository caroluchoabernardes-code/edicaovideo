# Biblioteca de recursos visuais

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

Regras: autorização de quem aparece; sem personagens, uniformes, músicas ou logos
protegidos; sem humor com corpo, peso, doença ou paciente.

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

## Matriz de seleção rápida

| Assunto | Recursos sugeridos |
|---|---|
| Emagrecimento com medicamentos | A4, A5, B1, B3, D1, D2, E4 |
| Hipertrofia e treino | A2, B5, D1, C2 |
| Composição corporal | B1, B2, B7, E4, D3 |
| Metabolismo e hormônios | A1, A4, B4 |
| Gordura abdominal | A3, B3, D1, D2 |
| Microbiota e intestino | A6, B2, D2 |
| Energia e cansaço | A7, D5, C1 |
| Mitos de dieta | C3, C4, C5, B5 |
| Assinatura do app | E1, E5, E6, D6, C1 |
| Institucional | D4, D5, E4 |
