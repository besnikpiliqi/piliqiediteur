const { chromium } = require('playwright');
const path = require('path');
const S = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/23/sortie/';
(async () => {
  const b = await chromium.launch();
  const res = [];
  const ok = (c, m) => { res.push((c ? 'OK   ' : 'ÉCHEC ') + m); };
  for (const w of [1280, 390]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    const errs = []; page.on('pageerror', e => errs.push(String(e)));
    const nom = () => path.basename(page.url()).replace('.html', '');
    const clic = async (sel, attendu, msg) => {
      await page.locator(sel).first().click({ force: true });
      ok(nom() === attendu, w + ' · ' + msg + ' → ' + nom() + (nom() === attendu ? '' : ' (attendu ' + attendu + ')'));
    };
    await page.goto('file://' + S + 'index.html');
    await clic('a:has-text("Commencer")', 'N23.8-compte-de-la-societe-non-branche', 'Commencer');
    await clic('a:has-text("Connecter votre compte Stripe")', 'N23.8-fenetre-brancher-le-compte-de-la-societe', '« Connecter votre compte Stripe »');
    await clic('[role=dialog] a:has-text("Annuler")', 'N23.8-compte-de-la-societe-non-branche', '« Annuler »');
    await clic('a:has-text("Connecter votre compte Stripe")', 'N23.8-fenetre-brancher-le-compte-de-la-societe', '« Connecter votre compte Stripe » (2)');
    await clic('[role=dialog] a:has-text("Continuer vers Stripe")', 'N23.8-fenetre-double-authentification', '« Continuer vers Stripe »');
    await clic('[role=dialog] a:has-text("Confirmer")', 'N23.11-confirmer-le-compte-stripe', '« Confirmer »');
    ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), w + ' · pas de défilement horizontal');
    await clic('a:has-text("Ce n’est pas le bon compte")', 'N23.8-compte-de-la-societe-non-branche', '« Ce n’est pas le bon compte »');
    // page corrigée : Fermer de l'aperçu de relance → fenêtre « Relancer » (depuis l'index)
    await page.goto('file://' + S + 'E23.2-modele-relance-payer-en-ligne.html');
    await clic('[role=dialog] a:has-text("Fermer")', 'E23.3-facture-relancer-lien', 'E23.2 relance : « Fermer »');
    ok(errs.length === 0, w + ' · aucune erreur de script ' + errs.join('|'));
    await ctx.close();
  }
  await b.close();
  console.log(res.join('\n'));
})();
