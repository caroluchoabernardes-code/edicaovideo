#!/usr/bin/env python3
"""Biblioteca de LUTs própria (.cube 17³), gerada por fórmula: sem direitos de terceiros.

    python3 motor/luts.py [pasta]      # padrão: biblioteca-recursos/luts/

Uso no projeto do montar.py: "cor": {"lut": "../../biblioteca-recursos/luts/clinico-limpo.cube"}
Cada LUT tem perfil indicado em LUTS (ver biblioteca-recursos/luts/LEIA-ME.md).
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(os.path.dirname(AQUI), 'biblioteca-recursos', 'luts')
N = 17


def cl(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def luma(r, g, b):
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def curva_s(x, k):
    """Contraste em S centrado em 0,5 (k>0 mais contraste)."""
    return cl(x + k * (x - 0.5) * (1 - abs(2 * x - 1)))


def sat(r, g, b, s):
    y = luma(r, g, b)
    return y + (r - y) * s, y + (g - y) * s, y + (b - y) * s


def clinico_limpo(r, g, b):
    # Dr. Fernando / Excellence: neutro levemente frio, pele preservada, pretos limpos
    r, g, b = (curva_s(c, 0.18) for c in (r, g, b))
    r, g, b = sat(r, g, b, 1.04)
    return r * 0.99, g, b * 1.02 + 0.005


def premium_quente(r, g, b):
    # Excellence Health: dourado suave nos realces, sombras azul-marinho, contraste elegante
    y = luma(r, g, b)
    r, g, b = (curva_s(c, 0.22) for c in (r, g, b))
    r += 0.035 * y
    g += 0.012 * y
    b += 0.03 * (1 - y) - 0.02 * y
    return sat(r, g, b, 0.96)


def vlog_luminoso(r, g, b):
    # Dra. Carol dia a dia: claro, arejado, pele quente, verde/rosa vivos sem estourar
    r, g, b = (cl(c * 0.94 + 0.06) for c in (r, g, b))  # pretos levantados (mate)
    r, g, b = (curva_s(c, 0.08) for c in (r, g, b))
    r, g, b = r * 1.025, g * 1.005, b * 0.985
    return sat(r, g, b, 1.10)


def receita_apetitosa(r, g, b):
    # Receitas: calor e saturação em vermelhos/laranjas/verdes, contraste para textura
    r, g, b = (curva_s(c, 0.20) for c in (r, g, b))
    r, g, b = sat(r, g, b, 1.18)
    return r * 1.03, g * 1.01, b * 0.96


def ligdoctor_fresco(r, g, b):
    # LigDoctor Nutri: limpo, ciano leve nas sombras, alto astral
    y = luma(r, g, b)
    r, g, b = (curva_s(c, 0.12) for c in (r, g, b))
    g += 0.015 * (1 - y)
    b += 0.03 * (1 - y)
    return sat(r, g, b, 1.08)


def nostalgia_filme(r, g, b):
    # Humor/flashback: desbotado, quente, pretos mate (efeito "foto antiga")
    r, g, b = (cl(c * 0.86 + 0.08) for c in (r, g, b))
    r, g, b = sat(r, g, b, 0.72)
    return r * 1.05, g * 1.0, b * 0.88


def pb_contraste(r, g, b):
    # Momento dramático/meme: preto e branco com contraste
    y = curva_s(luma(r, g, b), 0.35)
    return y, y, y


LUTS = {
    'clinico-limpo': (clinico_limpo, 'dr-fernando, excellence-health', 'autoridade, consultório, explicação'),
    'premium-quente': (premium_quente, 'excellence-health', 'publicidade premium, lifestyle'),
    'vlog-luminoso': (vlog_luminoso, 'dra-carol', 'vlog do dia a dia, rotina, família'),
    'receita-apetitosa': (receita_apetitosa, 'dra-carol, ligdoctor-nutri', 'receitas, comida, mesa'),
    'ligdoctor-fresco': (ligdoctor_fresco, 'ligdoctor-nutri', 'publicidade criativa, app, rotina'),
    'nostalgia-filme': (nostalgia_filme, 'todos (humor)', 'flashback, "eu antigamente", meme'),
    'pb-contraste': (pb_contraste, 'todos (pontual)', 'pausa dramática, virada, meme'),
}


def gerar(pasta=PASTA):
    os.makedirs(pasta, exist_ok=True)
    for nome, (f, _, _) in LUTS.items():
        linhas = [f'TITLE "{nome}"', f'LUT_3D_SIZE {N}', 'DOMAIN_MIN 0 0 0', 'DOMAIN_MAX 1 1 1']
        for bi in range(N):  # ordem .cube: R varia mais rápido
            for gi in range(N):
                for ri in range(N):
                    r, g, b = f(ri / (N - 1), gi / (N - 1), bi / (N - 1))
                    linhas.append(f'{cl(r):.5f} {cl(g):.5f} {cl(b):.5f}')
        open(os.path.join(pasta, nome + '.cube'), 'w').write('\n'.join(linhas) + '\n')
    leia = ['# Biblioteca de LUTs (própria)', '',
            'Geradas por `motor/luts.py` (fórmulas próprias, uso comercial livre). Aplicar com',
            '`"cor": {"lut": "<caminho>.cube"}` no projeto do `montar.py`. Intensidade: combine com',
            '`contraste`/`saturacao` do próprio bloco `cor`. Sempre conferir pele no QC.', '',
            '| LUT | Perfis | Quando usar |', '|---|---|---|']
    leia += [f'| `{n}.cube` | {p} | {q} |' for n, (_, p, q) in LUTS.items()]
    open(os.path.join(pasta, 'LEIA-ME.md'), 'w').write('\n'.join(leia) + '\n')
    return sorted(LUTS)


if __name__ == '__main__':
    print('OK:', ', '.join(gerar(sys.argv[1] if len(sys.argv) > 1 else PASTA)))
