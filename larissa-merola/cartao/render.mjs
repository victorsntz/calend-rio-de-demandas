// Gera o cartão de fim de ano: PDF de gráfica (com sangria) e PNGs de prévia.
// O fundo (selo, textura, escrita à mão) é achatado numa imagem de 600 dpi antes do PDF:
// filtros e máscaras SVG "vivos" no PDF quebram em alguns visualizadores (Quick Look do Mac).
// Os textos e o logo continuam por cima, nítidos.
// Uso: node cartao/render.mjs
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { resolve, dirname } from 'node:path';
import { mkdir, readFile } from 'node:fs/promises';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node-tools/node_modules/playwright'); }

const aqui = dirname(fileURLToPath(import.meta.url));
const saida = resolve(aqui, '..', 'saida', 'cartao-fim-de-ano');
await mkdir(saida, { recursive: true });
const mm = 96 / 25.4;
const b = await pw.chromium.launch();
const abrir = async dpi => {
  const p = await b.newPage({ viewport: { width: 500, height: 400 }, deviceScaleFactor: dpi / 96 });
  await p.goto(pathToFileURL(resolve(aqui, 'cartao.html')).href);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  return p;
};

// 1. fundo achatado em 600 dpi (sem bloco de texto)
const pf = await abrir(600);
await pf.addStyleTag({ content: '.bloco { visibility: hidden !important; }' });
const fundoPng = resolve(saida, 'fundo-600dpi.png');
await pf.screenshot({ path: fundoPng, clip: await (await pf.$('.face')).boundingBox() });
await pf.close();

// 2. página final: troca o fundo vivo pela imagem e gera PDF e prévias
const p = await abrir(300);
const dataUrl = 'data:image/png;base64,' + (await readFile(fundoPng)).toString('base64');
await p.evaluate(src => {
  const face = document.querySelector('.face');
  face.querySelector('svg.fundo').remove();
  face.querySelector('.janela')?.remove();
  const img = document.createElement('img');
  img.src = src;
  img.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;display:block';
  face.prepend(img);
  return img.decode();
}, dataUrl);
await p.pdf({ path: resolve(saida, 'cartao-10x7-com-sangria.pdf'), width: '106mm', height: '76mm', printBackground: true, preferCSSPageSize: true });
const box = await (await p.$('.face')).boundingBox();
await p.screenshot({ path: resolve(saida, 'cartao-com-sangria.png'), clip: box });
await p.screenshot({ path: resolve(saida, 'cartao.png'), clip: { x: box.x + 3 * mm, y: box.y + 3 * mm, width: 100 * mm, height: 70 * mm } });
await b.close();
console.log('pronto:', saida);
