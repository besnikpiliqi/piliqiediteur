const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');
(async () => {
  const b = await chromium.launch();
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: +(process.env.VW||1280), height: 900 } });
    await p.goto('file://' + f);
    console.log(f.split('/').pop(), JSON.stringify(await p.evaluate(() => { const r = s => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); return [Math.round(b.top + scrollY), Math.round(b.height)]; }; return { app: r('#app'), top: r('.top'), mod: r('.mod'), ov: r('.ov'), main: r('main'), asideH: r('aside.annotation') }; })));
  }
  await b.close();
})();
