#!/usr/bin/env python3
"""Biblioteca permanente de técnicas aprendidas com referências (e controle de repetição).

Duas camadas:
  - Recursos A1…J6: `biblioteca-recursos/recursos.md` (a paleta de recursos de edição).
  - Técnicas T-001…: `biblioteca-recursos/tecnicas.json` (mecanismos extraídos de referências e
    aprovados pela Dra. Carol). `tecnicas.md` é gerado a partir do JSON; não editar à mão.

Comandos:
  python3 motor/tecnicas.py listar [--perfil dr-fernando] [--status aprovada]
  python3 motor/tecnicas.py propor --nome "..." --mecanismo "..." --como "..." --quando "..." \
          --perfis dr-fernando,dra-carol --origem "ref-003 (link)" [--grupo J]
  python3 motor/tecnicas.py aprovar T-004 [--data 2026-12-03]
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
# limite por vídeo dos grupos F-J (biblioteca-recursos/recursos.md, "Regra de uso")
LIMITE_GRUPO = {'F': 2, 'G': 3, 'H': 1, 'J': 1}
COD = re.compile(r'\b([A-J]\d{1,2}|T-\d{3})\b')


def carregar(caminho=JSON):
    if not os.path.exists(caminho):
        return {'versao': 1, 'tecnicas': []}
    return json.load(open(caminho, encoding='utf-8'))


def salvar(dados, caminho=JSON, md=MD):
    json.dump(dados, open(caminho, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    open(md, 'w', encoding='utf-8').write(gerar_md(dados))


def codigos_recursos(caminho=RECURSOS):
    txt = open(caminho, encoding='utf-8').read()
    return set(re.findall(r'^\|\s*([A-J]\d{1,2})\s*\|', txt, re.M))


def proximo_codigo(dados):
    nums = [int(t['codigo'][2:]) for t in dados['tecnicas']]
    return f'T-{(max(nums) + 1 if nums else 1):03d}'


def propor(dados, nome, mecanismo, como, quando, perfis, origem, grupo=None, hoje=None):
    perfis = [p.strip() for p in perfis.split(',') if p.strip()]
    ruins = [p for p in perfis if p not in PERFIS]
    if ruins:
        raise ValueError(f'perfil desconhecido: {ruins}; use {PERFIS}')
    if any(t['nome'].lower() == nome.lower() for t in dados['tecnicas']):
        raise ValueError(f'já existe técnica com o nome "{nome}"')
    t = {'codigo': proximo_codigo(dados), 'nome': nome, 'mecanismo': mecanismo, 'como_aplicar': como,
         'quando_usar': quando, 'perfis': perfis, 'origem': origem, 'grupo': grupo,
         'status': 'proposta', 'proposta_em': hoje or datetime.date.today().isoformat(), 'aprovada_em': None}
    dados['tecnicas'].append(t)
    return t


def aprovar(dados, codigo, data=None):
    for t in dados['tecnicas']:
        if t['codigo'] == codigo:
            t['status'] = 'aprovada'
            t['aprovada_em'] = data or datetime.date.today().isoformat()
            return t
    raise ValueError(f'técnica {codigo} não encontrada')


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
        L += ['| Código | Técnica | Mecanismo (por que funciona) | Como aplicar | Quando usar | Perfis | Origem |',
              '|---|---|---|---|---|---|---|']
        for t in ts:
            L.append(f"| {t['codigo']} | {t['nome']} | {t['mecanismo']} | {t['como_aplicar']} | "
                     f"{t['quando_usar']} | {', '.join(t['perfis'])} | {t['origem']} |")
        L.append('')
    return '\n'.join(L)


def _num_projeto(nome):
    m = re.match(r'^(?:ref-)?(\d+)', nome)
    return int(m.group(1)) if m else -1


def uso_por_projeto(pasta=PROJETOS):
    """{projeto: {codigo: n}} lendo os .md de cada projeto (storyboards, pacotes)."""
    res = {}
    if not os.path.isdir(pasta):
        return res
    for p in sorted(os.listdir(pasta), key=_num_projeto):
        d = os.path.join(pasta, p)
        if not os.path.isdir(d):
            continue
        cont = {}
        for raiz, _, arqs in os.walk(d):
            if 'analise' in raiz.split(os.sep):
                continue
            for a in arqs:
                if a.endswith('.md'):
                    for c in COD.findall(open(os.path.join(raiz, a), encoding='utf-8').read()):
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
    usos = uso_por_projeto(pasta)
    ultimos = list(usos)[-janela:]
    if len(ultimos) >= janela:
        for c in codigos:
            if all(usos[p].get(c) for p in ultimos):
                alertas.append(f'{c}: usado nos últimos {janela} projetos; variar')
    return alertas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('listar'); s.add_argument('--perfil'); s.add_argument('--status')
    s = sub.add_parser('propor')
    for k in ('nome', 'mecanismo', 'como', 'quando', 'perfis', 'origem'):
        s.add_argument('--' + k, required=True)
    s.add_argument('--grupo')
    s = sub.add_parser('aprovar'); s.add_argument('codigo'); s.add_argument('--data')
    sub.add_parser('uso')
    s = sub.add_parser('repeticao'); s.add_argument('codigos', nargs='+'); s.add_argument('--janela', type=int, default=3)
    a = ap.parse_args()
    dados = carregar()
    try:
        if a.cmd == 'listar':
            for t in dados['tecnicas']:
                if (a.perfil and a.perfil not in t['perfis']) or (a.status and t['status'] != a.status):
                    continue
                print(f"{t['codigo']} [{t['status']}] {t['nome']} · {', '.join(t['perfis'])}")
        elif a.cmd == 'propor':
            t = propor(dados, a.nome, a.mecanismo, a.como, a.quando, a.perfis, a.origem, a.grupo)
            salvar(dados); print(f"proposta registrada: {t['codigo']} {t['nome']}")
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
