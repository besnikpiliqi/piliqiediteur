const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const r = await t.page.evaluate(() => ({ info20: ic('info',20), check20: ic('check',20), warn20: ic('warn',20), check12: ic('check',12), check14: ic('check',14), info14: ic('info',14), warn14: ic('warn',14), clock14: ic('clock',14) }));
  fs.writeFileSync(__dirname + '/icones.json', JSON.stringify(r, null, 1));
  console.log(Object.keys(r), r.check12);
  await t.fermer();
})();
