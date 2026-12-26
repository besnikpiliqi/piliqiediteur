// Diagnostic du clic « Annuler » de la fenêtre de F21.1-077 dans publie-tout : lecture seule.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const txt of ['Annuler', 'Enregistrer']) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const pg = await ctx.newPage(); const errs = [], reqs = [];
    pg.on('pageerror', e => errs.push(e.message));
    pg.on('response', r => { if (r.status() >= 400) reqs.push(r.status() + ' ' + r.url()); });
    await pg.goto('http://127.0.0.1:8793/essai.html#p-21-19');
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(400);
    const avant = await pg.evaluate(() => ({ href: location.href, role: (document.getElementById('qr-role') || {}).value, dlg: !!document.querySelector('[role=dialog]') }));
    const el = pg.locator('a, button').filter({ hasText: new RegExp('^\\s*' + txt + '\\s*$') }).first();
    const info = await el.evaluate(e => ({ html: e.outerHTML.slice(0, 300), dansFenetre: !!e.closest('[role=dialog]') }));
    await el.click({ timeout: 4000 });
    await pg.waitForTimeout(1200);
    const apres = await pg.evaluate(() => ({ href: location.href, titre: document.title, h1: (document.querySelector('h1') || {}).textContent, bande: !!document.getElementById('qr-bande'), dlg: !!document.querySelector('[role=dialog]'), corps: document.body.innerText.slice(0, 200) }));
    console.log(JSON.stringify({ txt, avant, info, apres, errs, reqs }));
    await ctx.close();
  }
  await b.close();
})();
