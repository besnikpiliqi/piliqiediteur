const { ouvrir } = require(process.argv[2] + '/tests/m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2] + '/piliqi-demo.html');
  const { page } = t;
  for (const cle of ['claire','paul','ines','sarah','marc']) {
    await t.aller(cle, { v: 'c', t: 'dash' });
    const nav = await page.evaluate(() => [...document.querySelectorAll('[data-a="go"][data-r]')].filter(x=>x.closest('aside,nav,.side,.fi-side')).map(x => x.textContent.trim().replace(/\s+/g,' ') + ' => ' + x.dataset.r));
    console.log(cle, JSON.stringify(nav,null,0));
  }
  await t.aller('claire', { v: 'dos', d: '0427', t: 'syn' });
  console.log(await page.evaluate(()=>[...document.querySelectorAll('main [data-a="go"][data-r]')].map(x=>x.textContent.trim().replace(/\s+/g,' ')+' => '+x.dataset.r).slice(0,40).join('\n')));
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
