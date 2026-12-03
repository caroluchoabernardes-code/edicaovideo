#!/usr/bin/env python3
"""Motor de montagem do excellence-reels-studio.

Lê um projeto de edição (EDL em JSON) e renderiza o Reel 9:16 em MP4.
Como o projeto inteiro fica descrito no JSON, uma alteração pontual
(trocar uma legenda, mover um corte, tirar um efeito) é só editar o JSON
e renderizar de novo: nada precisa ser reconstruído à mão.

Uso:
  python3 montar.py projeto.json            # vídeo final 1080x1920
  python3 montar.py projeto.json --previa   # prévia leve 540x960 com marca "PRÉVIA"
  python3 montar.py projeto.json --so-cortes  # só calcula cortes e mostra a lista

Recursos do JSON (v6): trechos com "zoom" [ini, fim] ou "zoom_keys" [[t, z], ...],
"rastreio" (arquivo de motor/visao.py: a janela 9:16 acompanha a pessoa) e "transicao"
{"tipo": fade|slideleft|circleopen|..., "dur": 0.3}; "efeitos" na linha do tempo editada
(soco, tremor, flash, brilho, glitch, pb); "cor" com "lut" (.cube), "balanco_auto",
"vibracao"; camadas com "x_keys"/"y_keys"/"escala_keys" e "mascara" (circulo, cortina).
Exemplo completo em motor/README.md.

Requisitos: ffmpeg com libass e libx264; Python 3.9+. Veja motor/README.md.
"""
import json
import os
import re
import subprocess
import sys

W, H, FPS = 1080, 1920, 30
AQUI = os.path.dirname(os.path.abspath(__file__))
FONTES = os.path.join(AQUI, 'fontes')
FFMPEG = os.environ.get('FFMPEG_PATH', 'ffmpeg')
FFPROBE = os.environ.get('FFPROBE_PATH', 'ffprobe')
sys.path.insert(0, AQUI)
import keyframes as KF  # noqa: E402


def r3(x):
    return round(float(x), 3)


def sh(args, **kw):
    p = subprocess.run(args, capture_output=True, text=True, **kw)
    if p.returncode != 0:
        raise SystemExit('ffmpeg falhou:\n' + '\n'.join(p.stderr.strip().splitlines()[-8:]))
    return p


def probe(path):
    out = sh([FFPROBE, '-v', 'error', '-show_entries',
              'format=duration:stream=codec_type,width,height', '-of', 'json', path]).stdout
    d = json.loads(out)
    v = next((s for s in d['streams'] if s['codec_type'] == 'video'), None)
    a = any(s['codec_type'] == 'audio' for s in d['streams'])
    return {'dur': float(d['format']['duration']), 'w': v['width'] if v else W,
            'h': v['height'] if v else H, 'audio': a}


# ---------------------------------------------------------------- cortes
def detectar_pausas(path, limiar_db=-32, minimo=0.35):
    err = subprocess.run([FFMPEG, '-hide_banner', '-i', path, '-af',
                          f'silencedetect=n={limiar_db}dB:d={minimo}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]
    fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
    return list(zip(ini, fim + [None] * (len(ini) - len(fim))))


def trechos_sem_pausas(path, dur, cfg):
    folga = cfg.get('folga', 0.08)
    pausas = detectar_pausas(path, cfg.get('limiar_db', -32), cfg.get('min', 0.35))
    trechos, cursor = [], 0.0
    for s, e in pausas:
        e = dur if e is None else e
        a, b = cursor, min(dur, s + folga)
        if b - a > 0.25:
            trechos.append({'in': r3(a), 'out': r3(b)})
        cursor = max(0.0, e - folga)
    if dur - cursor > 0.25:
        trechos.append({'in': r3(cursor), 'out': r3(dur)})
    return trechos


def remapear(t, trechos):
    """Converte um tempo do bruto para o tempo do vídeo cortado (None se caiu num corte)."""
    off = 0.0
    for tr in trechos:
        if tr['in'] <= t < tr['out']:
            return tr.get('_ini', off) + t - tr['in']
        off += tr['out'] - tr['in']
    return None


def esc(caminho):
    """Caminho seguro dentro do filtro do ffmpeg."""
    return caminho.replace('\\', '/').replace(':', r'\:').replace("'", r"\'")


def efeitos_filtros(efs):
    """Efeitos de edição na linha do tempo final (humor/meme, ênfase)."""
    if not efs:
        return []
    out = []
    por = lambda tipo: [e for e in efs if e['tipo'] == tipo]
    soco = KF.janelas(por('soco'), lambda a, b, e: f"between(t,{a},{b})*{e.get('intensidade', 0.18)}"
                      f"*sin(PI*min(1,(t-{a})/{r3(max(0.05, b - a))}))")
    trem = KF.janelas(por('tremor'), lambda a, b, e: f'between(t,{a},{b})')
    amp = max([float(e.get('intensidade', 16)) for e in por('tremor')] or [0])
    if por('soco') or por('tremor'):
        z = f'(1+{soco}+{r3(2.4 * amp / W)}*{trem})'
        out.append(f"scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame:flags=bicubic")
        out.append(f"crop={W}:{H}:x='(iw-{W})/2+{amp}*{trem}*sin(2*PI*11*t)':"
                   f"y='(ih-{H})/2+{amp}*{trem}*sin(2*PI*7*t+1)'")
    luz = []
    if por('flash'):
        luz.append(KF.janelas(por('flash'), lambda a, b, e: f"between(t,{a},{b})*{e.get('intensidade', 0.7)}"
                              f"*(1-(t-{a})/{r3(max(0.05, b - a))})"))
    if por('brilho'):
        luz.append(KF.janelas(por('brilho'), lambda a, b, e: f"between(t,{a},{b})*({e.get('valor', 0.25)})"))
    if luz:
        out.append(f"eq=brightness='{'+'.join(luz)}':eval=frame")
    for e in por('glitch'):
        k = int(e.get('intensidade', 14))
        out.append(f"rgbashift=rh={k}:bh=-{k}:gv={k // 2}:enable='between(t,{e['inicio']},{e['fim']})'")
    for e in por('pb'):
        out.append(f"hue=s=0:enable='between(t,{e['inicio']},{e['fim']})'")
    desconhecidos = {e['tipo'] for e in efs} - {'soco', 'tremor', 'flash', 'brilho', 'glitch', 'pb'}
    if desconhecidos:
        raise ValueError(f'efeito desconhecido: {sorted(desconhecidos)}')
    return out


# ---------------------------------------------------------------- legendas (ASS)
def ts(t):
    t = max(0.0, t)
    h, m = int(t // 3600), int(t % 3600 // 60)
    return f'{h}:{m:02d}:{t % 60:05.2f}'


def ass_cor(hexcor, alfa='00'):
    h = hexcor.lstrip('#')
    return f'&H{alfa}{h[4:6]}{h[2:4]}{h[0:2]}'.upper()


def gerar_ass(proj, palavras, dur):
    est = {'fonte': 'DM Sans 9pt', 'tamanho': 74, 'cor': '#FFFFFF', 'destaque': '#C4A060',
           'contorno': '#000000', 'y': 1350, 'palavras_por_tela': 3, 'maiusculas': False,
           'caixa': None}
    est.update(proj.get('estilo_legenda', {}))
    destaques = {d.lower() for d in proj.get('destaques', [])}
    linhas = [
        '[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}',
        'WrapStyle: 2', 'ScaledBorderAndShadow: yes', '',
        '[V4+ Styles]',
        'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, '
        'Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, '
        'Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
        f"Style: Cap,{est['fonte']},{est['tamanho']},{ass_cor(est['cor'])},&H000000FF,"
        f"{ass_cor(est['contorno'])},&H64000000,-1,0,0,0,100,100,0,0,1,5,2,5,70,70,0,1",
        f"Style: Txt,{est['fonte']},90,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,"
        "100,100,0,0,1,4,2,5,70,70,0,1",
        '', '[Events]',
        'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text',
    ]
    dcor = ass_cor(est['destaque'])
    n = max(1, int(est['palavras_por_tela']))
    grupos, g = [], []
    for p in palavras:
        g.append(p)
        fim_frase = re.search(r'[.!?,;:]$', p['w'])
        if len(g) >= n or fim_frase:
            grupos.append(g)
            g = []
    if g:
        grupos.append(g)
    for gi, g in enumerate(grupos):
        fim_grupo = grupos[gi + 1][0]['start'] if gi + 1 < len(grupos) else g[-1]['end'] + 0.3
        fim_grupo = min(fim_grupo, g[-1]['end'] + 0.6, dur)
        for i, p in enumerate(g):
            ini = p['start'] if i else p['start']
            fim = g[i + 1]['start'] if i + 1 < len(g) else fim_grupo
            partes = []
            for j, q in enumerate(g):
                txt = q['w'].upper() if est['maiusculas'] else q['w']
                limpo = re.sub(r'[^\wÀ-ÿ]', '', q['w']).lower()
                if j == i or limpo in destaques:
                    escala = r'\fscx108\fscy108' if j == i else ''
                    partes.append(f'{{\\c{dcor}{escala}}}{txt}{{\\r}}')
                else:
                    partes.append(txt)
            pop = r'{\t(0,80,\fscx104\fscy104)\t(80,160,\fscx100\fscy100)}' if i == 0 else ''
            linhas.append(f"Dialogue: 1,{ts(ini)},{ts(fim)},Cap,,0,0,0,,"
                          f"{{\\pos({W // 2},{est['y']})}}{pop}{' '.join(partes)}")
    for t in proj.get('textos', []):
        cor = ass_cor(t.get('cor', '#FFFFFF'))
        fonte = t.get('fonte', est['fonte'])
        tam = t.get('tamanho', 90)
        y = t.get('y', 420)
        anim = {'pop': r'\fscx60\fscy60\t(0,140,\fscx106\fscy106)\t(140,220,\fscx100\fscy100)',
                'fade': r'\fad(200,150)',
                'slam': r'\fscx180\fscy180\alpha&HFF&\t(0,120,\fscx100\fscy100\alpha&H00&)'}.get(
                    t.get('animacao', 'pop'), '')
        caixa = ''
        if t.get('caixa'):
            caixa = rf"\3c{ass_cor(t['caixa'])}\bord18\shad0"
        texto = t['texto'].replace('\n', r'\N')
        linhas.append(f"Dialogue: 2,{ts(t['inicio'])},{ts(t['fim'])},Txt,,0,0,0,,"
                      f"{{\\pos({t.get('x', W // 2)},{y})\\fn{fonte}\\fs{tam}\\c{cor}{caixa}{anim}}}{texto}")
    return '\n'.join(linhas) + '\n', grupos


# ---------------------------------------------------------------- filtro
def montar(proj_path, previa=False, so_cortes=False):
    base_dir = os.path.dirname(os.path.abspath(proj_path))
    proj = json.load(open(proj_path, encoding='utf-8'))
    P = lambda p: p if os.path.isabs(p) else os.path.join(base_dir, p)
    trabalho = os.path.join(base_dir, 'trabalho')
    os.makedirs(trabalho, exist_ok=True)

    entradas, vf, af = [], [], []
    fonte = proj.get('fonte')
    trechos = []
    if fonte:
        info = probe(P(fonte))
        trechos = proj.get('trechos') or (
            trechos_sem_pausas(P(fonte), info['dur'], proj['cortar_pausas'])
            if proj.get('cortar_pausas') else [{'in': 0, 'out': info['dur']}])
        if proj.get('zoom_auto', True):
            for i, tr in enumerate(trechos):
                tr.setdefault('zoom', [1.0, 1.04] if i % 2 == 0 else [1.12, 1.14])
        dur = sum(t['out'] - t['in'] for t in trechos)
        if so_cortes:
            bruto = info['dur']
            print(json.dumps(trechos, indent=1))
            print(f'Bruto: {bruto:.2f} s -> editado: {dur:.2f} s ({bruto - dur:.2f} s de pausas removidas)')
            return
        entradas += ['-i', P(fonte)]
        horizontal = info['w'] / info['h'] > 0.62
        for i, tr in enumerate(trechos):
            z0, z1 = tr.get('zoom', [1.0, 1.0])
            d = tr['out'] - tr['in']
            z = KF.expr(tr['zoom_keys']) if tr.get('zoom_keys') else f'({z0}+({z1}-{z0})*t/{r3(d)})'
            rx = None
            if tr.get('rastreio'):
                pts = json.load(open(P(tr['rastreio']), encoding='utf-8'))['pontos']
                pts = [[p['t'], p['x']] for p in pts if tr['in'] - 1 <= p['t'] <= tr['out'] + 1] or [[0, 0.5]]
                rx = KF.expr(pts, desloc=tr['in'])
            if horizontal and rx:
                vf.append(f"[0:v]trim={tr['in']}:{tr['out']},setpts=PTS-STARTPTS,scale=-2:{H},"
                          f"crop={W}:{H}:x='clip({rx}*iw-{W}/2,0,iw-{W})':y=0,setsar=1,fps={FPS}[s{i}]")
                rx = None
            elif horizontal:
                vf.append(f"[0:v]trim={tr['in']}:{tr['out']},setpts=PTS-STARTPTS,split=2[b{i}][f{i}]")
                vf.append(f'[b{i}]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=40:4[bb{i}]')
                vf.append(f'[f{i}]scale={W}:-2[ff{i}]')
                vf.append(f'[bb{i}][ff{i}]overlay=(W-w)/2:(H-h)/2,setsar=1,fps={FPS}[s{i}]')
            else:
                vf.append(f"[0:v]trim={tr['in']}:{tr['out']},setpts=PTS-STARTPTS,"
                          f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}[s{i}]')
            cx = f"'clip({rx}*iw-{W}/2,0,iw-{W})'" if rx else f'(iw-{W})/2'
            vf.append(f"[s{i}]scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame:flags=bicubic,"
                      f"crop={W}:{H}:{cx}:(ih-{H})*{tr.get('foco_y', 0.4)},setsar=1[v{i}]")
            if info['audio']:
                af.append(f"[0:a]atrim={tr['in']}:{tr['out']},asetpts=PTS-STARTPTS,"
                          f"afade=t=in:d=0.012,afade=t=out:st={r3(max(0, d - 0.012))}:d=0.012[a{i}]")
            else:
                af.append(f'anullsrc=r=48000:cl=mono,atrim=0:{r3(d)}[a{i}]')
        n = len(trechos)
        trans = [float((tr.get('transicao') or {}).get('dur', 0.3)) if tr.get('transicao') and k < n - 1 else 0.0
                 for k, tr in enumerate(trechos)]
        ini = 0.0
        for k, tr in enumerate(trechos):
            tr['_ini'] = r3(ini)
            ini += tr['out'] - tr['in'] - trans[k]
        if any(trans):
            va, aa, acum = 'v0', 'a0', trechos[0]['out'] - trechos[0]['in']
            for k in range(1, n):
                td, tipo = trans[k - 1], (trechos[k - 1].get('transicao') or {}).get('tipo', 'fade')
                if td:
                    vf.append(f'[{va}][v{k}]xfade=transition={tipo}:duration={td}:offset={r3(acum - td)}[x{k}]')
                    af.append(f'[{aa}][a{k}]acrossfade=d={td}:c1=tri:c2=tri[y{k}]')
                else:
                    vf.append(f'[{va}][v{k}]concat=n=2:v=1:a=0[x{k}]')
                    af.append(f'[{aa}][a{k}]concat=n=2:v=0:a=1[y{k}]')
                va, aa = f'x{k}', f'y{k}'
                acum += trechos[k]['out'] - trechos[k]['in'] - td
            vf.append(f'[{va}]null[vc]')
            af.append(f'[{aa}]anull[ac0]')
            dur = acum
        else:
            vf.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[vc][ac0]')
        voz_real = info['audio']
    else:
        dur = float(proj['duracao'])
        vf.append(f"color=c={proj.get('fundo', '#1C2A4A')}:s={W}x{H}:r={FPS}:d={r3(dur)}[vc]")
        af.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{r3(dur)}[ac0]')
        voz_real = False

    # cor e luz
    cor = proj.get('cor', {})
    eq = (f"eq=contrast={cor.get('contraste', 1.04)}:saturation={cor.get('saturacao', 1.06)}:"
          f"gamma={cor.get('gama', 1.0)}:brightness={cor.get('brilho', 0.0)}")
    quente = ',colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02' if cor.get('quente') else ''
    extra = ''
    if cor.get('balanco_auto'):
        extra += ',format=gbrpf32le,grayworld,format=yuv420p'
    if cor.get('lut'):
        lut = (P(cor['lut']) if cor['lut'].endswith('.cube') else  # nome curto = biblioteca da skill
               os.path.join(os.path.dirname(AQUI), 'biblioteca-recursos', 'luts', cor['lut'] + '.cube'))
        if not os.path.isfile(lut):
            raise FileNotFoundError(f'LUT não encontrada: {lut}')
        extra += f",lut3d=file='{esc(os.path.relpath(lut, base_dir))}':interp=tetrahedral"
    if cor.get('vibracao'):
        extra += f",vibrance=intensity={cor['vibracao']}"
    efs = efeitos_filtros(proj.get('efeitos', []))
    vf.append(f'[vc]{eq}{quente}{extra}' + ''.join(',' + e for e in efs) + '[vg]')  # efeitos depois da cor (pb fica pb)

    # camadas (imagens, vídeos, animações) sobre a linha do tempo editada
    atual = 'vg'
    idx = len(entradas) // 2
    for k, c in enumerate(proj.get('camadas', [])):
        arq = P(c['arquivo'])
        a, b = float(c['inicio']), float(c['fim'])
        img = arq.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))
        if img:
            entradas += ['-loop', '1', '-t', str(r3(b + 0.1)), '-i', arq]
        else:
            entradas += ['-i', arq]
        largura = c.get('largura', W)
        f = c.get('fade', 0.15)
        ajuste = (f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}' if c.get('tela_cheia', largura >= W)
                  else f'scale={largura}:-2')
        tempo = '' if img else f',setpts=PTS-STARTPTS+{a}/TB'
        fades = (f',fade=t=in:st={a}:d={f}:alpha=1,fade=t=out:st={r3(b - f)}:d={f}:alpha=1' if f > 0 else '')
        mov = ''
        m = c.get('mascara')
        if m:
            md = r3(m.get('dur', 0.4))
            prog = f'clip((T-{a})/{md},0,1)'
            if m.get('tipo', 'circulo') == 'circulo':
                cond = f'clip((hypot(W/2,H/2)*{prog}-hypot(X-W/2,Y-H/2))/12,0,1)'
            elif m['tipo'] == 'cortina':
                cond = f'clip((W*{prog}-X)/12,0,1)'
            elif m['tipo'] == 'cortina_v':
                cond = f'clip((H*{prog}-Y)/12,0,1)'
            else:
                raise ValueError(f"máscara desconhecida: {m['tipo']}")
            mov += f",geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='alpha(X,Y)*{cond}'"
        if c.get('escala_keys'):  # depois da máscara: o geq não aceita tamanho variável
            e = KF.expr(c['escala_keys'])
            mov += f",scale=w='trunc(iw*{e}/2)*2':h='trunc(ih*{e}/2)*2':eval=frame"
        vf.append(f'[{idx}:v]{ajuste},format=rgba,fps={FPS}{tempo}{fades}{mov}[c{k}]')
        x = f"'{KF.expr(c['x_keys'])}'" if c.get('x_keys') else c.get('x', '(W-w)/2')
        y = f"'{KF.expr(c['y_keys'])}'" if c.get('y_keys') else c.get('y', '(H-h)/2')
        vf.append(f"[{atual}][c{k}]overlay=x={x}:y={y}:enable='between(t,{a},{b})':eof_action=pass:eval=frame[o{k}]")
        atual = f'o{k}'
        idx += 1

    # legendas e textos
    palavras = proj.get('palavras', [])
    if proj.get('palavras_arquivo'):
        palavras = json.load(open(P(proj['palavras_arquivo']), encoding='utf-8'))
        palavras = palavras.get('words', palavras) if isinstance(palavras, dict) else palavras
    if palavras and trechos and proj.get('palavras_no_tempo_do_bruto', True):
        novas = []
        for p in palavras:
            s, e = remapear(p['start'], trechos), remapear(max(p['start'], p['end'] - 0.01), trechos)
            if s is not None:
                novas.append({'w': p['w'], 'start': r3(s), 'end': r3(e if e is not None else s + 0.25)})
        palavras = novas
    ass, grupos = gerar_ass(proj, palavras, dur)
    ass_path = os.path.join(trabalho, 'legendas.ass')
    open(ass_path, 'w', encoding='utf-8').write(ass)
    json.dump({'trechos': trechos, 'palavras': palavras, 'duracao': r3(dur)},
              open(os.path.join(trabalho, 'linha-do-tempo.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    ass_rel = os.path.relpath(ass_path, base_dir).replace('\\', '/').replace(':', r'\:')
    fontes_rel = os.path.relpath(FONTES, base_dir).replace('\\', '/')
    final = f'[{atual}]ass={ass_rel}:fontsdir={fontes_rel}'
    if previa:
        final += (",scale=540:960,drawtext=fontfile=" + os.path.relpath(os.path.join(FONTES, 'DMSans-Bold.ttf'), base_dir)
                  + ":text='PRÉVIA':x=w-tw-24:y=24:fontsize=28:fontcolor=white@0.7")
    vf.append(final + ',format=yuv420p[vout]')

    # áudio: voz limpa e nivelada, trilha com ducking, efeitos sonoros
    aud = proj.get('audio', {})
    lufs = aud.get('lufs', -14)
    limpeza = 'highpass=f=80,afftdn=nf=-25,' if aud.get('limpeza', True) and voz_real else ''
    af.append(f'[ac0]{limpeza}aresample=48000,aformat=channel_layouts=stereo,'
              f'loudnorm=I={lufs}:TP=-2:LRA=11,apad=whole_dur={r3(dur)}[voz]')
    mix = []
    tr = proj.get('trilha')
    if tr:
        entradas += ['-stream_loop', '-1', '-i', P(tr['arquivo'])]
        mi = idx
        idx += 1
        af.append('[voz]asplit=2[v1][vsc]')
        af.append(f"[{mi}:a]atrim=0:{r3(dur)},aresample=48000,aformat=channel_layouts=stereo,"
                  f"volume={tr.get('vol', 0.25)},afade=t=in:d=0.6,afade=t=out:st={r3(max(0, dur - 1.5))}:d=1.5[m0]")
        if tr.get('ducking', True) and voz_real:
            af.append('[m0][vsc]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=350[mduck]')
            mix += ['[v1]', '[mduck]']
        else:
            af.append('[vsc]anullsink')
            mix += ['[v1]', '[m0]']
    else:
        mix.append('[voz]')
    for j, s in enumerate(proj.get('sfx', [])):
        entradas += ['-i', P(s['arquivo'])]
        ms = int(float(s['t']) * 1000)
        af.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={s.get('vol', 0.5)},"
                  f'adelay={ms}|{ms}[sfx{j}]')
        mix.append(f'[sfx{j}]')
        idx += 1
    af.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,"
              f'atrim=0:{r3(dur)},loudnorm=I={lufs}:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.77:level=disabled[aout]')

    grafo = os.path.join(trabalho, 'filtro.txt')
    open(grafo, 'w', encoding='utf-8').write(';\n'.join(vf + af))
    saida = P(proj.get('saida', 'saida/reel.mp4'))
    if previa:
        saida = saida.replace('.mp4', '-PREVIA.mp4')
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    cod = (['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '28'] if previa else
           ['-c:v', 'libx264', '-preset', 'medium', '-b:v', '12M', '-maxrate', '16M', '-bufsize', '24M',
            '-profile:v', 'high'])
    sh([FFMPEG, '-y', '-v', 'error', *entradas, '-filter_complex_script', grafo,
        '-map', '[vout]', '-map', '[aout]', '-t', str(r3(dur)), '-r', str(FPS), *cod,
        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', saida], cwd=base_dir)
    print(f'OK: {saida} ({dur:.2f} s, {len(trechos) or 1} trecho(s), {len(palavras)} palavras legendadas)')
    return saida


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    montar(sys.argv[1], previa='--previa' in sys.argv, so_cortes='--so-cortes' in sys.argv)
