// Visão computacional local (sem API paga; nada sai da máquina depois do download do modelo).
//   node motor/visao.mjs detectar <pasta-de-quadros> <saida.json>   pessoas por quadro (YOLOS-tiny, Apache-2.0)
//   node motor/visao.mjs recortar <entrada...> --saida <pasta>       recorte de pessoa com transparência (MODNet, Apache-2.0)
// Modelos ficam em edicaovideo/data/models (ou VISAO_CACHE). Chamado por motor/visao.py.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const { pipeline, env } = await import('@huggingface/transformers');
env.cacheDir = process.env.VISAO_CACHE || path.resolve(AQUI, '../../../data/models');

const [, , cmd, ...args] = process.argv;

if (cmd === 'detectar') {
  const [pasta, saida] = args;
  const det = await pipeline('object-detection', process.env.VISAO_DETECTOR || 'Xenova/yolos-tiny', { dtype: 'q8' });
  const arqs = fs.readdirSync(pasta).filter((f) => f.endsWith('.jpg') || f.endsWith('.png')).sort();
  const out = [];
  for (const f of arqs) {
    const r = await det(path.join(pasta, f), { threshold: 0.45 });
    out.push({ quadro: f, pessoas: r.filter((x) => x.label === 'person').map((x) => ({ score: +x.score.toFixed(3), ...x.box })) });
  }
  fs.writeFileSync(saida, JSON.stringify(out));
  console.log('quadros:', out.length);
} else if (cmd === 'recortar') {
  const i = args.indexOf('--saida');
  const destino = args[i + 1];
  const entradas = args.filter((_, k) => k !== i && k !== i + 1);
  const seg = await pipeline('background-removal', process.env.VISAO_RECORTE || 'Xenova/modnet', { dtype: 'q8' });
  fs.mkdirSync(destino, { recursive: true });
  for (const e of entradas) {
    const r = await seg(e);
    const im = Array.isArray(r) ? r[0] : r;
    await im.save(path.join(destino, path.basename(e).replace(/\.\w+$/, '.png')));
  }
  console.log('recortes:', entradas.length);
} else {
  console.error('uso: visao.mjs detectar <pasta> <saida.json> | recortar <arquivos...> --saida <pasta>');
  process.exit(2);
}
