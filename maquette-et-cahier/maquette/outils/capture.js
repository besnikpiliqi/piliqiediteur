// Capture un écran de la maquette, vu par une personne, pour le comparer à l'écran construit dans PILIQI.
// node outils/capture.js piliqi-demo.html <personne> '<route JSON>' sortie.png [largeur=1440] [clair|sombre] [pleine]
// Exemple : node outils/capture.js piliqi-demo.html hperrin '{"v":"m","g":"MTR","t":"factures"}' factures.png 1440 clair pleine
// Les routes de chaque écran sont dans ECRANS.md.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [file, per, route, out, w = '1440', theme = 'clair', pleine] = process.argv.slice(2);
  if (!file || !per || !route || !out) { console.error('usage : node outils/capture.js piliqi-demo.html <personne> \'<route JSON>\' sortie.png [largeur] [clair|sombre] [pleine]'); process.exit(2); }
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: +w, height: +w < 600 ? 844 : 900 }, deviceScaleFactor: 1, colorScheme: theme === 'sombre' ? 'dark' : 'light' });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + path.resolve(file)); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const h1 = await page.evaluate(([per, r]) => { if (!PER[per]) return '__personne inconnue'; S.per = per; S.route[per] = JSON.parse(r); S.tourOpen = false; if (typeof closeModal === 'function') closeModal(); render(); window.scrollTo(0, 0); const h = document.querySelector('main h1'); return h ? h.textContent.trim() : ''; }, [per, route]);
  if (h1 === '__personne inconnue') { console.error('personne inconnue : ' + per); await b.close(); process.exit(2); }
  await page.waitForTimeout(250);
  await page.screenshot({ path: out, fullPage: pleine === 'pleine' });
  console.log(out + ' · ' + (h1 || '(sans titre)') + (errs.length ? ' · erreurs : ' + errs.join(' | ') : ''));
  await b.close();
})();
