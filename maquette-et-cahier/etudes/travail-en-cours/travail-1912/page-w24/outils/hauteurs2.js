const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  for (const f of process.argv.slice(2)) {
    await p.goto('file://' + f);
    const d = await p.evaluate(() => {
      const out = [];
      for (const el of document.body.children) { const r = el.getBoundingClientRect(); out.push(el.tagName + '.' + el.className + ':' + Math.round(r.top) + '+' + Math.round(r.height)); }
      const m = document.querySelector('main'); const r = m.getBoundingClientRect();
      const h2 = [...document.querySelectorAll('h2')].find(x => /Vos (clients|dossiers)/.test(x.textContent));
      return { h: document.documentElement.scrollHeight, body: out.join(' | '), main: Math.round(r.top) + '+' + Math.round(r.height), h2: h2 ? Math.round(h2.getBoundingClientRect().height) : -1 };
    });
    console.log(JSON.stringify(d));
  }
  await b.close();
})();
