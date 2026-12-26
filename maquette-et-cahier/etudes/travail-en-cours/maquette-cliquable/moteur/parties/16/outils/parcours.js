const { chromium } = require('playwright');
const path = require('path');
const S = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/16/sortie/';
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + S + 'R16.1-synthese-tenue-par-mon-cabinet.html');
  const etapes = [
    ['main a:text-is("Écritures"), .content a:text-is("Écritures")', 'onglet Écritures'],
    ['a:text-is("Nouvelle écriture")', 'Nouvelle écriture'],
    ['a:text-is("Enregistrer au brouillard")', 'Enregistrer au brouillard'],
    ['a:text-is("Écritures")', 'fil d’Ariane / onglet Écritures'],
    ['a:text-is("Extourner")', 'Extourner'],
    ['a:text-is("Saisir la correction")', 'Saisir la correction'],
  ];
  const vus = [];
  const nom = () => path.basename(pg.url());
  vus.push('départ : ' + nom());
  for (const [sel, lib] of etapes) {
    const l = pg.locator(sel).first();
    const n = await l.count();
    if (!n) { vus.push('INTROUVABLE : ' + lib + ' sur ' + nom()); break; }
    const href = await l.getAttribute('href');
    await Promise.all([pg.waitForURL('**/*.html', { timeout: 5000 }).catch(() => {}), l.click()]);
    vus.push(lib + ' -> ' + nom() + ' (href ' + href + ')');
  }
  await pg.goBack();
  vus.push('retour -> ' + nom());
  await pg.screenshot({ path: '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/16/outils/parcours-fin.png' });
  console.log(vus.join('\n'));
  await b.close();
})();
