// Sonde : liste des liens et boutons visibles (shadow DOM compris, par les localisateurs) d'une page de publie-tout. Lecture seule.
const { chromium } = require('playwright');
const fs = require('fs');
const PORT = process.env.PORT || 8792;
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const cibles = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  for (const c of cibles) {
    const [nn, page] = c.split(':');
    const i = man.parties[nn].pages.findIndex(x => x[0] === page);
    const pg = await ctx.newPage();
    await pg.goto('http://127.0.0.1:' + PORT + '/essai.html#p-' + nn + '-' + i);
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(400);
    const l = await pg.locator('header a, header button, nav a, nav button, a.ni, button.ni, a.filtre, button.filtre, a.srch, button.srch, .fc').evaluateAll(es => es.filter(e => e.getClientRects().length > 0).slice(0, 70).map(e => [e.tagName, (e.getAttribute('class') || '').slice(0, 28), (e.getAttribute('aria-label') || e.getAttribute('title') || '').slice(0, 30), e.textContent.trim().replace(/\s+/g, ' ').slice(0, 34), !!e.closest('[inert]'), e.closest('nav') ? (e.closest('nav').getAttribute('class') || 'nav') : (e.closest('header') ? 'header' : '')]));
    console.log('== ' + c + ' #p-' + nn + '-' + i);
    for (const x of l) console.log('  ' + JSON.stringify(x));
    await pg.close();
  }
  await b.close();
})();
