const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [dir, debut, ...libs] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  await p.goto('file://' + path.join(dir, debut));
  console.log('départ', debut);
  for (const l of libs) {
    const liens = await p.$$eval('a[href]', as => as.map(a => ({t: a.textContent.replace(/\s+/g, ' ').trim(), h: a.getAttribute('href'), m: a.dataset.essai || ''})));
    const c = liens.find(x => x.t.toLowerCase().includes(l.toLowerCase()) && (x.m === 'lien' || x.m === 'lien-exemple'));
    if (!c) {
      const autres = liens.filter(x => x.t.toLowerCase().includes(l.toLowerCase()));
      console.log('  ✗ «' + l + '» : pas de lien' + (autres.length ? ' (marque ' + autres.map(x => x.m || 'aucune').join(',') + ')' : ''));
      break;
    }
    await p.goto(new URL(c.h, p.url()).href);
    console.log('  ✓ «' + c.t.slice(0, 60) + '»', c.m === 'lien-exemple' ? '[Autre exemple]' : '', '->', path.basename(p.url()));
  }
  await b.close();
})();
