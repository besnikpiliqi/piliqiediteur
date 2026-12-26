const M = process.argv[2]; const OUT = __dirname + '/modeles/';
const { ouvrir } = require(M + '/tests/m1-outils');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html'); const { page } = t;
  for (const [nom, cle] of [['menu-cabinet-claire', 'claire'], ['menu-cabinet-paul', 'paul']]) {
    await t.aller(cle, { v: 'c', t: 'dash' });
    const s = await page.$('#side'); await s.screenshot({ path: OUT + nom + '.png' });
    console.log(nom, await page.evaluate(() => document.querySelector('#side').innerText.replace(/\s+/g, ' ')));
  }
  await t.aller('claire', { v: 'c', t: 'dash' });
  await page.click('.who'); await page.waitForTimeout(300); await page.screenshot({ path: OUT + 'menu-du-compte.png', clip: { x: 640, y: 0, width: 640, height: 450 } });
  await page.keyboard.press('Escape'); await page.evaluate(() => { try { closePop(); } catch (e) {} });
  await page.click('.bell'); await page.waitForTimeout(300); await page.screenshot({ path: OUT + 'cloche.png', clip: { x: 640, y: 0, width: 640, height: 600 } });
  console.log(t.erreurs.join('\n')); await t.fermer();
})();
