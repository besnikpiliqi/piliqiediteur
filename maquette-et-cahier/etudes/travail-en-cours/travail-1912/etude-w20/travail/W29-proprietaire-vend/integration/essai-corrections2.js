// Vérification 2 de la vague A : chaque lien corrigé est cliqué pour de vrai dans la maquette assemblée.
// Usage : NODE_PATH=$(npm root -g) node essai-corrections2.js <port> (serveur de publie-tout déjà lancé)
const { chromium } = require('playwright');
const fs = require('fs');
const PORT = process.argv[2] || '8799';
const BASE = 'http://127.0.0.1:' + PORT + '/essai.html';
const MAN = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const hashDe = (nn, nom) => { const i = MAN.parties[nn].pages.findIndex(p => p[0] === nom); if (i < 0) throw new Error('page absente ' + nn + ':' + nom); return '#p-' + nn + '-' + i; };
const REFUS = ['20', 'N20.3-refuser-le-compte-motif-obligatoire'];
const COMPTE = ['20', 'N20.3-compte-bancaire-a-confirmer-proprietaire'];
const LIVRE = ['12', 'N12.1-cloture-livre-police-etablissement'];
let fautes = 0;
const dire = (ok, m) => { if (!ok) fautes++; console.log(m, ok ? 'OK' : 'FAUTE'); };
(async () => {
  const b = await chromium.launch();
  const errs = [];
  for (const largeur of [1280, 390]) {
    console.log('--- largeur ' + largeur);
    const pg = await (await b.newContext({ viewport: { width: largeur, height: 900 } })).newPage();
    pg.on('pageerror', e => errs.push('pageerror ' + e.message));
    const attendre = async h => {
      await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande'), h, { timeout: 15000 });
      await pg.waitForTimeout(350);
    };
    const ici = () => pg.evaluate(() => location.hash);
    const aller = async (nn, nom) => {
      const h = hashDe(nn, nom);
      await pg.click('#qr-bande a[href="#parties"]');
      await pg.waitForFunction(() => !!document.querySelector('.parties'), null, { timeout: 15000 });
      const det = pg.locator('details[data-nn="' + nn + '"]');
      if (!(await det.evaluate(d => d.open))) await det.locator('summary').click();
      await det.locator('a[href="' + h + '"]').click();
      await attendre(h);
    };
    const bouton = (racine, texte) => pg.locator(racine + ' a, ' + racine + ' button').filter({ hasText: texte }).locator('visible=true').first();
    const cliquer = async loc => {
      const avant = await ici();
      await loc.click({ timeout: 5000 });
      await pg.waitForFunction(x => location.hash !== x, avant, { timeout: 8000 });
      const h = await ici();
      await attendre(h);
      return h;
    };
    const debut = async role => {
      await pg.goto(BASE);
      await pg.waitForFunction(() => !!document.getElementById('qr-role'), null, { timeout: 15000 });
      await pg.selectOption('#qr-role', role);
      await pg.waitForTimeout(800);
    };

    // 1. compte bancaire à confirmer : « Refuser » ouvre la fenêtre de refus du compte, « Annuler » revient
    await debut('r1');
    await aller(...COMPTE);
    let h = await cliquer(bouton('main', 'Refuser'));
    dire(h === hashDe(...REFUS) && /Refuser le compte/.test(await pg.locator('[role="dialog"]').innerText()), '20 compte à confirmer « Refuser » -> ' + h);
    h = await cliquer(bouton('[role="dialog"]', 'Annuler'));
    dire(h === hashDe(...COMPTE), '20 fenêtre de refus « Annuler » -> ' + h);
    await aller('20', 'N20.3-confirmer-le-compte');
    const cible = await pg.evaluate(() => Array.from(document.querySelectorAll('[role="dialog"] a')).filter(a => a.textContent.trim() === 'Refuser').map(a => a.getAttribute('href')));
    dire(cible.length === 1 && cible[0].indexOf('N20.3-refuser-le-compte-motif-obligatoire') >= 0, '20 confirmer le compte « Refuser » : ' + JSON.stringify(cible));
    h = await cliquer(bouton('[role="dialog"]', 'Refuser'));
    dire(h === hashDe(...REFUS), '20 confirmer le compte « Refuser » (clic) -> ' + h);

    // 2. clôture du livre de police : « Annuler » puis « Fermer » ferment sur place, sur le livre
    for (const nom of ['Annuler', 'Fermer']) {
      await debut('r1');
      await aller(...LIVRE);
      const dlg = pg.locator('[role="dialog"]');
      dire(await dlg.isVisible(), '12 la fenêtre de clôture est ouverte');
      const b1 = nom === 'Fermer' ? pg.locator('[role="dialog"] [aria-label="Fermer"]').first() : bouton('[role="dialog"]', 'Annuler');
      await b1.click({ timeout: 5000 });
      await pg.waitForTimeout(500);
      const apres = await ici();
      const main = await pg.evaluate(() => { const m = document.querySelector('main'); return m ? m.innerText.replace(/\s+/g, ' ') : ''; });
      dire(apres === hashDe(...LIVRE) && !(await dlg.isVisible()) && /Livre de police · Nantes · Talensac/.test(main), '12 « ' + nom + ' » ferme la fenêtre sur place, livre de Nantes dessous (' + apres + ')');
      const voiles = await pg.evaluate(() => Array.from(document.querySelectorAll('.pile-m__voile, .voile, .ov')).filter(v => { const r = v.getBoundingClientRect(); return r.width > 0 && r.height > 0; }).length);
      dire(voiles === 0, '12 « ' + nom + ' » : aucun voile ne reste (' + voiles + ')');
      // « Clore » mène à la page affichée : la fenêtre fermée sur place se rouvre
      await pg.locator('main a, main button').filter({ hasText: /^\s*Clore\s*$/ }).locator('visible=true').first().click({ timeout: 5000 });
      await dlg.waitFor({ state: 'visible', timeout: 8000 }).catch(() => {});
      dire(await dlg.isVisible() && (await ici()) === hashDe(...LIVRE), '12 « Clore » rouvre la fenêtre après « ' + nom + ' »');
      await (nom === 'Fermer' ? pg.locator('[role="dialog"] [aria-label="Fermer"]').first() : bouton('[role="dialog"]', 'Annuler')).click({ timeout: 5000 });
      await pg.waitForTimeout(400);
      dire(!(await dlg.isVisible()), '12 « ' + nom + ' » la referme');
    }

    // 3. vendeur : « Factures » de son menu de référence mène à F6.10, dont « Ma caisse » ouvre la page « Ma caisse »
    await debut('r9');
    const menu = async texte => {
      if (largeur < 900) { const ham = pg.locator('.ham').locator('visible=true').first(); if (await ham.count()) await ham.click(); await pg.waitForTimeout(300); }
      return cliquer(pg.locator('#side a, #side button').filter({ hasText: new RegExp('^\\s*' + texte + '\\s*$') }).locator('visible=true').first());
    };
    h = await menu('Factures');
    dire(h === hashDe('06', 'F6.10-fiche-ticket-sans-bouton-avoir'), 'vendeur « Factures » -> ' + h);
    h = await menu('Ma caisse');
    dire(h === hashDe('06', 'E6.6-ma-caisse-especes-a-part') && /Ma caisse/.test(await pg.locator('main').innerText()), 'vendeur « Ma caisse » de F6.10 -> ' + h);
    await pg.context().close();
  }
  await b.close();
  console.log('fautes', fautes, 'erreurs JS', errs.length, errs.slice(0, 3));
  process.exit(fautes || errs.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
