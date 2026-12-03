#!/usr/bin/env python3
"""Biblioteca permanente de técnicas aprendidas com referências (e controle de repetição).

Duas camadas:
  - Recursos A1…J6: `biblioteca-recursos/recursos.md` (a paleta de recursos de edição).
  - Técnicas T-001…: `biblioteca-recursos/tecnicas.json` (mecanismos extraídos de referências e
    aprovados pela Dra. Carol). `tecnicas.md` é gerado a partir do JSON; não editar à mão.

Ficha de cada técnica (v2): nome, categoria (5 categorias + vlog-humor), referência de origem,
objetivo narrativo, funções narrativas, momento ideal, mecanismo de retenção, emoção, como aplicar,
perfis compatíveis, complexidade, ferramentas, custo estimado, exemplos, quando NÃO usar,
histórico de utilização e desempenho real pós-publicação.

Comandos:
  python3 motor/tecnicas.py listar [--perfil dr-fernando] [--status aprovada] [--categoria vlog-humor]
  python3 motor/tecnicas.py propor --nome "..." --mecanismo "..." --como "..." --quando "..." \
          --perfis dr-fernando,dra-carol --origem "ref-003 (link)" [--grupo J] \
          [--categoria ...] [--objetivo ...] [--funcoes gancho,humor] [--emocao ...] [--complexidade baixa] \
          [--ferramentas "graficos.py emoji|montar.py"] [--custo "R$ 0 (local)"] [--exemplos "a|b"] [--nao-usar ...]
  python3 motor/tecnicas.py aprovar T-004 [--data 2026-12-03]
  python3 motor/tecnicas.py usar T-004 --projeto 002-x --momento "0-1,5 s, gancho"
  python3 motor/tecnicas.py desempenho T-004 --projeto 002-x --metricas "alcance=12000,retencao_3s=0.71,salvamentos=340"
  python3 motor/tecnicas.py ficha T-004
  python3 motor/tecnicas.py uso                 # quantas vezes cada código aparece nos projetos
  python3 motor/tecnicas.py repeticao A2 G1 J4 T-002 [--janela 3]
"""
import argparse
import datetime
import json
import os
import re
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIB = os.path.join(SKILL, 'biblioteca-recursos')
JSON = os.path.join(BIB, 'tecnicas.json')
MD = os.path.join(BIB, 'tecnicas.md')
RECURSOS = os.path.join(BIB, 'recursos.md')
PROJETOS = os.path.join(SKILL, 'projetos')
PERFIS = ('dr-fernando', 'dra-carol', 'excellence-health', 'ligdoctor-nutri')
CATEGORIAS = {
    'autoridade-medica': 'Autoridade médica (Dr. Fernando)',
    'nutricao-identificacao': 'Nutrição e identificação (Dra. Carol)',
    'publicidade-premium': 'Publicidade premium (Excellence Health)',
    'publicidade-criativa': 'Publicidade criativa (LigDoctor Nutri)',
    'edicao-avancada': 'Técnicas avançadas de edição',
    'vlog-humor': 'Vlog, receitas e humor (Dra. Carol pessoal)',
}
COMPLEXIDADE = ('baixa', 'media', 'alta')
CAMPOS_V2 = {'categoria': None, 'objetivo_narrativo': '', 'funcoes': [], 'emocao': '', 'complexidade': 'media',
             'ferramentas': [], 'custo_estimado': '', 'exemplos': [], 'quando_nao_usar': '', 'historico': [],
             'desempenho': []}
# limite por vídeo dos grupos F-J (biblioteca-recursos/recursos.md, "Regra de uso")
LIMITE_GRUPO = {'F': 2, 'G': 3, 'H': 1, 'J': 1}
COD = re.compile(r'\b([A-J]\d{1,2}|T-\d{3})\b')


def carregar(caminho=JSON):
    if not os.path.exists(caminho):
        return {'versao': 2, 'tecnicas': []}
    d = json.load(open(caminho, encoding='utf-8'))
    for t in d['tecnicas']:  # migração v1 -> v2 (campos novos vazios)
        for k, v in CAMPOS_V2.items():
            t.setdefault(k, list(v) if isinstance(v, list) else v)
    d['versao'] = 2
    return d


def salvar(dados, caminho=JSON, md=MD):
    json.dump(dados, open(caminho, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    open(md, 'w', encoding='utf-8').write(gerar_md(dados))


def codigos_recursos(caminho=RECURSOS):
    txt = open(caminho, encoding='utf-8').read()
    return set(re.findall(r'^\|\s*([A-J]\d{1,2})\s*\|', txt, re.M))


def proximo_codigo(dados):
    nums = [int(t['codigo'][2:]) for t in dados['tecnicas']]
    return f'T-{(max(nums) + 1 if nums else 1):03d}'


def _lista(v, sep=','):
    if isinstance(v, (list, tuple)):
        return [x.strip() for x in v if str(x).strip()]
    return [x.strip() for x in (v or '').split(sep) if x.strip()]


def propor(dados, nome, mecanismo, como, quando, perfis, origem, grupo=None, hoje=None, **ficha):
    """Registra uma técnica como PROPOSTA. `mecanismo` = mecanismo de retenção; `quando` = momento ideal.
    Campos extras da ficha: categoria, objetivo_narrativo, funcoes, emocao, complexidade, ferramentas,
    custo_estimado, exemplos, quando_nao_usar."""
    perfis = _lista(perfis)
    ruins = [p for p in perfis if p not in PERFIS]
    if ruins:
        raise ValueError(f'perfil desconhecido: {ruins}; use {PERFIS}')
    if any(t['nome'].lower() == nome.lower() for t in dados['tecnicas']):
        raise ValueError(f'já existe técnica com o nome "{nome}"')
    cat = ficha.get('categoria')
    if cat is not None and cat not in CATEGORIAS:
        raise ValueError(f'categoria desconhecida: {cat}; use {list(CATEGORIAS)}')
    cx = ficha.get('complexidade') or 'media'
    if cx not in COMPLEXIDADE:
        raise ValueError(f'complexidade deve ser {COMPLEXIDADE}')
    t = {'codigo': proximo_codigo(dados), 'nome': nome, 'categoria': cat, 'origem': origem,
         'objetivo_narrativo': ficha.get('objetivo_narrativo', ''), 'funcoes': _lista(ficha.get('funcoes')),
         'momento_ideal': quando, 'mecanismo_retencao': mecanismo, 'emocao': ficha.get('emocao', ''),
         'como_aplicar': como, 'perfis': perfis, 'complexidade': cx,
         'ferramentas': _lista(ficha.get('ferramentas'), '|'), 'custo_estimado': ficha.get('custo_estimado', ''),
         'exemplos': _lista(ficha.get('exemplos'), '|'), 'quando_nao_usar': ficha.get('quando_nao_usar', ''),
         'grupo': grupo, 'status': 'proposta', 'proposta_em': hoje or datetime.date.today().isoformat(),
         'aprovada_em': None, 'historico': [], 'desempenho': []}
    dados['tecnicas'].append(t)
    return t


def _achar(dados, codigo):
    for t in dados['tecnicas']:
        if t['codigo'] == codigo:
            return t
    raise ValueError(f'técnica {codigo} não encontrada')


def registrar_uso(dados, codigo, projeto, momento='', data=None):
    t = _achar(dados, codigo)
    if t['status'] != 'aprovada':
        raise ValueError(f'{codigo} ainda não foi aprovada; não pode entrar em projeto')
    t['historico'].append({'projeto': projeto, 'momento': momento, 'data': data or datetime.date.today().isoformat()})
    return t


def registrar_desempenho(dados, codigo, projeto, metricas, nota='', data=None):
    """Métricas reais do Reel publicado (Instagram/Metricool), nunca estimativas."""
    t = _achar(dados, codigo)
    if not any(h['projeto'] == projeto for h in t['historico']):
        raise ValueError(f'{codigo} não tem uso registrado em {projeto}; rode "usar" antes')
    if isinstance(metricas, str):
        metricas = dict(kv.split('=', 1) for kv in _lista(metricas))
    met = {}
    for k, v in metricas.items():
        try:
            met[k] = float(v)
        except (TypeError, ValueError):
            raise ValueError(f'métrica {k} precisa ser número (recebi {v!r})')
    t['desempenho'].append({'projeto': projeto, 'data': data or datetime.date.today().isoformat(),
                            'metricas': met, 'nota': nota})
    return t


def resumo_desempenho(t):
    """Média de cada métrica nos projetos publicados (texto curto para a ficha)."""
    if not t.get('desempenho'):
        return 'sem dados publicados ainda'
    soma = {}
    for d in t['desempenho']:
        for k, v in d['metricas'].items():
            soma.setdefault(k, []).append(v)
    return f"{len(t['desempenho'])} publicação(ões): " + ', '.join(
        f'{k} média {sum(v) / len(v):.3g}' for k, v in sorted(soma.items()))


def aprovar(dados, codigo, data=None):
    t = _achar(dados, codigo)
    t['status'] = 'aprovada'
    t['aprovada_em'] = data or datetime.date.today().isoformat()
    return t


def gerar_md(dados):
    L = ['# Técnicas aprendidas com referências', '',
         '> Gerado por `motor/tecnicas.py` a partir de `tecnicas.json`. Não editar à mão.',
         '> Só técnicas **aprovadas** podem entrar em roteiros; propostas aguardam a Dra. Carol.', '']
    for st in ('aprovada', 'proposta'):
        ts = [t for t in dados['tecnicas'] if t['status'] == st]
        L += [f'## {"Aprovadas" if st == "aprovada" else "Propostas (aguardando aprovação)"}', '']
        if not ts:
            L += ['Nenhuma ainda.', '']
            continue
        L += ['| Código | Técnica | Categoria | Funções | Perfis | Complexidade | Custo | Usos | Desempenho |',
              '|---|---|---|---|---|---|---|---|---|']
        for t in ts:
            L.append(f"| {t['codigo']} | {t['nome']} | {CATEGORIAS.get(t.get('categoria'), '—')} | "
                     f"{', '.join(t.get('funcoes') or []) or '—'} | {', '.join(t['perfis'])} | "
                     f"{t.get('complexidade', '—')} | {t.get('custo_estimado') or '—'} | {len(t.get('historico', []))} | "
                     f"{resumo_desempenho(t)} |")
        L.append('')
        for t in ts:
            L += [f"### {t['codigo']} · {t['nome']}", ''] + ficha_md(t) + ['']
    return '\n'.join(L)


def ficha_md(t):
    g = lambda k: t.get(k) or '—'
    j = lambda k: ' · '.join(t.get(k) or []) or '—'
    hist = '; '.join(f"{h['projeto']} ({h['momento'] or 's/ momento'}, {h['data']})" for h in t.get('historico', []))
    return [f"- **Referência de origem:** {g('origem')}",
            f"- **Categoria:** {CATEGORIAS.get(t.get('categoria'), '—')}",
            f"- **Objetivo narrativo:** {g('objetivo_narrativo')}",
            f"- **Funções narrativas:** {j('funcoes')} · **emoção:** {g('emocao')}",
            f"- **Momento ideal:** {g('momento_ideal') if 'momento_ideal' in t else g('quando_usar')}",
            f"- **Mecanismo de retenção:** {g('mecanismo_retencao') if 'mecanismo_retencao' in t else g('mecanismo')}",
            f"- **Como aplicar:** {g('como_aplicar')}",
            f"- **Perfis compatíveis:** {', '.join(t['perfis'])}",
            f"- **Complexidade:** {g('complexidade')} · **Custo estimado:** {g('custo_estimado')}",
            f"- **Ferramentas:** {j('ferramentas')}",
            f"- **Exemplos:** {j('exemplos')}",
            f"- **Quando NÃO usar:** {g('quando_nao_usar')}",
            f"- **Histórico de utilização:** {hist or 'nenhum ainda'}",
            f"- **Desempenho real pós-publicação:** {resumo_desempenho(t)}",
            f"- **Status:** {t['status']} (proposta em {t.get('proposta_em')}"
            + (f", aprovada em {t['aprovada_em']})" if t.get('aprovada_em') else ')')]


def _num_projeto(nome):
    m = re.match(r'^(?:ref-)?(\d+)', nome)
    return int(m.group(1)) if m else -1


def produzido(d):
    """Projeto que virou Reel (tem montagem) ou não é só análise de referência."""
    nome = os.path.basename(d)
    return not nome.startswith('ref-') or any(os.path.exists(os.path.join(d, x)) for x in ('projeto.json', 'saida'))


def uso_por_projeto(pasta=PROJETOS, so_producao=False):
    """{projeto: {codigo: n}} lendo os .md de cada projeto (storyboards, pacotes).
    so_producao=True ignora pastas de referência ainda não produzidas (análise não é uso)."""
    res = {}
    if not os.path.isdir(pasta):
        return res
    for p in sorted(os.listdir(pasta), key=_num_projeto):
        d = os.path.join(pasta, p)
        if not os.path.isdir(d) or (so_producao and not produzido(d)):
            continue
        cont = {}
        for raiz, _, arqs in os.walk(d):
            if 'analise' in raiz.split(os.sep):
                continue
            for a in arqs:
                if a.endswith('.md'):
                    for linha in open(os.path.join(raiz, a), encoding='utf-8'):
                        if '«' in linha:  # campo do modelo ainda não preenchido não é uso
                            continue
                        for c in COD.findall(linha):
                            cont[c] = cont.get(c, 0) + 1
        res[p] = cont
    return res


def repeticao(codigos, janela=3, pasta=PROJETOS, validos=None, dados=None):
    """Alertas para um storyboard novo: código inexistente, técnica não aprovada, excesso por grupo,
    e código usado em todos os últimos `janela` projetos (fórmula repetida)."""
    alertas = []
    validos = validos if validos is not None else codigos_recursos()
    dados = dados or carregar()
    tec = {t['codigo']: t for t in dados['tecnicas']}
    for c in codigos:
        if c.startswith('T-'):
            if c not in tec:
                alertas.append(f'{c}: técnica não existe na biblioteca')
            elif tec[c]['status'] != 'aprovada':
                alertas.append(f'{c}: técnica ainda não aprovada')
        elif c not in validos:
            alertas.append(f'{c}: recurso não existe em recursos.md')
    for g, lim in LIMITE_GRUPO.items():
        n = len({c for c in codigos if c.startswith(g)})
        if n > lim:
            alertas.append(f'grupo {g}: {n} recursos (limite {lim} por vídeo)')
    usos = uso_por_projeto(pasta, so_producao=True)
    ultimos = list(usos)[-janela:]
    if len(ultimos) >= janela:
        for c in codigos:
            if all(usos[p].get(c) for p in ultimos):
                alertas.append(f'{c}: usado nos últimos {janela} projetos; variar')
    return alertas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('listar'); s.add_argument('--perfil'); s.add_argument('--status'); s.add_argument('--categoria')
    s = sub.add_parser('propor')
    for k in ('nome', 'mecanismo', 'como', 'quando', 'perfis', 'origem'):
        s.add_argument('--' + k, required=True)
    for k in ('grupo', 'categoria', 'objetivo', 'funcoes', 'emocao', 'complexidade', 'ferramentas', 'custo',
              'exemplos', 'nao-usar'):
        s.add_argument('--' + k)
    s = sub.add_parser('aprovar'); s.add_argument('codigo'); s.add_argument('--data')
    s = sub.add_parser('usar'); s.add_argument('codigo'); s.add_argument('--projeto', required=True)
    s.add_argument('--momento', default='')
    s = sub.add_parser('desempenho'); s.add_argument('codigo'); s.add_argument('--projeto', required=True)
    s.add_argument('--metricas', required=True); s.add_argument('--nota', default='')
    s = sub.add_parser('ficha'); s.add_argument('codigo')
    sub.add_parser('uso')
    s = sub.add_parser('repeticao'); s.add_argument('codigos', nargs='+'); s.add_argument('--janela', type=int, default=3)
    a = ap.parse_args()
    dados = carregar()
    try:
        if a.cmd == 'listar':
            for t in dados['tecnicas']:
                if ((a.perfil and a.perfil not in t['perfis']) or (a.status and t['status'] != a.status)
                        or (a.categoria and t.get('categoria') != a.categoria)):
                    continue
                print(f"{t['codigo']} [{t['status']}] {t['nome']} · {t.get('categoria') or '—'} · {', '.join(t['perfis'])}")
        elif a.cmd == 'propor':
            t = propor(dados, a.nome, a.mecanismo, a.como, a.quando, a.perfis, a.origem, a.grupo,
                       categoria=a.categoria, objetivo_narrativo=a.objetivo or '', funcoes=a.funcoes,
                       emocao=a.emocao or '', complexidade=a.complexidade, ferramentas=a.ferramentas,
                       custo_estimado=a.custo or '', exemplos=a.exemplos, quando_nao_usar=a.nao_usar or '')
            salvar(dados); print(f"proposta registrada: {t['codigo']} {t['nome']}")
        elif a.cmd == 'usar':
            t = registrar_uso(dados, a.codigo, a.projeto, a.momento); salvar(dados)
            print(f"uso registrado: {t['codigo']} em {a.projeto}")
        elif a.cmd == 'desempenho':
            t = registrar_desempenho(dados, a.codigo, a.projeto, a.metricas, a.nota); salvar(dados)
            print(f"{t['codigo']}: {resumo_desempenho(t)}")
        elif a.cmd == 'ficha':
            print('\n'.join([f"{a.codigo} · {_achar(dados, a.codigo)['nome']}"] + ficha_md(_achar(dados, a.codigo))))
        elif a.cmd == 'aprovar':
            t = aprovar(dados, a.codigo, a.data); salvar(dados); print(f"aprovada: {t['codigo']} {t['nome']}")
        elif a.cmd == 'uso':
            for p, c in uso_por_projeto().items():
                print(p, ' '.join(f'{k}×{v}' for k, v in sorted(c.items())) or '(nenhum código)')
        elif a.cmd == 'repeticao':
            al = repeticao(a.codigos, a.janela)
            print('\n'.join(al) if al else 'OK: sem repetição excessiva nem código inválido')
            sys.exit(1 if al else 0)
    except ValueError as e:
        print(f'ERRO: {e}', file=sys.stderr); sys.exit(2)


if __name__ == '__main__':
    main()
