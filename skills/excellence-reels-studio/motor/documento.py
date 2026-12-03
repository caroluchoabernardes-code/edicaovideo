#!/usr/bin/env python3
"""Gera PDFs dos pacotes com acabamento editorial (DM Sans + Cormorant, azul-marinho e dourado).

    python3 motor/documento.py pdf guia-gravacao.md guia.pdf [--rodape "Reel 001 · guia"]
    python3 motor/documento.py teleprompter pacote.md teleprompter.pdf

`pdf`: Markdown (títulos, tabelas, listas, citações, checklists, negrito/itálico) → PDF A4.
`teleprompter`: usa a seção cujo título contém "Teleprompter" (senão o arquivo inteiro) e gera
páginas com letra grande, uma frase por linha; indicações em itálico ficam em dourado.
Requer o Chromium do Playwright (na nuvem já existe; no Mac: `npm i playwright` e
`npx playwright install chromium`).
"""
import argparse
import base64
import html
import json
import os
import re
import subprocess
import sys
import tempfile

FONTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes')
ITEM = re.compile(r'^(- |\d+\. )')


def inl(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)\*(?!\w)', r'<i>\1</i>', t)
    return t


def md_para_html(texto):
    L = texto.split('\n')
    o, i = [], 0
    while i < len(L):
        l = L[i]
        if l.startswith('|'):
            rows = []
            while i < len(L) and L[i].startswith('|'):
                rows.append([c.strip() for c in L[i].strip().strip('|').split('|')])
                i += 1
            corpo = [r for r in rows[1:] if not all(re.fullmatch(r':?-{2,}:?', c) for c in r)]
            o.append('<table><tr>' + ''.join(f'<th>{inl(c)}</th>' for c in rows[0]) + '</tr>' +
                     ''.join('<tr>' + ''.join(f'<td>{inl(c)}</td>' for c in r) + '</tr>' for r in corpo) + '</table>')
            continue
        if l.startswith('>'):
            b = []
            while i < len(L) and L[i].startswith('>'):
                b.append(L[i][1:].strip())
                i += 1
            ps, cur = [], []
            for x in b + ['']:
                if x:
                    cur.append(inl(x))
                elif cur:
                    ps.append('<br>'.join(cur))
                    cur = []
            cls = ' class=tp' if len(ps) > 5 else ''
            o.append(f'<blockquote{cls}>' + ''.join(f'<p>{p}</p>' for p in ps) + '</blockquote>')
            continue
        if ITEM.match(l):
            tag = 'ol' if l[0].isdigit() else 'ul'
            itens = []
            while i < len(L) and (ITEM.match(L[i]) or (L[i].startswith('  ') and itens)):
                if ITEM.match(L[i]):
                    itens.append(ITEM.sub('', L[i]))
                else:
                    itens[-1] += ' ' + L[i].strip()
                i += 1
            li = ''.join(('<li class=ck>☐ ' + inl(x[4:]) if x.startswith('[ ] ') else
                          '<li class=ck>☑ ' + inl(x[4:]) if x.lower().startswith('[x] ') else
                          '<li>' + inl(x)) + '</li>' for x in itens)
            o.append(f'<{tag}>{li}</{tag}>')
            continue
        m = re.match(r'^(#{1,4}) (.*)', l)
        if m:
            n = len(m.group(1))
            o.append(f'<h{n}>{inl(m.group(2))}</h{n}>')
        elif l.strip() == '---':
            o.append('<hr>')
        elif l.strip():
            p = [l]
            while i + 1 < len(L) and L[i + 1].strip() and not re.match(r'^(#|\||>|- |\d+\. |---)', L[i + 1]):
                i += 1
                p.append(L[i])
            o.append('<p>' + inl(' '.join(x.strip() for x in p)) + '</p>')
        i += 1
    return ''.join(o)


def _fonte(n):
    return base64.b64encode(open(os.path.join(FONTES, n), 'rb').read()).decode()


def css_base():
    return (f"@font-face{{font-family:DM;src:url(data:font/ttf;base64,{_fonte('DMSans-SemiBold.ttf')})}}"
            f"@font-face{{font-family:DM;font-weight:700;src:url(data:font/ttf;base64,{_fonte('DMSans-Bold.ttf')})}}"
            f"@font-face{{font-family:CG;src:url(data:font/ttf;base64,{_fonte('CormorantGaramond-SemiBold.ttf')})}}"
            "body{font-family:DM;color:#1C2A4A;font-size:10.5pt;line-height:1.45}"
            "h1{font-family:CG;font-size:23pt;margin:0 0 6pt;border-bottom:2px solid #C4A060;padding-bottom:6pt}"
            "h2{font-family:CG;font-size:16pt;margin:16pt 0 6pt;page-break-after:avoid}"
            "h3{font-size:11.5pt;color:#9a7a3e;margin:10pt 0 4pt;page-break-after:avoid}"
            "hr{border:0;border-top:1px solid #e3dccd;margin:12pt 0}"
            "table{border-collapse:collapse;width:100%;margin:6pt 0;font-size:9.5pt;page-break-inside:avoid}"
            "th{background:#1C2A4A;color:#fff;text-align:left;padding:5pt}"
            "td{border-bottom:1px solid #e3dccd;padding:5pt;vertical-align:top}"
            "blockquote{background:#F7F2E8;border-left:4px solid #C4A060;margin:8pt 0;padding:6pt 12pt}"
            "blockquote p{margin:5pt 0}blockquote.tp p{font-size:14pt;line-height:1.5;margin:9pt 0}"
            "code{background:#f1ede4;padding:0 3pt;border-radius:3px;font-size:9pt}"
            "li.ck{list-style:none;margin-left:-14pt}b{font-weight:700}")


CSS_TELEPROMPTER = ("body{font-size:26pt;line-height:1.55;color:#111}p{margin:0 0 22pt}"
                    "i{color:#9a7a3e;font-size:17pt;font-style:normal}h1{font-size:20pt}b{color:#1C2A4A}")


def secao_teleprompter(texto):
    m = re.search(r'^(#{2,3}) [^\n]*teleprompter[^\n]*\n(.*?)(?=^#{1,2} |\Z)', texto, re.I | re.M | re.S)
    corpo = m.group(2) if m else texto
    corpo = re.sub(r'^> ?', '', corpo, flags=re.M)
    blocos = [b.strip() for b in re.split(r'\n\s*\n', corpo) if b.strip() and not b.strip().startswith('#')]
    return blocos


def html_teleprompter(texto, titulo):
    ps = ''.join('<p>' + '<br>'.join(inl(x.strip()) for x in b.split('\n')) + '</p>'
                 for b in secao_teleprompter(texto))
    return f'<h1>{html.escape(titulo)}</h1>{ps}'


def para_pdf(corpo_html, saida, css_extra='', rodape=''):
    doc = (f'<!doctype html><html lang=pt-BR><meta charset=utf-8><style>{css_base()}{css_extra}</style>'
           f'<body>{corpo_html}</body></html>')
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'doc.html')
        open(h, 'w', encoding='utf-8').write(doc)
        rod = html.escape(rodape)
        js = f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto({json.dumps('file://' + h)});
  await p.pdf({{path: {json.dumps(os.path.abspath(saida))}, format: 'A4', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888">{rod} · <span class=pageNumber></span>/<span class=totalPages></span></div>',
    margin: {{top: '16mm', bottom: '16mm', left: '15mm', right: '15mm'}}}});
  await b.close();
}})().catch(e => {{ console.error(e); process.exit(1); }});"""
        r = subprocess.run(['node', '-e', js], capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError('falha ao gerar PDF (Playwright/Chromium): ' + r.stderr[-800:])
    return saida


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('modo', choices=['pdf', 'teleprompter'])
    ap.add_argument('entrada')
    ap.add_argument('saida')
    ap.add_argument('--rodape', default='')
    ap.add_argument('--titulo', default='Teleprompter')
    a = ap.parse_args()
    texto = open(a.entrada, encoding='utf-8').read()
    try:
        if a.modo == 'pdf':
            para_pdf(md_para_html(texto), a.saida, rodape=a.rodape or os.path.basename(a.entrada))
        else:
            para_pdf(html_teleprompter(texto, a.titulo), a.saida, CSS_TELEPROMPTER, a.rodape or a.titulo)
    except RuntimeError as e:
        print(f'ERRO: {e}', file=sys.stderr)
        sys.exit(2)
    print(f'OK: {a.saida}')


if __name__ == '__main__':
    main()
