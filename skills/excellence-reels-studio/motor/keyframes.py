"""Keyframes → expressões do ffmpeg (sem aninhamento, aceita dezenas de pontos).

expr([[0, 1.0], [0.4, 1.25], [2, 1.0]], suave=True)  -> expressão em t
Com suave=True cada segmento usa smoothstep (entrada e saída macias, sem tranco).
"""


def _n(x):
    s = f'{float(x):.4f}'.rstrip('0').rstrip('.')
    s = '0' if s in ('', '-', '-0') else s
    return f'({s})' if s.startswith('-') else s


def expr(pontos, var='t', suave=True, desloc=0.0):
    """Interpolação por partes. `desloc` soma ao tempo (ex.: início do trecho no bruto)."""
    pts = sorted((float(t), float(v)) for t, v in pontos)
    if not pts:
        raise ValueError('keyframes vazios')
    if len(pts) == 1:
        return _n(pts[0][1])
    T = f'({var}+{_n(desloc)})' if desloc else var
    partes = [f'lt({T},{_n(pts[0][0])})*{_n(pts[0][1])}']
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t1 <= t0:
            continue
        u = f'(({T}-{_n(t0)})/{_n(t1 - t0)})'
        f = f'({u}*{u}*(3-2*{u}))' if suave else u
        partes.append(f'gte({T},{_n(t0)})*lt({T},{_n(t1)})*({_n(v0)}+({_n(v1 - v0)})*{f})')
    partes.append(f'gte({T},{_n(pts[-1][0])})*{_n(pts[-1][1])}')
    return '(' + '+'.join(partes) + ')'


def janelas(itens, termo):
    """Soma de termos por janela de tempo: termo(a, b, item) -> string; 0 se vazio."""
    ts = [termo(float(i['inicio']), float(i['fim']), i) for i in itens]
    return '(' + '+'.join(ts) + ')' if ts else '0'


def valor(expr_str, t):
    """Avalia a expressão em Python (para testes) com as funções do ffmpeg usadas aqui."""
    import math
    amb = {'lt': lambda a, b: float(a < b), 'gte': lambda a, b: float(a >= b), 'between': lambda x, a, b: float(a <= x <= b),
           'sin': math.sin, 'PI': math.pi, 'min': min, 'max': max, 'clip': lambda x, a, b: max(a, min(b, x)), 't': t}
    return eval(expr_str.replace('^', '**'), {'__builtins__': {}}, amb)
