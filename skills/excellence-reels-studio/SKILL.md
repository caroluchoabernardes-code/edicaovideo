---
name: excellence-reels-studio
description: >
  Estrutura central de edição audiovisual de Reels (9:16, 1080×1920) com módulos de
  identidade e linguagem por perfil: Dr. Fernando Bernardes (principal), Dra. Maria Carolina
  Uchoa, LigDoctor Nutri e Excellence Health. Use quando pedirem Reel, roteiro, storyboard,
  edição de vídeo bruto, legenda, capa ou plano de produção para esses perfis. Identifica o
  perfil, aplica logo, paleta, tipografia, linguagem, legendas, ritmo, recursos visuais, CTA e
  encerramento, escolhe a modalidade e os recursos da biblioteca (grupos A-J) conforme a
  narrativa, gera prévia, renderiza o MP4 com o motor próprio (motor/) após aprovação e só
  entrega depois do checklist obrigatório de qualidade. Também faz engenharia reversa de Reels
  de referência (links do Instagram, vídeos, roteiros) e entrega o pacote de 10 itens adaptado;
  ou parte de roteiro próprio (Modo B) com plano criativo por função narrativa. Estilos de vlog,
  receita e humor com emoji para a Dra. Carol.
---

# Excellence Reels Studio

Uma estrutura central de edição + módulos independentes por perfil. O objetivo de todo Reel
é **parar o scroll, prender até o fim e deixar uma ideia clara**, com rigor científico e
dentro das normas de publicidade em saúde. A edição conta a história; não decora a fala.

## Perfis atendidos

| Perfil | Módulo | Direcionamento | Prioridade |
|---|---|---|---|
| Dr. Fernando Bernardes | `perfis/dr-fernando.md` | Medicina, emagrecimento, hipertrofia, saúde metabólica | **Principal** |
| Dra. Maria Carolina Uchoa | `perfis/dra-carol.md` | Microbiota, nutrição, emagrecimento, saúde feminina | Alta |
| LigDoctor Nutri | `perfis/ligdoctor-nutri.md` | Tecnologia, alimentação, conversão de assinantes | Alta |
| Excellence Health | `perfis/excellence-health.md` | Acompanhamento médico e nutricional, premium | Alta |
| LigDoctor Prevent | `perfis/outros.md` | Corporativo, só sob demanda | Baixa |
| Excellence Educação | `perfis/outros.md` | Produção pausada | Pausada |

Não desenvolver material para Prevent ou Educação sem pedido explícito.

## Mapa de arquivos

| Pasta | Conteúdo |
|---|---|
| `perfis/` | Um módulo por perfil: logo, paleta, tipografia, linguagem, legendas, ritmo, recursos, CTA, encerramento |
| `marcas-oficiais/` | **Somente** arquivos oficiais enviados pela Dra. Carol (logos, fontes, manuais). Nada da internet |
| `modalidades/modalidades.md` | As 8 modalidades de Reel e quando usar cada uma |
| `biblioteca-recursos/recursos.md` | Biblioteca de recursos (A animações científicas, B infográficos, C humor, D b-roll, E apps, F efeitos e composição, G motion design, H storytelling visual, I sound design, J ganchos visuais) e matriz de seleção |
| `fluxos/` | `referencia.md` (Modo A: chegou uma referência), `roteiro-proprio.md` (Modo B: roteiro próprio + perfil + estilo), `inteligencia-criativa.md` (função e emoção de cada momento), `video-bruto.md` (chegou gravação) e `tema.md` (chegou só o tema) |
| `references/` | Padrão de edição, compliance em saúde, prompts de IA, **checklist de qualidade obrigatório**, **auditoria técnica** (o que o motor faz e o que depende de integração) |
| `styles/` | Estilos extraídos de vídeos (ex.: NAD+). Referência de qualidade técnica, não template |
| `templates/` | Briefing, modelo do pacote de entrega e `pacote-referencia.md` (os 10 entregáveis) |
| `biblioteca-recursos/tecnicas.md` | Técnicas aprendidas com referências, com ficha completa (categoria, objetivo, momento, mecanismo, perfis, complexidade, ferramentas, custo, exemplos, quando não usar, histórico e desempenho). Gerado por `motor/tecnicas.py`; só as aprovadas entram em roteiros |
| `biblioteca-recursos/luts/` | LUTs próprias por perfil e estilo (`motor/luts.py`) |
| `tests/` | Testes automatizados (`bash tests/rodar.sh`): rodar depois de qualquer mudança no motor |
| `motor/` | **Produção real:** `montar.py` (MP4 e prévia a partir de um projeto JSON), `graficos.py` (grafismos e sons), `qc.py` (QC do vídeo), `referencia.py` (engenharia reversa medida), `tecnicas.py` (biblioteca de técnicas e controle de repetição), `compliance.py` (verificação de texto), `documento.py` (PDF e teleprompter), `criativo.py` (Modo B: plano criativo), `transcrever.py` (Whisper local), `visao.py` (rastreio de pessoa e recorte, local), `luts.py`, `keyframes.py`. Ver `motor/README.md` |
| `projetos/` | Um diretório por Reel, com o pacote aprovado e o aprendizado |

## Como decidir (sempre nesta ordem)

1. **Identificar o perfil.** Pelo pedido, por quem fala no vídeo ou pelo tema. Se ambíguo
   entre dois perfis, perguntar. Carregar o módulo em `perfis/`.
2. **Identificar a entrada.**
   - Referência (link, vídeo de outro perfil, roteiro de terceiros) → `fluxos/referencia.md`.
   - Vídeo bruto → `fluxos/video-bruto.md` (não pedir roteiro escrito).
   - Só tema → `fluxos/tema.md` (escrever o roteiro completo).
   - Roteiro próprio + perfil + estilo (vlog, receita, crianças…) → `fluxos/roteiro-proprio.md`
     (`python3 motor/criativo.py roteiro.md --perfil … --estilo …`).
   - Em todos: cada recurso precisa de função narrativa e porquê (`fluxos/inteligencia-criativa.md`).
3. **Escolher a modalidade** em `modalidades/modalidades.md` conforme objetivo e público.
   Pode combinar duas (ex.: provocativo + científico).
4. **Selecionar recursos** em `biblioteca-recursos/recursos.md` e técnicas aprovadas em
   `biblioteca-recursos/tecnicas.md` conforme o assunto de cada trecho. Conferir variedade com
   `python3 motor/tecnicas.py repeticao <códigos>`.
5. **Aplicar a identidade** do módulo do perfil: logo, cores, fontes, legenda, CTA e
   encerramento.
6. **Montar o pacote** (`templates/pacote-referencia.md` ou `templates/roteiro-storyboard.md`),
   passar `motor/compliance.py` sem FALHA, **com prévia em vídeo**
   (`motor/montar.py --previa`; animatic quando ainda não há gravação) e **parar para
   aprovação**.
7. **Produzir** só depois do OK: `motor/montar.py` gera o MP4 final.
8. **Controle de qualidade obrigatório:** `motor/qc.py` + revisão dos 13 itens de
   `references/checklist-qualidade.md`. Vídeo sem QC aprovado não é entregue como final.
9. **Registrar o aprendizado** só quando virar técnica nova ou regra (biblioteca de técnicas).

## Dois fluxos: produção cotidiana × desenvolvimento da skill

**Produção (padrão quando chega material bruto ou roteiro):** usar a skill, editar, renderizar e
entregar o MP4 final (SendUserFile). Trabalhar em `producao/` (fora do git). **Sem** commit,
PDF, relatório, backup ZIP, arquivamento de sessão ou sessão de teste por vídeo. Compliance e QC
continuam (são locais e gratuitos), mas sem gerar documentos. Só recursos locais e gratuitos
(`motor/`); Higgsfield, Kairogen, Canva, Apify ou qualquer ferramenta com crédito **só depois de
mostrar custo e justificativa e receber OK**. Parar para aprovação antes do render só quando o
pedido for roteiro novo ou referência (pacote); vídeo bruto da própria Dra. Carol/Dr. Fernando
vai direto para edição e entrega, com ajustes depois se ela pedir.

**Desenvolvimento (só quando ela pedir melhoria na skill ou aprovar técnica):** código, testes,
CHANGELOG, commit e push na branch; nova versão e backup só em mudança de versão. O GitHub guarda
a skill e a biblioteca de técnicas aprovadas, nunca as produções.

## Regras de marca (inegociáveis)

- Usar **somente** logos e arquivos de `marcas-oficiais/`. Nunca buscar, baixar, recriar,
  redesenhar ou substituir logotipos por versões da internet ou de outras pastas sem
  autorização explícita da Dra. Carol.
- Se o logo oficial do perfil não estiver em `marcas-oficiais/`, produzir sem logo e avisar.
- LigDoctor e LigDoctor Nutri são identidades distintas. Não usar a logo da LigDoctor em
  peças da LigDoctor Nutri.
- Não misturar paleta, público, preço ou linguagem entre perfis.

## Regras de conteúdo (inegociáveis)

- Nunca inventar dado, estudo, preço, resultado ou credencial.
- Toda afirmação científica com referência verificável; números com fonte na tela;
  proporções didáticas marcadas como "ilustrativo".
- Sem antes e depois, sem promessa de resultado, sem prazo de melhora.
- Excellence Health: preço nunca aparece em conteúdo público.
- Peças médicas: nome + CRM (Dr. Fernando: CRM-GO 9372); sem RQE ou especialidade sem confirmação documental. Medicamentos pelo princípio
  ativo, sempre com prescrição e acompanhamento.
- Nutricionista não prescreve nem aplica medicamentos; não associar a Dra. Carol a
  procedimentos médicos.
- Humor nunca com corpo, peso, aparência, doença ou paciente.
- Crianças (filhos da Dra. Carol): humor a favor delas; sem escola, uniforme, choro, banho ou
  rotina que localize a família; vídeos delas não vão para serviços externos de IA.
- Paródias: personagens originais, sem marcas, uniformes ou personagens protegidos por
  direito autoral.
- Sem marca d'água de terceiros e sem tela final de editor.

## Checklist final de qualidade

- [ ] Perfil, modalidade e recursos escolhidos estão registrados no pacote
- [ ] Gancho verbal e visual até 3,0 s
- [ ] Nenhuma tomada parada por mais de 3 s sem elemento novo
- [ ] Legenda sincronizada (desvio ≤ 0,15 s), ortografia e termos técnicos revisados
- [ ] Logo, cores e fontes só de `marcas-oficiais/` e do módulo do perfil
- [ ] Números com fonte; ilustrativos marcados
- [ ] Áudio −14 LUFS, pico ≤ −1 dBTP, trilha −18 a −22 dB abaixo da voz
- [ ] Texto dentro das margens seguras (topo 12%, base 18%, laterais 6%)
- [ ] Registro profissional presente quando houver orientação; sem promessa; sem preço (Excellence Health)
- [ ] Exportado em 1080×1920 ou mais, 30 fps, H.264/H.265, ≥ 10 Mbps
