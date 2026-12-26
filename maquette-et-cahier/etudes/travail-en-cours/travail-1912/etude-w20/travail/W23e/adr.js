const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await t.aller('claire', { v: 'dos', d: '0633', t: 'vach' });
  console.log(JSON.stringify(await page.evaluate(() => [['0702','LYO'],['0655','NTE'],['0633','LYN'],['0641','PAR']].map(([d,g]) => { try { const f = etabFiche(d,g); const I = FICHE_SOC[d] ? identite(d) : {}; return [d,g,f.nom,f.adr,f.cp,f.ville,I.rs||rsClient(d)]; } catch(e) { return [d,g,String(e)]; } }))));
  await t.fermer();
})();
