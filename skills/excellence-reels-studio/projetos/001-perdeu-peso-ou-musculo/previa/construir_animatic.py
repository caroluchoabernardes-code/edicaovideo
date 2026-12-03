#!/usr/bin/env python3
"""Constrói a prévia animada (animatic) do Reel 001 v2 e renderiza com o motor.

Uso: python3 construir_animatic.py [--final]
Gera recursos/ (grafismos, cartões de plano, sons), animatic.json e
saida/reel001-v2-animatic-PREVIA.mp4. Tudo é reproduzível a partir deste arquivo.
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.abspath(os.path.join(AQUI, '..', '..', '..', 'motor'))
FONTES = os.path.join(MOTOR, 'fontes')
R = os.path.join(AQUI, 'recursos')
os.makedirs(R, exist_ok=True)
W, H = 1080, 1920
NAVY, OURO, CREME, AZUL = '#1C2A4A', '#C4A060', '#F7F2E8', '#6F8BBF'


def g(*args):
    subprocess.run([sys.executable, os.path.join(MOTOR, 'graficos.py'), *args], check=True)


def f(nome, tam):
    return ImageFont.truetype(os.path.join(FONTES, nome), tam)


def cartao(nome, cena, titulo, detalhe, tipo='GRAVAÇÃO'):
    """Cartão provisório de plano (onde vai entrar a gravação/b-roll)."""
    im = Image.new('RGB', (W, H), (40, 44, 52))
    d = ImageDraw.Draw(im)
    for y in range(H):
        c = int(34 + 22 * (1 - abs(y - H / 2) / (H / 2)))
        d.line((0, y, W, y), fill=(c, c + 3, c + 10))
    d.rounded_rectangle((90, 300, W - 90, 980), radius=40, outline=(120, 128, 145), width=4)
    d.text((W // 2, 380), f'CENA {cena} · {tipo}', font=f('DMSans-Bold.ttf', 40), fill=(196, 160, 96), anchor='mm')
    y = 480
    for linha in titulo.split('\n'):
        d.text((W // 2, y), linha, font=f('DMSans-Bold.ttf', 60), fill=(235, 235, 240), anchor='mm')
        y += 74
    y += 20
    for linha in detalhe.split('\n'):
        d.text((W // 2, y), linha, font=f('DMSans-SemiBold.ttf', 36), fill=(175, 180, 192), anchor='mm')
        y += 50
    d.text((W // 2, 1660), 'provisório · substituir pela gravação', font=f('DMSans-SemiBold.ttf', 30),
           fill=(130, 135, 150), anchor='mm')
    im.save(os.path.join(R, nome))
    return 'recursos/' + nome


def comparacao():
    """B3: Pessoa A × Pessoa B (sem porcentagens; ilustrativo, com fontes)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((70, 420, W - 70, 1195), radius=36, fill=(10, 18, 36, 215))
    fb, fs, fn = f('DMSans-Bold.ttf', 50), f('DMSans-SemiBold.ttf', 38), f('DMSans-SemiBold.ttf', 25)
    for k, (rot, pct) in enumerate([('Pessoa A', 0.78), ('Pessoa B', 0.55)]):
        y = 540 + k * 230
        d.text((130, y), rot, font=fb, fill='white', anchor='lm')
        x0, x1 = 130, W - 130
        xm = x0 + (x1 - x0) * pct
        d.rounded_rectangle((x0, y + 50, xm - 8, y + 140), radius=20, fill=OURO)
        d.rounded_rectangle((xm + 8, y + 50, x1, y + 140), radius=20, fill=AZUL)
    d.rounded_rectangle((180, 1025, 214, 1055), radius=6, fill=OURO)
    d.text((230, 1040), 'gordura', font=fs, fill=OURO, anchor='lm')
    d.rounded_rectangle((560, 1025, 594, 1055), radius=6, fill=AZUL)
    d.text((610, 1040), 'massa magra', font=fs, fill=AZUL, anchor='lm')
    d.text((W // 2, 1105), 'Ilustrativo. Varia entre estudos e entre pessoas.', font=fn, fill=(255, 255, 255, 190), anchor='mm')
    d.text((W // 2, 1135), 'Fontes: STEP 1 (NEJM 2021) · SURMOUNT-1 (NEJM 2022)', font=fn,
           fill=(255, 255, 255, 190), anchor='mm')
    d.text((W // 2, 1165), 'Neeland et al. (Diabetes Obes Metab 2024)', font=fn, fill=(255, 255, 255, 190), anchor='mm')
    im.save(os.path.join(R, 'b3-comparacao.png'))
    return 'recursos/b3-comparacao.png'


# ------------------------------------------------------------------ recursos
g('sfx', R)
g('trilha', os.path.join(R, 'trilha-teste.wav'), '--dur', '58')
g('barra', os.path.join(R, 'b1-barra.mov'), '--dur', '6', '--rotulo', '−10 kg', '--a', 'GORDURA',
  '--b', 'MASSA MAGRA', '--pct', '0.62', '--nota', 'Representação ilustrativa', '--cor-b', AZUL)
g('cinetico', os.path.join(R, 'g1-medicamentos.mov'), '--dur', '3.6', '--texto', 'SEMAGLUTIDA TIRZEPATIDA',
  '--tamanho', '104', '--passo', '0.45')
for i, p in enumerate(['FORÇA', 'METABOLISMO', 'AUTONOMIA']):
    g('cinetico', os.path.join(R, f'g1-{i}.mov'), '--dur', '1.6', '--texto', p, '--tamanho', '130',
      '--destaque', p)
g('cinetico', os.path.join(R, 'g1-final.mov'), '--dur', '2.2', '--texto', 'NÃO É PERDER VOCÊ', '--tamanho', '128',
  '--passo', '0.22', '--destaque', 'VOCÊ')
g('checklist', os.path.join(R, 'g6-pilares.mov'), '--dur', '8.6', '--itens',
  'Proteína certa pra você|Treino de força|Composição corporal')
g('card', os.path.join(R, 'card-final.mp4'), '--dur', '2.0', '--marca', 'Excellence Health',
  '--nome', 'Dr. Fernando Bernardes', '--registro', 'CRM-GO 9372',
  '--linha', 'Medicamentos só com prescrição|e acompanhamento médico.')

C = {
    1: cartao('c01.png', 1, 'Balança digital\n−10,0 kg + confete', 'close extremo, push-in\n(IA ou gravação própria)', 'B-ROLL J4 + C1'),
    2: cartao('c02.png', 2, 'Quadro congela e corta para\nDr. Fernando, plano próximo', 'push-in 10% · sobrancelha erguida', 'GRAVAÇÃO H5 + J2'),
    3: cartao('c03.png', 3, 'Dr. Fernando\nplano médio', '"?" dourado flutua ao lado do ombro', 'GRAVAÇÃO F3'),
    4: cartao('c04.png', 4, 'Dr. Fernando à esquerda\nsilhueta B2 à direita', 'aponta cada camada: gordura,\nmúsculo, água, osso', 'GRAVAÇÃO F7 + B2'),
    5: cartao('c05.png', 5, 'Dr. Fernando "parte"\na barra com as mãos', 'barra animada por cima (abaixo)', 'GRAVAÇÃO F7 + G4'),
    52: cartao('c05b.png', 5, 'Fibras musculares 3D', 'câmera entra no bloco de massa magra', 'ANIMAÇÃO A2 (IA)'),
    6: cartao('c06.png', 6, 'Mão com caneta\naplicadora genérica', 'sem marca, sobre bancada clara', 'B-ROLL D'),
    81: cartao('c08a.png', 8, 'Mulher 50+ sobe escada\ncom sacolas', 'corte na batida', 'B-ROLL D5'),
    82: cartao('c08b.png', 8, 'Levanta da cadeira\ncom firmeza', 'corte na batida', 'B-ROLL D5'),
    83: cartao('c08c.png', 8, 'Brincando com criança\nno chão', 'corte na batida', 'B-ROLL D5'),
    7: cartao('c07.png', 7, 'Fundo neutro desfocado', 'infográfico B3 em destaque', 'FUNDO'),
    9: cartao('c09.png', 9, 'Close: conta "três"\ncom os dedos', 'punch-in 12% · riser', 'GRAVAÇÃO'),
    10: cartao('c10.png', 10, 'Prato visto de cima', 'proteína + salada', 'B-ROLL D2'),
    11: cartao('c11.png', 11, 'Agachamento com halteres', 'técnica correta', 'B-ROLL D1'),
    12: cartao('c12.png', 12, 'Tela real do app\nExcellence Health', 'composição corporal · perfil demo', 'TELA E4'),
    13: cartao('c13.png', 13, 'Dr. Fernando\nplano médio, dolly-in', 'tom mais baixo, trilha cai', 'GRAVAÇÃO'),
    14: cartao('c14.png', 14, 'Dr. Fernando + Dra. Carol\nno consultório', 'conversa real sobre relatório', 'GRAVAÇÃO D4'),
    15: cartao('c15.png', 15, 'Close final\nolhando a câmera', 'silêncio antes de "você"', 'GRAVAÇÃO'),
}
b3 = comparacao()

# ------------------------------------------------------------------ linha do tempo
def cam(arq, a, b, **kw):
    return dict(arquivo=arq, inicio=a, fim=b, fade=kw.pop('fade', 0.0), **kw)

camadas = [
    cam(C[1], 0, 1.6), cam(C[2], 1.6, 3.6), cam(C[3], 3.6, 7.4), cam(C[4], 7.4, 11.6),
    cam(C[5], 11.6, 15.6), cam(C[52], 15.6, 17.6), cam(C[6], 17.6, 21.2), cam(C[7], 21.2, 24.8),
    cam(C[81], 24.8, 26.4), cam(C[82], 26.4, 28.0), cam(C[83], 28.0, 29.8), cam(C[9], 29.8, 32.0),
    cam(C[10], 32.0, 34.6), cam(C[11], 34.6, 37.0), cam(C[12], 37.0, 40.6), cam(C[13], 40.6, 45.2),
    cam(C[14], 45.2, 50.6), cam(C[15], 50.6, 53.4),
    # grafismos (por cima)
    cam('recursos/b1-barra.mov', 11.8, 15.6, fade=0.15),
    cam('recursos/g1-medicamentos.mov', 17.7, 21.1, fade=0.1),
    cam(b3, 21.3, 24.7, fade=0.2),
    cam('recursos/g1-0.mov', 24.9, 26.4, fade=0.05), cam('recursos/g1-1.mov', 26.5, 28.0, fade=0.05),
    cam('recursos/g1-2.mov', 28.1, 29.7, fade=0.05),
    cam('recursos/g6-pilares.mov', 32.0, 40.5, fade=0.15),
    cam('recursos/g1-final.mov', 52.1, 53.4, fade=0.05),
    cam('recursos/card-final.mp4', 53.4, 55.4, fade=0.2),
]

falas = [
    (0.3, 1.5, 'Você perdeu dez quilos.'), (1.9, 3.5, 'Mas já parou pra pensar no que realmente perdeu?'),
    (3.6, 7.3, 'A balança não mente. Mas ela também não conta a história inteira.'),
    (7.4, 11.5, 'O seu peso é a soma de tudo: gordura, músculo, água, osso.'),
    (11.6, 17.4, 'Quando você emagrece, nem tudo o que sai é gordura. Uma parte é massa magra, e o músculo está nela.'),
    (17.6, 24.6, 'Com semaglutida e tirzepatida, a perda de peso pode ser grande. E a parte que vem da massa magra varia muito de pessoa pra pessoa.'),
    (24.8, 29.6, 'E músculo não é só estética. É força, é metabolismo, é autonomia pra envelhecer bem.'),
    (29.8, 31.8, 'Então, três coisas não podem faltar.'), (32.0, 34.4, 'Proteína na quantidade certa pra você.'),
    (34.6, 36.8, 'Treino de força, com regularidade.'), (37.0, 40.4, 'E avaliação da composição corporal, não só da balança.'),
    (40.6, 45.0, 'O remédio ajuda a perder peso. O acompanhamento cuida pra que seja a perda certa.'),
    (45.2, 50.4, 'No Excellence Health, médico e nutricionista acompanham juntos o que você perde e o que você preserva.'),
    (50.6, 52.0, 'Porque emagrecer é perder gordura.'),
]
palavras = []
for a, b, txt in falas:
    ws = txt.split()
    passo = (b - a) / len(ws)
    for i, w in enumerate(ws):
        palavras.append({'w': w, 'start': round(a + i * passo, 3), 'end': round(a + (i + 0.9) * passo, 3)})

projeto = {
    '_nota': 'Animatic do Reel 001 v2: tempos estimados pelo roteiro; trocar cartões pelas gravações.',
    'duracao': 55.4, 'fundo': NAVY,
    'palavras': palavras, 'palavras_no_tempo_do_bruto': False,
    'destaques': ['quilos', 'realmente', 'inteira', 'músculo', 'gordura', 'magra', 'pessoa', 'força',
                  'metabolismo', 'autonomia', 'proteína', 'treino', 'composição', 'certa', 'juntos', 'preserva'],
    'estilo_legenda': {'palavras_por_tela': 3, 'y': 1340, 'tamanho': 72, 'destaque': OURO},
    'textos': [
        {'texto': '−10 kg', 'inicio': 0.2, 'fim': 1.6, 'y': 820, 'tamanho': 190, 'animacao': 'slam', 'cor': OURO},
        {'texto': '?', 'inicio': 5.6, 'fim': 7.4, 'x': 860, 'y': 640, 'tamanho': 220, 'animacao': 'pop', 'cor': OURO},
        {'texto': '3 COISAS', 'inicio': 30.0, 'fim': 31.9, 'y': 800, 'tamanho': 150, 'animacao': 'slam', 'cor': OURO},
    ],
    'camadas': camadas,
    'sfx': [{'arquivo': 'recursos/tique.wav', 't': t, 'vol': 0.5} for t in (0.1, 0.35, 0.6, 0.85, 7.6, 8.6, 9.6, 10.6, 21.4, 22.6)]
    + [{'arquivo': 'recursos/pop.wav', 't': t, 'vol': 0.5} for t in (1.2, 5.6, 32.0, 34.6, 37.0)]
    + [{'arquivo': 'recursos/whoosh.wav', 't': t, 'vol': 0.45} for t in (1.6, 13.0, 17.6)]
    + [{'arquivo': 'recursos/impacto.wav', 't': t, 'vol': 0.7} for t in (0.2, 16.8, 24.9, 26.5, 28.1, 52.1)]
    + [{'arquivo': 'recursos/riser.wav', 't': 29.9, 'vol': 0.5}],
    'trilha': {'arquivo': 'recursos/trilha-teste.wav', 'vol': 0.35, 'ducking': False},
    'audio': {'limpeza': False, 'lufs': -14},
    'cor': {'contraste': 1.0, 'saturacao': 1.0},
    'saida': 'saida/reel001-v2-animatic.mp4',
}
json.dump(projeto, open(os.path.join(AQUI, 'animatic.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
args = [sys.executable, os.path.join(MOTOR, 'montar.py'), os.path.join(AQUI, 'animatic.json')]
if '--final' not in sys.argv:
    args.append('--previa')
subprocess.run(args, check=True)
