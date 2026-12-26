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
    const ouvrirMenu = async () => { if (w < 900) { await page.locator('button.ham, [data-a=nav]').first().click(); await page.waitForTimeout(80); } };
    // parcours 1
    await page.goto('file://' + S + 'index.html');
    await page.locator('a:has-text("Commencer")').first().click();
    ok(nom() === 'N24.11-premieres-etapes-votre-formule', w + ' · Commencer → ' + nom());
    ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), w + ' · pas de défilement horizontal (N24.11)');
    await ouvrirMenu();
    await page.locator('nav.side a:has-text("Vérification")').first().click();
    ok(nom() === 'E24.1-verification-validee-abonnement-proprietaire', w + ' · menu « Vérification » → ' + nom());
    const voir = page.locator('a:has-text("Voir votre abonnement"), button:has-text("Voir votre abonnement")').first();
    const html = await voir.evaluate(e => e.outerHTML.slice(0, 220));
    const avant = page.url();
    await voir.click({ force: true });
    ok(new URL(page.url()).pathname === new URL(avant).pathname && (await voir.getAttribute("data-essai")) === "manque", w + ' · « Voir votre abonnement » (EG) ne mène nulle part : écran à dessiner · ' + html);
    // parcours 2
    await page.goto('file://' + S + 'index.html');
    await page.locator('a[href="N24.1-abonnement-actif.html"]').first().click();
    ok(nom() === 'N24.1-abonnement-actif', w + ' · index → ' + nom());
    ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), w + ' · pas de défilement horizontal (abonnement actif)');
    await page.locator('a:has-text("Changer votre formule et vos options")').first().click();
    ok(nom() === 'N24.10-changer-votre-formule-fenetre', w + ' · « Changer votre formule et vos options » → ' + nom());
    ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), w + ' · pas de défilement horizontal (fenêtre)');
    await page.locator('[role=dialog] a:has-text("Annuler")').first().click();
    ok(nom() === 'N24.1-abonnement-actif', w + ' · « Annuler » → ' + nom());
    await page.locator('a:has-text("Changer votre formule et vos options")').first().click();
    await page.locator('[role=dialog] a:has-text("Enregistrer le changement")').first().click();
    ok(nom() === 'N24.1-abonnement-baisse-a-venir', w + ' · « Enregistrer le changement » → ' + nom());
    await page.locator('a:has-text("Annuler ce changement")').first().click();
    ok(nom() === 'N24.1-abonnement-actif', w + ' · « Annuler ce changement » → ' + nom());
    await page.locator('a:has-text("Passer à l’année")').first().click();
    ok(nom() === 'N24.13-passer-a-l-annee-fenetre', w + ' · « Passer à l’année » → ' + nom());
    await page.locator('[role=dialog] a:has-text("Fermer"), [role=dialog] a:has-text("Annuler")').first().click();
    ok(nom() === 'N24.1-abonnement-actif', w + ' · fermer la fenêtre → ' + nom());
    ok(errs.length === 0, w + ' · aucune erreur de script ' + errs.join('|'));
    await ctx.close();
  }
  await b.close();
  console.log(res.join('\n'));
})();
