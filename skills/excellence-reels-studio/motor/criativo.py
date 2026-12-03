#!/usr/bin/env python3
"""Inteligência criativa: função narrativa e emocional de cada momento do vídeo.

Modo B (roteiro próprio, sem referência externa):
    python3 motor/criativo.py roteiro.md --perfil dra-carol [--estilo vlog|receita|criancas|autoridade|premium|criativo]
                              [--saida plano-criativo.md]

1. Divide o roteiro em batidas (frases/parágrafos) e classifica a função de cada uma
   (gancho, identificação, tensão, dado, explicação, virada, humor, lista, demonstração, prova,
   emoção, CTA, encerramento), com a emoção-alvo e o porquê daquele recurso naquele momento.
2. Sugere recursos da biblioteca (A1…J6) e técnicas APROVADAS (T-…) compatíveis com perfil,
   estilo e função, respeitando limites por grupo e evitando o que foi usado nos últimos 3 projetos.
3. Quando nenhuma técnica aprovada cobre uma função, propõe ideias NOVAS (ficam como sugestão;
   só entram na biblioteca via `tecnicas.py propor` + aprovação).

O resultado é um rascunho para Claude e a Dra. Carol decidirem; não substitui o julgamento.
A mesma taxonomia é usada no Modo A (engenharia reversa): seção "Mapa de batidas" do pacote.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tecnicas as TEC  # noqa: E402

# função: (objetivo, emoção-alvo, por que funciona neste momento)
FUNCOES = {
    'gancho': ('parar o polegar e abrir uma pergunta', 'curiosidade / surpresa',
               'a decisão de continuar acontece no primeiro segundo e meio: quebra de padrão visual + lacuna de '
               'curiosidade que só o vídeo fecha'),
    'identificacao': ('fazer a pessoa se ver na cena', 'reconhecimento ("sou eu")',
                      'quem se reconhece fica e compartilha; humaniza antes de ensinar'),
    'tensao': ('mostrar o custo de não saber', 'incômodo leve',
               'cria motivo para assistir até a solução, sem medo nem promessa'),
    'dado': ('ancorar a fala em evidência', 'surpresa + confiança',
             'número concreto com fonte vira prova e memória; destaque visual no momento exato da fala'),
    'explicacao': ('fazer entender o mecanismo', 'clareza / alívio',
                   'metáfora ou esquema reduz esforço mental; o espectador sente que aprendeu'),
    'virada': ('reengajar no meio do vídeo', 'surpresa',
               'a atenção cai no meio; uma violação de expectativa (mas, na verdade) reinicia o interesse'),
    'humor': ('aliviar e aproximar', 'riso / afeto',
              'alívio cômico reseta a atenção, humaniza a autoridade e aumenta compartilhamento'),
    'lista': ('organizar passos práticos', 'controle / progresso',
              'progresso visível (1, 2, 3) prende até o último item (efeito de completude)'),
    'demonstracao': ('mostrar o processo (receita, rotina, app)', 'desejo / satisfação',
                     'processo visual satisfatório e antecipação do resultado final'),
    'prova': ('dar confiança', 'segurança',
              'evidência (estudo, acompanhamento, bastidor real) sustenta a autoridade sem prometer resultado'),
    'emocao': ('criar vínculo', 'ternura / pertencimento',
               'momento afetivo (família, conquista) gera conexão e memória da marca pessoal'),
    'cta': ('pedir uma única ação', 'decisão',
            'um pedido específico e de baixo atrito, quando o valor já foi entregue'),
    'encerramento': ('fixar a ideia e a assinatura', 'memória',
                     'frase-tese no fim é o que fica (efeito de fim); assinatura reforça autoria'),
}

SINAIS = [  # (função, regex) em ordem de prioridade
    ('cta', r'\b(comenta|comente|salva|salve|compartilh|manda pra|envia pra|link|bio|siga|segue|agend|whats|'
            r'assin|baix|chama no|clica|toque)\w*'),
    ('humor', r'(kkk|rs\b|😂|🤣|meme|plot twist|eu fingindo|ninguém:|eu:|socorro|piada|zoeira)'),
    ('demonstracao', r'\b(receita|ingrediente|modo de preparo|misture|bata|asse|forno|airfryer|panela|'
                     r'mostro|olha só|passo a passo|montando)\w*'),
    ('dado', r'(\d+\s*%|\d+[.,]?\d*\s*(kg|g|mg|vezes|dias|semanas|meses|anos|pessoas)|estudo|pesquisa|'
             r'ensaio|revisão|segundo a|dados)'),
    ('virada', r'\b(mas|só que|porém|na verdade|o problema|acontece que|surpresa|e se eu te disser)\b'),
    ('lista', r'(^\s*(\d+[.)]|[-•])\s|\b(primeiro|segundo|terceiro|passo \d|dica \d|(duas|três|quatro|cinco|\d) '
              r'(coisas|passos|dicas|erros|regras|hábitos))\b)'),
    ('identificacao', r'\b(você já|sabe quando|quem nunca|eu também|todo mundo|a gente|sua rotina|'
                      r'no dia a dia|toda vez que)\b'),
    ('emocao', r'\b(filh|crianç|família|amor|orgulho|saudade|conquista|gratid|aprovou|adorou|amou|abraç)\w*'),
    ('explicacao', r'\b(porque|por isso|funciona|o corpo|hormôni|metabol|músculo|intestin|microbiota|'
                   r'insulina|significa)\w*'),
    ('prova', r'\b(acompanh|paciente|consultório|exame|bioimpedância|resultado de exame|bastidor)\w*'),
    ('tensao', r'\b(erro|cuidado|risco|perde|perder|piora|ninguém te conta|ninguém fala)\w*'),
]

# recursos por função: comuns + por perfil + por estilo (códigos de biblioteca-recursos/recursos.md)
RECURSOS = {
    'gancho': {'*': ['J6', 'J4', 'J5', 'G1'], 'dr-fernando': ['J6', 'J2', 'J4'], 'dra-carol': ['J5', 'J1'],
               'excellence-health': ['J3', 'G1'], 'ligdoctor-nutri': ['J4', 'C1'],
               'vlog': ['C9', 'J5'], 'receita': ['J5', 'C7'], 'criancas': ['C8', 'J1']},
    'identificacao': {'*': ['H2', 'D5', 'C9'], 'ligdoctor-nutri': ['D6', 'H2'], 'vlog': ['C9', 'C11']},
    'tensao': {'*': ['H4', 'I7', 'B3'], 'dr-fernando': ['H4', 'I7']},
    'dado': {'*': ['B5', 'G4', 'I1'], 'dr-fernando': ['B5', 'B1', 'B4'], 'excellence-health': ['B7', 'E4']},
    'explicacao': {'*': ['H3', 'A2', 'F3'], 'dr-fernando': ['A4', 'A2', 'H3'], 'dra-carol': ['A6', 'H3', 'F3']},
    'virada': {'*': ['H5', 'I4', 'C5'], 'vlog': ['C11', 'C10'], 'criancas': ['C10', 'C12']},
    'humor': {'*': ['C4', 'C5', 'C1'], 'dr-fernando': ['C4', 'C5', 'C2'], 'vlog': ['C9', 'C10', 'I9'],
              'receita': ['C11', 'C7', 'I9'], 'criancas': ['C10', 'C8', 'I9', 'C12']},
    'lista': {'*': ['G6', 'B6', 'I3'], 'dra-carol': ['F2', 'F8', 'G6'], 'vlog': ['F8', 'C9']},
    'demonstracao': {'*': ['D2', 'G6'], 'ligdoctor-nutri': ['E5', 'E1'], 'excellence-health': ['E4', 'E1'],
                     'receita': ['D2', 'C7', 'C8']},
    'prova': {'*': ['D3', 'D4', 'E4']},
    'emocao': {'*': ['D5', 'I7'], 'criancas': ['C8', 'D5', 'C12'], 'vlog': ['D5', 'C7']},
    'cta': {'*': ['G1', 'E1'], 'ligdoctor-nutri': ['E1', 'E5'], 'excellence-health': ['D4', 'G1']},
    'encerramento': {'*': ['G1', 'I1']},
}

# ideias novas (viram proposta só com aprovação); estilo/perfil → função → ideia
IDEIAS_NOVAS = {
    'gancho': 'pedido absurdo ao "editor/IA" em voz off ("chat, deixa essa marmita mais saudável") com a imagem '
              'mudando literalmente a cada pedido',
    'identificacao': 'legenda-trocadilho em primeira pessoa sobre selfie do momento real ("acordei igual boleto: '
                     'pronta pra vencer") com figurinhas',
    'lista': 'caderno-colagem: papel quadriculado, figurinhas recortadas da própria pessoa e cada item digitado',
    'virada': 'escalada de três pedidos que exageram o efeito e o último volta ao início (regra de três + retorno)',
    'humor': 'tremor + zoom-soco no flagra das crianças com som de arranhão de disco e emoji reagindo',
    'emocao': 'moldura de afeto: rabiscos e corações desenhados à mão contornando o rosto em close, em loop curto',
    'demonstracao': 'receita em 3 batidas de emoji (ingredientes chovem, preparo acelerado, prato final com tcharam)',
    'dado': 'número que aparece "carimbado" sobre o objeto real (prato, balança) com recorte e sombra',
    'tensao': 'pergunta curta em caixa destacada sobre b-roll calmo, resposta curta logo abaixo (objeção → resposta)',
}


def batidas(texto):
    """Falas do roteiro: usa a seção "Teleprompter" se existir; ignora títulos, tabelas e marcações;
    junta linhas quebradas no meio da frase."""
    for titulo in ('teleprompter', r'roteiro (?:da fala|completo)|roteiro\b|fala|locu'):
        m = re.search(r'^#{2,3} [^\n]*(?:' + titulo + r')[^\n]*\n(.*?)(?=^#{1,3} |\Z)', texto, re.I | re.M | re.S)
        if m and m.group(1).strip():
            texto = m.group(1)
            break
    out = []
    for l in texto.split('\n'):
        s = l.strip()
        if not s or s.startswith(('#', '|', '```', '---', '<!--')):
            continue
        s = re.sub(r'^>\s?', '', s)
        s = re.sub(r'\*\*|__|`', '', s)
        s = re.sub(r'^\[[^\]]*\]\s*', '', s)  # [0-3 s] marcações
        s = re.sub(r'\*?\((pausa|respira|sorri|olha)[^)]*\)\*?', '', s, flags=re.I).replace('*', '').strip()
        if re.search(r'palavras/s|vers[aã]o de \d+ ?s|^(nota|obs)\b', s, re.I):
            continue  # observação de produção, não fala
        if len(re.findall(r'[A-Za-zÀ-ú]', s)) < 4:
            continue  # fragmento (referência [40,6], marcação solta)
        if out and not re.search(r'[.?!…:"”)]$', out[-1]) and s[0].islower():
            out[-1] += ' ' + s  # continuação de frase quebrada
        else:
            out.append(s)
    return out


def classificar(frase, i, n):
    """Função narrativa de uma frase pela posição e pelos sinais de linguagem."""
    f = frase.lower()
    if i == 0:
        return 'gancho'
    for fun, rx in SINAIS:
        if re.search(rx, f, re.I | re.M):
            if fun == 'cta' and i < n * 0.6:
                continue  # CTA só no fim; antes disso é provavelmente outra coisa
            if i == n - 1 and fun != 'cta':
                return 'encerramento'
            return fun
    if i == n - 1:
        return 'encerramento'
    if frase.rstrip().endswith('?'):
        return 'tensao'
    return 'explicacao'


def recursos_para(fun, perfil, estilo):
    m = RECURSOS.get(fun, {})
    vistos, out = set(), []
    for chave in (estilo, perfil, '*'):
        for c in m.get(chave or '', []):
            if c not in vistos:
                vistos.add(c)
                out.append(c)
    return out


def planejar(texto, perfil, estilo=None, dados=None, pasta_projetos=TEC.PROJETOS, validos=None):
    if perfil not in TEC.PERFIS:
        raise ValueError(f'perfil desconhecido: {perfil}')
    dados = dados or TEC.carregar()
    validos = validos if validos is not None else TEC.codigos_recursos()
    usos = TEC.uso_por_projeto(pasta_projetos, so_producao=True)
    ultimos = list(usos)[-3:]
    repetidos = {c for c in validos if len(ultimos) >= 3 and all(usos[p].get(c) for p in ultimos)}
    aprovadas = [t for t in dados['tecnicas'] if t['status'] == 'aprovada' and perfil in t['perfis']]
    fs = batidas(texto)
    plano, escolhidos = [], []
    contagem = {g: 0 for g in TEC.LIMITE_GRUPO}
    itens_lista = 0
    for i, fr in enumerate(fs):
        fun = classificar(fr, i, len(fs))
        m = re.search(r'\b(duas|três|quatro|cinco|\d) (coisas|passos|dicas|erros|regras|hábitos)', fr, re.I)
        if m:  # anúncio de lista: as próximas falas curtas são os itens
            itens_lista = {'duas': 2, 'três': 3, 'quatro': 4, 'cinco': 5}.get(m.group(1).lower()) or int(m.group(1))
        elif itens_lista and len(fr) <= 90 and fun not in ('cta', 'dado', 'encerramento'):
            fun, itens_lista = 'lista', itens_lista - 1
        rec = None
        for c in recursos_para(fun, perfil, estilo):
            if c not in validos or c in repetidos or c in escolhidos:
                continue
            g = c[0]
            if g in contagem and contagem[g] >= TEC.LIMITE_GRUPO[g]:
                continue
            rec = c
            if g in contagem:
                contagem[g] += 1
            escolhidos.append(c)
            break
        tec = next((t for t in aprovadas if fun in (t.get('funcoes') or []) and t['codigo'] not in escolhidos), None)
        if tec:
            escolhidos.append(tec['codigo'])
        objetivo, emocao, porque = FUNCOES[fun]
        plano.append({'n': i + 1, 'frase': fr, 'funcao': fun, 'objetivo': objetivo, 'emocao': emocao,
                      'porque': porque, 'recurso': rec, 'tecnica': tec['codigo'] if tec else None,
                      'ideia_nova': None if tec else IDEIAS_NOVAS.get(fun)})
    return {'perfil': perfil, 'estilo': estilo, 'batidas': plano, 'codigos': escolhidos,
            'evitados_por_repeticao': sorted(repetidos), 'alertas': TEC.repeticao(
                [c for c in escolhidos], pasta=pasta_projetos, validos=validos, dados=dados)}


def plano_md(p):
    L = [f"# Plano criativo (Modo B) · perfil {p['perfil']}" + (f" · estilo {p['estilo']}" if p['estilo'] else ''), '',
         '> Rascunho automático: cada batida do roteiro com função narrativa, emoção-alvo, recurso e o porquê.',
         '> Ideias novas são sugestões; só viram técnica com `tecnicas.py propor` + aprovação.', '',
         '| # | Fala | Função | Emoção-alvo | Recurso / técnica | Por que neste momento |', '|---|---|---|---|---|---|']
    for b in p['batidas']:
        rt = ' + '.join(x for x in (b['recurso'], b['tecnica']) if x) or '—'
        L.append(f"| {b['n']} | {b['frase'][:90]} | {b['funcao']} | {b['emocao']} | {rt} | {b['porque']} |")
    novas = [(b['funcao'], b['ideia_nova']) for b in p['batidas'] if b['ideia_nova']]
    if novas:
        L += ['', '## Ideias novas para avaliar (sem técnica aprovada cobrindo a função)', '']
        vistos = set()
        for f, ideia in novas:
            if f not in vistos:
                vistos.add(f)
                L.append(f'- **{f}:** {ideia}')
    L += ['', f"**Códigos escolhidos:** {' '.join(p['codigos']) or '—'}"]
    if p['evitados_por_repeticao']:
        L.append(f"**Evitados por repetição (últimos 3 projetos):** {' '.join(p['evitados_por_repeticao'])}")
    L.append('**Conferência de variedade:** ' + ('; '.join(p['alertas']) if p['alertas'] else 'OK'))
    return '\n'.join(L) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('roteiro')
    ap.add_argument('--perfil', required=True, choices=TEC.PERFIS)
    ap.add_argument('--estilo', choices=['vlog', 'receita', 'criancas', 'autoridade', 'premium', 'criativo'])
    ap.add_argument('--saida')
    a = ap.parse_args()
    md = plano_md(planejar(open(a.roteiro, encoding='utf-8').read(), a.perfil, a.estilo))
    if a.saida:
        open(a.saida, 'w', encoding='utf-8').write(md)
        print('OK:', a.saida)
    else:
        print(md)


if __name__ == '__main__':
    main()
