const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, n] of [[1280, 'large'], [390, 'tel']]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    const err = []; p.on('pageerror', e => err.push(e.message)); p.on('console', m => { if (m.type() === 'error') err.push(m.text()); });
    await p.goto('http://127.0.0.1:8765/essai.html');
    await p.waitForTimeout(600);
    await p.screenshot({ path: 'vue-' + n + '.png' });
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    await p.click('button.fiche[data-p="cabinet/suivi-des-pieces"]');
    await p.waitForSelector('.ecr', { timeout: 8000 });
    const ecrs = await p.$$eval('.ecr', x => x.length);
    await p.click('.ecr >> nth=0 >> summary');
    await p.waitForTimeout(300);
    await p.screenshot({ path: 'volet-' + n + '.png' });
    const txt = await p.$eval('.ecr .ecr__corps', x => x.innerText.slice(0, 600));
    await p.keyboard.press('Escape');
    const ferme = await p.$eval('#volet', x => x.hidden);
    await p.click('.opt[data-q="QP1"][data-l="b"]');
    const resume = await p.$eval('#resume-texte', x => x.textContent);
    console.log(n, 'scrollWidth', sw, 'écrans', ecrs, 'fermé', ferme, 'erreurs', JSON.stringify(err));
    console.log(txt); console.log('résumé:', resume);
    await p.close();
  }
  await b.close();
})();
