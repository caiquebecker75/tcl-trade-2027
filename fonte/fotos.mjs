// Fotos rápidas de telas ao vivo (com animação concluída): node fonte/fotos.mjs <pasta> [telas 1,2,3] [pdf]
import { chromium } from '/Volumes/hd caique becker/Mac Caique/Projetos/ariuno-videos/node_modules/playwright/index.mjs';
import { mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
const OUT = process.argv[2]; const SO = (process.argv[3] || '').split(',').filter(Boolean).map(Number); const PDF = process.argv[4] === 'pdf';
mkdirSync(OUT, { recursive: true });
const BASE = 'file://' + fileURLToPath(new URL('../index.html', import.meta.url));
const nav = await chromium.launch({ channel: 'chrome' });
const pg = await nav.newPage({ viewport: { width: 1600, height: 900 } });
pg.on('pageerror', e => console.log('ERRO', e.message));
pg.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await pg.goto(BASE + (PDF ? '?pdf=1' : '') + '#1', { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready);
const total = await pg.evaluate(() => document.querySelectorAll('.tela').length);
for (let n = 1; n <= total; n++) {
  if (SO.length && !SO.includes(n)) continue;
  await pg.evaluate(n => { location.hash = '#' + n; }, n); await pg.waitForTimeout(PDF ? 500 : 3200);
  await pg.screenshot({ path: `${OUT}/${String(n).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 72 });
}
await nav.close();
