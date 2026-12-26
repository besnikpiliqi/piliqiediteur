const { chromium } = require('playwright');
const fs = require('fs');
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const idx = {};
for (const [nn, p] of Object.entries(man.parties)) p.pages.forEach((x, i) => { idx[nn + ':' + x[0]] = i; });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  for (const k of ['1:N1-reactiver-compte-suspendu-confirmation-apres', '23:N23.7-banque-societe-apres-affectation-versement-strip', '20:N20.1-fil-comptable-clos']) {
    const [nn, page] = k.split(':');
    const pg = await ctx.newPage(); const errs = [];
    pg.on('pageerror', e => errs.push(e.message));
    const dep = '#p-' + nn + '-' + idx[k];
    await pg.goto('http://127.0.0.1:8783/essai.html' + dep);
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(300);
    const el = pg.locator('a.srch, button.srch').first();
    const info = await el.evaluate(e => ({ outer: e.outerHTML.slice(0, 300), vis: !!(e.offsetWidth || e.offsetHeight), r: e.getBoundingClientRect().toJSON(), top: (() => { const r = e.getBoundingClientRect(); const t = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return t ? t.outerHTML.slice(0, 160) : null; })() }));
    console.log(k, JSON.stringify(info));
    await el.click({ timeout: 4000 });
    for (const w of [900, 3000]) { await pg.waitForTimeout(w); console.log('  après', w, 'ms :', await pg.evaluate(() => location.hash), 'dialog/palette ouvert ?', await pg.evaluate(() => !!document.querySelector('[role=dialog]:not([hidden]), .palette:not([hidden])'))); }
    console.log('  erreurs', errs);
    await pg.close();
  }
  await b.close();
})();
