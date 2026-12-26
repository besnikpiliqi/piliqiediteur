const { chromium } = require('playwright');
const path = require('path');
const S = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/03/sortie/';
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
    await clic('a:has-text("Commencer")', 'E3.1-parametres-fiscaux-ajouts', 'Commencer');
    await clic('main a:text-is("Changer")', 'N3.1-regime-de-tva-deja-prevu', '« Changer » (régime, un changement est déjà prévu)');
    await clic('[role=dialog] a:has-text("Ouvrir l’historique")', 'N3.7-historique-des-reglages-fiscaux', '« Ouvrir l’historique »');
    await clic('a:text-is("Corriger")', 'N3.7-historique-des-reglages-fiscaux-corriger', '« Corriger »');
    await clic('[role=dialog] a:text-is("Annuler cette saisie")', 'N3.7-historique-des-reglages-fiscaux', '« Annuler cette saisie »');
    if (w < 700) { await page.locator('.ham').first().click(); await page.waitForTimeout(700); }
    await clic('nav.side a:has-text("Tableau de bord")', 'E3.8-a-faire-regimes-et-exercice', 'menu « Tableau de bord »');
    await clic('a:text-is("Passer au mensuel")', 'N3.2-rythme-de-la-ca3-passage-d-office', 'carte « Passer au mensuel »');
    await clic('[role=dialog] a:text-is("Annuler")', 'F3.5-parametres-fiscaux-enregistrer-ouvre-la-fenetre-datee', '« Annuler » de la fenêtre');
    await clic('a:text-is("Enregistrer")', 'N3.3-option-pour-les-debits-opter', '« Enregistrer » (F3.5 : la fenêtre datée de l’option pour les débits)');
    ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), w + ' · pas de défilement horizontal');
    ok(errs.length === 0, w + ' · aucune erreur de script ' + errs.join('|'));
    await ctx.close();
  }
  await b.close();
  console.log(res.join('\n'));
})();
