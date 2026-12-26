const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  await t.aller('claire', { v: 'dos', d: process.argv[2] || '0633', t: 'vach' });
  await t.clic('[data-a="cptm"][data-v="A"]');
  console.log((await t.texte('main')).slice(0, 1500));
  console.log(await page.evaluate(() => [...document.querySelectorAll('main [data-a]')].map(e=>e.dataset.a+'|'+(e.dataset.v||e.dataset.j||'')+'|'+e.textContent.trim().slice(0,30)).slice(0,60).join('\n')));
  await t.fermer();
})();
