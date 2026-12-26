const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  for (const f of process.argv.slice(2)) {
    await p.goto('file://' + f);
    const d = await p.evaluate(() => {
      const a = document.querySelector('aside.annotation');
      const r = a ? a.getBoundingClientRect() : null;
      const pos = a ? getComputedStyle(a).position : '';
      return { h: document.documentElement.scrollHeight, aside: r ? Math.round(r.height) : 0, top: r ? Math.round(r.top) : 0, pos,
        lis: a ? a.querySelectorAll('li').length : 0 };
    });
    console.log(JSON.stringify(d), f.split('/').slice(-1)[0]);
  }
  await b.close();
})();
