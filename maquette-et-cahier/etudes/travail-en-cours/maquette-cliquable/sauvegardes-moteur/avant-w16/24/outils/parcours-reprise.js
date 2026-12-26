const { chromium } = require('playwright');
const path = require('path');
const S = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/24/sortie/';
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
    const ouvrirMenu = async () => { if (w < 900) { await page.locator('button.ham, [data-a=nav]').first().click(); await page.waitForTimeout(80); } };
    await page.goto('file://' + S + 'index.html');
    await clic('a:has-text("Commencer")', 'N24.11-premieres-etapes-votre-formule', 'Commencer');
    await ouvrirMenu();
    await clic('nav.side a:has-text("Vérification")', 'E24.1-verification-validee-abonnement-proprietaire', 'menu « Vérification »');
    const ajouter = page.locator('a:has-text("Ajouter un moyen de paiement")').first();
    ok((await ajouter.getAttribute('data-essai')) === 'lien-exemple', w + ' · « Ajouter un moyen de paiement » est marqué Autre exemple');
    await clic('a:has-text("Ajouter un moyen de paiement")', 'N24.3-fenetre-carte', '« Ajouter un moyen de paiement »');
    await clic('[role=dialog] a:has-text("Annuler")', 'N24.1-abonnement-actif', '« Annuler » de la fenêtre');
    await page.goBack(); await page.goBack();
    ok(nom() === 'E24.1-verification-validee-abonnement-proprietaire', w + ' · retour navigateur → ' + nom());
    await clic('a:has-text("Voir votre abonnement")', 'N24.1-abonnement-actif', '« Voir votre abonnement »');
    ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), w + ' · pas de défilement horizontal (abonnement)');
    await clic('a:has-text("Changer votre formule et vos options")', 'N24.10-changer-votre-formule-fenetre', '« Changer votre formule et vos options »');
    await clic('[role=dialog] a:has-text("Enregistrer le changement")', 'N24.1-abonnement-baisse-a-venir', '« Enregistrer le changement »');
    await clic('a:has-text("Annuler ce changement")', 'N24.1-abonnement-actif', '« Annuler ce changement »');
    await clic('a:has-text("Passer à l’année")', 'N24.13-passer-a-l-annee-fenetre', '« Passer à l’année »');
    await clic('[role=dialog] a:has-text("Passer à l’année")', 'N24.1-abonnement-a-l-annee', 'confirmer « Passer à l’année »');
    await clic('a:has-text("Revenir au paiement chaque mois")', 'N24.13-revenir-au-mois-fenetre', '« Revenir au paiement chaque mois »');
    await clic('[role=dialog] a:has-text("Revenir au paiement chaque mois")', 'N24.1-abonnement-actif', 'confirmer « Revenir au paiement chaque mois »');
    ok(errs.length === 0, w + ' · aucune erreur de script ' + errs.join('|'));
    if (w === 1280) await page.screenshot({ path: S + '../controle/parcours-1280-fin.png' });
    await ctx.close();
  }
  await b.close();
  console.log(res.join('\n'));
})();
