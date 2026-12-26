// Vague A : sur la maquette assemblée, chaque bouton du parcours d'inscription d'une entreprise qui ouvre l'étape 3 est
// cliqué pour de vrai et mène à la page à 5 étapes. Usage : node essai-frise.js <port> (serveur de publie-tout déjà lancé)
const { chromium } = require('playwright');
const fs = require('fs');
const PORT = process.argv[2] || '8799';
const BASE = 'http://127.0.0.1:' + PORT + '/essai.html';
const MAN = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const hashDe = (nn, nom) => { const i = MAN.parties[nn].pages.findIndex(p => p[0] === nom); if (i < 0) throw new Error('page absente ' + nn + ':' + nom); return '#p-' + nn + '-' + i; };
const CIBLE = ['2b', 'A3-inscription-proprietaire-v2'];
const BOUTONS = [['2', 'A2-inscription-siren', 'Continuer'], ['2', 'A2-diffusion-partielle', 'Continuer'],
  ['2', 'A4-inscription-envoyee', 'recommencez la demande'], ['2', 'L3-lien-confirmation', 'Modifier'],
  ['2', 'L3-lien-case-non-cochee', 'Modifier'], ['2', 'L3-lien-trop-de-courriers', 'Modifier'],
  ['2b', 'L3-lien-adresse-introuvable', 'Modifier']];
(async () => {
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  const errs = [];
  let fautes = 0;
  pg.on('pageerror', e => errs.push('pageerror ' + e.message));
  const attendre = async h => {
    await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande'), h, { timeout: 15000 });
    await pg.waitForTimeout(350);
  };
  const aller = async (nn, nom) => {
    const h = hashDe(nn, nom);
    await pg.click('#qr-bande a[href="#parties"]');
    await pg.waitForFunction(() => !!document.querySelector('.parties'), null, { timeout: 15000 });
    const det = pg.locator('details[data-nn="' + nn + '"]');
    if (!(await det.evaluate(d => d.open))) await det.locator('summary').click();
    await det.locator('a[href="' + h + '"]').click();
    await attendre(h);
  };
  const lire = () => pg.evaluate(() => {
    const m = document.querySelector('main') || document.body;
    const t = (m.innerText || '').replace(/\s+/g, ' ');
    return { etape: (/Étape \d+ sur \d+/.exec((m.textContent || '').replace(/\s+/g, ' ')) || [null])[0], vente: /Votre vente/.test(t) };
  });
  await pg.goto(BASE);
  await pg.waitForFunction(() => !!document.getElementById('qr-role'), null, { timeout: 15000 });
  await pg.selectOption('#qr-role', 'v2');
  await pg.waitForTimeout(800);
  for (const [nn, page, libelle] of BOUTONS) {
    await aller(nn, page);
    const avant = await pg.evaluate(() => location.hash);
    await pg.locator('a, button').filter({ hasText: libelle }).locator('visible=true').first().click({ timeout: 5000 });
    await pg.waitForFunction(x => location.hash !== x, avant, { timeout: 8000 });
    const h = await pg.evaluate(() => location.hash);
    await attendre(h);
    const e = await lire();
    const ok = h === hashDe(...CIBLE) && e.etape === 'Étape 3 sur 5' && !e.vente;
    if (!ok) fautes++;
    console.log(nn + ':' + page, '« ' + libelle + ' »', '->', h, e.etape, ok ? 'OK' : 'FAUTE');
    if (page === 'A2-inscription-siren') {
      const h3 = await pg.evaluate(() => location.hash);
      await pg.locator('a, button').filter({ hasText: 'Recevoir le lien d’inscription' }).locator('visible=true').first().click({ timeout: 5000 });
      await pg.waitForFunction(x => location.hash !== x, h3, { timeout: 8000 });
      const h4 = await pg.evaluate(() => location.hash);
      const ok4 = h4 === hashDe('2', 'A4-inscription-envoyee');
      if (!ok4) fautes++;
      console.log('  puis « Recevoir le lien d’inscription » ->', h4, ok4 ? 'OK' : 'FAUTE');
    }
  }
  await b.close();
  console.log('boutons', BOUTONS.length, 'fautes', fautes, 'erreurs JS', errs.length, errs.slice(0, 3));
  process.exit(fautes || errs.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
