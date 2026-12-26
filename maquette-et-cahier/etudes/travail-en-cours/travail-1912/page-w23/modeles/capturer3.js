// Fenêtre « Poser une question au client » de l'origine (dossier 0633, vue Suivi des pièces)
const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  await t.aller('claire', { v: 'dos', d: '0633', t: 'vach' });
  await t.clic('[data-a="cptm"][data-v="C"]');
  await page.waitForTimeout(300);
  await t.clic('[data-a="cptq"]');
  await page.waitForTimeout(400);
  await page.screenshot({ path: __dirname + '/modele-question.png' });
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
