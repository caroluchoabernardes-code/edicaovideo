# Fluxo: Modo B (roteiro próprio, sem referência externa)

Entrada: roteiro (ou tema + falas), **perfil**, **tema** e **estilo**. Nem todo Reel depende de
uma referência: a skill usa a biblioteca de técnicas aprovadas e propõe ideias novas.

## 1. Plano criativo (automático)

```bash
python3 motor/criativo.py roteiro.md --perfil dra-carol --estilo receita --saida projetos/<n>/plano-criativo.md
```

- Lê a seção "Teleprompter" ou "Roteiro" se existir; senão o texto inteiro.
- Para cada fala: função narrativa, emoção-alvo, recurso sugerido e o porquê
  (`fluxos/inteligencia-criativa.md`).
- Usa só técnicas **aprovadas** do perfil; evita recursos usados nos últimos 3 projetos;
  respeita os limites F≤2, G≤3, H≤1, J≤1.
- Quando nenhuma técnica aprovada cobre a função, lista **ideias novas** (não entram sozinhas).

Estilos: `vlog` (dia a dia com emoji), `receita` (receitas com emoji), `criancas` (humor com os
filhos), `autoridade` (Dr. Fernando), `premium` (Excellence Health), `criativo` (LigDoctor Nutri).

## 2. Revisão de Claude (obrigatória)

O plano é um rascunho por regras. Claude confere se a função de cada fala está certa, troca
recursos que não servem ao tema, garante 1 gancho forte, 1 virada no meio e 1 CTA, e escreve no
storyboard **por que** cada recurso entra naquele momento.

## 3. Pacote e produção

Segue `templates/roteiro-storyboard.md` (tema) ou os itens 3-10 de
`templates/pacote-referencia.md`; compliance (`motor/compliance.py`); aprovação; gravação;
`motor/montar.py`; QC; registro de uso (`tecnicas.py usar`) e, após publicar, desempenho
(`tecnicas.py desempenho`).

## Receitas de produção por estilo (o que o motor já faz)

| Estilo | Visual | Som | Cor |
|---|---|---|---|
| vlog | legenda-meme digitada (`graficos.py digitar --estilo meme`), emoji-figurinha (`emoji --anim pop`), figurinha recortada (`visao.py recortar --contorno 14`) | pop, digitação, boing | LUT `vlog-luminoso` |
| receita | chuva de ingredientes (`emoji --anim chuva`, emojis separados por barra vertical), checklist, zoom-soco no prato final | digitação, brilho, tcharam | LUT `receita-apetitosa` |
| criancas | zoom-soco + tremor (`efeitos`), estouro de emoji, flashback (`pb`/`nostalgia-filme`) | arranhão de disco, apito, boing | LUT `vlog-luminoso` |

Privacidade das crianças: rastreio e recorte rodam **localmente** (`motor/visao.py`); vídeos delas
não vão para Higgsfield, Kairogen, Canva ou qualquer serviço externo; nada de escola, uniforme,
endereço, choro ou banho.
