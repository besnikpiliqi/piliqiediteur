const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  const req = [];
  p.on('request', r => { if (!r.url().startsWith('file:')) req.push(r.url()); });
  await p.goto('file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html');
  // open all details
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
  const t = await p.evaluate(() => document.body.innerText);
  require('fs').writeFileSync('texte.txt', t);
  console.log('requests', req);
  await b.close();
})();
