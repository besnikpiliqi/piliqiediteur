const { chromium } = require('playwright');
const fs = require('fs');
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
(async () => {
  const b = await chromium.launch();
  for (const [nn, nom] of [['04', 'E4.1-clients-exporter-importer-et-statut'], ['11', 'E11.1-tableau-de-bord-du-proprietaire']]) {
    const pg = await b.newPage({ viewport: { width: 1280, height: 900 } });
    const i = man.parties[nn].pages.findIndex(x => x[0] === nom);
    await pg.goto('http://127.0.0.1:8771/essai.html#p-' + nn + '-' + i); await pg.waitForTimeout(1500);
    const bt = pg.locator('[data-a="palette"]').first();
    console.log(nn, nom, 'bouton', await bt.count(), await bt.evaluate(e => e.outerHTML.slice(0, 300)).catch(() => ''));
    await bt.click(); await pg.waitForTimeout(1500);
    const r = await pg.evaluate(() => { const x = document.querySelector('.qr-entete'); if (!x) return { hash: location.hash, entete: null };
      return { hash: location.hash, cls: x.className, de: x.getAttribute('data-essai'), liens: Array.from(x.querySelectorAll('a')).slice(0, 8).map(a => [a.getAttribute('href'), a.getAttribute('data-essai'), (a.textContent || '').trim().slice(0, 40)]),
        boutons: Array.from(x.querySelectorAll('button,[role=option]')).slice(0, 6).map(a => [a.tagName, a.getAttribute('data-essai'), (a.textContent || '').trim().slice(0, 40)]) }; });
    console.log(JSON.stringify(r));
    await pg.close();
  }
  await b.close();
})();
