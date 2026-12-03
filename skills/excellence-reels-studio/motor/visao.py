#!/usr/bin/env python3
"""Visão computacional local: rastrear pessoa (reenquadramento inteligente) e recortar pessoas.

    python3 motor/visao.py rastrear video.mov rastreio.json [--fps 3]
    python3 motor/visao.py recortar foto.jpg recorte.png [--contorno 14]
    python3 motor/visao.py recortar-video video.mov recorte.mov [--fps 15] [--contorno 0]

- rastrear: amostra quadros, detecta pessoas (YOLOS-tiny), escolhe o sujeito principal
  (maior e mais contínuo), estima o centro do rosto (topo da caixa) e suaviza o movimento.
  Saída usada por montar.py no campo "rastreio" de um trecho: a janela 9:16 acompanha a pessoa.
- recortar: pessoa com fundo transparente (MODNet). --contorno N cria a borda branca de
  "figurinha" (estilo scrapbook/vlog).
- recortar-video: o mesmo quadro a quadro, gera .mov com transparência para usar como camada.

Modelos abertos (Apache-2.0), rodam na máquina; na primeira vez baixam de huggingface.co.
Não envie vídeos de crianças a serviços externos: este módulo é local justamente para isso.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
FFMPEG = os.environ.get('FFMPEG_PATH', shutil.which('ffmpeg') or 'ffmpeg')
FFPROBE = os.environ.get('FFPROBE_PATH', shutil.which('ffprobe') or 'ffprobe')


def _node(*args):
    env = dict(os.environ)
    env.setdefault('NODE_USE_ENV_PROXY', '1')
    r = subprocess.run(['node', os.path.join(AQUI, 'visao.mjs'), *args], env=env, capture_output=True, text=True,
                       timeout=3600)
    if r.returncode != 0:
        raise RuntimeError('falha no módulo de visão: ' + r.stderr[-1000:])
    return r.stdout


def _dims(video):
    d = json.loads(subprocess.run([FFPROBE, '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                   'stream=width,height:format=duration', '-of', 'json', video],
                                  capture_output=True, text=True, check=True).stdout)
    s = d['streams'][0]
    return s['width'], s['height'], float(d['format']['duration'])


def escolher_sujeito(quadros, largura, altura):
    """Uma posição normalizada (x, y do rosto, altura da pessoa) por quadro; None se ninguém."""
    pontos, ant = [], None
    for q in quadros:
        cands = []
        for p in q['pessoas']:
            w, h = p['xmax'] - p['xmin'], p['ymax'] - p['ymin']
            cx, fy = (p['xmin'] + p['xmax']) / 2 / largura, (p['ymin'] + 0.15 * h) / altura
            area = w * h / (largura * altura)
            dist = abs(cx - ant[0]) if ant else abs(cx - 0.5)
            cands.append((area * p['score'] - 0.6 * dist * area, (cx, fy, h / altura)))
        esc = max(cands)[1] if cands else None
        pontos.append(esc)
        if esc:
            ant = esc
    return pontos


def suavizar(valores, janela=5, passo_max=0.06):
    """Preenche lacunas, média móvel centrada e limita a velocidade (câmera calma, sem tranco)."""
    ult = next((v for v in valores if v is not None), 0.5)
    cheio = []
    for v in valores:
        ult = v if v is not None else ult
        cheio.append(ult)
    k = janela // 2
    media = [sum(cheio[max(0, i - k):i + k + 1]) / len(cheio[max(0, i - k):i + k + 1]) for i in range(len(cheio))]
    out = media[:1]
    for v in media[1:]:
        out.append(out[-1] + max(-passo_max, min(passo_max, v - out[-1])))
    return out


def rastrear(video, saida, fps=3.0):
    largura, altura, dur = _dims(video)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([FFMPEG, '-v', 'error', '-i', video, '-vf', f'fps={fps},scale=480:-2', '-q:v', '3',
                        os.path.join(tmp, 'q%05d.jpg')], check=True)
        lw, lh = Image.open(os.path.join(tmp, 'q00001.jpg')).size
        bruto = os.path.join(tmp, 'det.json')
        _node('detectar', tmp, bruto)
        quadros = json.load(open(bruto))
    suj = escolher_sujeito(quadros, lw, lh)
    xs = suavizar([s[0] if s else None for s in suj])
    ys = suavizar([s[1] if s else None for s in suj], passo_max=0.04)
    pontos = [{'t': round((i + 0.5) / fps, 3), 'x': round(x, 4), 'y': round(y, 4),
               'achou': suj[i] is not None} for i, (x, y) in enumerate(zip(xs, ys))]
    res = {'video': os.path.basename(video), 'largura': largura, 'altura': altura, 'duracao': round(dur, 3),
           'fps_amostra': fps, 'cobertura': round(sum(p['achou'] for p in pontos) / max(1, len(pontos)), 3),
           'pontos': pontos}
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    json.dump(res, open(saida, 'w'), indent=1)
    return res


def contorno(im, px):
    """Borda branca de figurinha em volta do recorte."""
    if px <= 0:
        return im
    pad = px * 2
    base = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    base.paste(im, (pad, pad), im)
    a = base.getchannel('A').point(lambda v: 255 if v > 90 else 0)
    borda = a.filter(ImageFilter.MaxFilter(px * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2))
    branco = Image.new('RGBA', base.size, (255, 255, 255, 255))
    branco.putalpha(borda)
    branco.alpha_composite(base)
    return branco


def recortar(entrada, saida, borda=0):
    with tempfile.TemporaryDirectory() as tmp:
        _node('recortar', os.path.abspath(entrada), '--saida', tmp)
        im = Image.open(os.path.join(tmp, os.path.splitext(os.path.basename(entrada))[0] + '.png')).convert('RGBA')
    orig = Image.open(entrada).convert('RGB')
    if im.size != orig.size:  # aplica a máscara na resolução original
        mask = im.getchannel('A').resize(orig.size, Image.LANCZOS)
        im = orig.convert('RGBA')
        im.putalpha(mask)
    im = contorno(im, borda)
    os.makedirs(os.path.dirname(os.path.abspath(saida)) or '.', exist_ok=True)
    im.save(saida)
    return saida


def recortar_video(video, saida, fps=15, borda=0):
    with tempfile.TemporaryDirectory() as tmp:
        q = os.path.join(tmp, 'q')
        r = os.path.join(tmp, 'r')
        os.makedirs(q)
        subprocess.run([FFMPEG, '-v', 'error', '-i', video, '-vf', f"fps={fps},scale='min(1080,iw)':-2",
                        os.path.join(q, 'q%05d.png')], check=True)
        arqs = sorted(os.listdir(q))
        for i in range(0, len(arqs), 40):  # lotes para não estourar a linha de comando
            _node('recortar', *[os.path.join(q, a) for a in arqs[i:i + 40]], '--saida', r)
        for a in arqs:
            orig = Image.open(os.path.join(q, a)).convert('RGBA')
            m = Image.open(os.path.join(r, a)).getchannel('A').resize(orig.size, Image.LANCZOS)
            orig.putalpha(m)
            contorno(orig, borda).save(os.path.join(r, a))
        os.makedirs(os.path.dirname(os.path.abspath(saida)) or '.', exist_ok=True)
        subprocess.run([FFMPEG, '-y', '-v', 'error', '-framerate', str(fps), '-i', os.path.join(r, 'q%05d.png'),
                        '-c:v', 'png', '-pix_fmt', 'rgba', saida], check=True)
    return saida


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('modo', choices=['rastrear', 'recortar', 'recortar-video'])
    ap.add_argument('entrada')
    ap.add_argument('saida')
    ap.add_argument('--fps', type=float)
    ap.add_argument('--contorno', type=int, default=0)
    a = ap.parse_args()
    try:
        if a.modo == 'rastrear':
            r = rastrear(a.entrada, a.saida, a.fps or 3.0)
            print(f"OK: {len(r['pontos'])} pontos, pessoa encontrada em {r['cobertura']:.0%} dos quadros → {a.saida}")
        elif a.modo == 'recortar':
            print('OK:', recortar(a.entrada, a.saida, a.contorno))
        else:
            print('OK:', recortar_video(a.entrada, a.saida, a.fps or 15, a.contorno))
    except (RuntimeError, subprocess.CalledProcessError) as e:
        print(f'ERRO: {e}', file=sys.stderr)
        sys.exit(2)


if __name__ == '__main__':
    main()
