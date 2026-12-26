// Rend une page de la maquette sans sa bande d'annotation : node rendre.js <sortie.png> <page.html> [...]
const { chromium } = require('playwright');
const zone = require(__dirname + '/zone.js');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const a = process.argv.slice(2);
  for (let i = 0; i < a.length; i += 2) {
    await p.goto('file://' + a[i + 1]);
    await p.addStyleTag({ content: 'aside.annotation{display:none!important}' });
    await p.waitForTimeout(250);
    await p.screenshot({ path: a[i], fullPage: true, clip: await zone(p, process.env.DEBUT || null) });
    console.log(a[i].split('/').pop(), await p.evaluate(() => document.documentElement.scrollHeight));
  }
  await b.close();
})();
