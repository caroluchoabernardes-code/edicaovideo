"""Testes da v6: keyframes, efeitos, transições, reenquadramento por rastreio, máscaras, LUTs,
emojis, texto digitado, sons de humor, visão local, biblioteca de técnicas v2 e Modo B.

Tudo com material sintético. Os testes que precisam dos modelos locais (Whisper, YOLOS, MODNet)
rodam só quando os modelos já estão baixados (no CI ficam como "pulados", com o motivo).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOTOR = os.path.join(SKILL, 'motor')
RAIZ = os.path.dirname(os.path.dirname(SKILL))
MODELOS = os.path.join(RAIZ, 'data', 'models')
sys.path.insert(0, MOTOR)
PY = sys.executable


def sh(*cmd, ok=True, timeout=900, cwd=None):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=cwd)
    if ok and r.returncode != 0:
        raise AssertionError(f'falhou: {" ".join(map(str, cmd))}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}')
    return r


def probe(path):
    return json.loads(sh('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path).stdout)


def luma_media(video, t, x0=0.0, x1=1.0):
    """Luminância média (0-255) de uma faixa horizontal do quadro no tempo t."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', video, '-frames:v', '1', '-vf',
                        f'crop=iw*{x1 - x0}:ih:iw*{x0}:0,scale=32:32,format=gray', '-f', 'rawvideo', '-'],
                       capture_output=True, check=True)
    return sum(r.stdout) / len(r.stdout)


def modelo_local(nome):
    return os.path.isdir(os.path.join(MODELOS, nome)) and shutil.which('node') and os.path.isdir(
        os.path.join(RAIZ, 'node_modules', '@huggingface', 'transformers'))


class Keyframes(unittest.TestCase):
    def test_interpolacao_suave_e_linear(self):
        import keyframes as K
        e = K.expr([[0, 1], [1, 2], [2, -1]])
        self.assertEqual([round(K.valor(e, t), 3) for t in (-1, 0, 0.5, 1, 1.5, 2, 3)],
                         [1.0, 1.0, 1.5, 2.0, 0.5, -1.0, -1.0])
        self.assertAlmostEqual(K.valor(K.expr([[0, 0], [1, 10]], suave=False, desloc=0.5), 0.25), 7.5)
        self.assertEqual(K.expr([[3, 0.7]]), '0.7')
        muitos = K.expr([[i / 3, i % 5] for i in range(90)])  # 90 pontos, sem aninhamento
        self.assertEqual(muitos.count('if('), 0)

    def test_efeito_desconhecido_da_erro(self):
        import montar
        with self.assertRaises(ValueError):
            montar.efeitos_filtros([{'tipo': 'explodir', 'inicio': 0, 'fim': 1}])
        f = ' '.join(montar.efeitos_filtros([{'tipo': 'soco', 'inicio': 0.5, 'fim': 0.8},
                                             {'tipo': 'tremor', 'inicio': 1, 'fim': 1.4},
                                             {'tipo': 'flash', 'inicio': 2, 'fim': 2.2},
                                             {'tipo': 'glitch', 'inicio': 3, 'fim': 3.2},
                                             {'tipo': 'pb', 'inicio': 4, 'fim': 4.5}]))
        for k in ('scale=', 'crop=', 'eq=brightness', 'rgbashift', 'hue=s=0'):
            self.assertIn(k, f)


class LUTs(unittest.TestCase):
    def test_biblioteca_gerada_e_valida(self):
        import luts
        tmp = tempfile.mkdtemp()
        try:
            nomes = luts.gerar(tmp)
            self.assertGreaterEqual(len(nomes), 7)
            for n in nomes:
                L = open(os.path.join(tmp, n + '.cube')).read().split('\n')
                self.assertEqual(L[1], f'LUT_3D_SIZE {luts.N}')
                vals = [float(x) for l in L[4:] if l for x in l.split()]
                self.assertEqual(len(vals), 3 * luts.N ** 3)
                self.assertTrue(all(0 <= v <= 1 for v in vals))
            r, g, b = luts.clinico_limpo(0.5, 0.5, 0.5)  # cinza médio continua neutro
            self.assertLess(max(abs(r - g), abs(b - g)), 0.03)
            self.assertTrue(os.path.isfile(os.path.join(tmp, 'LEIA-ME.md')))
        finally:
            shutil.rmtree(tmp)

    def test_biblioteca_da_skill_existe(self):
        pasta = os.path.join(SKILL, 'biblioteca-recursos', 'luts')
        self.assertTrue(os.path.isfile(os.path.join(pasta, 'vlog-luminoso.cube')))
        self.assertTrue(os.path.isfile(os.path.join(pasta, 'receita-apetitosa.cube')))


class GrafismosV6(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='teste-graf-')
        g = os.path.join(MOTOR, 'graficos.py')
        sh(PY, g, 'emoji', os.path.join(cls.tmp, 'pop.mov'), '--emoji', '😂', '--anim', 'pop', '--dur', '1')
        sh(PY, g, 'emoji', os.path.join(cls.tmp, 'chuva.mov'), '--emoji', '🥑|🍓', '--anim', 'chuva', '--dur', '1.5')
        sh(PY, g, 'digitar', os.path.join(cls.tmp, 'dig.mov'), '--texto', 'eu às 6h da manhã', '--estilo', 'nota',
           '--dur', '1.5')
        sh(PY, g, 'sfx', os.path.join(cls.tmp, 'sons'))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def alfa_visivel(self, mov, t):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', mov, '-frames:v', '1', '-vf',
                            'alphaextract,scale=54:96', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                           capture_output=True, check=True)
        return sum(1 for b in r.stdout if b > 128) / len(r.stdout)

    def test_emoji_e_digitar_com_transparencia(self):
        for n, t in (('pop', 0.5), ('chuva', 1.0), ('dig', 1.2)):
            mov = os.path.join(self.tmp, n + '.mov')
            self.assertIn('a', probe(mov)['streams'][0]['pix_fmt'], n)
            cob = self.alfa_visivel(mov, t)
            self.assertGreater(cob, 0.002, f'{n}: nada visível')
            self.assertLess(cob, 0.6, f'{n}: fundo não está transparente')

    def test_emoji_inexistente_da_erro(self):
        import graficos
        with self.assertRaises(ValueError):
            graficos.emoji_img('\U000E0001', 100)

    def test_sons_de_humor(self):
        pasta = os.path.join(self.tmp, 'sons')
        for n in ('boing', 'ding', 'brilho', 'arranhao', 'apito-sobe', 'apito-desce', 'grave', 'erro', 'tcharam',
                  'digitacao', 'pulo', 'whoosh', 'impacto', 'pop'):
            arq = os.path.join(pasta, n + '.wav')
            self.assertTrue(os.path.isfile(arq), n)
            r = sh('ffmpeg', '-hide_banner', '-i', arq, '-af', 'volumedetect', '-f', 'null', '-')
            pico = float([l for l in r.stderr.split('\n') if 'max_volume' in l][0].split()[-2])
            self.assertGreater(pico, -30, f'{n} quase mudo')
            self.assertLessEqual(pico, 0.0)


class MotorV6(unittest.TestCase):
    """Render real com transição, efeitos, LUT, máscara, keyframes e reenquadramento por rastreio."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = d = tempfile.mkdtemp(prefix='teste-v6-')
        g = os.path.join(MOTOR, 'graficos.py')
        # fonte horizontal em degradê (esquerda escura → direita clara): mostra para onde a janela 9:16 foi
        sh('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "nullsrc=s=1920x1080:d=6:r=30,geq=lum='X/W*255':cb=128:cr=128",
           '-f', 'lavfi', '-i', "aevalsrc='0.3*sin(2*PI*220*t)':s=48000:d=6", '-c:v', 'libx264', '-pix_fmt',
           'yuv420p', '-c:a', 'aac', '-shortest', os.path.join(d, 'horiz.mp4'))
        json.dump({'pontos': [{'t': t / 2, 'x': 0.15 + 0.7 * t / 12, 'y': 0.3} for t in range(13)]},
                  open(os.path.join(d, 'rastreio.json'), 'w'))
        os.makedirs(os.path.join(d, 'rec'))
        sh(PY, g, 'emoji', os.path.join(d, 'rec', 'emoji.mov'), '--emoji', '😂', '--dur', '1.5')
        sh(PY, g, 'sfx', os.path.join(d, 'rec'))
        # 1) só rastreio: a janela anda da esquerda para a direita
        json.dump({'fonte': 'horiz.mp4', 'zoom_auto': False, 'trechos': [{'in': 0, 'out': 6, 'rastreio': 'rastreio.json'}],
                   'cor': {'contraste': 1.0, 'saturacao': 1.0}, 'saida': 'saida/rastreio.mp4'},
                  open(os.path.join(d, 'p1.json'), 'w'))
        sh(PY, os.path.join(MOTOR, 'montar.py'), os.path.join(d, 'p1.json'))
        # 2) tudo junto
        json.dump({
            'fonte': 'horiz.mp4', 'zoom_auto': False,
            'trechos': [{'in': 0, 'out': 2.5, 'rastreio': 'rastreio.json', 'transicao': {'tipo': 'circleopen', 'dur': 0.4}},
                        {'in': 3, 'out': 6, 'zoom_keys': [[0, 1.0], [0.5, 1.3], [2.5, 1.05]]}],
            'efeitos': [{'tipo': 'soco', 'inicio': 0.5, 'fim': 0.8}, {'tipo': 'tremor', 'inicio': 1.2, 'fim': 1.6},
                        {'tipo': 'flash', 'inicio': 2.0, 'fim': 2.3}, {'tipo': 'brilho', 'inicio': 3.0, 'fim': 3.5},
                        {'tipo': 'glitch', 'inicio': 3.6, 'fim': 3.9}, {'tipo': 'pb', 'inicio': 4.0, 'fim': 4.5}],
            'cor': {'lut': 'vlog-luminoso', 'balanco_auto': True, 'vibracao': 0.2},
            'camadas': [{'arquivo': 'rec/emoji.mov', 'inicio': 0.3, 'fim': 1.8, 'fade': 0,
                         'x_keys': [[0.3, -300], [0.8, 0], [1.8, 200]], 'y': 0},
                        {'arquivo': 'rec/emoji.mov', 'inicio': 2.6, 'fim': 4.1, 'fade': 0,
                         'mascara': {'tipo': 'circulo', 'dur': 0.5}, 'escala_keys': [[2.6, 0.6], [3.2, 1.0]]}],
            'sfx': [{'arquivo': 'rec/boing.wav', 't': 0.5}, {'arquivo': 'rec/arranhao.wav', 't': 1.2}],
            'audio': {'lufs': -14}, 'saida': 'saida/tudo.mp4'}, open(os.path.join(d, 'p2.json'), 'w'))
        sh(PY, os.path.join(MOTOR, 'montar.py'), os.path.join(d, 'p2.json'))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_reenquadramento_segue_o_rastreio(self):
        v = os.path.join(self.tmp, 'saida', 'rastreio.mp4')
        p = probe(v)
        vs = [s for s in p['streams'] if s['codec_type'] == 'video'][0]
        self.assertEqual((vs['width'], vs['height']), (1080, 1920))
        ini, fim = luma_media(v, 0.3), luma_media(v, 5.6)
        self.assertGreater(fim - ini, 60, f'a janela não acompanhou o sujeito (luma {ini:.0f} → {fim:.0f})')

    def test_transicao_encurta_e_tudo_renderiza(self):
        v = os.path.join(self.tmp, 'saida', 'tudo.mp4')
        dur = float(probe(v)['format']['duration'])
        self.assertAlmostEqual(dur, 2.5 + 3.0 - 0.4, delta=0.1)
        filtro = open(os.path.join(self.tmp, 'trabalho', 'filtro.txt'), encoding='utf-8').read()
        for k in ('xfade=transition=circleopen', 'acrossfade', 'lut3d=', 'grayworld', 'vibrance', 'rgbashift',
                  "geq=", 'eq=brightness', 'clip(', 'eval=frame'):
            self.assertIn(k, filtro, k)

    def test_pb_e_flash_aparecem_no_video(self):
        v = os.path.join(self.tmp, 'saida', 'tudo.mp4')

        def sat(t):
            r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', v, '-frames:v', '1', '-vf',
                                'crop=iw:ih/3:0:ih*2/3,scale=32:16,format=rgb24', '-f', 'rawvideo', '-'],
                               capture_output=True, check=True)
            px = r.stdout
            return sum(max(px[i:i + 3]) - min(px[i:i + 3]) for i in range(0, len(px), 3)) / (len(px) / 3)
        self.assertLess(sat(4.25), 1.5, 'trecho "pb" ainda colorido')
        self.assertGreater(sat(4.8), sat(4.25) + 1, 'LUT não coloriu fora do trecho pb')
        self.assertGreater(luma_media(v, 2.02), luma_media(v, 1.9) + 15, 'flash não clareou')

    def test_lut_inexistente_da_erro_claro(self):
        proj = json.load(open(os.path.join(self.tmp, 'p1.json')))
        proj['cor'] = {'lut': 'nao-existe'}
        json.dump(proj, open(os.path.join(self.tmp, 'p3.json'), 'w'))
        r = sh(PY, os.path.join(MOTOR, 'montar.py'), os.path.join(self.tmp, 'p3.json'), ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('LUT não encontrada', r.stderr)


class VisaoLocal(unittest.TestCase):
    def test_escolha_do_sujeito_e_suavizacao(self):
        import visao
        q = [{'pessoas': [{'score': 0.9, 'xmin': 10, 'ymin': 10, 'xmax': 110, 'ymax': 310},
                          {'score': 0.9, 'xmin': 300, 'ymin': 100, 'xmax': 330, 'ymax': 160}]},
             {'pessoas': []},
             {'pessoas': [{'score': 0.8, 'xmin': 20, 'ymin': 10, 'xmax': 120, 'ymax': 310}]}]
        s = visao.escolher_sujeito(q, 480, 854)
        self.assertAlmostEqual(s[0][0], 60 / 480, places=3)  # o maior, não o pequeno
        self.assertIsNone(s[1])
        xs = visao.suavizar([0.1, None, 0.9, 0.9, 0.9], janela=1, passo_max=0.2)
        self.assertEqual(len(xs), 5)
        self.assertTrue(all(abs(b - a) <= 0.2 + 1e-9 for a, b in zip(xs, xs[1:])), xs)
        self.assertAlmostEqual(xs[1], 0.1 + 0.0, places=6)  # lacuna preenchida com o último valor

    def test_contorno_de_figurinha(self):
        import visao
        from PIL import Image, ImageDraw
        im = Image.new('RGBA', (100, 100), (0, 0, 0, 0))
        ImageDraw.Draw(im).ellipse([30, 30, 70, 70], fill=(200, 30, 30, 255))
        out = visao.contorno(im, 6)
        self.assertGreater(out.width, 100)
        borda = out.getpixel((out.width // 2, 30 + 12 - 4))
        self.assertEqual(borda[:3], (255, 255, 255))

    @unittest.skipUnless(modelo_local('Xenova/modnet'), 'modelo MODNet não baixado nesta máquina')
    def test_recorte_com_modelo_local(self):
        import visao
        from PIL import Image
        tmp = tempfile.mkdtemp()
        try:
            src = os.path.join(tmp, 'f.png')
            sh('ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc2=s=480x640', '-frames:v', '1', src)
            out = visao.recortar(src, os.path.join(tmp, 'r.png'), 0)
            im = Image.open(out)
            self.assertEqual((im.mode, im.size), ('RGBA', (480, 640)))
        finally:
            shutil.rmtree(tmp)


class TranscricaoLocal(unittest.TestCase):
    def test_arquivo_inexistente(self):
        import transcrever
        with self.assertRaises(RuntimeError):
            transcrever.transcrever('/nao/existe.mov', os.path.join(tempfile.gettempdir(), 'x.json'))

    @unittest.skipUnless(modelo_local('onnx-community/whisper-small_timestamped'), 'Whisper não baixado nesta máquina')
    def test_transcreve_formato_do_motor(self):
        import transcrever
        tmp = tempfile.mkdtemp()
        try:
            v = os.path.join(tmp, 'tom.mp4')
            sh('ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', "aevalsrc='0.2*sin(2*PI*440*t)':s=16000:d=3", v)
            d = transcrever.transcrever(v, os.path.join(tmp, 'p.json'))
            self.assertIn('words', d)
            self.assertIsInstance(d['words'], list)
        finally:
            shutil.rmtree(tmp)


class TecnicasV2(unittest.TestCase):
    def setUp(self):
        import tecnicas
        self.t = tecnicas
        self.d = {'versao': 2, 'tecnicas': []}

    def test_ficha_completa_e_ciclo_de_vida(self):
        t = self.t.propor(self.d, 'Caderno', 'micro-recompensa', 'papel + figurinha', 'listas de 3-5 itens',
                          'dra-carol', 'ref-001', 'F', hoje='2026-12-03', categoria='vlog-humor',
                          objetivo_narrativo='lista íntima', funcoes='lista,identificacao', emocao='afeto',
                          complexidade='baixa', ferramentas='visao.py|graficos.py', custo_estimado='R$ 0',
                          exemplos='a|b', quando_nao_usar='Dr. Fernando')
        for k in ('categoria', 'origem', 'objetivo_narrativo', 'momento_ideal', 'mecanismo_retencao', 'perfis',
                  'complexidade', 'ferramentas', 'custo_estimado', 'exemplos', 'quando_nao_usar', 'historico',
                  'desempenho'):
            self.assertIn(k, t)
        self.assertEqual(t['ferramentas'], ['visao.py', 'graficos.py'])
        with self.assertRaises(ValueError):  # não aprovada não entra em projeto
            self.t.registrar_uso(self.d, 'T-001', '002-x')
        self.t.aprovar(self.d, 'T-001', '2026-12-04')
        with self.assertRaises(ValueError):  # desempenho exige uso registrado
            self.t.registrar_desempenho(self.d, 'T-001', '002-x', 'alcance=100')
        self.t.registrar_uso(self.d, 'T-001', '002-x', '0-1,5 s')
        with self.assertRaises(ValueError):
            self.t.registrar_desempenho(self.d, 'T-001', '002-x', 'alcance=muito')
        self.t.registrar_desempenho(self.d, 'T-001', '002-x', 'alcance=1000,retencao_3s=0.7')
        self.assertIn('alcance média 1e+03', self.t.resumo_desempenho(t))
        md = self.t.gerar_md(self.d)
        self.assertIn('Quando NÃO usar', md)
        self.assertIn('Desempenho real pós-publicação', md)

    def test_validacoes(self):
        with self.assertRaises(ValueError):
            self.t.propor(self.d, 'X', 'm', 'c', 'q', 'dra-carol', 'o', categoria='inexistente')
        with self.assertRaises(ValueError):
            self.t.propor(self.d, 'Y', 'm', 'c', 'q', 'dra-carol', 'o', complexidade='enorme')
        self.assertEqual(len(self.t.CATEGORIAS), 6)

    def test_migracao_v1(self):
        tmp = tempfile.mkdtemp()
        try:
            arq = os.path.join(tmp, 't.json')
            json.dump({'versao': 1, 'tecnicas': [{'codigo': 'T-001', 'nome': 'a', 'mecanismo': 'm', 'como_aplicar': 'c',
                                                  'quando_usar': 'q', 'perfis': ['dra-carol'], 'origem': 'o',
                                                  'grupo': None, 'status': 'aprovada', 'proposta_em': 'x',
                                                  'aprovada_em': 'y'}]}, open(arq, 'w'))
            d = self.t.carregar(arq)
            self.assertEqual(d['versao'], 2)
            self.assertEqual(d['tecnicas'][0]['historico'], [])
            self.assertIn('Mecanismo de retenção:** m', '\n'.join(self.t.ficha_md(d['tecnicas'][0])))
        finally:
            shutil.rmtree(tmp)

    def test_biblioteca_real_tem_propostas_das_referencias(self):
        d = self.t.carregar()
        props = [t for t in d['tecnicas'] if t['origem'].startswith('ref-00')]
        self.assertGreaterEqual(len(props), 5)
        self.assertTrue(all(t['status'] == 'proposta' for t in props), 'nada pode ser aprovado sem a Dra. Carol')
        self.assertTrue(all(t.get('quando_nao_usar') and t.get('ferramentas') for t in props))

    def test_analise_de_referencia_nao_conta_como_uso(self):
        tmp = tempfile.mkdtemp()
        try:
            for n, cods in (('001-a', 'C9'), ('002-b', 'C9'), ('ref-003-c', 'C9'), ('ref-004-d', 'C9 | «A1…J6»')):
                os.makedirs(os.path.join(tmp, n))
                open(os.path.join(tmp, n, 'x.md'), 'w').write(cods)
            u = self.t.uso_por_projeto(tmp, so_producao=True)
            self.assertEqual(list(u), ['001-a', '002-b'])
            self.assertNotIn('A1', self.t.uso_por_projeto(tmp)['ref-004-d'])
        finally:
            shutil.rmtree(tmp)


class ModoB(unittest.TestCase):
    ROTEIRO = """# Panqueca
## Roteiro
Eu às 6h da manhã tentando fazer café com duas crianças pedindo tudo 😂
Você já sentiu que não dá tempo de comer direito de manhã?
Os ingredientes: 1 banana, 2 ovos e aveia. Misture tudo.
Mas o segredo é a frigideira bem quente.
Uma porção dessas tem cerca de 12 g de proteína.
O João Vitor aprovou na primeira mordida.
Salva essa receita e manda pra quem vive correndo de manhã.
## Storyboard
| 1 | J5 |
"""

    def setUp(self):
        import criativo
        self.c = criativo
        self.tmp = tempfile.mkdtemp()
        self.vazio = os.path.join(self.tmp, 'projetos')
        os.makedirs(self.vazio)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def plano(self, texto=None, perfil='dra-carol', estilo='receita', dados=None):
        return self.c.planejar(texto or self.ROTEIRO, perfil, estilo, dados=dados or {'tecnicas': []},
                               pasta_projetos=self.vazio)

    def test_funcoes_narrativas(self):
        p = self.plano()
        self.assertEqual([b['funcao'] for b in p['batidas']],
                         ['gancho', 'identificacao', 'demonstracao', 'virada', 'dado', 'emocao', 'cta'])
        self.assertTrue(all(b['porque'] and b['emocao'] for b in p['batidas']))

    def test_lista_anunciada_e_secao_teleprompter(self):
        txt = "## Teleprompter\nComeça assim.\nEntão, três coisas não podem faltar.\nProteína.\nTreino de força.\nSono.\nFim da conversa, e é isso."
        f = [b['funcao'] for b in self.plano(txt, 'dr-fernando', None)['batidas']]
        self.assertEqual(f[1:5], ['lista', 'lista', 'lista', 'lista'])
        self.assertEqual(f[-1], 'encerramento')

    def test_respeita_limites_e_so_usa_tecnica_aprovada(self):
        dados = {'tecnicas': [
            {'codigo': 'T-001', 'nome': 'a', 'status': 'proposta', 'perfis': ['dra-carol'], 'funcoes': ['gancho']},
            {'codigo': 'T-002', 'nome': 'b', 'status': 'aprovada', 'perfis': ['dra-carol'], 'funcoes': ['humor', 'gancho']}]}
        p = self.plano(dados=dados)
        self.assertIn('T-002', p['codigos'])
        self.assertNotIn('T-001', p['codigos'])
        for g, lim in {'F': 2, 'G': 3, 'H': 1, 'J': 1}.items():
            self.assertLessEqual(len([c for c in p['codigos'] if c.startswith(g)]), lim)
        md = self.c.plano_md(p)
        self.assertIn('| # | Fala | Função |', md)

    def test_sem_tecnica_aprovada_sugere_ideia_nova(self):
        p = self.plano()
        self.assertTrue(any(b['ideia_nova'] for b in p['batidas']))

    def test_perfil_invalido(self):
        with self.assertRaises(ValueError):
            self.plano(perfil='outro')


if __name__ == '__main__':
    unittest.main(verbosity=2)
