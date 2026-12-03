"""Testes automatizados da skill excellence-reels-studio.

Rodar (na raiz da skill):  python3 -m unittest discover -s tests -v
ou:                        bash tests/rodar.sh

Usam vídeos sintéticos gerados pelo ffmpeg (nada da internet, nenhum dado de paciente).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOTOR = os.path.join(SKILL, 'motor')
sys.path.insert(0, MOTOR)
PY = sys.executable


def sh(*cmd, ok=True, timeout=600):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=timeout)
    if ok and r.returncode != 0:
        raise AssertionError(f'falhou ({r.returncode}): {" ".join(map(str, cmd))[:200]}\n{r.stdout[-800:]}\n{r.stderr[-1500:]}')
    return r


def probe(path):
    r = sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=width,height,codec_type,pix_fmt,r_frame_rate',
           '-of', 'json', path)
    return json.loads(r.stdout)


def tem_playwright():
    return subprocess.run(['node', '-e', "require('playwright')"], capture_output=True).returncode == 0


class Estrutura(unittest.TestCase):
    """A skill está completa e coerente (arquivos citados existem, regras-chave presentes)."""

    def test_frontmatter_skill(self):
        txt = open(os.path.join(SKILL, 'SKILL.md'), encoding='utf-8').read()
        m = re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: >\n(.+?)\n---\n', txt, re.S)
        self.assertIsNotNone(m, 'frontmatter do SKILL.md inválido')
        self.assertEqual(m.group(1), 'excellence-reels-studio')
        self.assertLess(len(m.group(2)), 1024, 'descrição longa demais para o carregador de skills')

    def test_caminhos_citados_existem(self):
        txt = open(os.path.join(SKILL, 'SKILL.md'), encoding='utf-8').read()
        citados = set(re.findall(r'`((?:perfis|fluxos|references|templates|motor|modalidades|biblioteca-recursos|marcas-oficiais)/[^`*<>]+?)`', txt))
        self.assertTrue(citados)
        faltando = [c for c in citados if not os.path.exists(os.path.join(SKILL, c.split(' ')[0]))]
        self.assertEqual(faltando, [], f'citados no SKILL.md e inexistentes: {faltando}')

    def test_quatro_perfis(self):
        for p in ('dr-fernando', 'dra-carol', 'excellence-health', 'ligdoctor-nutri'):
            self.assertTrue(os.path.isfile(os.path.join(SKILL, 'perfis', f'{p}.md')), p)

    def test_regras_inegociaveis(self):
        dr = open(os.path.join(SKILL, 'perfis', 'dr-fernando.md'), encoding='utf-8').read()
        self.assertIn('CRM-GO 9372', dr)
        comp = open(os.path.join(SKILL, 'references', 'compliance-saude.md'), encoding='utf-8').read()
        self.assertIn('preço nunca aparece', comp)
        self.assertIn('Medicina Integrativa', comp)

    def test_codigos_da_biblioteca_unicos(self):
        txt = open(os.path.join(SKILL, 'biblioteca-recursos', 'recursos.md'), encoding='utf-8').read()
        cods = re.findall(r'^\|\s*([A-J]\d{1,2})\s*\|', txt, re.M)
        self.assertGreater(len(cods), 50)
        self.assertEqual(len(cods), len(set(cods)), 'código de recurso repetido')

    def test_modelo_dos_10_entregaveis(self):
        txt = open(os.path.join(SKILL, 'templates', 'pacote-referencia.md'), encoding='utf-8').read()
        secoes = re.findall(r'^## (\d+)\. ', txt, re.M)
        self.assertEqual(secoes, [str(i) for i in range(1, 11)])

    def test_nenhuma_logo_nao_aprovada(self):
        imgs = []
        for raiz, _, arqs in os.walk(os.path.join(SKILL, 'marcas-oficiais')):
            imgs += [a for a in arqs if a.lower().endswith(('.png', '.svg', '.jpg', '.ai', '.pdf'))]
        self.assertEqual(imgs, [], 'há arquivo de logo em marcas-oficiais sem aprovação registrada')


class Compliance(unittest.TestCase):
    def setUp(self):
        from compliance import verificar
        self.v = verificar

    def niveis(self, texto, perfil):
        return [(n, m) for n, _, m, _ in self.v(texto, perfil)]

    def test_texto_limpo_passa(self):
        t = ('Com semaglutida, sempre com prescrição e acompanhamento médico, a perda varia.\n'
             'Dr. Fernando Bernardes · CRM-GO 9372')
        self.assertEqual([n for n, _ in self.niveis(t, 'dr-fernando') if n == 'FALHA'], [])

    def test_promessa_prazo_marca(self):
        t = 'Perca 10 kg em 30 dias com Ozempic, resultado garantido. CRM-GO 9372'
        falhas = [m for n, m in self.niveis(t, 'dr-fernando') if n == 'FALHA']
        self.assertTrue(any('prazo' in m for m in falhas))
        self.assertTrue(any('garantia' in m for m in falhas))
        self.assertTrue(any('ozempic' in m for m in falhas))

    def test_preco_excellence_health(self):
        self.assertTrue(any(n == 'FALHA' for n, _ in self.niveis('Plano por R$ 450 por mês', 'excellence-health')))
        self.assertFalse(any('preço' in m for _, m in self.niveis('Plano por R$ 450 por mês', 'ligdoctor-nutri')))

    def test_especialidade_dr_fernando(self):
        r = self.niveis('Dr. Fernando · Medicina Integrativa · CRM-GO 9372', 'dr-fernando')
        self.assertTrue(any(n == 'FALHA' and 'especialidade' in m for n, m in r))
        r = self.niveis('Assinatura sem RQE e sem especialidade. CRM-GO 9372', 'dr-fernando')
        self.assertFalse(any(n == 'FALHA' for n, _ in r), 'linha que proíbe o termo não deve reprovar')

    def test_crm_ausente_e_medicamento_sem_prescricao(self):
        r = self.niveis('A tirzepatida reduz o apetite.', 'dr-fernando')
        self.assertTrue(any('CRM' in m for _, m in r))
        self.assertTrue(any('prescrição' in m for _, m in r))

    def test_nutricionista_nao_prescreve(self):
        r = self.niveis('Eu prescrevo a caneta para minhas pacientes. CRN-GO 20832', 'dra-carol')
        self.assertTrue(any('nutricionista' in m for _, m in r))

    def test_reel001_aprovado_passa(self):
        txt = open(os.path.join(SKILL, 'projetos', '001-perdeu-peso-ou-musculo', 'roteiro-storyboard-v2.md'),
                   encoding='utf-8').read()
        self.assertEqual([x for x in self.v(txt, 'dr-fernando') if x[0] == 'FALHA'], [])


class Tecnicas(unittest.TestCase):
    def setUp(self):
        import tecnicas
        self.t = tecnicas
        self.tmp = tempfile.mkdtemp()
        self.json = os.path.join(self.tmp, 't.json')
        self.md = os.path.join(self.tmp, 't.md')
        self.proj = os.path.join(self.tmp, 'projetos')
        for i, cods in enumerate(['A2 G1 J4', 'A2 G1 B3', 'A2 J2 G1'], start=1):
            os.makedirs(os.path.join(self.proj, f'00{i}-x'))
            open(os.path.join(self.proj, f'00{i}-x', 'roteiro.md'), 'w').write(f'| 1 | {cods} |')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_ciclo_propor_aprovar_gerar_md(self):
        d = self.t.carregar(self.json)
        t = self.t.propor(d, 'Contradição visual', 'quebra a expectativa', 'mostrar o oposto do que a fala diz',
                          'ganchos', 'dr-fernando,dra-carol', 'ref-001', 'J', hoje='2026-12-03')
        self.assertEqual(t['codigo'], 'T-001')
        self.assertEqual(t['status'], 'proposta')
        with self.assertRaises(ValueError):
            self.t.propor(d, 'Contradição visual', 'x', 'x', 'x', 'dr-fernando', 'x')
        with self.assertRaises(ValueError):
            self.t.propor(d, 'Outra', 'x', 'x', 'x', 'perfil-inexistente', 'x')
        self.t.aprovar(d, 'T-001', '2026-12-04')
        self.t.salvar(d, self.json, self.md)
        d2 = self.t.carregar(self.json)
        self.assertEqual(d2['tecnicas'][0]['status'], 'aprovada')
        self.assertIn('Contradição visual', open(self.md, encoding='utf-8').read())

    def test_repeticao_e_limites(self):
        d = self.t.carregar(self.json)
        self.t.propor(d, 'X', 'm', 'c', 'q', 'dr-fernando', 'o')
        al = self.t.repeticao(['A2', 'G1', 'F1', 'F2', 'F3', 'Z9', 'T-001', 'T-099'], janela=3, pasta=self.proj,
                              validos={'A2', 'G1', 'F1', 'F2', 'F3'}, dados=d)
        txt = '\n'.join(al)
        self.assertIn('A2: usado nos últimos 3', txt)
        self.assertIn('G1: usado nos últimos 3', txt)
        self.assertIn('grupo F: 3', txt)
        self.assertIn('Z9: recurso não existe', txt)
        self.assertIn('T-001: técnica ainda não aprovada', txt)
        self.assertIn('T-099: técnica não existe', txt)

    def test_biblioteca_real_carrega(self):
        self.assertGreater(len(self.t.codigos_recursos()), 50)
        self.assertIn('tecnicas', self.t.carregar())


class MotorProducao(unittest.TestCase):
    """Render real: cortes de pausa, legendas, camadas, textos, sons, prévia, final e QC."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='teste-motor-')
        d = cls.tmp
        # "fala" sintética: tom com duas pausas (2,0-2,8 s e 5,0-5,9 s), vídeo vertical 1080x1920
        sh('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc2=size=1080x1920:rate=30:duration=8',
           '-f', 'lavfi', '-i',
           "aevalsrc='0.3*sin(2*PI*220*t)*(lt(t,2)+between(t,2.8,5)+gt(t,5.9))':s=48000:d=8",
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', os.path.join(d, 'bruto.mp4'))
        os.makedirs(os.path.join(d, 'rec'))
        sh(PY, os.path.join(MOTOR, 'graficos.py'), 'barra', os.path.join(d, 'rec', 'barra.mov'), '--rotulo', '−10 kg',
           '--pct', '0.6', '--dur', '2')
        sh(PY, os.path.join(MOTOR, 'graficos.py'), 'sfx', os.path.join(d, 'rec'))
        palavras = [{'w': w, 'start': round(0.2 + i * 0.45, 2), 'end': round(0.55 + i * 0.45, 2)}
                    for i, w in enumerate('a balança não conta a história inteira do músculo'.split())]
        json.dump(palavras, open(os.path.join(d, 'palavras.json'), 'w'))
        proj = {'fonte': 'bruto.mp4', 'cortar_pausas': {'limiar_db': -32, 'min': 0.35, 'folga': 0.08},
                'palavras_arquivo': 'palavras.json', 'palavras_no_tempo_do_bruto': True, 'destaques': ['músculo'],
                'textos': [{'texto': 'TESTE', 'inicio': 0.0, 'fim': 1.2, 'y': 500, 'tamanho': 120, 'animacao': 'slam'}],
                'camadas': [{'arquivo': 'rec/barra.mov', 'inicio': 1.0, 'fim': 3.0, 'fade': 0.15}],
                'sfx': [{'arquivo': 'rec/impacto.wav', 't': 1.0, 'vol': 0.5}],
                'audio': {'limpeza': True, 'lufs': -14}, 'saida': 'saida/teste.mp4'}
        cls.proj = os.path.join(d, 'projeto.json')
        json.dump(proj, open(cls.proj, 'w'), ensure_ascii=False)
        cls.r_previa = sh(PY, os.path.join(MOTOR, 'montar.py'), cls.proj, '--previa')
        cls.r_final = sh(PY, os.path.join(MOTOR, 'montar.py'), cls.proj)
        cls.final = os.path.join(d, 'saida', 'teste.mp4')
        cls.r_qc = sh(PY, os.path.join(MOTOR, 'qc.py'), cls.final, os.path.join(d, 'trabalho'), ok=False)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_grafismo_com_transparencia(self):
        p = probe(os.path.join(self.tmp, 'rec', 'barra.mov'))
        self.assertIn('a', p['streams'][0].get('pix_fmt', ''), 'grafismo sem canal alfa')

    def test_previa_gerada(self):
        p = probe(os.path.join(self.tmp, 'saida', 'teste-PREVIA.mp4'))
        v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]
        self.assertEqual((v['width'], v['height']), (540, 960))

    def test_final_1080x1920_e_pausas_cortadas(self):
        p = probe(self.final)
        v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]
        self.assertEqual((v['width'], v['height']), (1080, 1920))
        self.assertEqual(v['r_frame_rate'], '30/1')
        dur = float(p['format']['duration'])
        self.assertLess(dur, 7.2, f'pausas não foram cortadas (duração {dur})')
        self.assertGreater(dur, 5.5)

    def test_legendas_e_linha_do_tempo(self):
        ass = open(os.path.join(self.tmp, 'trabalho', 'legendas.ass'), encoding='utf-8').read()
        self.assertIn('músculo', ass.lower())
        self.assertTrue(os.path.isfile(os.path.join(self.tmp, 'trabalho', 'linha-do-tempo.json')))

    def test_qc_mede_e_reporta(self):
        rel = os.path.join(self.tmp, 'saida', 'teste-qc', 'relatorio-qc.md')
        self.assertTrue(os.path.isfile(rel), self.r_qc.stdout[-500:])
        txt = open(rel, encoding='utf-8').read()
        self.assertRegex(txt, r'Resultado automático: (APROVADO|APROVADO COM ALERTAS|REPROVADO)')
        linha_vol = [l for l in txt.split('\n') if 'LUFS' in l and l.startswith('|')][0]
        self.assertIn('OK', linha_vol, 'nivelamento de volume fora da meta')
        self.assertTrue(os.path.isfile(os.path.join(self.tmp, 'saida', 'teste-qc', 'folha-de-contato.jpg')))

    def test_alteracao_pontual(self):
        proj = json.load(open(self.proj))
        proj['textos'][0]['texto'] = 'ALTERADO'
        proj['saida'] = 'saida/alterado.mp4'
        json.dump(proj, open(self.proj, 'w'), ensure_ascii=False)
        sh(PY, os.path.join(MOTOR, 'montar.py'), self.proj, '--previa')
        filtro = open(os.path.join(self.tmp, 'trabalho', 'filtro.txt'), encoding='utf-8').read()
        self.assertTrue('ALTERADO' in filtro or 'ALTERADO' in open(
            os.path.join(self.tmp, 'trabalho', 'legendas.ass'), encoding='utf-8').read())


class AnaliseReferencia(unittest.TestCase):
    """Engenharia reversa: cortes, ritmo, gancho, áudio e criação do pacote."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='teste-ref-')
        partes = []
        for i, (cor, dur) in enumerate([('red', 1.0), ('blue', 1.5), ('green', 1.5), ('white', 2.0)]):
            a = os.path.join(cls.tmp, f'p{i}.mp4')
            sh('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c={cor}:s=360x640:r=30:d={dur}',
               '-f', 'lavfi', '-i', f'sine=f={300 + 100 * i}:d={dur}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
               '-c:a', 'aac', '-ar', '48000', '-shortest', a)
            partes.append(a)
        lista = os.path.join(cls.tmp, 'lista.txt')
        open(lista, 'w').write(''.join(f"file '{p}'\n" for p in partes))
        cls.video = os.path.join(cls.tmp, 'ref.mp4')
        sh('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-c', 'copy', cls.video)
        palavras = [{'w': w, 'start': i * 0.4, 'end': i * 0.4 + 0.35} for i, w in enumerate('você perdeu peso ou músculo'.split())]
        cls.tr = os.path.join(cls.tmp, 'palavras.json')
        json.dump({'words': palavras}, open(cls.tr, 'w'))
        cls.proj = os.path.join(cls.tmp, 'ref-001-teste')
        cls.r = sh(PY, os.path.join(MOTOR, 'referencia.py'), cls.video, cls.proj, '--transcricao', cls.tr)
        cls.m = json.load(open(os.path.join(cls.proj, 'analise', 'metricas.json'), encoding='utf-8'))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_detecta_os_cortes(self):
        self.assertEqual(self.m['planos'], 4, self.m)
        self.assertEqual(self.m['cortes_nos_3s_iniciais'], 2)
        self.assertAlmostEqual(self.m['primeiro_corte_s'], 1.0, delta=0.15)

    def test_ritmo_e_fala(self):
        self.assertAlmostEqual(self.m['duracao_s'], 6.0, delta=0.2)
        self.assertGreater(self.m['cortes_por_minuto'], 20)
        self.assertEqual(self.m['fala']['gancho_verbal_3s'], 'você perdeu peso ou músculo')

    def test_material_para_leitura_visual_e_pacote(self):
        an = os.path.join(self.proj, 'analise')
        for f in ('gancho.jpg', 'probe.json', 'shots.json', 'diagnostico-automatico.md'):
            self.assertTrue(os.path.isfile(os.path.join(an, f)), f)
        self.assertTrue(any(x.endswith(('.jpg', '.png')) for x in os.listdir(os.path.join(an, 'frames'))))
        pac = open(os.path.join(self.proj, 'pacote.md'), encoding='utf-8').read()
        self.assertIn('## 10. Legenda e CTA', pac)

    def test_arquivo_inexistente_da_erro_claro(self):
        r = sh(PY, os.path.join(MOTOR, 'referencia.py'), os.path.join(self.tmp, 'nao-existe.mp4'),
               os.path.join(self.tmp, 'x'), ok=False)
        self.assertEqual(r.returncode, 2)
        self.assertIn('não encontrado', r.stderr)


@unittest.skipUnless(tem_playwright(), 'Playwright/Chromium indisponível')
class Documentos(unittest.TestCase):
    def test_pdf_e_teleprompter(self):
        tmp = tempfile.mkdtemp()
        try:
            guia = os.path.join(SKILL, 'projetos', '001-perdeu-peso-ou-musculo', 'guia-gravacao.md')
            for modo in ('pdf', 'teleprompter'):
                out = os.path.join(tmp, f'{modo}.pdf')
                sh(PY, os.path.join(MOTOR, 'documento.py'), modo, guia, out)
                self.assertTrue(open(out, 'rb').read(5) == b'%PDF-')
            from documento import secao_teleprompter
            blocos = secao_teleprompter(open(guia, encoding='utf-8').read())
            self.assertTrue(blocos[0].startswith('Você perdeu dez quilos'))
            self.assertTrue(any('Não é perder você' in b for b in blocos))
        finally:
            shutil.rmtree(tmp)


if __name__ == '__main__':
    unittest.main(verbosity=2)
