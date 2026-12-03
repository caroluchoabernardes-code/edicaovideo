#!/usr/bin/env python3
"""Engenharia reversa automática de um Reel de referência.

Faz a parte mensurável da análise e prepara o material para a leitura visual do Claude:

    python3 motor/referencia.py <arquivo-ou-link> projetos/ref-001-nome [--transcricao palavras.json]

Gera em <projeto>/analise/:
  fonte/ref.mp4               vídeo baixado (link do Instagram/TikTok/YouTube via yt-dlp) ou copiado
  probe.json, shots.json      ficha técnica e lista de planos (cortes)
  frames/ (folhas de contato) quadros por plano para a leitura visual
  gancho.jpg                  7 quadros de 0 a 3 s (gancho visual)
  audio/, sfx.json            envelope, silêncios, sincronia com batida, eventos sonoros
  metricas.json               números consolidados (ritmo, cortes, áudio, fala)
  diagnostico-automatico.md   resumo legível + o que ainda precisa de leitura humana/visual
e cria <projeto>/pacote.md a partir de templates/pacote-referencia.md (se ainda não existir).

O vídeo baixado é tratado como dado não confiável: nada dele é executado.
"""
import argparse
import json
import os
import re
import shutil
import statistics
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ANALISE = os.path.join(AQUI, 'analise')
SKILL = os.path.dirname(AQUI)


def rodar(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise RuntimeError(f"falhou: {' '.join(cmd[:4])}...\n{r.stderr[-1500:]}")
    return r.stdout


def script(nome, *args):
    return rodar([sys.executable, '-I', os.path.join(ANALISE, nome), *map(str, args)])


def eh_link(s):
    return bool(re.match(r'^https?://', s))


def obter_video(fonte, destino):
    os.makedirs(destino, exist_ok=True)
    alvo = os.path.join(destino, 'ref.mp4')
    if eh_link(fonte):
        if not shutil.which('yt-dlp'):
            raise RuntimeError('yt-dlp não instalado: envie o arquivo do vídeo.')
        try:
            rodar(['yt-dlp', '--no-playlist', '--no-progress', '-f', 'bv*[height<=1920]+ba/b',
                   '--merge-output-format', 'mp4', '-o', alvo, fonte], timeout=300)
        except Exception as e:
            raise RuntimeError(
                'Não consegui baixar o link (o Instagram costuma exigir login para alguns Reels, '
                'ou o site não está liberado na rede). Envie o arquivo do vídeo (baixe pelo '
                f'celular ou computador) e rode de novo com o caminho.\nDetalhe: {e}')
    else:
        if not os.path.isfile(fonte):
            raise RuntimeError(f'arquivo não encontrado: {fonte}')
        shutil.copyfile(fonte, alvo)
    return alvo


def tira_gancho(video, saida, dur):
    """7 quadros entre 0 e 3 s, lado a lado (gancho visual)."""
    tempos = [min(t, max(dur - 0.05, 0)) for t in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0)]
    tmp = os.path.join(os.path.dirname(saida), '_gancho')
    os.makedirs(tmp, exist_ok=True)
    arqs = []
    for i, t in enumerate(tempos):
        a = os.path.join(tmp, f'g{i}.jpg')
        rodar(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1',
               '-vf', 'scale=270:-2', a])
        arqs.append(a)
    ins = []
    for a in arqs:
        ins += ['-i', a]
    rodar(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex',
           ''.join(f'[{i}:v]' for i in range(len(arqs))) + f'hstack=inputs={len(arqs)}', saida])
    shutil.rmtree(tmp, ignore_errors=True)
    return [round(t, 2) for t in tempos]


def loudness(video):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', video, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    i = re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)
    p = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r.stderr)
    return (float(i[-1]) if i else None, float(p[-1]) if p else None)


def metricas(probe, shots, audio, sfx, palavras, dur):
    lista = shots.get('shots', [])
    durs = [s['duration'] for s in lista]
    cortes = [s['start'] for s in lista[1:]]
    m = {
        'duracao_s': round(dur, 2),
        'formato': f"{probe.get('width')}x{probe.get('height')} {probe.get('orientation')} {probe.get('fps')} fps",
        'planos': len(lista),
        'plano_medio_s': round(statistics.mean(durs), 2) if durs else None,
        'plano_mediano_s': round(statistics.median(durs), 2) if durs else None,
        'plano_mais_longo_s': round(max(durs), 2) if durs else None,
        'cortes_por_minuto': round(len(cortes) / (dur / 60), 1) if dur else 0,
        'cortes_nos_3s_iniciais': sum(1 for c in cortes if c <= 3.0),
        'primeiro_corte_s': round(cortes[0], 2) if cortes else None,
    }
    # ritmo por quarto do vídeo (onde acelera / desacelera)
    q = dur / 4 if dur else 1
    m['cortes_por_quarto'] = [sum(1 for c in cortes if k * q <= c < (k + 1) * q) for k in range(4)]
    m['planos_acima_de_3s'] = [{'inicio': s['start'], 'dur': s['duration']} for s in lista if s['duration'] > 3.0]
    if audio.get('has_audio'):
        m['audio'] = {
            'proporcao_com_som': audio.get('speech_or_sound_ratio'),
            'silencios': len(audio.get('silences', [])),
            'sincronia_com_batida': audio.get('beat_sync_score'),
        }
    m['efeitos_sonoros_por_minuto'] = sfx.get('events_per_minute')
    m['efeitos_sonoros_em_cortes'] = sum(
        1 for e in sfx.get('events', []) if any(abs(e['t'] - c) <= 0.12 for c in cortes))
    if palavras:
        txt = ' '.join(p['w'] for p in palavras).strip()
        fala = (palavras[-1]['end'] - palavras[0]['start']) if len(palavras) > 1 else 0
        m['fala'] = {
            'palavras': len(palavras),
            'palavras_por_segundo': round(len(palavras) / fala, 2) if fala else None,
            'primeira_palavra_s': round(palavras[0]['start'], 2),
            'gancho_verbal_3s': ' '.join(p['w'] for p in palavras if p['start'] < 3.0).strip(),
            'transcricao': txt,
        }
    return m


def escrever_md(m, li, lp, caminho, tempos_gancho, fonte):
    L = ['# Diagnóstico automático da referência', '',
         f'Fonte: {fonte}', '',
         '> Números medidos por máquina. A leitura de gancho, narrativa, humor, autoridade, CTA e',
         '> grafismos é feita pelo Claude olhando `gancho.jpg` e as folhas em `frames/`, e entra no',
         '> `pacote.md` (seção 1). Não confundir medida com interpretação.', '',
         '| Medida | Valor |', '|---|---|']
    for k in ('duracao_s', 'formato', 'planos', 'plano_medio_s', 'plano_mediano_s', 'plano_mais_longo_s',
              'cortes_por_minuto', 'cortes_nos_3s_iniciais', 'primeiro_corte_s', 'cortes_por_quarto',
              'efeitos_sonoros_por_minuto', 'efeitos_sonoros_em_cortes'):
        L.append(f'| {k.replace("_", " ")} | {m.get(k)} |')
    L.append(f'| volume integrado | {li} LUFS (pico {lp} dBFS) |')
    if 'audio' in m:
        for k, v in m['audio'].items():
            L.append(f'| áudio: {k.replace("_", " ")} | {v} |')
    if m.get('planos_acima_de_3s'):
        L += ['', f"Planos acima de 3 s (possível queda de atenção, ou plano sustentado de propósito): "
              + ', '.join('%.1fs (%.1fs)' % (p['inicio'], p['dur']) for p in m['planos_acima_de_3s'])]
    if 'fala' in m:
        f = m['fala']
        L += ['', '## Fala', f"- Palavras: {f['palavras']} · {f['palavras_por_segundo']} palavras/s",
              f"- Primeira palavra em {f['primeira_palavra_s']} s",
              f"- Gancho verbal (0-3 s): \"{f['gancho_verbal_3s']}\"", '', '### Transcrição', f['transcricao']]
    else:
        L += ['', '## Fala', '- **Sem transcrição.** Rode com `--transcricao palavras.json` (Whisper no Mac '
              'ou na nuvem com huggingface.co liberado), ou transcreva ouvindo o vídeo.']
    L += ['', '## Material para leitura visual',
          f'- `gancho.jpg`: quadros em {tempos_gancho} s',
          '- `frames/`: folhas de contato, 1 quadro por plano', '- `audio/`: envelope de volume e silêncios',
          '', '## Pendências de leitura (preencher no pacote, seção 1)',
          '- Gancho verbal e visual · estrutura narrativa e mecanismos de retenção',
          '- Enquadramentos, movimentos de câmera e mudanças de perspectiva',
          '- Grafismos, animações, infográficos e interação visual · legendas e tipografia',
          '- Humor, surpresa, curiosidade, identificação · autoridade e conversão · CTA e encerramento']
    open(caminho, 'w', encoding='utf-8').write('\n'.join(L) + '\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('fonte', help='arquivo de vídeo ou link (Instagram, TikTok, YouTube)')
    ap.add_argument('projeto', help='pasta do projeto, ex.: projetos/ref-001-nome')
    ap.add_argument('--transcricao', help='JSON de palavras [{w,start,end}] ou {"words": [...]}')
    ap.add_argument('--limiar', type=float, default=0.27, help='sensibilidade de corte (0,2 a 0,4)')
    a = ap.parse_args()

    an = os.path.join(a.projeto, 'analise')
    os.makedirs(an, exist_ok=True)
    video = obter_video(a.fonte, os.path.join(an, 'fonte'))
    script('probe.py', video, os.path.join(an, 'probe.json'))
    probe = json.load(open(os.path.join(an, 'probe.json')))
    dur = float(probe.get('duration_s') or 0)
    script('detect_scenes.py', video, os.path.join(an, 'shots.json'), '--threshold', a.limiar, '--engine', 'ffmpeg')
    shots = json.load(open(os.path.join(an, 'shots.json')))
    script('extract_frames.py', video, os.path.join(an, 'frames'), '--shots', os.path.join(an, 'shots.json'))
    audio = {'has_audio': False}
    sfx = {'events': []}
    if probe.get('has_audio'):
        script('extract_audio.py', video, os.path.join(an, 'audio'), '--shots', os.path.join(an, 'shots.json'))
        arq = [f for f in os.listdir(os.path.join(an, 'audio')) if f.endswith('.json')]
        if arq:
            audio = json.load(open(os.path.join(an, 'audio', arq[0])))
        script('detect_sfx.py', video, os.path.join(an, 'sfx.json'))
        sfx = json.load(open(os.path.join(an, 'sfx.json')))
    tempos = tira_gancho(video, os.path.join(an, 'gancho.jpg'), dur)
    palavras = None
    if a.transcricao:
        d = json.load(open(a.transcricao, encoding='utf-8'))
        palavras = d.get('words', d) if isinstance(d, dict) else d
    m = metricas(probe, shots, audio, sfx, palavras, dur)
    li, lp = loudness(video) if probe.get('has_audio') else (None, None)
    m['volume_lufs'], m['pico_dbfs'] = li, lp
    json.dump(m, open(os.path.join(an, 'metricas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    escrever_md(m, li, lp, os.path.join(an, 'diagnostico-automatico.md'), tempos, a.fonte)
    pacote = os.path.join(a.projeto, 'pacote.md')
    if not os.path.exists(pacote):
        shutil.copyfile(os.path.join(SKILL, 'templates', 'pacote-referencia.md'), pacote)
    print(f"OK: {an}  ({m['planos']} planos, {m['cortes_por_minuto']} cortes/min, "
          f"{m['cortes_nos_3s_iniciais']} corte(s) nos 3 s iniciais)")


if __name__ == '__main__':
    try:
        main()
    except RuntimeError as e:
        print(f'ERRO: {e}', file=sys.stderr)
        sys.exit(2)
