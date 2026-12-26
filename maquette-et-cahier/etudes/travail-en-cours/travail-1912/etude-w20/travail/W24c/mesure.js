const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch();
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
    await p.goto('file://' + f);
    const r = await p.evaluate(() => {
      const tw = document.querySelector('.chx-tw');
      const ths = [...document.querySelectorAll('.chx-t thead th')].map(t => Math.round(t.getBoundingClientRect().width));
      return { sw: tw.scrollWidth, cw: tw.clientWidth, ths };
    });
    console.log(f.split('/').pop(), JSON.stringify(r));
    await p.close();
  }
  await b.close();
})();
