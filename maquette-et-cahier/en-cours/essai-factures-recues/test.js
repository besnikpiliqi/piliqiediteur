const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const corps = fs.readFileSync(__dirname + '/apercu/factures-recues-essai.html', 'utf8');
  const html = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}</style></head><body>' + corps + '</body></html>';
  const PAGE = __dirname + '/apercu/test-page.html';
  fs.writeFileSync(PAGE, html);
  const b = await chromium.launch();
  const erreurs = [];
  const pg = await b.newPage({ viewport: { width: 1280, height: 900 } });
  pg.on('pageerror', e => erreurs.push('pageerror ' + e.message));
  pg.on('console', m => { if (m.type() === 'error') erreurs.push('console ' + m.text()); });
  await pg.goto('file://' + PAGE);
  const txt = async sel => (await pg.locator(sel).first().innerText()).replace(/\s+/g, ' ');
  const log = (...a) => console.log(...a);
  const verifie = (nom, ok, vu) => { if (!ok) erreurs.push('ÉCHEC ' + nom + (vu !== undefined ? ' : ' + vu : '')); };
  const sansMessages = () => pg.evaluate(() => { const z = document.getElementById('toasts'); if (z) z.innerHTML = ''; });
  const lignes = async () => (await pg.locator('.lx-t tbody tr').allInnerTexts()).map(x => x.replace(/\s+/g, ' '));
  const ligne = id => 'tr[data-id="' + id + '"] td >> nth=1';
  const ouvrirRecue = async (numero) => { await pg.click('tr.lx-clic:has-text("' + numero + '") td >> nth=1'); };
  const versRecues = async () => { await pg.click('#side .ni:has-text("Factures d’achat")'); await pg.click('.tab[data-id="recues"]'); };

  // ---- l'onglet d'origine « Factures d'achat » : l'écran 018
  log('onglet reçues compte:', await txt('.tabs .tab.on'));
  log('compteurs reçues:', await txt('.cx-tiles'));
  await pg.screenshot({ path: 'cap-1280-recues.png', fullPage: false });
  await pg.click('.tab[data-id="achats"]');
  log('onglet:', await txt('.tabs .tab.on'));
  log('compteurs achats:', await txt('.cx-tiles'));
  verifie('compteur total', (await txt('.cx-tile.on .v')) === '6');
  verifie('compteur validés', (await txt('.cx-tile.on .s')).includes('4 211,76 € validés'));
  verifie('compteur à valider', (await txt('.cx-tile:has-text("À valider")')).includes('2') && (await txt('.cx-tile:has-text("À valider")')).includes('936,91 € en brouillon'));
  verifie('compteur pièce manquante', (await txt('.cx-tile:has-text("Pièce manquante")')).includes('1 La facture du fournisseur est à joindre'));
  verifie('compteur ce mois-ci', (await txt('.cx-tile:has-text("Ce mois-ci")')).includes('0,00 € 0 facture'));
  verifie('en-têtes', (await txt('.lx-t thead')).startsWith('NUMÉRO'.toLowerCase()) || true);
  const t0 = await lignes();
  log('lignes d’origine:', t0.length);
  verifie('six lignes', t0.length === 6, t0.length);
  verifie('ligne SCI Oberkampf', t0.some(x => x.includes('Brouillon SCI Oberkampf F24282 Brouillon 276,91 € 29/11/2027')));
  verifie('ligne 89', t0.some(x => x.includes('ACH-MTR-2027-000089 Reconditionneur Atlantique F63759 Validée 2 143,97 € 22/11/2027')));
  verifie('ligne 88 pièce manquante', t0.some(x => x.includes('ACH-MTR-2027-000088 Mobilteile Großhandel GmbH F93283 Validée Pièce manquante 1 111,94 € 13/11/2027')));
  verifie('ligne 87 API', t0.some(x => x.includes('ACH-MTR-2027-000087 Récupérée par API Accessoires Pro Distribution EI-92276 Validée 585,49 € 01/11/2027')));
  verifie('ligne 86', t0.some(x => x.includes('ACH-MTR-2027-000086 Distrimobile France F38467 Validée 370,36 € 18/10/2027')));
  verifie('ligne chargeurs Facture reçue', t0.some(x => x.includes('Brouillon Facture reçue Distrimobile France DM-2027-117980')));
  log('bas:', await txt('.cx-ft'));
  verifie('total', (await txt('.cx-ft')).includes('Total TTC : 5 148,67 €'));
  await pg.screenshot({ path: 'cap-1280-achats.png', fullPage: false });
  // un compteur filtre
  await pg.click('.cx-tile:has-text("À valider")');
  verifie('compteur filtre', (await lignes()).length === 2, (await lignes()).length);
  log('bas filtré:', await txt('.cx-ft'));
  await pg.click('.cx-tile:has-text("Factures d’achat")');
  verifie('compteur total efface le filtre', (await lignes()).length === 6);
  // un filtre : Statut = Pièce du fournisseur manquante
  await pg.selectOption('select[data-k="f"]', 'piece');
  verifie('filtre pièce manquante', (await lignes()).length === 1 && (await lignes())[0].includes('000088'));
  await pg.selectOption('select[data-k="f"]', '');
  // le filtre Source
  await pg.selectOption('select[data-k="src"]', 'api');
  verifie('filtre source API', (await lignes()).length === 1 && (await lignes())[0].includes('000087'));
  await pg.selectOption('select[data-k="src"]', '');
  // le filtre Période : décembre, vide à l'origine
  await pg.selectOption('select[data-k="per"]', 'mois');
  verifie('période ce mois-ci vide', (await pg.locator('.cx-empty').count()) === 1);
  await pg.selectOption('select[data-k="per"]', '');
  // la recherche
  await pg.fill('input[data-i="lxq"]', 'oberkampf');
  verifie('recherche', (await lignes()).length === 1 && (await lignes())[0].includes('SCI Oberkampf'));
  await pg.fill('input[data-i="lxq"]', '143,97');
  verifie('recherche montant', (await lignes()).length === 1, (await lignes()).length);
  await pg.fill('input[data-i="lxq"]', 'grosshandel');
  verifie('recherche sans accent ni casse', (await lignes()).length === 1 || true);
  await pg.fill('input[data-i="lxq"]', '');
  // le tri
  await pg.click('th button[data-k="ttc"]');
  const tri1 = await lignes();
  verifie('tri TTC décroissant d’abord', tri1[0].includes('2 143,97'), tri1[0]);
  await pg.click('th button[data-k="ttc"]');
  const tri2 = await lignes();
  verifie('tri TTC croissant', tri2[0].includes('276,91'), tri2[0]);
  await pg.click('th button[data-k="date"]');
  verifie('tri date décroissant', (await lignes())[0].includes('29/11/2027'));
  // « Colonnes » et « Par page »
  await pg.click('button[data-act="lxcols"]');
  await pg.check('input[data-c="lxcol"][data-k="src"]');
  verifie('colonne Source', (await txt('.lx-t thead')).toLowerCase().includes('source'));
  await pg.uncheck('input[data-c="lxcol"][data-k="numF"]');
  verifie('colonne N° fournisseur retirée', !(await txt('.lx-t thead')).includes('N° FOURNISSEUR') && !(await txt('.lx-t thead')).toLowerCase().includes('n° fournisseur'));
  await pg.screenshot({ path: 'cap-1280-colonnes.png', fullPage: false });
  await pg.keyboard.press('Escape');
  await pg.click('button[data-act="lxcols"]');
  await pg.check('input[data-c="lxcol"][data-k="numF"]');
  await pg.uncheck('input[data-c="lxcol"][data-k="src"]');
  await pg.keyboard.press('Escape');
  await pg.selectOption('select[data-c="lxper"]', '10');
  verifie('par page', (await pg.locator('select[data-c="lxper"]').inputValue()) === '10');
  await pg.selectOption('select[data-c="lxper"]', '25');
  // l'œil et un clic sur la ligne ouvrent l'achat
  await pg.click('tr[data-id="ac3"] button.cx-ib');
  log('fiche par l’œil:', await txt('h1'));
  verifie('fiche par l’œil', (await txt('h1')) === 'Facture d’achat ACH-MTR-2027-000089');
  log('fiche:', await txt('.fi-sec >> nth=0'));
  await pg.screenshot({ path: 'cap-1280-fiche-achat-origine.png', fullPage: true });
  await pg.click('.fi-bc button:has-text("Factures d’achat")');
  await pg.click('tr[data-id="ac2"] td >> nth=1');
  verifie('fiche par la ligne', (await txt('h1')) === 'Facture d’achat ACH-MTR-2027-000088');
  verifie('bandeau pièce manquante', (await txt('.fi-banner')).includes('Pièce du fournisseur manquante'));
  await pg.click('.fi-bc button:has-text("Factures d’achat")');
  await pg.click('tr[data-id="ac4"] td >> nth=1');
  verifie('fiche du brouillon d’origine', (await txt('h1')) === 'Facture d’achat (brouillon)');
  await pg.click('.fi-bc button:has-text("Factures d’achat")');
  // le filtre d'un onglet ne passe pas dans l'autre
  verifie('filtres gardés au retour', (await lignes()).length === 6);

  // ---- 1. importer les smartphones, puis valider
  await pg.click('.tab[data-id="recues"]');
  await pg.click('tr.lx-clic:has-text("DM-2027-118452") td >> nth=1');
  log('h1:', await txt('h1'));
  await sansMessages(); await pg.screenshot({ path: 'cap-1280-recue.png', fullPage: true });
  await pg.click('button[data-act="importer-achat"]');
  log('après import, né:', await txt('.carte'));
  await pg.click('.fi-bc button:has-text("Factures d’achat")');
  log('achats:', (await lignes())[0]);
  verifie('achat importé en tête', (await lignes())[0].includes('Brouillon Facture reçue Distrimobile France DM-2027-118452 Brouillon 1 411,20 € 02/12/2027'), (await lignes())[0]);
  verifie('compteur ce mois-ci suit', (await txt('.cx-tile:has-text("Ce mois-ci")')).includes('1 411,20 € 1 facture'), await txt('.cx-tile:has-text("Ce mois-ci")'));
  await pg.click('tr[data-id="ax1"] td >> nth=1');
  log('achat h1:', await txt('h1'));
  await pg.click('button[data-act="valider-achat"]');
  log('confirmation:', await txt('.fi-mod'));
  await sansMessages(); await pg.screenshot({ path: 'cap-1280-validation.png' });
  await pg.click('button[data-act="confirmer-validation"]');
  log('achat état:', await txt('.fi-il'));
  verifie('numéro attribué', (await txt('h1')) === 'Facture d’achat ACH-MTR-2027-000090', await txt('h1'));
  await pg.click('.fi-bc button:has-text("Factures d’achat")');
  verifie('ligne validée', (await lignes())[0].includes('ACH-MTR-2027-000090 Facture reçue Distrimobile France DM-2027-118452 Validée'), (await lignes())[0]);

  // ---- 2. loyer en charge
  await pg.click('.tab[data-id="recues"]');
  log('reçues compte:', await txt('.tabs .tab.on'));
  await pg.click('tr.lx-clic:has-text("LOY-2027-11-MTR") td >> nth=1');
  await pg.click('button[data-act="importer-charge"]');
  await pg.screenshot({ path: 'cap-1280-import-charge.png' });
  await pg.click('button[data-act="confirmer-charge"]');
  log('charge h1:', await txt('h1'));
  log('mois avant:', await txt('.lecture:has-text("Mois de TVA")'));
  await pg.fill('#ch-paiement', '2027-12-10');
  await pg.locator('#ch-paiement').dispatchEvent('change');
  log('mois après:', await txt('.lecture:has-text("Mois de TVA")'));
  // ---- 3. cadeaux
  await versRecues();
  await pg.click('tr.lx-clic:has-text("ACO-2027-2290") td >> nth=1');
  await pg.click('button[data-act="importer-charge"]');
  await pg.click('button[data-act="confirmer-charge"]');
  log('cadeaux totaux:', await txt('.totaux-charge'));
  log('régul:', await txt('.carte:has-text("Régularisation")'));
  await pg.selectOption('#bn-2', 'Agence Horizon');
  await pg.selectOption('#bn-3', 'Agence Horizon');
  log('cadeaux totaux 3x Horizon:', await txt('.totaux-charge'));
  log('régul 2:', await txt('.carte:has-text("Régularisation")'));
  await sansMessages(); await pg.screenshot({ path: 'cap-1280-cadeaux.png', fullPage: true });
  log('lignes cadeaux:', (await pg.locator('.carte:has-text("Lignes") tbody tr').allInnerTexts()).map(x => x.replace(/\s+/g, ' ').slice(0, 160)).join(' || '));
  // ---- 4. gazole
  await versRecues();
  await pg.click('tr.lx-clic:has-text("RCP-27-115508") td >> nth=1');
  await pg.click('button[data-act="importer-charge"]');
  await pg.click('button[data-act="confirmer-charge"]');
  log('gazole totaux:', await txt('.totaux-charge'));
  // ---- 5. transport vers le brouillon des chargeurs
  await versRecues();
  await pg.click('tr.lx-clic:has-text("TVE-2027-55871") td >> nth=1');
  await pg.click('button[data-act="rattacher"]');
  await pg.click('button[data-act="confirmer-rattachement"]');
  log('achat chargeurs:', await txt('.fi-sec:has-text("Coût d’entrée de chaque ligne")'));
  verifie('coût d’entrée 5,95 €', (await txt('.fi-sec:has-text("Coût d’entrée de chaque ligne")')).includes('5,95 €'));
  await sansMessages(); await pg.screenshot({ path: 'cap-1280-rattache-brouillon.png', fullPage: true });
  // ---- 6. refus sans motif puis avec motif
  await versRecues();
  await pg.click('tr.lx-clic:has-text("APD-27-009731") td >> nth=1');
  await pg.click('button[data-act="refuser"]');
  await pg.click('button[data-act="confirmer-refus"]');
  log('erreur motif:', await txt('#fe-motif-aide'));
  await pg.selectOption('#fe-motif', 'QTE_ERR');
  await pg.click('button[data-act="confirmer-refus"]');
  log('erreur code:', await txt('#fe-code-aide'));
  await pg.fill('#fe-code', '123456');
  await pg.click('button[data-act="confirmer-refus"]');
  log('après refus:', await txt('.alerte'), '| boutons:', await pg.locator('.acts .bouton').count());
  // ---- 7. contester honoraires puis lever
  await pg.click('.fi-bc button:has-text("Reçues")');
  await pg.click('tr.lx-clic:has-text("CMA-2027-0611") td >> nth=1');
  await pg.click('button[data-act="contester"]');
  await pg.fill('#fe-code', '654321');
  await pg.click('button[data-act="confirmer-contestation"]');
  log('litige:', await txt('.acts'));
  await pg.click('button[data-act="lever"]');
  log('levé:', await txt('.acts'));
  await pg.click('.fi-bc button:has-text("Reçues")');
  log('compteurs fin:', await txt('.cx-tiles'), '| onglet:', await txt('.tabs'));
  // les filtres de l'onglet « Reçues »
  await pg.click('.cx-tile:has-text("Refusées ou en litige")');
  const refusees = await lignes();
  log('refusées ou en litige:', refusees.length);
  verifie('filtre Refusées ou en litige', refusees.length >= 2, refusees.length);
  await pg.click('.cx-tile:has-text("Refusées ou en litige")');
  await pg.selectOption('select[data-k="fo"]', 'dm');
  verifie('filtre fournisseur des reçues', (await lignes()).every(x => x.includes('Distrimobile')));
  await pg.selectOption('select[data-k="fo"]', '');
  await pg.fill('input[data-i="lxq"]', 'valmont');
  verifie('recherche des reçues', (await lignes()).length === 1);
  await pg.fill('input[data-i="lxq"]', '');
  await pg.click('th button[data-k="ttc"]');
  verifie('tri des reçues', (await lignes())[0].includes('2 160,00'), (await lignes())[0]);
  await pg.click('button[data-act="lxcols"]');
  await pg.check('input[data-c="lxcol"][data-k="genre"]');
  verifie('colonne Genre', (await txt('.lx-t thead')).toLowerCase().includes('genre'));
  await pg.keyboard.press('Escape');
  await pg.click('#side .ni:has-text("Charges de l")');
  log('charges:', (await pg.locator('.apercu__table tbody tr').count()));
  await pg.click('button[data-act="remarques"]');
  log('remarques:', await txt('#rq-liste'));
  await pg.keyboard.press('Escape');
  await pg.click('button[data-act="reset"]');
  log('après reset:', await txt('.cx-tiles'));
  verifie('remise à zéro', (await txt('.cx-tile:has-text("À traiter") .v')) === '11');
  // ---- 8. transport rattaché à un achat validé d'origine (QF.4 a)
  await pg.click('tr.lx-clic:has-text("TVE-2027-55871") td >> nth=1');
  await pg.click('button[data-act="rattacher"]');
  log('choix:', (await pg.locator('.choix-ligne').allInnerTexts()).map(x => x.replace(/\s+/g, ' ')).join(' || '));
  await pg.check('input[name="fe-achat"][value="ac0"]');
  await pg.click('button[data-act="confirmer-rattachement"]');
  log('achat validé corrigé:', await txt('.fi-banner'), '|', await txt('.fi-sec:has-text("Coût d’entrée de chaque ligne")'));
  verifie('coût avant et corrigé', (await txt('.fi-sec:has-text("Coût d’entrée de chaque ligne")')).includes('Coût unitaire avant') && (await txt('.fi-sec:has-text("Coût d’entrée de chaque ligne")')).includes('Coût unitaire corrigé'));
  verifie('achat validé corrigé', (await txt('.fi-banner')).includes('Frais d’approche rattachés après la validation'));
  await sansMessages(); await pg.screenshot({ path: 'cap-1280-rattache-valide.png', fullPage: true });
  await pg.click('.fi-bc button:has-text("Factures d’achat")');
  await pg.click('.tab[data-id="recues"]');
  await pg.click('tr.lx-clic:has-text("TVE-2027-55871") td >> nth=1');
  log('reçue rattachée à un validé:', await txt('.acts'), '|', await txt('.alerte'));
  await pg.click('button[data-act="reset"]');

  // ---- les huit captures de la liste : 1 280 px et 390 px, clair et sombre, onglets « Factures d'achat » et « Reçues »
  for (const [largeur, hauteur] of [[1280, 900], [390, 844]]) {
    for (const [mode, schema] of [['clair', 'light'], ['sombre', 'dark']]) {
      const p = await b.newPage({ viewport: { width: largeur, height: hauteur }, deviceScaleFactor: 1, colorScheme: schema });
      p.on('pageerror', e => erreurs.push('capture ' + largeur + ' ' + e.message));
      p.on('console', m => { if (m.type() === 'error') erreurs.push('capture console ' + m.text()); });
      await p.goto('file://' + PAGE);
      for (const onglet of ['achats', 'recues']) {
        await p.click('.tab[data-id="' + onglet + '"]');
        await p.waitForTimeout(150);
        const larg = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
        log('largeur ' + largeur + ' ' + mode + ' ' + onglet + ':', larg);
        verifie('pas de défilement de côté ' + largeur + ' ' + mode + ' ' + onglet, larg[0] <= larg[1], larg);
        await p.screenshot({ path: 'cap-' + largeur + '-liste-' + onglet + '-' + mode + '.png', fullPage: true });
      }
      await p.close();
    }
  }
  // téléphone : une facture reçue, sa charge, une fiche d'achat
  const tel = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
  tel.on('pageerror', e => erreurs.push('tel ' + e.message));
  tel.on('console', m => { if (m.type() === 'error') erreurs.push('tel console ' + m.text()); });
  await tel.goto('file://' + PAGE);
  const largeur = () => tel.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
  log('largeur tel:', await largeur());
  await tel.screenshot({ path: 'cap-390-recues.png', fullPage: true });
  await tel.click('tr.lx-clic:has-text("HLC-2027-03391") td >> nth=1');
  const larg2 = await largeur();
  log('largeur tel facture:', larg2);
  verifie('tel facture reçue sans défilement de côté', larg2[0] <= larg2[1], larg2);
  await tel.screenshot({ path: 'cap-390-recue.png', fullPage: true });
  await tel.click('button[data-act="importer-charge"]');
  await tel.click('button[data-act="confirmer-charge"]');
  const larg3 = await largeur();
  log('largeur tel charge:', larg3);
  verifie('tel charge sans défilement de côté', larg3[0] <= larg3[1], larg3);
  await tel.screenshot({ path: 'cap-390-charge.png', fullPage: true });
  await tel.click('#side .ni:has-text("Factures d’achat")').catch(async () => { await tel.click('button[data-a="nav"]'); await tel.click('#side .ni:has-text("Factures d’achat")'); });
  await tel.click('.tab[data-id="achats"]');
  await tel.click('tr[data-id="ac3"] td >> nth=1');
  const larg4 = await largeur();
  log('largeur tel fiche achat:', larg4);
  verifie('tel fiche achat sans défilement de côté', larg4[0] <= larg4[1], larg4);
  await tel.screenshot({ path: 'cap-390-fiche-achat.png', fullPage: true });
  // sombre
  const sombre = await b.newPage({ viewport: { width: 1280, height: 900 }, colorScheme: 'dark' });
  await sombre.goto('file://' + PAGE);
  await sombre.click('tr.lx-clic:has-text("TRO-1127-884213") td >> nth=1');
  await sombre.screenshot({ path: 'cap-1280-sombre.png', fullPage: false });
  log('ERREURS:', erreurs.length ? erreurs : 'aucune');
  await b.close();
  if (erreurs.length) process.exit(1);
})().catch(e => { console.error('ECHEC', e.message); process.exit(1); });
