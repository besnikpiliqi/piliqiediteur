const { chromium } = require('playwright');
const path = require('path');
const R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/';
(async () => {
  const b = await chromium.launch();
  const res = [];
  const ok = (c, m) => { res.push((c ? 'OK   ' : 'ÉCHEC ') + m); };
  for (const w of [1280, 390]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    const errs = []; page.on('pageerror', e => errs.push(String(e)));
    const nom = () => path.basename(page.url()).replace('.html', '');
    const ouvrirMenu = async () => { if (w < 900) { await page.locator('button.ham, [data-a=nav]').first().click(); await page.waitForTimeout(80); } };
    const hscroll = async (m) => ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), w + ' · pas de défilement horizontal (' + m + ')');
    // ---- partie 20
    const S = R + '20/sortie/';
    await page.goto('file://' + S + 'index.html');
    await page.locator('a:has-text("Commencer")').first().click();
    ok(nom() === 'E20.1-073-nouvelle-facture-d-achat-fichiers-acceptes-et-documents-joints', w + ' · 20 Commencer → ' + nom());
    await hscroll('20 commencer');
    await page.locator('a:has-text("Ajouter un document")').first().click();
    ok(nom() === 'N20.1-joindre-un-document-libelle', w + ' · « Ajouter un document » → ' + nom());
    await hscroll('20 fenêtre');
    await page.locator('[role=dialog] a:has-text("Fermer")').first().click();
    ok(nom() === 'E20.1-073-nouvelle-facture-d-achat-fichiers-acceptes-et-documents-joints', w + ' · « Fermer » → ' + nom());
    await ouvrirMenu();
    await page.locator('nav.side a:has-text("Fournisseurs")').first().click();
    ok(nom() === 'E20.4-fiche-fournisseur-de-l-etablissement-contact', w + ' · menu « Fournisseurs » → ' + nom());
    await page.locator('a:has-text("Afficher")').first().click();
    ok(nom() === 'E20.2-fiche-achat-piece-et-documents-joints', w + ' · « Afficher » → ' + nom());
    await page.locator('a:has-text("Ajouter une page")').first().click();
    ok(nom() === 'N20.1-joindre-des-fichiers-piece-validee-ajouter-une-page', w + ' · « Ajouter une page » → ' + nom());
    await page.locator('[role=dialog] a:has-text("Fermer")').first().click();
    ok(nom() === 'E20.2-fiche-achat-piece-et-documents-joints', w + ' · « Fermer » → ' + nom());
    // geste d'affichage et geste hors
    const tel = page.locator('[data-essai="affichage"], a.essai-b').first();
    const avant = page.url();
    await page.locator('a:has-text("Télécharger")').first().click({ force: true });
    ok(new URL(page.url()).pathname === new URL(avant).pathname, w + ' · « Télécharger » (affichage) ne change pas de page');
    // ---- partie 20 : comptes bancaires (société)
    await page.goto('file://' + S + 'E20.7-fournisseurs-de-la-societe-filtres-compte.html');
    await page.locator('[aria-label*="Gestes de Distrimobile"], :text("Gestes de Distrimobile")').first().click();
    await page.locator('a:has-text("Voir")').first().click();
    ok(nom() === 'E20.5-fiche-fournisseur-de-la-societe-contact-compte-et-documents', w + ' · « Voir » → ' + nom());
    await page.locator('a:has-text("Afficher l’IBAN")').first().click();
    ok(nom() === 'N20.3-compte-bancaire-iban-affiche', w + ' · « Afficher l’IBAN » → ' + nom());
    await page.locator('a:has-text("Masquer l’IBAN")').first().click();
    ok(nom() === 'E20.5-fiche-fournisseur-de-la-societe-contact-compte-et-documents', w + ' · « Masquer l’IBAN » → ' + nom());
    await page.locator('a:has-text("Changer de compte")').first().click();
    ok(nom() === 'N20.3-changer-de-compte-case-a-cocher', w + ' · « Changer de compte » → ' + nom());
    await page.locator('[role=dialog] a:has-text("Annuler")').first().click();
    ok(nom() === 'E20.5-fiche-fournisseur-de-la-societe-contact-compte-et-documents', w + ' · « Annuler » → ' + nom());
    ok(errs.length === 0, w + ' · 20 : aucune erreur de script ' + errs.join('|'));
    // ---- partie 20b
    const T = R + '20b/sortie/';
    await page.goto('file://' + T + 'index.html');
    await page.locator('a:has-text("Commencer")').first().click();
    ok(nom() === 'F20b.2-E4.11-nouvelle-facture-d-achat-fournisseur-piece', w + ' · 20b Commencer → ' + nom());
    await hscroll('20b commencer');
    await page.locator('a:has-text("Créer")').last().click();
    ok(nom() === 'F20b.3-E5.6-fiche-achat-frais-piece-ouvrable', w + ' · « Créer » → ' + nom());
    await page.locator('a:has-text("Rattacher des frais")').first().click();
    ok(nom() === 'F20b.3-N5.5-frais-piece-ouvrable', w + ' · « Rattacher des frais » → ' + nom());
    await page.locator('[role=dialog] a:has-text("Rattacher")').last().click();
    ok(nom() === 'F20b.3-E5.6-fiche-achat-frais-piece-ouvrable', w + ' · « Rattacher » → ' + nom());
    ok(errs.length === 0, w + ' · 20b : aucune erreur de script ' + errs.join('|'));
    await ctx.close();
  }
  await b.close();
  console.log(res.join('\n'));
})();
