const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [nom, url] of [['source', 'file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-14/R14.1-avant-votre-lien.html'], ['construite', 'file://' + __dirname + '/moteur/parties/14/sortie/R14.1-avant-votre-lien.html']]) {
    const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
    await p.goto(url);
    const r = await p.evaluate(() => { const el = [...document.querySelectorAll('span,a')].find(e => e.textContent.trim() === 'Journaux' && e.getAttribute('role')); if (!el) return 'absent'; const s = getComputedStyle(el); const q = el.getBoundingClientRect(); return [el.tagName, el.className, s.color, s.backgroundColor, s.fontWeight, s.fontSize, s.padding, s.borderBottom, Math.round(q.width)+'x'+Math.round(q.height)].join(' | '); });
    console.log(nom, r);
  }
  await b.close();
})();
