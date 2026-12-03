# Fluxo: chegou um vídeo bruto

Objetivo: transformar a gravação em Reel **sem pedir que o roteiro seja reescrito**.

1. **Ler o arquivo:** duração, resolução, orientação, qualidade de áudio e luz (ffprobe e
   scripts de `reverse-video`). Se houver problema técnico grave (áudio estourado, vídeo
   horizontal), avisar e propor solução.
2. **Transcrever com tempos por palavra:** motor do edicaovideo (`src/transcribe.js`, Whisper
   local) → `{w, start, end}`. Na nuvem, exige huggingface.co liberado na rede; no Mac
   funciona direto. Se não houver transcrição no ambiente, avisar e oferecer as duas saídas.
   Pausas já podem ser removidas sem transcrição (`cortar_pausas`).
3. **Identificar o perfil** (quem fala) e carregar o módulo em `perfis/`.
4. **Mapear a fala:**
   - melhor frase para gancho (pode vir do meio da gravação);
   - momentos de maior impacto (dado, virada, frase memorável, humor);
   - trechos fracos: repetição, hesitação, "né", erro, tangente;
   - afirmações que precisam de fonte ou de ajuste de compliance.
5. **Propor a edição** (sem renderizar):
   - nova ordem dos trechos, com tempos de entrada e saída do bruto;
   - cortes e duração final;
   - modalidade escolhida e recursos da biblioteca por trecho;
   - legendas e destaques; capa; legenda de publicação; CTA e encerramento do perfil;
   - alertas de compliance e de fatos a confirmar.
6. **Aprovação** da Dra. Carol (ou do perfil). Ajustar.
7. **Montar** com `motor/montar.py` (projeto JSON em `projetos/<n>/projeto.json`, com `fonte`,
   `trechos` ou `cortar_pausas`, `palavras_arquivo`, camadas, textos, sons). Primeiro
   `--previa` para aprovação; depois o final. Para edição rápida e automática sem projeto
   manual, o painel do edicaovideo (`npm start`, no Mac) faz o vídeo inteiro.
8. **QC obrigatório:** `motor/qc.py` + `references/checklist-qualidade.md`. Alterações pontuais:
   editar o JSON e renderizar de novo.
9. **Registrar** em `projetos/<n>/aprendizado.md`.

Saída da etapa 5: arquivo `projetos/<n>/proposta-edicao.md` no modelo de
`templates/roteiro-storyboard.md`, com a coluna extra "trecho do bruto (início–fim)".
