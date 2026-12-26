const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.join(dir, 'sommaire.html'));
  const etapes = ['Commencer'];
  await p.click('a.go');
  console.log('1', path.basename(p.url()));
  // suivre les liens marqués lien/lien-exemple qui ne sont pas de menu, 6 fois, en préférant des libellés du parcours
  const voulus = [/valid|continuer|choisir/i, /abonnement/i, /changer votre formule/i, /enregistrer|confirmer|valider/i, /passer à l.année/i, /revenir/i];
  for (let k = 0; k < voulus.length; k++) {
    const liens = await p.$$eval('a[data-essai="lien"],a[data-essai="lien-exemple"]', as => as.map(a => ({t: a.textContent.trim().slice(0, 50), h: a.getAttribute('href'), m: a.dataset.essai, menu: !!a.closest('nav,aside.side,#side')})));
    const c = liens.find(l => !l.menu && voulus[k].test(l.t) && l.h && !l.h.startsWith('#')) || null;
    if (!c) { console.log('  pas de lien pour', voulus[k], '— liens de contenu :', liens.filter(l => !l.menu).slice(0, 8).map(l => l.t).join(' | ')); continue; }
    await p.goto(new URL(c.h, p.url()).href);
    console.log(k + 2, c.m, '«' + c.t + '» ->', path.basename(p.url()));
  }
  console.log('erreurs de script :', errs.length);
  await b.close();
})();
