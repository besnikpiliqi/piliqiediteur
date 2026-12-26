// Clic réel sur la puce « Atelier Morel » de R15.2-a-faire-du-cabinet (lecture seule) : page d'arrivée et compteurs.
const { chromium } = require('playwright');
const fs = require('fs');
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const nom = {}; for (const [nn, p] of Object.entries(man.parties)) p.pages.forEach((x, i) => { nom['#p-' + nn + '-' + i] = nn + ':' + x[0]; });
const compteurs = () => {
  const t = s => [...document.querySelectorAll(s)].map(x => x.textContent.trim().replace(/\s+/g, ' '));
  return { filtres: t('.filtres .filtre').slice(0, 4), puces: t('.chips14 > *').slice(0, 3), tuile: t('.chiffre').slice(0, 1) };
};
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  const out = [];
  for (const [nn, page] of [['15', 'R15.2-a-faire-du-cabinet'], ['18', 'F18.2-R15.2-a-faire-du-cabinet']]) {
    const i = man.parties[nn].pages.findIndex(x => x[0] === page);
    const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
    await pg.goto('http://127.0.0.1:8793/essai.html#p-' + nn + '-' + i);
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(400);
    const avant = await pg.evaluate(compteurs);
    const el = pg.locator('.chips14 > *').filter({ hasText: /^\s*Atelier Morel\s*9\s*$/ }).first();
    const info = await el.evaluate(e => ({ tag: e.tagName, cls: e.getAttribute('class'), href: e.getAttribute('href') }));
    let clic = 'ok';
    try { await el.scrollIntoViewIfNeeded(); await el.click({ timeout: 4000 }); } catch (e) { clic = 'clic impossible : ' + e.message.split('\n')[0]; }
    await pg.waitForTimeout(900);
    const h = await pg.evaluate(() => location.hash);
    const apres = await pg.evaluate(compteurs);
    await pg.screenshot({ path: '/dev/shm/verif-tour2/vues/puce-' + nn + '.png' });
    out.push({ depart: nn + ':' + page, info, clic, arrivee: nom[h] || h, avant, apres, erreurs_js: errs });
    await pg.close();
  }
  fs.writeFileSync('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour2/clics/clic-puce.json', JSON.stringify(out, null, 1));
  for (const o of out) console.log(JSON.stringify(o));
  await b.close();
})();
