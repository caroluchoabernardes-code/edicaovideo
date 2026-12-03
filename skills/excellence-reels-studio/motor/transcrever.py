#!/usr/bin/env python3
"""Transcrição local, palavra por palavra, com Whisper (sem API paga, o áudio não sai da máquina).

    python3 motor/transcrever.py video.mov saida/palavras.json

Usa o módulo `src/transcribe.js` do repositório edicaovideo (Whisper small, ONNX, quantizado).
Na primeira execução baixa o modelo (~240 MB) de huggingface.co e guarda em `edicaovideo/data/models`.
Saída: {"text": "...", "words": [{"w", "start", "end"}]} — o formato que `montar.py` e
`referencia.py --transcricao` leem.
Variáveis: EDICAOVIDEO (raiz do repositório, padrão: dois níveis acima de skills/), WHISPER_MODEL.
"""
import json
import os
import shutil
import subprocess
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAIZ = os.environ.get('EDICAOVIDEO', os.path.dirname(os.path.dirname(SKILL)))


def transcrever(video, saida):
    mod = os.path.join(RAIZ, 'src', 'transcribe.js')
    if not os.path.isfile(mod):
        raise RuntimeError(f'não achei {mod}; defina EDICAOVIDEO com a pasta do repositório edicaovideo')
    js = ("const t=require(%s);t.transcribe(%s).then(r=>{require('fs').writeFileSync(%s,JSON.stringify(r,null,1));"
          "console.log('palavras:',r.words.length)}).catch(e=>{console.error(e.stack||e);process.exit(1)})"
          % (json.dumps(mod), json.dumps(os.path.abspath(video)), json.dumps(os.path.abspath(saida))))
    env = dict(os.environ)
    env.setdefault('NODE_USE_ENV_PROXY', '1')  # o fetch do Node só usa o proxy da rede com isto (Node >= 22.21)
    env.setdefault('FFMPEG_PATH', shutil.which('ffmpeg') or 'ffmpeg')
    env.setdefault('FFPROBE_PATH', shutil.which('ffprobe') or 'ffprobe')
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    r = subprocess.run(['node', '-e', js], cwd=RAIZ, env=env, capture_output=True, text=True, timeout=1800)
    if r.returncode != 0:
        raise RuntimeError('falha na transcrição: ' + r.stderr[-1200:])
    return json.load(open(saida, encoding='utf-8'))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    try:
        d = transcrever(sys.argv[1], sys.argv[2])
    except RuntimeError as e:
        print(f'ERRO: {e}', file=sys.stderr)
        sys.exit(2)
    print(f"OK: {len(d['words'])} palavras → {sys.argv[2]}")
