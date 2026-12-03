# Inteligência criativa: por que cada recurso entra naquele momento

Regra central: **nenhum recurso entra sem função.** Em referência (Modo A) ou em roteiro próprio
(Modo B), cada batida do vídeo recebe quatro respostas:

1. **Função narrativa:** o que este momento precisa fazer na história?
2. **Emoção-alvo:** o que a pessoa deve sentir aqui?
3. **Por que neste momento:** qual queda de atenção, dúvida ou expectativa existe neste ponto?
4. **Como adaptar:** qual recurso nosso (A1…J6, C7-C12, F8, I9 ou T-xxx) cumpre a mesma
   função com a identidade do perfil, e o que não pode ser copiado.

A taxonomia está em `motor/criativo.py` (`FUNCOES`) e é a mesma nos dois modos.

## Funções narrativas

| Função | Objetivo | Emoção-alvo | Por que funciona neste ponto |
|---|---|---|---|
| gancho | parar o polegar, abrir uma pergunta | curiosidade, surpresa | a decisão de ficar acontece no primeiro segundo e meio |
| identificação | a pessoa se ver na cena | reconhecimento | quem se reconhece fica e compartilha |
| tensão | mostrar o custo de não saber | incômodo leve | cria motivo para chegar à solução (sem medo nem promessa) |
| dado | ancorar em evidência | surpresa e confiança | número com fonte vira prova e memória |
| explicação | fazer entender o mecanismo | clareza, alívio | metáfora ou esquema reduz o esforço mental |
| virada | reengajar no meio | surpresa | a atenção cai no meio; a quebra de expectativa a reinicia |
| humor | aliviar e aproximar | riso, afeto | o alívio cômico reinicia a atenção e humaniza a autoridade |
| lista | organizar passos | controle, progresso | progresso visível prende até o último item |
| demonstração | mostrar o processo (receita, app) | desejo, satisfação | processo satisfatório e antecipação do resultado |
| prova | dar confiança | segurança | evidência sem promessa |
| emoção | criar vínculo | ternura | momento afetivo gera conexão com a marca pessoal |
| CTA | pedir uma ação | decisão | um pedido específico, depois de entregar valor |
| encerramento | fixar a tese e a assinatura | memória | o fim é o que fica |

## Exemplo: o Reel do Dr. Fernando sobre perda muscular

Recurso: personagem musculoso com uma colagem de rosto propositalmente engraçada (C2/C3).

| Pergunta | Resposta |
|---|---|
| Função | humor + explicação (metáfora: o músculo como "herói" que pode ser perdido) |
| Emoção | riso curto logo depois de um dado pesado (perda de massa magra) |
| Por que neste momento | após o dado, a atenção cai e o tema pode soar ameaçador; o exagero visual alivia a tensão sem tirar a seriedade da mensagem, e o rosto do próprio médico humaniza a autoridade |
| Por que funciona o "malfeito" | a colagem tosca é intencional: sinaliza autoironia (ninguém acha que é real) e evita a estranheza de uma montagem realista |
| Como adaptar | Dra. Carol: figurinha recortada dela "segurando" um prato gigante (F8 + C4); LigDoctor Nutri: objeto com vida (C1), a marmita que comemora; Excellence Health: **não usar** (tom premium) |
| Quando não usar | tema de corpo/peso como alvo da piada; paciente; logo após um CTA |

## Como registrar no pacote

- **Modo A:** seção 1 do `templates/pacote-referencia.md` (diagnóstico + **mapa de batidas**
  com tempo, função, emoção, por que, como adaptar).
- **Modo B:** `python3 motor/criativo.py roteiro.md --perfil <perfil> [--estilo ...]` gera o
  plano criativo (rascunho); Claude revisa, ajusta e justifica cada escolha no storyboard.
- Técnica nova que se repete com bom resultado → `tecnicas.py propor` com a ficha completa →
  aprovação → `tecnicas.py usar` em cada projeto → `tecnicas.py desempenho` com métricas reais
  (alcance, retenção 3 s, retenção média, salvamentos, compartilhamentos) depois da publicação.
