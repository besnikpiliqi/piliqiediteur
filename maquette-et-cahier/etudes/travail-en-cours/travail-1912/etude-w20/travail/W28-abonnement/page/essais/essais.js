// Essais de SP17 : node essais.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const PAGE = path.resolve(__dirname, '..', 'SP17-abonnement-des-cabinets.html');
const URL_PAGE = 'file://' + PAGE;
const IMAGES = path.resolve(__dirname, '..', 'images');
const SITE = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/site-public';

let echecs = 0;
const norme = (s) => (s || '').replace(/[\u00a0\u202f]/g, ' ').replace(/’/g, "'").replace(/\s+/g, ' ').trim();
function verifier(nom, obtenu, attendu) {
  const ok = JSON.stringify(obtenu) === JSON.stringify(attendu);
  if (!ok) { echecs += 1; }
  console.log((ok ? 'OK    ' : 'ÉCHEC ') + nom + ' : ' + JSON.stringify(obtenu) + (ok ? '' : ' (attendu ' + JSON.stringify(attendu) + ')'));
}

async function ouvrir(browser, largeur, theme, erreurs, requetes) {
  const contexte = await browser.newContext({ viewport: { width: largeur, height: largeur < 500 ? 844 : 800 }, deviceScaleFactor: 1, colorScheme: theme, reducedMotion: 'reduce' });
  const page = await contexte.newPage();
  page.on('pageerror', (e) => erreurs.push(String(e)));
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') { erreurs.push(m.text()); } });
  page.on('request', (r) => { if (!r.url().startsWith('data:')) { requetes.push(r.url()); } });
  await page.goto(URL_PAGE);
  await page.evaluate(() => document.fonts.ready);
  return page;
}

(async () => {
  const browser = await chromium.launch();
  const erreurs = [];
  const requetes = [];
  const page = await ouvrir(browser, 1280, 'light', erreurs, requetes);

  const texte = async (sel) => norme(await page.locator(sel).first().textContent());
  const cab = () => texte('#cab-recap [data-total]');
  const cli = () => texte('#cli-recap [data-total]');
  const offert = () => texte('#cli-recap [data-offert]');
  const ligne = (volet, cle) => page.locator('#' + volet + '-recap [data-ligne="' + cle + '"]').count().then((n) => (n ? texte('#' + volet + '-recap [data-ligne="' + cle + '"]') : null));
  const montant = (volet, cle) => page.locator('#' + volet + '-recap [data-ligne="' + cle + '"] dd').textContent().then(norme);
  const saisir = async (champ, valeur) => { await page.fill('#' + champ, String(valeur)); await page.locator('#' + champ).blur(); };
  const exemple = (nom) => page.click('[data-exemple="' + nom + '"]');
  // Un bouton à sa limite se dit inactif (aria-disabled) : on le clique quand même, au milieu de l'écran pour ne pas toucher l'en-tête collé.
  const cliquerButee = async (loc) => { await loc.evaluate((e) => e.scrollIntoView({ block: 'center' })); await loc.click({ force: true }); };

  console.log('--- Départ');
  verifier('police chargée (Inter incluse)', await page.evaluate(() => document.fonts.check('16px "PILIQI Inter"') && [...document.fonts].some((f) => f.family.includes('PILIQI Inter') && f.status === 'loaded')), true);
  verifier('cabinet au départ', await cab(), 'Rien à payer');
  verifier('client au départ', await cli(), '28,00 € HT');
  verifier('client au départ, 3 mois', await offert(), 'Rien à payer');

  console.log('--- Trois exemples (1re année)');
  for (const [nom, attendu] of [['petit', 'Rien à payer'], ['moyen', '16,00 € HT'], ['grand', '113,00 € HT']]) {
    await exemple(nom);
    verifier('exemple ' + nom, await cab(), attendu);
    verifier('exemple ' + nom + ' marqué pressé', await page.getAttribute('[data-exemple="' + nom + '"]', 'aria-pressed'), 'true');
  }
  verifier('petit : total 0 écrit aussi', await (async () => { await exemple('petit'); return texte('#cab-recap [data-sous]'); })(), '0,00 € HT par mois.');

  console.log('--- Place de la 5e année');
  for (const [nom, go, attendu] of [['petit', 25, '5,00 € HT'], ['moyen', 150, '21,00 € HT'], ['grand', 750, '143,00 € HT']]) {
    await exemple(nom);
    await saisir('cab-place', go);
    verifier(nom + ', ' + go + ' Go', await cab(), attendu);
  }

  console.log('--- À l’année');
  await exemple('moyen');
  await page.check('#cab-annee');
  verifier('moyen à l’année, par mois', await cab(), '13,60 € HT');
  verifier('moyen à l’année, avance', await texte('#cab-recap [data-sous]'), "Payé d'avance pour 12 mois : 163,20 € HT.");
  verifier('moyen à l’année, remise', await montant('cab', 'remise'), '−2,40 € HT');
  await exemple('moyen');
  verifier('un exemple remet « chaque mois »', [await page.isChecked('#cab-mois'), await cab()], [true, '16,00 € HT']);
  await exemple('petit');
  await page.check('#cab-annee');
  verifier('petit à l’année', await cab(), 'Rien à payer');
  await saisir('cab-factures', 25);
  verifier('à l’année, 25 factures : 0,30 € sans remise', [await cab(), await montant('cab', 'factures'), await ligne('cab', 'remise')], ['1,50 € HT', '1,50 € HT', null]);
  await saisir('cab-factures', 40);
  verifier('à l’année, 40 factures : option remisée', await cab(), '5,10 € HT');

  console.log('--- Factures');
  await exemple('petit');
  for (const [n, total, motif] of [
    [20, 'Rien à payer', 'compris'],
    [21, '0,30 € HT', 'sans option : 1 au-delà de 20'],
    [25, '1,50 € HT', 'sans option : 5 au-delà de 20'],
    [39, '5,70 € HT', 'sans option : 19 au-delà de 20'],
    [40, '6,00 € HT', "avec l'option de 30 en plus"],
    [45, '6,00 € HT', "avec l'option de 30 en plus"],
    [50, '6,00 € HT', "avec l'option de 30 en plus"],
    [55, '8,00 € HT', "avec l'option de 40 en plus"],
    [210, '38,00 € HT', "avec l'option de 190 en plus"],
    [500, '96,00 € HT', "avec l'option de 480 en plus"],
    [501, 'Sur devis', 'sur devis'],
    [510, 'Sur devis', 'sur devis'],
  ]) {
    await saisir('cab-factures', n);
    const l = await ligne('cab', 'factures');
    verifier(n + ' factures', [await cab(), l.includes(motif)], [total, true]);
  }
  verifier('bouton de devis', await page.getAttribute('#cab-recap a', 'href'), 'SP10-aide-et-contact.html?sujet=Devis%20pour%20plus%20de%20500%20factures%20par%20mois#coordonnees');
  verifier('pas de bouton de devis sous 500', await (async () => { await saisir('cab-factures', 500); return page.locator('#cab-recap a').count(); })(), 0);

  console.log('--- Membres, bureaux, place : limites');
  await exemple('petit');
  for (const [champ, v, total] of [
    ['cab-membres', 3, 'Rien à payer'], ['cab-membres', 4, '5,00 € HT'], ['cab-membres', 0, 'Rien à payer'],
  ]) { await saisir(champ, v); verifier(champ + ' = ' + v, await cab(), total); }
  await exemple('petit');
  await saisir('cab-bureaux', 2); verifier('2 bureaux', await cab(), '20,00 € HT');
  await exemple('petit');
  for (const [v, total] of [[20, 'Rien à payer'], [20.5, '5,00 € HT'], [120, '5,00 € HT'], [121, '10,00 € HT'], [220, '10,00 € HT']]) {
    await saisir('cab-place', v); verifier('place ' + v + ' Go', await cab(), total);
  }

  console.log('--- Saisies hors bornes et boutons − +');
  await exemple('petit');
  await saisir('cab-membres', -5); verifier('membres négatifs', await page.inputValue('#cab-membres'), '0');
  await saisir('cab-bureaux', 0); verifier('0 bureau', await page.inputValue('#cab-bureaux'), '1');
  await saisir('cab-factures', ''); verifier('factures vides', [await page.inputValue('#cab-factures'), await cab()], ['0', 'Rien à payer']);
  await saisir('cab-membres', 4.7); verifier('membres à virgule', [await page.inputValue('#cab-membres'), await cab()], ['4', '5,00 € HT']);
  await exemple('petit');
  await page.click('[aria-label="Un bureau de plus"]'); verifier('bouton + bureau', await cab(), '20,00 € HT');
  await page.click('[aria-label="Un bureau de moins"]'); await cliquerButee(page.locator('[aria-label="Un bureau de moins"]')); verifier('bouton − bureau au plancher', [await page.inputValue('#cab-bureaux'), await cab()], ['1', 'Rien à payer']);
  await page.click('[aria-label="Dix factures de plus"]'); verifier('bouton + factures (15 → 25)', await cab(), '1,50 € HT');
  await page.click('[aria-label="Cinq gigaoctets de plus"]'); verifier('bouton + place (5 → 10)', await page.inputValue('#cab-place'), '10');

  console.log('--- Volet client');
  verifier('forfait + Votre comptable', await cli(), '28,00 € HT');
  await page.click('#f-comptable', { force: true });
  verifier('« Votre comptable » ne se décoche pas', [await page.isChecked('#f-comptable'), await cli()], [true, '28,00 € HT']);
  await page.check('#f-tva');
  verifier('TVA ajoute « Charges »', [await page.isChecked('#f-charges'), await cli()], [true, '44,00 € HT']);
  await page.click('#f-charges', { force: true });
  verifier('« Charges » bloquée avec TVA', [await page.isChecked('#f-charges'), await cli()], [true, '44,00 € HT']);
  await page.uncheck('#f-tva');
  verifier('TVA retirée, « Charges » ajoutée d’elle-même part', [await page.isChecked('#f-charges'), await cli()], [false, '28,00 € HT']);
  await page.check('#f-compta');
  verifier('Comptabilité ajoute « Charges » (51 €)', [await page.isChecked('#f-charges'), await cli()], [true, '51,00 € HT']);
  await page.uncheck('#f-compta');
  await page.check('#f-charges'); await page.check('#f-tva'); await page.uncheck('#f-tva');
  verifier('« Charges » cochée à la main reste', [await page.isChecked('#f-charges'), await cli()], [true, '36,00 € HT']);
  for (const f of ['tva', 'graph', 'treso', 'stock', 'signature', 'compta', 'stripe']) { await page.check('#f-' + f); }
  verifier('les neuf fonctions : plafond 79 €', await cli(), '79,00 € HT');
  verifier('ligne du plafond (102 − 79)', await montant('cli', 'plafond'), '−23,00 € HT');
  verifier('3 mois, plafond sans extra', await offert(), 'Rien à payer');
  await saisir('cli-etab', 2); await saisir('cli-comptes', 3); await saisir('cli-factures', 50);
  verifier('79 + 20 + 10 + 6', await cli(), '115,00 € HT');
  verifier('3 premiers mois : établissements, comptes, factures', await offert(), '36,00 € HT par mois');
  await saisir('cli-factures', 501);
  verifier('client à 501 factures', [await cli(), await offert()], ['Sur devis', 'Sur devis']);
  await saisir('cli-etab', 0); await saisir('cli-comptes', 0);
  verifier('client : planchers', [await page.inputValue('#cli-etab'), await page.inputValue('#cli-comptes')], ['1', '0']);

  console.log('--- D01 : à l’année, les factures se comptent sur l’année');
  await exemple('petit');
  await saisir('cab-factures', 25);
  verifier('chaque mois : rien sur l’année', (await texte('#cab-recap')).includes("sur l'année"), false);
  await page.check('#cab-annee');
  verifier('25 factures : libellé du total', await texte('#cab-recap .recap-total span'), "Votre prix en moyenne par mois, à l'année");
  verifier('25 factures : ligne', await ligne('cab', 'factures'), "25 factures par mois sans option : 60 au-delà des 240 de l'année, à 0,30 € ; en moyenne par mois1,50 € HT");
  verifier('25 factures : sous le total', await texte('#cab-recap [data-sous]'), "Au-delà de 240 factures sur l'année : 0,30 € HT la facture, sans remise, facturée le 1er du mois suivant. Au même rythme chaque mois : 18,00 € HT sur l'année.");
  const taille = page.viewportSize();
  for (const largeur of [1280, 390]) {
    await page.setViewportSize({ width: largeur, height: 900 });
    verifier(largeur + ' px, 25 factures : « au-delà » se voit à l\'écran', await page.$eval('#cab-recap [data-ligne="factures"] .comment', (e) => e.innerText.replace(/\s+/g, ' ').includes('60 au-delà des 240')), true);
  }
  await page.setViewportSize(taille);
  verifier('plus de « se paient chaque mois »', (await texte('#cab-recap')).includes('se paient chaque mois'), false);
  // Le même total, compté mois par mois comme la règle : 240 sur l'année, puis 0,30 € la facture.
  verifier('compte mois par mois : total et mois payants', await page.evaluate(() => {
    let cumul = 0; const mois = [];
    for (let m = 0; m < 12; m += 1) { const avant = Math.max(0, cumul - 240); cumul += 25; mois.push((Math.max(0, cumul - 240) - avant) * 30); }
    return [mois.reduce((a, b) => a + b, 0), mois.map((c, i) => (c ? i + 1 : 0)).filter(Boolean)];
  }), [1800, [10, 11, 12]]);
  await saisir('cab-membres', 4);
  verifier('année, 1 membre en plus et 25 factures', [await cab(), await texte('#cab-recap [data-sous]')], ['5,75 € HT', "Payé d'avance pour 12 mois : 51,00 € HT. Au-delà de 240 factures sur l'année : 0,30 € HT la facture, sans remise, facturée le 1er du mois suivant. Au même rythme chaque mois : 18,00 € HT sur l'année."]);
  verifier('année, 1 membre en plus : la remise laisse les factures', [await montant('cab', 'remise'), await texte('#cab-recap .recap-total span')], ['−0,75 € HT', "Votre prix en moyenne par mois, à l'année"]);
  await exemple('petit'); await page.check('#cab-annee'); await saisir('cab-factures', 40);
  verifier('année avec option : nombre de l’année', (await ligne('cab', 'factures')).includes("avec l'option de 30 en plus, à 0,20 €, soit 600 sur l'année"), true);
  verifier('année avec option : libellé', await texte('#cab-recap .recap-total span'), "Votre prix par mois, à l'année");
  await saisir('cab-factures', 20);
  verifier('année, 20 factures : 240 sur l’année', await ligne('cab', 'factures'), "20 factures par mois 20 comprises, soit 240 sur l'annéecompris");
  await saisir('cab-factures', 501);
  verifier('année, 501 factures : sur devis, sans moyenne', [await cab(), await texte('#cab-recap .recap-total span')], ['Sur devis', 'Votre prix par mois']);
  verifier('le client n’a pas de paiement à l’année', await page.locator('#volet-client input[type="radio"]').count(), 0);
  const prix = norme(await page.textContent('.tab-prix'));
  verifier('tableau des prix : la ligne à l’année', [prix.includes("À l'année : chaque facture au-delà de votre nombre de l'année0,30 € HT, sans remise"), prix.includes('240 sans option')], [true, true]);

  console.log('--- D07 : l’aide dit ce que le simulateur compare');
  const aide = await texte('#aide-factures');
  verifier('aide', [aide.includes('arrondie à la dizaine du dessus'), aide.includes('le moins cher de ces deux'), aide.includes('le plus petit des deux')], [true, true, false]);
  await exemple('petit'); await saisir('cab-factures', 51);
  verifier('51 factures : la dizaine du dessus (choix QCAB11 a)', await cab(), '8,00 € HT');

  console.log('--- D16 : comptes du client, sans le propriétaire');
  verifier('étiquette et plancher', [await texte('label[for="cli-comptes"]'), await page.getAttribute('#cli-comptes', 'min')], ['Ses comptes, sans le propriétaire', '0']);
  await page.reload(); await page.evaluate(() => document.fonts.ready);
  for (const [v, total] of [[0, '28,00 € HT'], [1, '28,00 € HT'], [2, '33,00 € HT']]) {
    await saisir('cli-comptes', v);
    verifier(v + ' compte(s)', [await cli(), (await texte('#cli-recap')).includes('−')], [total, false]);
  }
  await saisir('cli-comptes', 0);
  verifier('0 compte : aucune ligne « compte », rien à payer 3 mois', [await ligne('cli', 'comptes'), await offert()], [null, 'Rien à payer']);

  const hauts = await page.$$eval('.champs.trois .pas', (l) => l.map((e) => Math.round(e.getBoundingClientRect().top)));
  verifier('1280 px : les trois champs du client alignés', [hauts.length, new Set(hauts).size], [3, 1]);

  console.log('--- D17 : boutons − et + à leur limite');
  await page.reload(); await page.evaluate(() => document.fonts.ready);
  const bouton = (champ, pas) => page.locator('[data-cible="' + champ + '"][data-pas' + (pas < 0 ? '^="-"]' : ']:not([data-pas^="-"])'));
  for (const champ of ['cab-membres', 'cab-bureaux', 'cab-factures', 'cab-place', 'cli-etab', 'cli-comptes', 'cli-factures']) {
    const min = Number(await page.getAttribute('#' + champ, 'min'));
    const max = Number(await page.getAttribute('#' + champ, 'max'));
    const etat = async () => [await bouton(champ, -1).getAttribute('aria-disabled'), await bouton(champ, 1).getAttribute('aria-disabled')];
    await saisir(champ, min); verifier(champ + ' au plancher', await etat(), ['true', 'false']);
    await cliquerButee(bouton(champ, -1)); verifier(champ + ' : − au plancher ne change rien', Number(await page.inputValue('#' + champ)), min);
    await saisir(champ, min + 1); verifier(champ + ' au-dessus du plancher', await etat(), ['false', 'false']);
    await saisir(champ, max - 1); verifier(champ + ' sous le plafond', await etat(), ['false', 'false']);
    await saisir(champ, max); verifier(champ + ' au plafond', await etat(), ['false', 'true']);
    await cliquerButee(bouton(champ, 1)); verifier(champ + ' : + au plafond ne change rien', Number(await page.inputValue('#' + champ)), max);
  }
  await saisir('cab-membres', 1); await bouton('cab-membres', -1).click();
  verifier('par le bouton : de 1 à 0, puis inactif', [await page.inputValue('#cab-membres'), await bouton('cab-membres', -1).getAttribute('aria-disabled')], ['0', 'true']);
  await bouton('cab-membres', 1).click();
  verifier('par le bouton : de retour à 1, actif', await bouton('cab-membres', -1).getAttribute('aria-disabled'), 'false');
  await exemple('grand');
  verifier('un exemple met les boutons à jour', await bouton('cab-membres', -1).getAttribute('aria-disabled'), 'false');
  await page.reload(); await page.evaluate(() => document.fonts.ready);

  console.log('--- D02, D06, D09 à D13 : textes de la page publique');
  const vu = norme(await page.evaluate(() => document.documentElement.textContent)).toLowerCase();
  const brut = norme(fs.readFileSync(PAGE, 'utf-8')).toLowerCase();
  for (const interdit of ['pennylane', 'payé à piliqi par les clients', 'si tous les clients sont liés', 'un client lié paie au moins', "partie « cabinets »"]) {
    verifier('absent « ' + interdit + ' »', [vu.includes(interdit), brut.includes(interdit)], [false, false]);
  }
  verifier('les deux boutons « Inscrire mon cabinet »', await page.$$eval('main a', (l) => l.filter((a) => a.textContent.trim() === 'Inscrire mon cabinet').map((a) => a.getAttribute('href'))), ['../images-module-2/A2-inscription-cabinet.html', '../images-module-2/A2-inscription-cabinet.html']);
  verifier('lien des conditions', [await texte('#conditions a'), await page.getAttribute('#conditions a', 'href')], ['Conditions générales', '../images-module-2b/N11-conditions-generales.html']);
  verifier('carte « Vous ne voyez rien » : l’exception', (await texte('#clients')).includes("hors une facture de PILIQI importée dans les charges d'un client, qui se lit comme toute charge"), true);
  verifier('article 24 marqué à relire', norme(await page.locator('.fq details').nth(6).textContent()).includes('À relire avant publication (W28-1)'), true);
  verifier('étape 2 : à partir de 13 €', (await texte('.etapes li:nth-child(2)')).includes('à partir de 13 € HT par mois (forfait), plus ses comptes en plus à 5 € HT'), true);

  console.log('--- Contenu');
  const tout = norme(await page.evaluate(() => document.documentElement.textContent)).toLowerCase();
  const source = norme(fs.readFileSync(PAGE, 'utf-8')).toLowerCase();
  for (const interdit of ["caisse de l'établissement", 'option caisse', 'stock et fidélité', 'autant de caisses']) {
    verifier('absent « ' + interdit + ' »', [tout.includes(interdit), source.includes(interdit)], [false, false]);
  }
  verifier('mot « gratuit » (occurrences)', (tout.match(/gratuit/g) || []).length, 0);
  verifier('ordre des blocs', await page.$$eval('main > section', (s) => s.map((e) => e.id)), ['haut', 'compris', 'paie', 'jamais', 'clients', 'simulateur', 'commencer', 'conditions', 'questions']);
  verifier('note avant l’en-tête', await page.evaluate(() => !!(document.querySelector('.note-editeur').compareDocumentPosition(document.querySelector('header')) & Node.DOCUMENT_POSITION_FOLLOWING)), true);
  verifier('titre', norme(await page.textContent('h1')), 'Votre cabinet sur PILIQI : 0 € HT par mois');
  verifier('sept questions', await page.locator('.fq details').count(), 7);
  await page.click('.fq details:nth-child(3) summary');
  verifier('une question s’ouvre', await page.locator('.fq details:nth-child(3)').getAttribute('open'), '');
  verifier('aucun formulaire', await page.locator('form').count(), 0);
  verifier('aucun appel au serveur dans le code', /fetch\(|xmlhttprequest|sendbeacon|websocket|localstorage/.test(source), false);
  verifier('identifiants en double', await page.evaluate(() => { const i = [...document.querySelectorAll('[id]')].map((e) => e.id); return i.filter((v, k) => i.indexOf(v) !== k); }), []);
  verifier('champs sans étiquette', await page.$$eval('input', (l) => l.filter((e) => !e.labels || !e.labels.length || !e.labels[0].textContent.trim()).map((e) => e.id)), []);
  verifier('boutons sans nom', await page.$$eval('button', (l) => l.filter((e) => !(e.getAttribute('aria-label') || e.textContent.trim())).length), 0);
  const liens = await page.$$eval('a[href]', (l) => [...new Set(l.map((e) => e.getAttribute('href')))]);
  verifier('liens morts depuis site-public/', liens.filter((h) => !h.startsWith('#') && !fs.existsSync(path.resolve(SITE, h.split(/[?#]/)[0]))), []);
  verifier('ancres mortes', await page.evaluate(() => [...document.querySelectorAll('a[href^="#"]')].map((a) => a.getAttribute('href')).filter((h) => !document.querySelector(h))), []);
  verifier('lien SP6 et SP8 dans le contenu', [await page.locator('main a[href="SP6-cabinets.html"]').count() > 0, await page.locator('main a[href="SP8-abonnements.html"]').count() > 0], [true, true]);
  const sp8 = fs.readFileSync(SITE + '/SP8-abonnements.html', 'utf-8');
  const moi = fs.readFileSync(PAGE, 'utf-8');
  const bloc = (s, re) => s.match(re)[0];
  verifier('pied de page identique à SP8', bloc(moi, /<footer class="pied">.*?<\/footer>/s) === bloc(sp8, /<footer class="pied">.*?<\/footer>/s), true);
  verifier('en-tête identique à SP8 (hors marque de rubrique)', bloc(moi, /<header class="entete">.*?<\/header>/s).replace(/aria-current="true"/g, 'aria-current="page"') === bloc(sp8, /<header class="entete">.*?<\/header>/s), true);

  console.log('--- Largeurs');
  for (const largeur of [320, 360, 390, 640, 800, 801, 900, 1024, 1280]) {
    const p = await ouvrir(browser, largeur, 'light', erreurs, requetes);
    // Le pire cas : montants longs, devis, toutes les fonctions.
    await p.click('[data-exemple="grand"]');
    await p.check('#cab-annee');
    for (const f of ['tva', 'graph', 'treso', 'stock', 'signature', 'compta', 'stripe']) { await p.check('#f-' + f); }
    await p.fill('#cab-factures', '100000'); await p.fill('#cab-place', '100000'); await p.fill('#cli-factures', '100000');
    await p.$$eval('.fq details', (d) => d.forEach((e) => { e.open = true; }));
    const r = await p.evaluate(() => ({
      page: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      tableaux: [...document.querySelectorAll('.defil')].map((e) => e.scrollWidth - e.clientWidth),
      blocs: [...document.querySelectorAll('main *')].filter((e) => { const b = e.getBoundingClientRect(); return b.width > 1 && !e.classList.contains('sr') && (b.right > document.documentElement.clientWidth + 1 || b.left < -1); }).map((e) => e.tagName + '.' + e.className).slice(0, 5),
    }));
    if (largeur >= 390 || largeur === 320 || largeur === 360) {
      verifier(largeur + ' px : débordement page / tableaux / éléments', [r.page, r.tableaux, r.blocs], [0, [0, 0], []]);
    }
    await p.context().close();
  }

  console.log('--- Captures');
  fs.mkdirSync(IMAGES, { recursive: true });
  for (const largeur of [390, 1280]) {
    for (const [theme, nomTheme] of [['light', 'clair'], ['dark', 'sombre']]) {
      const p = await ouvrir(browser, largeur, theme, erreurs, requetes);
      await p.screenshot({ path: IMAGES + '/SP17-' + nomTheme + '-' + largeur + '.png', fullPage: true });
      await p.context().close();
    }
  }
  // États du simulateur : grand cabinet (13 personnes, 2 bureaux, 150 Go), à l'année, sur devis et plafond.
  for (const [largeur, theme, nomTheme] of [[1280, 'light', 'clair'], [390, 'dark', 'sombre'], [1280, 'dark', 'sombre'], [390, 'light', 'clair']]) {
    const p = await ouvrir(browser, largeur, theme, erreurs, requetes);
    await p.addStyleTag({ content: '.entete{position:static}.volet .recap{position:static}' });
    await p.click('[data-exemple="grand"]');
    for (const f of ['tva', 'graph', 'treso', 'stock', 'signature', 'compta', 'stripe']) { await p.check('#f-' + f); }
    await p.fill('#cli-etab', '2'); await p.fill('#cli-comptes', '3'); await p.fill('#cli-factures', '50');
    await p.locator('#volet-cabinet').screenshot({ path: IMAGES + '/SP17-etat-grand-' + nomTheme + '-' + largeur + '.png' });
    await p.locator('#volet-client').screenshot({ path: IMAGES + '/SP17-etat-client-plafond-' + nomTheme + '-' + largeur + '.png' });
    await p.check('#cab-annee');
    await p.locator('#volet-cabinet').screenshot({ path: IMAGES + '/SP17-etat-annee-' + nomTheme + '-' + largeur + '.png' });
    await p.click('[data-exemple="petit"]'); await p.check('#cab-annee'); await p.fill('#cab-membres', '4'); await p.fill('#cab-factures', '25');
    await p.locator('#volet-cabinet').screenshot({ path: IMAGES + '/SP17-etat-annee-factures-' + nomTheme + '-' + largeur + '.png' });
    await p.fill('#cab-factures', '510');
    await p.locator('#volet-cabinet').screenshot({ path: IMAGES + '/SP17-etat-devis-' + nomTheme + '-' + largeur + '.png' });
    await p.context().close();
  }

  console.log('--- Erreurs et requêtes');
  verifier('erreurs de page et de console', erreurs, []);
  verifier('requêtes hors du fichier', [...new Set(requetes)].filter((u) => u !== URL_PAGE), []);
  console.log(echecs ? echecs + ' ÉCHEC(S)' : 'TOUT PASSE');
  await browser.close();
  process.exit(echecs ? 1 : 0);
})();
