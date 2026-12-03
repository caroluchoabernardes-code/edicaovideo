# Instalação, dependências e recuperação

## O que é cada parte

- **Skill `excellence-reels-studio`** (esta pasta): o sistema de produção. É texto e
  configuração; funciona em qualquer Claude Code.
- **Plugin Reverse Any Video** (`rahul-kumbhar0/Reverse-any-video`, licença MIT): analisa
  vídeos de referência (`/reverse-video`) e monta vídeos (`/create-video`). Uma cópia vai no
  pacote de backup, na pasta `plugin-reverse-any-video/`.
- **Projeto edicaovideo**: motor de edição (legenda karaokê, tons, zooms, música) em
  `src/`. A skill usa esse motor na etapa de produção.

## Instalar a skill no Claude Code do seu computador

Opção A, para todos os seus projetos:
```bash
mkdir -p ~/.claude/skills
cp -r excellence-reels-studio ~/.claude/skills/
```

Opção B, só no projeto edicaovideo: manter a pasta em `edicaovideo/skills/` e copiar para
`edicaovideo/.claude/skills/excellence-reels-studio/`.

Depois, abra uma sessão nova do Claude Code e peça, por exemplo: "Use a skill
excellence-reels-studio para o Reel sobre inchaço e intestino, perfil Dra. Carol".

## Instalar o plugin Reverse Any Video

```bash
claude plugin marketplace add rahul-kumbhar0/Reverse-any-video
claude plugin install reverse-any-video@reverse-any-video-marketplace
```

## Dependências

| Ferramenta | Versão | Para quê | Como instalar no Mac |
|---|---|---|---|
| ffmpeg | qualquer recente | cortar, analisar e montar vídeo | `brew install ffmpeg` |
| Python | 3.9+ com numpy | scripts de análise | já vem no Mac; `pip3 install numpy` |
| Pillow + pyspellchecker | recentes | motor de produção (grafismos, QC, ortografia) | `pip3 install pillow pyspellchecker` |
| Node.js | 18+ | edicaovideo e Remotion | https://nodejs.org (LTS) |
| yt-dlp | recente | baixar vídeo por link | `brew install yt-dlp` |
| Fontes | DM Sans, Cormorant Garamond (OFL) | identidade Excellence Health | Google Fonts |

## Recuperar o trabalho se a sessão na nuvem for perdida

1. Baixe o ZIP do pacote.
2. Copie `excellence-reels-studio/` para `edicaovideo/skills/`.
3. Faça commit e push pelo GitHub Desktop, VS Code ou pelo site do GitHub (Add file →
   Upload files).
4. Ou, no Terminal, dentro de `edicaovideo`, aplique os patches da pasta `git-patch/`:
   ```bash
   git am git-patch/*.patch
   git push
   ```

## Acesso do Claude ao GitHub (o que está faltando)

Diagnóstico de 3 de dezembro de 2026:
- A sua conta do GitHub consegue escrever no repositório `caroluchoabernardes-code/edicaovideo`.
- O envio (push) feito pela sessão do Claude é recusado com o erro 403 "Claude doesn't have
  GitHub access to caroluchoabernardes-code/edicaovideo". Isso indica que o **app do Claude
  no GitHub não está instalado nessa conta, ou não tem acesso a esse repositório**.

Como liberar:
1. Entre em https://github.com/apps/claude/installations/select_target logada na conta
   `caroluchoabernardes-code`.
2. Escolha a conta `caroluchoabernardes-code` → **Only select repositories** → marque
   `edicaovideo` (ou **All repositories**) → **Install** (ou **Save**, se já existir).
   O app pede leitura e escrita de conteúdo (Contents) e de pull requests; aceite.
3. Em https://claude.ai/connect-github, reconecte o GitHub com a mesma conta.
4. Abra uma sessão nova do Claude Code com o repositório `edicaovideo` selecionado e peça
   para enviar o branch `claude/install-reverse-video-skill-d5vqz9`.

O repositório `NutriAIExcellence` fica em outra conta (`caroluchoabernardesnutri-lang`); se
quiser que o Claude também envie alterações lá, repita os passos 1-2 nessa conta.
