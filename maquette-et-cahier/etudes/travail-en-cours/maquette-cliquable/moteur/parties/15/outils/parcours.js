const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const S = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/15/sortie/';
const OUT = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/15/controle/';
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 });
  const nom = () => pg.url().split('/').pop().replace('.html', '');
  const pas = []; process.on('exit', () => console.log(pas.join('\n')));
  await pg.goto('file://' + S + 'index.html');
  await pg.click('a.go'); pas.push('Commencer -> ' + nom());
  const clic = async (texte, nth = 0) => {
    const loc = pg.locator('a:not(nav.side a):not(header a)').filter({ hasText: new RegExp('^\\s*' + texte + '\\s*$') }).nth(nth);
    await loc.click({ timeout: 5000 }); pas.push('« ' + texte + ' » -> ' + nom());
  };
  await clic('Nouvelle demande');
  await pg.screenshot({ path: OUT + 'p1.png' });
  await pg.locator('[role=dialog] a', { hasText: /^\s*Annuler\s*$/ }).first().click(); pas.push('Annuler -> ' + nom());
  await clic('Annuler la demande', 0);
  await pg.screenshot({ path: OUT + 'p2.png' });
  await pg.locator('[role=dialog] a', { hasText: /Garder la demande/ }).first().click(); pas.push('Garder la demande -> ' + nom());
  await clic('Redemander', 0);
  await pg.locator('[role=dialog] a', { hasText: /^\s*Annuler\s*$/ }).first().click(); pas.push('Annuler -> ' + nom());
  await pg.locator('nav.side a', { hasText: /Messagerie/ }).first().click(); pas.push('menu Messagerie -> ' + nom());
  await clic('Nouveau fil');
  await pg.screenshot({ path: OUT + 'p3.png' });
  await pg.locator('[role=dialog] a').first().click({ timeout: 5000 }); pas.push('Fermer -> ' + nom());
  await pg.locator('nav.side a', { hasText: /Accueil/ }).first().click(); pas.push('menu Accueil -> ' + nom());
  await clic('Ouvrir les échanges', 0);
  pas.push('(fin) ' + nom());

  await b.close();
})().catch(e => { console.log('ERREUR', e.message.split('\n')[0]); process.exit(1); });
