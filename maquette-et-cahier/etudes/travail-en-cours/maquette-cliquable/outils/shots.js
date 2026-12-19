const { chromium } = require('playwright');
const fs = require('fs');
const src = JSON.parse(fs.readFileSync(__dirname + '/sources.json'));
const OUT = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23/';
const SH = __dirname + '/shots/';
const only = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  fs.mkdirSync(SH, { recursive: true });
  for (const theme of ['light', 'dark']) {
    for (const w of [1280, 390]) {
      const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1, colorScheme: theme });
      const page = await ctx.newPage();
      for (const n of Object.keys(src)) {
        if (only.length && !only.includes(n)) continue;
        for (const v of ['orig', 'new']) {
          const url = v === 'orig' ? 'file://' + src[n] : 'file://' + OUT + n + '.html';
          await page.goto(url, { waitUntil: 'load' });
          await page.addStyleTag({ content: 'aside.annotation,#essai-notes,.essai-retour{display:none!important}' });
          if (v === 'new') await page.evaluate(() => { const m = document.getElementById('essai-marques'); if (m) m.remove(); });
          await page.waitForTimeout(30);
          await page.screenshot({ path: `${SH}${n}__${w}__${theme}__${v}.png`, fullPage: true });
        }
      }
      await ctx.close();
    }
  }
  await b.close();
})();
