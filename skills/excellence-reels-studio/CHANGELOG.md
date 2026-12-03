# Histórico de versões: excellence-reels-studio

Cada versão tem um backup ZIP próprio. **Nenhum backup anterior é sobrescrito.**

## v6 (2026-12-03): estilos vlog/receita/humor, inteligência criativa e motor avançado
- Modo B (`motor/criativo.py` + `fluxos/roteiro-proprio.md`): roteiro próprio, sem depender de
  referência; plano criativo por função narrativa (13 funções), emoção, porquê e recurso.
- `fluxos/inteligencia-criativa.md`: por que cada recurso entra em cada momento (com o exemplo
  do personagem musculoso do Dr. Fernando).
- Biblioteca de técnicas v2: ficha completa (origem, objetivo, momento, mecanismo, perfis,
  complexidade, ferramentas, custo, exemplos, quando não usar, histórico, desempenho real),
  6 categorias. T-001 a T-005 propostas a partir das 5 referências de vlog (aguardam aprovação).
- Motor: transcrição local (Whisper), rastreio e reenquadramento por pessoa, recorte/figurinha,
  keyframes, transições, máscaras animadas, efeitos de meme (soco, tremor, flash, glitch, P&B),
  7 LUTs próprias, balanço de branco, emoji animado, texto digitado, 11 sons de humor novos.
- Estilos pessoais da Dra. Carol (vlog, receita, crianças) com regras de privacidade.
- Validação Higgsfield/Kairogen só por consulta (sem créditos).
- 54 testes (28 da v5 + 26 novos). Auditoria reescrita (v6).

## v5 (2026-12-03): estrutura operacional para referências, validada por testes
- `fluxos/referencia.md` + `templates/pacote-referencia.md`: referência → 10 entregáveis.
- `motor/referencia.py`: engenharia reversa medida (cortes, ritmo, gancho, áudio, efeitos,
  fala) com scripts de análise MIT incluídos em `motor/analise/` (plugin deixa de ser obrigatório).
- `motor/tecnicas.py` + `biblioteca-recursos/tecnicas.json|md`: biblioteca permanente de técnicas
  (propor → aprovar) e controle de repetição/limites por grupo.
- `motor/compliance.py`: verificação automática de texto (CFM/CFN e regras do ecossistema).
- `motor/documento.py`: PDF dos pacotes e teleprompter.
- `tests/`: 28 testes automatizados (estrutura, motor, análise, compliance, técnicas, PDFs).
- Skill registrada em `.claude/skills/` no repositório.
- `references/auditoria-tecnica.md` reescrita (v5).

## v4 (2026-12-03): produção real de vídeo

**Aprovado pela Dra. Carol:** estrutura central da v3.

**Novo**
- `motor/` com três ferramentas:
  - `montar.py`: projeto JSON → MP4 1080×1920 ou prévia 540×960. Faz corte de pausas, cortes manuais, zoom e punch-in, legenda por palavra com destaque, camadas, textos animados, cor, limpeza e nivelamento de áudio (−14 LUFS), trilha com ducking e efeitos sonoros.
  - `graficos.py`: barra que se divide, contador, tipografia cinética, checklist, card de encerramento, efeitos sonoros próprios.
  - `qc.py`: controle de qualidade automático com relatório e folha de contato.
  - Fontes DM Sans e Cormorant Garamond (licença OFL) e dicionário extra.
- `references/auditoria-tecnica.md`: as 14 funções classificadas com evidência de teste.
- `references/checklist-qualidade.md`: checklist obrigatório de 13 itens antes de qualquer entrega.
- Biblioteca: grupos **F** (efeitos e composição), **G** (motion design), **H** (storytelling visual), **I** (sound design) e **J** (ganchos visuais), com regra de uso e limites por vídeo.
- Reel 001 **v2** (`roteiro-storyboard-v2.md`) com os novos recursos e prévia animada (`previa/saida/reel001-v2-animatic-PREVIA.mp4`). A v1 foi preservada.
- `marcas-oficiais/excellence-medical/`: nova pasta para separar a clínica do produto Excellence Health.

**Alterado**
- Dr. Fernando:
  - assinatura "CRM-GO 9372";
  - **sem RQE e sem especialidade** até confirmação documental;
  - paleta do Excellence Health virou referência institucional, não obrigatória;
  - nova seção "Liberdade estética" (cinematográfica, científica, esportiva, provocativa, humorística, institucional).
- Excellence Health: sem logo encontrada no Drive. "LOGO EXCELLENCE 2022" é da clínica e **não** será usada no produto sem decisão. Encerramento em tipografia.
- LigDoctor Nutri: paleta observada nas artes do Drive, registrada como **não confirmada**. Logo continua pendente.
- Fluxos de vídeo bruto e de tema passaram a usar o motor, a prévia e o QC obrigatório.
- SKILL.md: ordem de decisão inclui prévia em vídeo e QC.

**Testado nesta versão**
- Vídeo do NAD+ (73,8 s): pausas removidas (−8,4 s), zoom, legenda, grafismos, efeitos, trilha, cor e MP4.
- QC aprovado: 1080×1920, 30 fps, 11,9 Mbps, −14,7 LUFS, −2,1 dBTP.
- Alteração pontual: trocar o texto do gancho e renderizar de novo.
- Motor do edicaovideo de ponta a ponta, com transcrição em cache.

**Pendências**
- Transcrição na nuvem: depende de liberar huggingface.co.
- Logos para aprovação: Excellence Medical (candidato) e LigDoctor Nutri (falta o arquivo).
- Aprovação do Reel 001 v2.

## v3 (2026-12-03)
Foco em 4 perfis, módulos por perfil, 8 modalidades, biblioteca A-E, fluxos vídeo bruto × tema, pasta `marcas-oficiais/`.

## v2 (2026-12-03)
Sistema excellence-reels-studio: padrões de edição, identidades, Reel 001 v1.

## v1 (2026-12-03)
Skill de estilo `reel-explicativo-karaoke-roxo` extraída do Reel do NAD+.

## v4.1 (2026-12-03)
- "LOGO EXCELLENCE 2022" marcado como desatualizado e reprovado. As logos atualizadas estão nas
  conversas do ChatGPT da Dra. Carol; aguardando os arquivos.
