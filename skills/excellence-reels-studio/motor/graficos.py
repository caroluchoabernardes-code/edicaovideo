#!/usr/bin/env python3
"""Gerador de grafismos animados e efeitos sonoros próprios (sem direitos de terceiros).

Cada gerador cria um clipe .mov com transparência (codec PNG) para ser usado
como "camada" no projeto do montar.py, ou um .wav de efeito sonoro.

Uso (exemplos):
  python3 graficos.py barra   saida.mov --rotulo PESO --a GORDURA --b "MASSA MAGRA" --pct 0.62 --nota "Ilustrativo"
  python3 graficos.py contador saida.mov --de 0 --ate 39 --sufixo "%" --legenda "..." --fonte "Fonte: ..."
  python3 graficos.py cinetico saida.mov --texto "PERDEU PESO OU PERDEU MÚSCULO?"
  python3 graficos.py card     saida.mov --nome "Dr. Fernando Bernardes" --registro "CRM-GO 9372"
  python3 graficos.py checklist saida.mov --itens "Proteína|Treino de força|Acompanhamento"
  python3 graficos.py sfx      pasta/   (gera whoosh, impacto, pop, riser, tique)
  python3 graficos.py trilha   trilha-teste.wav --dur 40   (pad sintético só para testar a mixagem)

Paleta e fontes: --cor-fundo, --cor-a, --cor-b, --cor-texto aceitam #RRGGBB.
Recursos: B1, B5, B6, G1, G4 e card de encerramento da biblioteca.
"""
import argparse
import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
AQUI = os.path.dirname(os.path.abspath(__file__))
F_BOLD = os.path.join(AQUI, 'fontes', 'DMSans-Bold.ttf')
F_SEMI = os.path.join(AQUI, 'fontes', 'DMSans-SemiBold.ttf')
F_SERIF = os.path.join(AQUI, 'fontes', 'CormorantGaramond-SemiBold.ttf')
FFMPEG = os.environ.get('FFMPEG_PATH', 'ffmpeg')


def hexrgb(h, a=255):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def back(x):
    x = max(0.0, min(1.0, x))
    c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def fonte(path, tam):
    return ImageFont.truetype(path, tam)


def texto_c(d, xy, txt, f, cor, anchor='mm'):
    d.text(xy, txt, font=f, fill=cor, anchor=anchor)


class Gravador:
    def __init__(self, saida, fundo=None):
        self.saida = saida
        self.fundo = fundo
        os.makedirs(os.path.dirname(os.path.abspath(saida)) or '.', exist_ok=True)
        alfa = saida.lower().endswith('.mov')
        cod = ['-c:v', 'png', '-pix_fmt', 'rgba'] if alfa else ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16']
        self.p = subprocess.Popen([FFMPEG, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba',
                                   '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *cod, saida],
                                  stdin=subprocess.PIPE)

    def quadro(self):
        return Image.new('RGBA', (W, H), self.fundo or (0, 0, 0, 0))

    def add(self, im):
        self.p.stdin.write(im.tobytes())

    def fim(self):
        self.p.stdin.close()
        self.p.wait()
        print('OK:', self.saida)


def painel(d, y0, y1, cor=(10, 18, 36, 200)):
    d.rounded_rectangle((70, y0, W - 70, y1), radius=36, fill=cor)


def barra(a):
    g = Gravador(a.saida)
    ca, cb, ct = hexrgb(a.cor_a), hexrgb(a.cor_b), hexrgb(a.cor_texto)
    fT, fL, fN = fonte(F_BOLD, 70), fonte(F_BOLD, 46), fonte(F_SEMI, 30)
    total = int(a.dur * FPS)
    x0, x1, y0, y1 = 130, W - 130, 880, 1010
    for i in range(total):
        t = i / FPS
        im = g.quadro()
        d = ImageDraw.Draw(im)
        painel(d, 640, 1290)
        cresce = ease(t / 0.6)
        divide = ease((t - 1.0) / 0.7)
        texto_c(d, (W // 2, 760), a.rotulo, fL if divide > 0.5 else fT, ct)
        xr = x0 + (x1 - x0) * cresce
        if divide <= 0:
            d.rounded_rectangle((x0, y0, xr, y1), radius=24, fill=(255, 255, 255, 235))
        else:
            xm = x0 + (x1 - x0) * a.pct
            gap = 14 * divide
            d.rounded_rectangle((x0, y0, xm - gap, y1), radius=24, fill=ca)
            d.rounded_rectangle((xm + gap, y0, x1, y1), radius=24, fill=cb)
            al = int(255 * divide)
            d.text(((x0 + xm) / 2, 1080), a.a, font=fL, fill=ct[:3] + (al,), anchor='mm')
            d.text(((xm + x1) / 2, 1080), a.b, font=fL, fill=ct[:3] + (al,), anchor='mm')
        if a.nota:
            texto_c(d, (W // 2, 1230), a.nota, fN, ct[:3] + (170,))
        g.add(im)
    g.fim()


def contador(a):
    g = Gravador(a.saida)
    ct, ca = hexrgb(a.cor_texto), hexrgb(a.cor_a)
    fN, fL, fF = fonte(F_BOLD, 230), fonte(F_SEMI, 50), fonte(F_SEMI, 28)
    total = int(a.dur * FPS)
    for i in range(total):
        t = i / FPS
        im = g.quadro()
        d = ImageDraw.Draw(im)
        painel(d, 620, 1300)
        v = a.de + (a.ate - a.de) * ease(t / 1.2)
        num = f'{v:.0f}{a.sufixo}'
        s = back(t / 0.35)
        f = fonte(F_BOLD, max(10, int(230 * (0.6 + 0.4 * s))))
        texto_c(d, (W // 2, 880), num, f, ca)
        al = int(255 * ease((t - 0.5) / 0.4))
        for k, linha in enumerate(a.legenda.split('|')):
            d.text((W // 2, 1070 + k * 62), linha, font=fL, fill=ct[:3] + (al,), anchor='mm')
        if a.fonte:
            d.text((W // 2, 1250), a.fonte, font=fF, fill=ct[:3] + (min(al, 170),), anchor='mm')
        g.add(im)
    g.fim()


def cinetico(a):
    g = Gravador(a.saida)
    ct, ca = hexrgb(a.cor_texto), hexrgb(a.cor_a)
    palavras = a.texto.split()
    f = fonte(F_BOLD, a.tamanho)
    linhas, atual = [], []
    for p in palavras:
        teste = ' '.join(atual + [p])
        if atual and f.getlength(teste) > W - 200:
            linhas.append(atual)
            atual = [p]
        else:
            atual.append(p)
    linhas.append(atual)
    passo = a.passo
    total = int(a.dur * FPS)
    alt = int(a.tamanho * 1.15)
    y_ini = H // 2 - alt * (len(linhas) - 1) // 2 - 120
    for i in range(total):
        t = i / FPS
        im = g.quadro()
        d = ImageDraw.Draw(im)
        k = 0
        for li, linha in enumerate(linhas):
            larg = f.getlength(' '.join(linha))
            x = (W - larg) / 2
            for p in linha:
                pt = t - k * passo
                if pt > 0:
                    s = back(pt / 0.22)
                    fp = fonte(F_BOLD, max(8, int(a.tamanho * (0.5 + 0.5 * s))))
                    destaque = p.strip('?!.,').upper() in {x.upper() for x in a.destaque.split('|') if x}
                    cor = ca if destaque else ct
                    cx = x + f.getlength(p) / 2
                    d.text((cx + 4, y_ini + li * alt + 6), p, font=fp, fill=(0, 0, 0, 120), anchor='mm')
                    d.text((cx, y_ini + li * alt), p, font=fp, fill=cor, anchor='mm')
                x += f.getlength(p + ' ')
                k += 1
        g.add(im)
    g.fim()


def checklist(a):
    g = Gravador(a.saida)
    ct, ca = hexrgb(a.cor_texto), hexrgb(a.cor_a)
    itens = a.itens.split('|')
    fI, fN = fonte(F_BOLD, 56), fonte(F_BOLD, 50)
    total = int(a.dur * FPS)
    for i in range(total):
        t = i / FPS
        im = g.quadro()
        d = ImageDraw.Draw(im)
        painel(d, 620, 660 + 150 * len(itens))
        for k, it in enumerate(itens):
            pt = ease((t - 0.25 - k * 0.55) / 0.35)
            if pt <= 0:
                continue
            y = 720 + k * 150
            xo = int(-60 * (1 - pt))
            d.ellipse((140 + xo, y - 4, 230 + xo, y + 86), fill=ca[:3] + (int(255 * pt),))
            d.text((185 + xo, y + 41), str(k + 1), font=fN, fill=(28, 42, 74, int(255 * pt)), anchor='mm')
            d.text((270 + xo, y + 41), it, font=fI, fill=ct[:3] + (int(255 * pt),), anchor='lm')
        g.add(im)
    g.fim()


def card(a):
    g = Gravador(a.saida, fundo=hexrgb(a.cor_fundo))
    ct, ca = hexrgb(a.cor_texto), hexrgb(a.cor_a)
    fNome, fReg, fL = fonte(F_SERIF, 92), fonte(F_BOLD, 44), fonte(F_SEMI, 30)
    logo = None
    if a.logo and os.path.exists(a.logo):
        logo = Image.open(a.logo).convert('RGBA')
        logo.thumbnail((640, 300))
    total = int(a.dur * FPS)
    for i in range(total):
        t = i / FPS
        im = g.quadro()
        d = ImageDraw.Draw(im)
        e = ease(t / 0.6)
        al = int(255 * e)
        d.line((W // 2 - 180 * e, 1010, W // 2 + 180 * e, 1010), fill=ca, width=4)
        d.text((W // 2, 900 + int(30 * (1 - e))), a.nome, font=fNome, fill=ct[:3] + (al,), anchor='mm')
        d.text((W // 2, 1090), a.registro, font=fReg, fill=ca[:3] + (al,), anchor='mm')
        if a.linha:
            for k, l in enumerate(a.linha.split('|')):
                d.text((W // 2, 1450 + k * 44), l, font=fL, fill=ct[:3] + (int(al * 0.7),), anchor='mm')
        if a.marca:
            d.text((W // 2, 700), a.marca, font=fonte(F_SERIF, 76), fill=ca[:3] + (al,), anchor='mm')
        if logo is not None:
            lg = logo.copy()
            lg.putalpha(lg.getchannel('A').point(lambda v: int(v * e)))
            im.alpha_composite(lg, ((W - lg.width) // 2, 560))
        g.add(im)
    g.fim()


def sfx(a):
    os.makedirs(a.saida, exist_ok=True)
    defs = {
        'whoosh.wav': ['-f', 'lavfi', '-i', 'anoisesrc=d=0.5:c=pink:r=48000:a=0.6', '-af',
                       'bandpass=f=1500:width_type=h:w=2400,afade=t=in:d=0.3:curve=qsin,afade=t=out:st=0.3:d=0.2'],
        'impacto.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.9*sin(2*PI*(55+90*exp(-9*t))*t)*exp(-6*t):s=48000:d=0.7',
                        '-af', 'lowpass=f=900'],
        'pop.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.6*sin(2*PI*(500+2600*t)*t)*exp(-28*t):s=48000:d=0.18'],
        'riser.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.35*sin(2*PI*(200+900*t*t)*t)*(t/1.2):s=48000:d=1.2',
                      '-af', 'afade=t=out:st=1.1:d=0.1'],
        'tique.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.5*sin(2*PI*2200*t)*exp(-90*t):s=48000:d=0.06'],
    }
    for nome, args in defs.items():
        subprocess.run([FFMPEG, '-y', '-v', 'error', *args, os.path.join(a.saida, nome)], check=True)
        print('OK:', os.path.join(a.saida, nome))


def trilha(a):
    expr = ('0.08*sin(2*PI*110*t)+0.06*sin(2*PI*164.8*t)+0.05*sin(2*PI*220*t)'
            '+0.05*sin(2*PI*55*t)*(0.5+0.5*sin(2*PI*2*t))')
    subprocess.run([FFMPEG, '-y', '-v', 'error', '-f', 'lavfi', '-i',
                    f'aevalsrc={expr}|{expr}:s=48000:d={a.dur}', '-af', 'aecho=0.8:0.6:120:0.3', a.saida],
                   check=True)
    print('OK:', a.saida, '(trilha sintética só para teste de mixagem)')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('tipo', choices=['barra', 'contador', 'cinetico', 'checklist', 'card', 'sfx', 'trilha'])
    ap.add_argument('saida')
    ap.add_argument('--dur', type=float, default=3.0)
    ap.add_argument('--cor-fundo', default='#1C2A4A')
    ap.add_argument('--cor-a', default='#C4A060')
    ap.add_argument('--cor-b', default='#6F8BBF')
    ap.add_argument('--cor-texto', default='#FFFFFF')
    ap.add_argument('--rotulo', default='PESO')
    ap.add_argument('--a', default='GORDURA')
    ap.add_argument('--b', default='MASSA MAGRA')
    ap.add_argument('--pct', type=float, default=0.6)
    ap.add_argument('--nota', default='Representação ilustrativa')
    ap.add_argument('--de', type=float, default=0)
    ap.add_argument('--ate', type=float, default=100)
    ap.add_argument('--sufixo', default='')
    ap.add_argument('--legenda', default='')
    ap.add_argument('--fonte', default='')
    ap.add_argument('--texto', default='')
    ap.add_argument('--destaque', default='')
    ap.add_argument('--tamanho', type=int, default=120)
    ap.add_argument('--passo', type=float, default=0.18)
    ap.add_argument('--itens', default='')
    ap.add_argument('--nome', default='')
    ap.add_argument('--registro', default='')
    ap.add_argument('--linha', default='')
    ap.add_argument('--logo', default='')
    ap.add_argument('--marca', default='', help='nome da marca em tipografia (quando não há logo aprovada)')
    a = ap.parse_args()
    {'barra': barra, 'contador': contador, 'cinetico': cinetico, 'checklist': checklist,
     'card': card, 'sfx': sfx, 'trilha': trilha}[a.tipo](a)


if __name__ == '__main__':
    sys.exit(main())
