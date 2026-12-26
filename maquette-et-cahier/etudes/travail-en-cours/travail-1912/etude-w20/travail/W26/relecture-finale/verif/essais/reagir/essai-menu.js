const { chromium } = require('playwright');
const OUT = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif/essais/reagir/captures/';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  const err = []; p.on('pageerror', e => err.push(String(e)));
  const res = [];
  const man = await (await fetch('http://127.0.0.1:8765/manifeste.json')).json();
  const cas = [];
  for (const nn of man.ordre) man.parties[nn].pages.forEach((x, i) => { if (/clients|fiche-client/.test(x[0])) cas.push([nn, x[0], i]); });
  let vus = 0;
  for (const [nn, nom, i] of cas) {
    await p.goto('http://127.0.0.1:8765/essai.html#p-' + nn + '-' + i); await p.waitForTimeout(900);
    const bts = p.locator('[data-a="clmenu"],[data-a="clmenu2"]');
    const n = await bts.count(); if (!n) continue;
    vus++;
    const bt = bts.first();
    await bt.scrollIntoViewIfNeeded().catch(() => {});
    await bt.click().catch(e => res.push([nn, nom, 'clic: ' + String(e).slice(0, 80)])); await p.waitForTimeout(900);
    const o = await p.evaluate(() => { const x = document.querySelector('.qr-menu'); if (!x) return null; const r = x.getBoundingClientRect();
      return { items: Array.from(x.children).map(c => (c.innerText || '').trim() + (c.getAttribute('href') ? ' -> ' + c.getAttribute('href') : ' [' + (c.getAttribute('data-essai') || '') + ']')), top: Math.round(r.top), left: Math.round(r.left), w: Math.round(r.width) }; });
    const bulle = await p.evaluate(() => { const c = document.getElementById('charge'); return c && c.getClientRects().length ? c.textContent : ''; });
    res.push([nn, nom, n, o, bulle]);
    if (vus <= 3) await p.screenshot({ path: OUT + 'menu-' + nn + '-' + vus + '.png' });
    if (o && o.items.length) {
      // cliquer le premier élément qui est un lien
      const a = p.locator('.qr-menu > a[href]').first();
      if (await a.count()) { const h0 = await p.evaluate(() => location.hash); await a.click(); await p.waitForTimeout(1200);
        const h1 = await p.evaluate(() => location.hash); res.push([nn, nom, 'clic du 1er élément', h0, '->', h1, await p.evaluate(() => !!document.querySelector('.qr-menu'))]); }
    }
  }
  console.log('pages avec ⋯ :', vus);
  for (const r of res) console.log(JSON.stringify(r));
  console.log('erreurs JS', err.length, err.slice(0, 3));
  await b.close();
})();
