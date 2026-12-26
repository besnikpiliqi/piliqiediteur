// Sonde de l'index « Tous les écrans » de publie-tout. Lecture seule.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  await pg.goto('http://127.0.0.1:8792/essai.html#parties');
  await pg.waitForTimeout(1500);
  const l = await pg.locator('a, button').evaluateAll(es => es.filter(e => e.getClientRects().length > 0).map(e => [e.tagName, e.getAttribute('class'), e.getAttribute('href'), e.textContent.trim().replace(/\s+/g, ' ').slice(0, 60)]));
  console.log(l.length); for (const x of l.slice(0, 15)) console.log(JSON.stringify(x));
  for (const x of l.filter(x => /21|15/.test(x[3]) ).slice(0, 10)) console.log('P', JSON.stringify(x));
  await b.close();
})();
