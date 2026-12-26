// Rend une fenêtre de la maquette (écran visible seulement), sans la bande d'annotation : node rendre-fenetre.js <sortie.png> <page.html> [...]
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const a = process.argv.slice(2);
  for (let i = 0; i < a.length; i += 2) {
    await p.goto('file://' + a[i + 1]);
    await p.addStyleTag({ content: 'aside.annotation{display:none!important}' });
    await p.waitForTimeout(250);
    await p.screenshot({ path: a[i] });
    console.log(a[i].split('/').pop());
  }
  await b.close();
})();
