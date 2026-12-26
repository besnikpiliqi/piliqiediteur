// Position de l'onglet « Livre de police » (pastille) sur deux pages sources, à 1280 de large, pour recouper la capture.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const EC = 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
  for (const p of ['images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html', 'images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html']) {
    const pg = await b.newPage({ viewport: { width: 1280, height: 800 } });
    await pg.goto(EC + p);
    const r = await pg.evaluate(() => {
      const t = [...document.querySelectorAll('button')].find(x => /^Livre de police/.test(x.textContent.trim()));
      if (!t) return null;
      const q = t.getBoundingClientRect();
      return { texte: t.textContent.trim(), x: q.x + scrollX, y: q.y + scrollY, w: q.width, h: q.height };
    });
    console.log(p, JSON.stringify(r));
    await pg.close();
  }
  await b.close();
})();
