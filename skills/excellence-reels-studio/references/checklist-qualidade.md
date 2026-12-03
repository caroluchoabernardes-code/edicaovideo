# Checklist obrigatório de qualidade audiovisual

**Nenhum vídeo é entregue como finalizado sem esta revisão completa.** A revisão tem duas
partes:

1. **Automática:** `python3 motor/qc.py saida/video.mp4 trabalho` mede o que a máquina mede e
   gera `relatorio-qc.md` + folha de contato. Uma FALHA bloqueia a entrega. Um ALERTA precisa
   de justificativa escrita.
2. **Revisão crítica:** o Claude assiste à folha de contato e aos quadros-chave, preenche os
   itens abaixo e registra o resultado em `projetos/<n>/qc.md`. Depois, a aprovação final é
   da Dra. Carol (ou do perfil).

Legenda: **[A]** medido pelo qc.py · **[R]** revisão crítica · **[A+R]** os dois.

| # | Item | Como verificar | Critério de aprovação |
|---|---|---|---|
| 1 | Qualidade da imagem [A+R] | qc.py: 1080×1920, 30 fps, ≥ 10 Mbps, sem tela preta; revisão: foco, ruído, pele natural, sem upscale borrado | Tudo OK; nenhum plano visivelmente borrado ou pixelado |
| 2 | Naturalidade das cenas [R] | Imagens de IA sem mãos/rostos deformados, sem texto ilegível, sem "brilho plástico"; zoom sem cortar testa/queixo | Nada que denuncie IA ou edição amadora |
| 3 | Sincronização das legendas [A+R] | qc.py confirma tempo por palavra; revisão em 3 trechos (início, meio, fim) | Desvio ≤ 0,15 s; nenhuma legenda antes da fala |
| 4 | Legibilidade no celular [A+R] | qc.py: corpo ≥ 60 px; revisão da folha de contato em tamanho de celular | Lê-se em 1 s; contraste suficiente sobre qualquer fundo |
| 5 | Áreas seguras do Instagram [A+R] | qc.py: textos entre 12% e 80% da altura; margem lateral de 70 px (6,5%) fixa no estilo; revisão: nada perto dos botões laterais | Nada sob a interface (topo, legenda do post, botões laterais) |
| 6 | Ritmo narrativo [A+R] | qc.py: sem plano parado > 3 s, sem pausa morta > 0,7 s; revisão: curva de atenção (gancho, reset no meio, fecho) | Gancho ≤ 3 s; um estímulo novo a cada 1,5-3 s conforme o perfil |
| 7 | Qualidade do áudio [A+R] | qc.py: −14 LUFS ± 1, pico ≤ −1 dBTP; revisão com fone: chiado, eco, estalos, música encobrindo voz | Voz limpa e inteligível do início ao fim |
| 8 | Coerência científica [R] | Cada afirmação ligada a uma referência do pacote; números com fonte na tela; "ilustrativo" quando for didático | Zero afirmação sem fonte; zero exagero |
| 9 | Identidade visual [R] | Módulo do perfil: logo só de `marcas-oficiais/`, paleta/estética registrada, assinatura correta (Dr. Fernando: CRM-GO 9372) | Sem mistura de marcas; sem logo não aprovada |
| 10 | Ortografia [A+R] | qc.py: dicionário pt + `motor/dicionario-extra.txt`; revisão de acentos, crase, termos técnicos | Zero erro |
| 11 | Sem imagens repetitivas ou genéricas [A+R] | qc.py: pares de quadros quase idênticos; revisão: banco de imagem óbvio, mesmo b-roll duas vezes | Cada plano acrescenta informação |
| 12 | Potencial de retenção [R] | Os 3 primeiros segundos param o scroll? Há promessa cumprida? Há virada no meio? Final dá motivo para salvar/compartilhar? | Nota ≥ 8/10 com justificativa |
| 13 | Conformidade CFM/CFN [R] | `references/compliance-saude.md`: sem antes e depois, sem promessa, sem preço (Excellence Health), medicamento só pelo princípio ativo e com prescrição, sem RQE/especialidade não confirmada | Todos os itens cumpridos |

## Registro (copiar para `projetos/<n>/qc.md`)

```
Vídeo: ______  Versão: ___  Data: ___
Relatório automático: APROVADO / COM ALERTAS / REPROVADO  (alertas justificados: ...)
Itens críticos 1-13: [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ]
Nota de retenção: __/10 — por quê:
Correções feitas:
Aprovação final (Dra. Carol / perfil): ______
```
