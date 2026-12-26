const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  for (const h of ['#p-15-52', '#p-04-74', '#p-1c-34', '#p-1-9']) {
    await pg.goto('http://127.0.0.1:8765/essai.html' + h);
    await pg.waitForFunction(() => !!document.getElementById('qr-bande') && !document.querySelector('.parties'));
    await pg.waitForTimeout(300);
    console.log(h, JSON.stringify(await pg.evaluate(() => [...document.querySelectorAll('.voile,.ov,.pile-m__voile')].filter(v => !v.matches('.modal-m>.ov')).map(v => {
      const r = v.getBoundingClientRect(); const d = v.querySelector('[role="dialog"],.fenetre,.mod'); const c = d && d.querySelector('.fenetre__corps');
      return { cls: v.className, parent: v.parentElement.id || v.parentElement.className, top: Math.round(r.top), h: Math.round(r.height), sh: v.scrollHeight, ch: v.clientHeight, disp: getComputedStyle(v).display, dlg: d ? d.className.slice(0, 40) : null, dh: d ? Math.round(d.getBoundingClientRect().height) : null, corps: c ? [c.scrollHeight, c.clientHeight] : null };
    }))));
  }
  await b.close();
})();
