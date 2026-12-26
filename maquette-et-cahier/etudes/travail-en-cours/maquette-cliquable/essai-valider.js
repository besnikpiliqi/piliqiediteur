const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [nom, url] of [['source', 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-2d/VC3-code-expire-bientot.html'], ['construite', 'file://' + __dirname + '/moteur/parties/2d/sortie/VC3-code-expire-bientot.html']]) {
    const p = await b.newPage({ viewport: { width: 390, height: 900 } });
    await p.goto(url);
    const r = await p.evaluate(() => { const el = [...document.querySelectorAll('button,a')].find(e => e.textContent.trim() === 'Valider'); if (!el) return 'absent'; const s = getComputedStyle(el); return [el.tagName, el.className, s.backgroundColor, s.backgroundImage.slice(0,60), s.color, s.opacity, s.filter].join(' | '); });
    console.log(nom, r);
  }
  await b.close();
})();
