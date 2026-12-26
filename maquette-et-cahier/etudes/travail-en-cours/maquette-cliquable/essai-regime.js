const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  await pg.goto('http://127.0.0.1:8765/essai.html#p-03-0');
  await pg.waitForFunction(() => !!document.getElementById('qr-bande') && !document.querySelector('.parties'));
  await pg.waitForTimeout(300);
  const info = await pg.evaluate(() => {
    const els = [...document.querySelectorAll('.voile [data-essai]')].map(e => ({ t: e.tagName, lib: (e.innerText || e.value || '').trim().replace(/\s+/g, ' ').slice(0, 40), essai: e.dataset.essai, href: e.getAttribute('href') }));
    const radios = [...document.querySelectorAll('.voile input[type=radio]')].map(r => ({ name: r.name, checked: r.checked, disabled: r.disabled, lab: (r.closest('label') || {}).innerText ? r.closest('label').innerText.trim().slice(0, 25) : '' }));
    return { els, radios: radios.slice(0, 12) };
  });
  console.log(JSON.stringify(info, null, 0).slice(0, 3000));
  // cliquer la tuile « Franchise en base »
  const t = pg.locator('.voile label', { hasText: 'Franchise en base' }).first();
  console.log('tuile', await t.count());
  if (await t.count()) {
    const avant = await t.evaluate(e => getComputedStyle(e).borderColor + ' ' + getComputedStyle(e).backgroundColor);
    await t.click(); await pg.waitForTimeout(200);
    const apres = await t.evaluate(e => getComputedStyle(e).borderColor + ' ' + getComputedStyle(e).backgroundColor);
    const r = await pg.evaluate(() => [...document.querySelectorAll('.voile input[type=radio]')].filter(x => x.checked).map(x => (x.closest('label') || x.parentElement).innerText.trim().slice(0, 25)));
    console.log('avant', avant, '| après', apres, '| cochés', JSON.stringify(r));
    await pg.screenshot({ path: 'essai-fen/regime-clic.png' });
  }
  await b.close();
})();
