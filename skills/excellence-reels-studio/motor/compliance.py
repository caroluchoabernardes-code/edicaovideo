#!/usr/bin/env python3
"""Verificação automática de compliance (CFM/CFN e regras do ecossistema) em roteiros e pacotes.

    python3 motor/compliance.py pacote.md --perfil dr-fernando

Perfis: dr-fernando, dra-carol, excellence-health, ligdoctor-nutri.
FALHA bloqueia a aprovação; ALERTA exige revisão humana. Não substitui a revisão de
`references/compliance-saude.md`: pega o que dá para pegar por texto.
Saída: relatório no terminal; código 1 se houver FALHA.
"""
import argparse
import re
import sys
import unicodedata

PERFIS = ('dr-fernando', 'dra-carol', 'excellence-health', 'ligdoctor-nutri')
MARCAS_MEDICAMENTO = ('ozempic', 'wegovy', 'rybelsus', 'mounjaro', 'zepbound', 'saxenda', 'victoza')
PRINCIPIOS = ('semaglutida', 'tirzepatida', 'liraglutida', 'medicamento', 'remédio', 'remedio', 'caneta')


def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


REGRAS = [
    # (nível, padrão em texto sem acento, mensagem, perfis ou None = todos)
    ('FALHA', r'\bgarant(id|e|ia|imos)', 'promessa/garantia de resultado', None),
    ('FALHA', r'\b100 ?%', '"100%": soa como promessa', None),
    ('FALHA', r'\bcura(r|mos)?\b|\bmilagr', 'promessa de cura ou milagre', None),
    ('FALHA', r'antes e depois', 'antes e depois de paciente é vedado', None),
    ('FALHA', r'(perca|elimine|emagreca|seque)\s+\d+\s*(kg|quilos)', 'promessa de quantidade de peso', None),
    ('FALHA', r'\bem\s+\d+\s+(dias|semanas|meses)\b', 'prazo de resultado', None),
    ('FALHA', r'\brqe\b', 'RQE só com confirmação documental', ('dr-fernando', 'excellence-health')),
    ('FALHA', r'medicina integrativa|especialista em|\bespecialidade\b',
     'anúncio de especialidade sem confirmação documental', ('dr-fernando', 'excellence-health')),
    ('FALHA', r'r\$\s?\d|\d+\s?reais\b|\bpreco\b|\bvalor(es)? (do|da) (plano|mensalidade)',
     'preço do Excellence Health não aparece em conteúdo público', ('excellence-health',)),
    ('ALERTA', r'\b(prescrev|aplico|aplicar a caneta|injet)', 'nutricionista não prescreve nem aplica medicamento',
     ('dra-carol',)),
    ('ALERTA', r'\bligdoctor\b(?!\s+nutri)', '"LigDoctor" sem "Nutri": conferir se é a marca certa', ('ligdoctor-nutri',)),
]


# linha que cita o termo para proibi-lo ou dizer que foi retirado não conta como uso
NEGA = re.compile(r'\b(sem|nao|nunca|vedad\w*|proib\w*|retirad\w*|evitar|remov\w*)\b')
# linhas de especificação técnica (zoom, px, volume) não são afirmação de saúde
TECNICO = re.compile(r'zoom|punch|push|\bpx\b|altura|largura|volume|\bdb\b|fps|lufs|mbps|opacidade|'
                     r'tela cheia|escala|velocidade|duracao|ducking|bitrate|\bcrf\b')


def verificar(texto, perfil):
    if perfil not in PERFIS:
        raise ValueError(f'perfil desconhecido: {perfil}')
    t = sem_acento(texto)
    linhas = texto.split('\n')
    linhas_n = [sem_acento(l) for l in linhas]
    achados = []

    def onde(pos):
        n = t.count('\n', 0, pos)
        return n + 1, linhas[n].strip()[:110]

    for nivel, pad, msg, perfis in REGRAS:
        if perfis and perfil not in perfis:
            continue
        for m in re.finditer(pad, t):
            ln, trecho = onde(m.start())
            # linhas de checklist/regra que citam o termo para proibi-lo não contam
            if NEGA.search(linhas_n[ln - 1]):
                continue
            achados.append((nivel, ln, msg, trecho))
    for marca in MARCAS_MEDICAMENTO:
        for m in re.finditer(r'\b' + marca + r'\b', t):
            ln, trecho = onde(m.start())
            achados.append(('FALHA', ln, f'marca comercial "{marca}": usar o princípio ativo', trecho))
    if any(p in t for p in PRINCIPIOS) and not re.search(r'prescri|acompanhamento medico', t):
        achados.append(('ALERTA', 0, 'cita medicamento sem "prescrição" ou "acompanhamento médico"', ''))
    if perfil == 'dr-fernando' and 'crm-go 9372' not in t.replace('9.372', '9372'):
        achados.append(('ALERTA', 0, 'falta "CRM-GO 9372" na peça', ''))
    if perfil == 'dra-carol' and re.search(r'orient|recomend|plano alimentar', t) and 'crn-go 20832' not in t.replace('20.832', '20832'):
        achados.append(('ALERTA', 0, 'orientação profissional sem "CRN-GO 20832"', ''))
    for m in re.finditer(r'\d+([.,]\d+)?\s?(%|kg)', t):
        ln, trecho = onde(m.start())
        if TECNICO.search(linhas_n[ln - 1]):
            continue
        viz = ' '.join(linhas_n[max(0, ln - 2):ln + 1])
        if not re.search(r'fonte|ilustrativ|nejm|lancet|jama|estudo|\bet al\b|doi', viz):
            achados.append(('ALERTA', ln, 'número sem fonte ou selo "ilustrativo" por perto', trecho))
    vistos, unicos = set(), []
    for x in achados:
        if (x[1], x[2]) not in vistos:
            vistos.add((x[1], x[2])); unicos.append(x)
    return unicos


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('arquivo')
    ap.add_argument('--perfil', required=True, choices=PERFIS)
    a = ap.parse_args()
    achados = verificar(open(a.arquivo, encoding='utf-8').read(), a.perfil)
    falhas = [x for x in achados if x[0] == 'FALHA']
    for nivel, ln, msg, trecho in sorted(achados, key=lambda x: (x[0] != 'FALHA', x[1])):
        print(f'{nivel:6} {"linha " + str(ln) if ln else "geral":>10}  {msg}' + (f'  ← "{trecho}"' if trecho else ''))
    print(f'\nResultado: {"REPROVADO" if falhas else ("COM ALERTAS" if achados else "APROVADO")} '
          f'({len(falhas)} falha(s), {len(achados) - len(falhas)} alerta(s))')
    sys.exit(1 if falhas else 0)


if __name__ == '__main__':
    main()
