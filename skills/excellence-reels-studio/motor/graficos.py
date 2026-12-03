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
  python3 graficos.py emoji    saida.mov --emoji "😂" --anim pop --x 800 --y 600 --tamanho 220 --dur 1.5
  python3 graficos.py emoji    saida.mov --emoji "🥑|🍓|🥗" --anim chuva --tamanho 150 --dur 3
  python3 graficos.py digitar  saida.mov --texto "eu às 6h da manhã" --estilo meme|caixa|nota --tamanho 72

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
        # humor / vlog / receita (todos sintetizados aqui: uso comercial livre)
        'boing.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.6*sin(2*PI*(180*t+40*sin(2*PI*14*t)/(2*PI*14)*(1+6*t)))'
                      '*exp(-3.5*t):s=48000:d=0.8'],
        'ding.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.4*(sin(2*PI*1320*t)+0.5*sin(2*PI*2640*t)+0.25*sin(2*PI*3960*t))'
                     '*exp(-5*t):s=48000:d=1.0'],
        'brilho.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.25*sin(2*PI*(2000+3000*t)*t)*(0.5+0.5*sin(2*PI*30*t))'
                       '*exp(-4*t):s=48000:d=0.6'],
        'arranhao.wav': ['-f', 'lavfi', '-i', 'anoisesrc=d=0.45:c=white:r=48000:a=0.7', '-af',
                         "bandpass=f=1100:w=1400,vibrato=f=9:d=1,afade=t=out:st=0.3:d=0.15,volume=22,alimiter=limit=0.8"],
        'apito-sobe.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.4*sin(2*PI*(500*t+700*t*t))*(1+0.1*sin(2*PI*6*t))'
                           ':s=48000:d=0.7', '-af', 'afade=t=out:st=0.6:d=0.1'],
        'apito-desce.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.4*sin(2*PI*(1400*t-700*t*t))*(1+0.1*sin(2*PI*6*t))'
                            ':s=48000:d=0.7', '-af', 'afade=t=out:st=0.6:d=0.1'],
        'grave.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.9*sin(2*PI*(90*exp(-2.5*t))*t*3)*exp(-1.8*t):s=48000:d=1.4',
                      '-af', 'lowpass=f=300'],
        'erro.wav': ['-f', 'lavfi', '-i', "aevalsrc='0.3*(sin(2*PI*150*t)+sin(2*PI*157*t))*lt(mod(t,0.3),0.24)'"
                     ':s=48000:d=0.6'],
        'tcharam.wav': ['-f', 'lavfi', '-i', "aevalsrc='0.18*(sin(2*PI*523*t)+sin(2*PI*659*t)+sin(2*PI*784*t)"
                        "+gte(t,0.15)*sin(2*PI*1047*t))*exp(-1.6*t)':s=48000:d=1.3"],
        'digitacao.wav': ['-f', 'lavfi', '-i', "aevalsrc='0.5*sin(2*PI*3200*t)*exp(-140*mod(t,0.09))"
                          "*lt(mod(t,0.09),0.03)':s=48000:d=1.5"],
        'pulo.wav': ['-f', 'lavfi', '-i', 'aevalsrc=0.5*sin(2*PI*(250*t+900*t*t))*exp(-5*t):s=48000:d=0.35'],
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


# ---------------------------------------------------------------- v6: vlog, receita, humor
F_EMOJI = os.path.join(AQUI, 'fontes', 'NotoColorEmoji.ttf')


def emoji_img(ch, tam):
    """Emoji colorido (Noto, OFL) como imagem RGBA com lado `tam`."""
    f = ImageFont.truetype(F_EMOJI, 109)
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor='mm')
    bb = im.getbbox()
    if not bb:
        raise ValueError(f'emoji não suportado pela fonte: {ch!r}')
    im = im.crop(bb)
    k = tam / max(im.size)
    return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)


def _cola(quadro, im, cx, cy, escala=1.0, ang=0.0, alfa=1.0):
    if escala <= 0.01 or alfa <= 0.01:
        return
    e = im.resize((max(1, int(im.width * escala)), max(1, int(im.height * escala))), Image.BICUBIC)
    if ang:
        e = e.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alfa < 1:
        e.putalpha(e.getchannel('A').point(lambda v: int(v * alfa)))
    quadro.alpha_composite(e, (int(cx - e.width / 2), int(cy - e.height / 2)))


def emoji(a):
    """Figurinha de emoji animada (vlog, receita, humor). Animações:
    pop (entra com salto e sai), balanco, flutuar, pulsar, chuva (vários caindo), explosao (estouro do centro)."""
    import random
    rnd = random.Random(7)
    lista = [c for c in a.emoji.split('|') if c] or ['😂']
    ims = [emoji_img(c, a.tamanho) for c in lista]
    n = int(a.dur * FPS)
    x0, y0 = (a.x if a.x >= 0 else W // 2), (a.y if a.y >= 0 else H // 2)
    parts = []
    if a.anim == 'chuva':
        parts = [(rnd.uniform(60, W - 60), rnd.uniform(-0.6, a.dur * 0.7), rnd.uniform(-25, 25), rnd.uniform(0.6, 1.1),
                  ims[k % len(ims)]) for k in range(int(a.quantidade))]
    if a.anim == 'explosao':
        import math as m
        parts = [(m.cos(k * 2.399) * rnd.uniform(0.6, 1), m.sin(k * 2.399) * rnd.uniform(0.6, 1), rnd.uniform(-40, 40),
                  rnd.uniform(0.5, 1.0), ims[k % len(ims)]) for k in range(int(a.quantidade))]
    g = Gravador(a.saida)
    for i in range(n):
        t = i / FPS
        q = g.quadro()
        fim = min(1.0, (a.dur - t) / 0.2)
        if a.anim == 'chuva':
            for px, t0, giro, esc, im in parts:
                u = t - t0
                if u >= 0:
                    _cola(q, im, px + 30 * math.sin(u * 3), -150 + u * 900, esc, giro * u * 3, max(0, fim))
        elif a.anim == 'explosao':
            for dx, dy, giro, esc, im in parts:
                u = ease(t / 0.7)
                _cola(q, im, x0 + dx * 520 * u, y0 + dy * 520 * u + 400 * max(0, t - 0.5) ** 2, esc * min(1, t / 0.15),
                      giro * t, max(0, min(1, (a.dur - t) / 0.4)))
        else:
            im = ims[0]
            ent = back(t / 0.35)
            sai = max(0.0, min(1.0, (a.dur - t) / 0.18))
            esc, ang, dy = ent * sai, 0.0, 0.0
            if a.anim == 'balanco':
                ang = 12 * math.sin(t * 7)
            elif a.anim == 'flutuar':
                dy = 18 * math.sin(t * 3.2)
            elif a.anim == 'pulsar':
                esc *= 1 + 0.12 * abs(math.sin(t * 6))
            elif a.anim == 'pop':
                ang = 8 * math.sin(t * 9) * max(0, 1 - t)
            _cola(q, im, x0, y0 + dy, esc, ang)
        g.add(q)
    g.fim()


def _quebra(d, texto, f, larg):
    linhas, cur = [], ''
    for w in texto.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > larg and cur:
            linhas.append(cur)
            cur = w
        else:
            cur = t
    return linhas + ([cur] if cur else [])


def digitar(a):
    """Texto que aparece letra a letra (máquina de escrever), com cursor. Estilos:
    meme (branco com contorno preto, topo), caixa (faixa colorida), nota (papel quadriculado com fita)."""
    f = fonte(F_BOLD, a.tamanho)
    rasc = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    larg = 860 if a.estilo == 'nota' else 940
    linhas = _quebra(rasc, a.texto, f, larg - 80)
    total = sum(len(l) for l in linhas)
    lh = int(a.tamanho * 1.22)
    y_top = a.y if a.y >= 0 else (260 if a.estilo == 'meme' else 700)
    alt = lh * len(linhas) + 120
    g = Gravador(a.saida)
    for i in range(int(a.dur * FPS)):
        t = i / FPS
        k = int(min(total, t * a.cps))
        q = g.quadro()
        d = ImageDraw.Draw(q)
        if a.estilo == 'nota':
            esc = back(t / 0.3)
            if esc > 0.02:
                papel = Image.new('RGBA', (larg, alt), (250, 248, 242, 255))
                pd = ImageDraw.Draw(papel)
                for gx in range(0, larg, 34):
                    pd.line([(gx, 0), (gx, alt)], fill=(205, 220, 235, 255), width=1)
                for gy in range(0, alt, 34):
                    pd.line([(0, gy), (larg, gy)], fill=(205, 220, 235, 255), width=1)
                fita = Image.new('RGBA', (220, 54), hexrgb(a.cor_a, 200))
                papel = papel.rotate(-2.2, resample=Image.BICUBIC, expand=True)
                _cola(q, papel, W / 2, y_top + alt / 2, esc)
                _cola(q, fita.rotate(4, expand=True), W / 2, y_top + 6, esc)
            cor_txt, contorno = hexrgb(a.cor_b), 0
        elif a.estilo == 'caixa':
            if k:
                d.rounded_rectangle([W / 2 - larg / 2, y_top, W / 2 + larg / 2, y_top + alt - 40], 26,
                                    fill=hexrgb(a.cor_a, 235))
            cor_txt, contorno = hexrgb(a.cor_texto), 0
        else:
            cor_txt, contorno = (255, 255, 255, 255), max(4, a.tamanho // 14)
        resto, y = k, y_top + 60
        for l in linhas:
            parte = l[:max(0, resto)]
            resto -= len(l)
            if parte:  # linhas centralizadas pela largura final, para o texto não "dançar" ao digitar
                x0 = W / 2 - d.textlength(l, font=f) / 2
                d.text((x0, y), parte, font=f, fill=cor_txt, anchor='la', stroke_width=contorno,
                       stroke_fill=(0, 0, 0, 255))
            if resto < 0 or (resto == 0 and k < total and l is linhas[-1]):
                if k < total and int(t * 2.5) % 2 == 0:  # cursor piscando enquanto digita
                    xc = W / 2 - d.textlength(l, font=f) / 2 + d.textlength(parte, font=f) + 6
                    d.rectangle([xc, y + 4, xc + 6, y + a.tamanho], fill=cor_txt)
                break
            y += lh
        g.add(q)
    g.fim()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('tipo', choices=['barra', 'contador', 'cinetico', 'checklist', 'card', 'sfx', 'trilha',
                                     'emoji', 'digitar'])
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
    ap.add_argument('--emoji', default='😂', help='um ou vários separados por | (ex.: "🥑|🍓|🥗")')
    ap.add_argument('--anim', default='pop', choices=['pop', 'balanco', 'flutuar', 'pulsar', 'chuva', 'explosao'])
    ap.add_argument('--x', type=int, default=-1)
    ap.add_argument('--y', type=int, default=-1)
    ap.add_argument('--quantidade', type=int, default=14)
    ap.add_argument('--estilo', default='meme', choices=['meme', 'caixa', 'nota'])
    ap.add_argument('--cps', type=float, default=18, help='letras por segundo (digitar)')
    a = ap.parse_args()
    {'emoji': emoji, 'digitar': digitar, 'barra': barra, 'contador': contador, 'cinetico': cinetico, 'checklist': checklist,
     'card': card, 'sfx': sfx, 'trilha': trilha}[a.tipo](a)


if __name__ == '__main__':
    sys.exit(main())
