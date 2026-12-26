const { chromium } = require('playwright'); const fs = require('fs');
const EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const L = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  for (const k of L) {
    const [m, f] = k.split('__'); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
    await p.goto('file://' + EC + (m==='1d'?'images-module-1d/':'images-module-' + m + '/') + f + '.html'); await p.waitForTimeout(200);
    await p.addStyleTag({ content: 'aside.annotation{display:none!important}' });
    await p.screenshot({ path: __dirname + '/pages-v/' + k + '.png', fullPage: false });
    await p.close();
  }
  await b.close();
})();
