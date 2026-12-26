// usage: node parcours.js NN depart "libellé[#n]" ... ; clique les liens du contenu (main) un à un, affiche la page atteinte
const { chromium } = require('playwright');
const path = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/';
(async () => {
  const [nn, start, ...steps] = process.argv.slice(2);
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + path + nn + '/sortie/' + start + '.html');
  let ok = true;
  for (const s of steps) {
    const m = s.match(/^(.*?)(?:#(\d+))?$/); const lib = m[1]; const n = m[2] ? +m[2] : 0;
    const loc = pg.locator('a:visible').filter({ hasText: new RegExp(lib.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')) });
    const c = await loc.count();
    if (c <= n) { console.log('ÉCHEC : lien « ' + lib + ' » #' + n + ' introuvable (' + c + ' trouvés) sur ' + pg.url().split('/').pop()); ok = false; break; }
    const href = await loc.nth(n).getAttribute('href');
    await loc.nth(n).click(); await pg.waitForLoadState();
    console.log('« ' + lib + ' » → ' + pg.url().split('/').pop() + ' (' + href + ')');
  }
  if (ok) await pg.screenshot({ path: path + nn + '/controle/parcours-fin.png' });
  console.log(ok ? 'PARCOURS OK' : 'PARCOURS ÉCHEC');
  await b.close();
})();
