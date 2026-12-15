// Gera o cartão de fim de ano: PDF de gráfica (com sangria) e PNGs de prévia (no tamanho final, sem sangria).
// Uso: node cartao/render.mjs
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { resolve, dirname } from 'node:path';
import { mkdir } from 'node:fs/promises';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node-tools/node_modules/playwright'); }

const aqui = dirname(fileURLToPath(import.meta.url));
const saida = resolve(aqui, '..', 'saida', 'cartao-fim-de-ano');
await mkdir(saida, { recursive: true });
const b = await pw.chromium.launch();
const mm = 96 / 25.4;                                  // px CSS por mm
const p = await b.newPage({ viewport: { width: 500, height: 800 }, deviceScaleFactor: 300 / 96 });
await p.goto(pathToFileURL(resolve(aqui, 'cartao.html')).href);
await p.evaluate(() => document.fonts.ready);
await p.waitForTimeout(300);

await p.pdf({ path: resolve(saida, 'cartao-10x7-com-sangria.pdf'), width: '106mm', height: '76mm', printBackground: true, preferCSSPageSize: true });

const faces = await p.$$('.face');
const nomes = faces.length === 1 ? ['cartao'] : ['frente', 'verso'];
for (let i = 0; i < faces.length; i++) {
  const box = await faces[i].boundingBox();
  // com sangria (300 dpi) e recortado no tamanho final 100x70 (300 dpi = 1181 x 827 px)
  await p.screenshot({ path: resolve(saida, `${nomes[i]}-com-sangria.png`), clip: box });
  await p.screenshot({ path: resolve(saida, `${nomes[i]}.png`), clip: { x: box.x + 3 * mm, y: box.y + 3 * mm, width: 100 * mm, height: 70 * mm } });
}
await b.close();
console.log('pronto:', saida);
