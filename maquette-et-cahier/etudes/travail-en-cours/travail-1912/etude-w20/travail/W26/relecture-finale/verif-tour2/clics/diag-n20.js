// Diagnostic lecture seule : ce qui couvre l'onglet « Synthèse » de N20.1 (capture et élément au point du clic).
const { chromium } = require('playwright');
const fs = require('fs');
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  for (const page of ['N20.1-fil-comptable-clos', 'N20.1-relance-envoyee-demande-comptable']) {
    const i = man.parties['20'].pages.findIndex(x => x[0] === page);
    const pg = await ctx.newPage();
    await pg.goto('http://127.0.0.1:8792/essai.html#p-20-' + i);
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(400);
    const el = pg.locator('a.filtre, button.filtre').filter({ hasText: /^\s*Synthèse\s*$/ }).first();
    await el.scrollIntoViewIfNeeded();
    const bb = await el.boundingBox();
    const info = await pg.evaluate(({ x, y }) => {
      const e = document.elementFromPoint(x, y);
      const chaine = []; let n = e; while (n && chaine.length < 8) { chaine.push(n.tagName + (n.id ? '#' + n.id : '') + (n.className && typeof n.className === 'string' ? '.' + n.className.split(' ').join('.') : '')); n = n.parentElement; }
      const f = document.querySelector('iframe'); 
      return { chaine, iframe: !!f, html: e ? e.outerHTML.slice(0, 300) : null };
    }, { x: bb.x + bb.width / 2, y: bb.y + bb.height / 2 });
    console.log(page, JSON.stringify(bb), JSON.stringify(info));
    await pg.screenshot({ path: '/dev/shm/verif-tour2/vues/diag-' + page + '.png' });
    await pg.close();
  }
  await b.close();
})();
