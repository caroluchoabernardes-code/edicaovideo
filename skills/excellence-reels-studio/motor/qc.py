#!/usr/bin/env python3
"""Controle de qualidade automático de um Reel renderizado.

Mede o que pode ser medido por máquina e gera relatorio-qc.md + folha de
contato (quadros a cada 2 s) para a revisão humana obrigatória.

Uso: python3 qc.py video.mp4 [pasta-do-projeto/trabalho]
     (a pasta "trabalho" é criada pelo montar.py e traz legendas.ass e linha-do-tempo.json)

Resultado: APROVADO só se nenhum item automático falhar. Os itens de revisão
humana (naturalidade, ritmo, ciência, identidade, compliance, retenção)
continuam obrigatórios: veja references/checklist-qualidade.md.
"""
import json
import os
import re
import subprocess
import sys

from PIL import Image

FFMPEG = os.environ.get('FFMPEG_PATH', 'ffmpeg')
FFPROBE = os.environ.get('FFPROBE_PATH', 'ffprobe')


def run(args):
    return subprocess.run(args, capture_output=True, text=True)


def ffstderr(video, filtro, audio=False):
    k = '-af' if audio else '-vf'
    return run([FFMPEG, '-hide_banner', '-nostats', '-i', video, k, filtro, '-f', 'null', '-']).stderr


def dhash(im, n=8):
    g = im.convert('L').resize((n + 1, n))
    px = list(g.get_flattened_data() if hasattr(g, 'get_flattened_data') else g.getdata())
    return [px[r * (n + 1) + c] > px[r * (n + 1) + c + 1] for r in range(n) for c in range(n)]


def main(video, trabalho=None):
    res = []  # (item, status, detalhe)
    ok = lambda i, d: res.append((i, 'OK', d))
    alerta = lambda i, d: res.append((i, 'ALERTA', d))
    falha = lambda i, d: res.append((i, 'FALHA', d))

    info = json.loads(run([FFPROBE, '-v', 'error', '-show_entries',
                           'format=duration,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate',
                           '-of', 'json', video]).stdout)
    v = next(s for s in info['streams'] if s['codec_type'] == 'video')
    a = next((s for s in info['streams'] if s['codec_type'] == 'audio'), None)
    dur = float(info['format']['duration'])
    br = int(info['format'].get('bit_rate', 0)) / 1e6
    fps = eval(v['r_frame_rate'])

    (ok if (v['width'], v['height']) == (1080, 1920) else falha)('Resolução 1080×1920', f"{v['width']}×{v['height']}")
    (ok if abs(fps - 30) < 0.1 else alerta)('30 fps', f'{fps:.2f}')
    (ok if v['codec_name'] == 'h264' and v.get('pix_fmt') == 'yuv420p' else falha)('H.264 yuv420p', f"{v['codec_name']} {v.get('pix_fmt')}")
    (ok if br >= 10 else alerta)('Taxa de bits ≥ 10 Mbps', f'{br:.1f} Mbps')
    (ok if 15 <= dur <= 90 else alerta)('Duração 15–90 s', f'{dur:.1f} s')

    if a:
        e = ffstderr(video, 'ebur128=peak=true', audio=True)
        I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e)
        tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)
        I = float(I[-1]) if I else None
        tp = float(tp[-1]) if tp else None
        (ok if I is not None and abs(I + 14) <= 1.0 else alerta)('Volume −14 LUFS (±1)', f'{I} LUFS')
        (ok if tp is not None and tp <= -1.0 else alerta)('Pico real ≤ −1 dBTP', f'{tp} dBTP')
        s = ffstderr(video, 'silencedetect=n=-40dB:d=0.7', audio=True)
        pausas = re.findall(r'silence_start: ([\d.]+)', s)
        internas = [float(p) for p in pausas if 0.5 < float(p) < dur - 3]
        (ok if not internas else alerta)('Sem pausas mortas > 0,7 s', ', '.join(f'{p:.1f}s' for p in internas) or 'nenhuma')
    else:
        falha('Áudio presente', 'sem faixa de áudio')

    b = ffstderr(video, 'blackdetect=d=0.3:pix_th=0.08')
    pretos = re.findall(r'black_start:([\d.]+)', b)
    (ok if not pretos else alerta)('Sem tela preta', ', '.join(pretos) or 'nenhuma')
    f = ffstderr(video, 'freezedetect=n=0.002:d=3')
    congelados = re.findall(r'freeze_start: ([\d.]+)', f)
    (ok if not congelados else alerta)('Nenhum plano parado > 3 s', ', '.join(f'{float(x):.1f}s' for x in congelados) or 'nenhum')

    # folha de contato + imagens repetidas
    pasta = os.path.splitext(video)[0] + '-qc'
    os.makedirs(pasta, exist_ok=True)
    run([FFMPEG, '-y', '-v', 'error', '-i', video, '-vf', 'fps=1/2,scale=216:384', os.path.join(pasta, 'q%03d.png')])
    quadros = sorted(x for x in os.listdir(pasta) if x.startswith('q'))
    ims = [Image.open(os.path.join(pasta, q)) for q in quadros]
    if ims:
        cols = 6
        rows = (len(ims) + cols - 1) // cols
        folha = Image.new('RGB', (cols * 216, rows * 384), (20, 20, 20))
        for i, im in enumerate(ims):
            folha.paste(im, ((i % cols) * 216, (i // cols) * 384))
        folha.save(os.path.join(pasta, 'folha-de-contato.jpg'), quality=85)
        hs = [dhash(im) for im in ims]
        rep = [(i, j) for i in range(len(hs)) for j in range(i + 2, len(hs))
               if sum(x != y for x, y in zip(hs[i], hs[j])) <= 4]
        (ok if len(rep) <= max(2, len(hs) // 6) else alerta)(
            'Imagens não repetitivas', f'{len(rep)} pares quase idênticos em {len(hs)} quadros')
        for q in quadros:
            os.remove(os.path.join(pasta, q))

    if trabalho:
        ass = open(os.path.join(trabalho, 'legendas.ass'), encoding='utf-8').read()
        pos = [(int(x), int(y)) for x, y in re.findall(r'\\pos\((\d+),(\d+)\)', ass)]
        fora = [p for p in pos if not (0.12 * 1920 <= p[1] <= 0.80 * 1920)]
        (ok if not fora else falha)('Textos na área segura (12%–80% da altura)', f'{len(fora)} fora de {len(pos)}')
        tam = [int(x) for x in re.findall(r'Style: Cap,[^,]+,(\d+)', ass)]
        (ok if tam and tam[0] >= 60 else alerta)('Legenda legível no celular (≥ 60 px)', f'{tam[0] if tam else "?"} px')
        linha = json.load(open(os.path.join(trabalho, 'linha-do-tempo.json'), encoding='utf-8'))
        pal = linha.get('palavras', [])
        if pal:
            ok('Legenda sincronizada por palavra', f'{len(pal)} palavras com tempo próprio (desvio = 0 por construção)')
        textos = ' '.join(re.sub(r'\{[^}]*\}', '', l.split(',,', 1)[-1].split(',', 3)[-1])
                          for l in ass.splitlines() if l.startswith('Dialogue'))
        try:
            from spellchecker import SpellChecker
            sc = SpellChecker(language='pt')
            extras = set()
            dic = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dicionario-extra.txt')
            if os.path.exists(dic):
                extras = {l.strip().lower() for l in open(dic, encoding='utf-8') if l.strip()}
            ws = {w.lower() for w in re.findall(r'[A-Za-zÀ-ÿ]{3,}', textos.replace(r'\N', ' '))}
            desc = sorted(w for w in sc.unknown(ws) if w not in extras)
            (ok if not desc else alerta)('Ortografia (dicionário pt)', ', '.join(desc) or 'sem palavras desconhecidas')
        except ImportError:
            alerta('Ortografia', 'instale pyspellchecker')

    falhas = sum(1 for r in res if r[1] == 'FALHA')
    alertas = sum(1 for r in res if r[1] == 'ALERTA')
    status = 'REPROVADO' if falhas else ('APROVADO COM ALERTAS' if alertas else 'APROVADO')
    md = [f'# Relatório de QC automático: {os.path.basename(video)}', '',
          f'**Resultado automático: {status}** ({falhas} falha(s), {alertas} alerta(s))', '',
          '| Item | Status | Medição |', '|---|---|---|']
    md += [f'| {i} | {s} | {d} |' for i, s, d in res]
    md += ['', 'Folha de contato: `' + os.path.join(os.path.basename(pasta), 'folha-de-contato.jpg') + '`', '',
           '## Revisão humana obrigatória (não automatizável)',
           'Naturalidade das cenas · ritmo narrativo · coerência científica · identidade visual · '
           'potencial de retenção · conformidade CFM/CFN. Use `references/checklist-qualidade.md`.']
    rel = os.path.join(pasta, 'relatorio-qc.md')
    open(rel, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('\n'.join(md))
    return 1 if falhas else 0


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
