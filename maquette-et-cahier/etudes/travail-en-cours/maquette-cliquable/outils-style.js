const { chromium } = require('playwright');
(async () => {
  const [a, b] = process.argv.slice(2);
  const br = await chromium.launch();
  const out = [];
  for (const f of [a, b]) {
    const p = await br.newPage({ viewport: { width: 390, height: 800 }, colorScheme: 'dark' });
    await p.goto('file://' + f);
    const r = await p.evaluate(() => {
      const el = document.elementFromPoint(195, 587 - window.scrollY);
      const all = [...document.querySelectorAll('button,a')].filter(e => { const q = e.getBoundingClientRect(); return q.top + window.scrollY < 600 && q.bottom + window.scrollY > 575 && q.width > 200; });
      return all.map(e => { const s = getComputedStyle(e); return [e.tagName, e.className, e.textContent.trim().slice(0, 40), s.color, s.backgroundColor, s.backgroundImage.slice(0, 80), s.opacity, s.filter, s.borderColor, s.boxShadow.slice(0,60)]; });
    });
    out.push(r);
    await p.close();
  }
  console.log(JSON.stringify(out, null, 1));
  await br.close();
})();
