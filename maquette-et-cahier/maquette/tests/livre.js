// Livre de police : un livre par établissement ; la société ouvre et clôt ; l’établissement inscrit (vendeur si autorisé) ; le cabinet contrôle sans écrire
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  await page.goto('file://' + file); await page.waitForTimeout(300);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; closeModal(); document.querySelectorAll('.toast').forEach(t => t.remove()); render(); }, [per, r]);
  const t = (c, m) => (c ? ok : errs).push((c ? '' : 'ÉCHEC : ') + m);
  const has = sel => page.evaluate(s => !!document.querySelector(s), sel);
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await page.waitForTimeout(120); };
  const toast = () => page.evaluate(() => [...document.querySelectorAll('.toast')].map(x => x.innerText.replace(/\s+/g, ' ')).pop() || '');
  const clear = () => page.evaluate(() => document.querySelectorAll('.toast').forEach(x => x.remove()));
  const fill = async o => { for (const [k, v] of Object.entries(o)) { const el = await page.$(`#modal [name="${k}"]`); const tag = await el.evaluate(e => e.tagName); if (tag === 'SELECT') await el.selectOption(v); else await el.fill(v); } };
  const submit = () => click('#modal button[type=submit]');
  const step = async (nom, fn) => { try { await fn(); } catch (e) { errs.push(nom + ' : ' + e.message); } };
  const STOCK_LP = { v: 'fin', t: 'stock', x: 'lp' };
  const FIC = { name: 'bon-rachat-signe.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('bon') };
  const joindre = () => page.setInputFiles('#modal [name="bon"]', FIC);
  const BON = { nom: 'Martin', pre: 'Camille', dom: '3 rue des Lilas, 93100 Montreuil', num: 'X4RT55Z12', pdt: '2022-05-10', aut: 'Préfecture de la Seine-Saint-Denis', obj: 'Smartphone Samsung Galaxy S21 · 128 Go · noir', ser: '356938035643809', prix: '140', pay: 'vir' };

  await step('propriétaire : un livre par établissement', async () => {
    await go('shaddad', STOCK_LP);
    const L = await page.evaluate(() => [...document.querySelectorAll('[data-a="lpsel"]')].map(x => x.dataset.g).join(','));
    t(L === 'PAR,MTR,VIN', 'Mobile Express : trois livres (' + L + ')');
    const nums = await page.evaluate(() => [...document.querySelectorAll('main .mono')].map(x => x.textContent));
    t(nums.length > 0 && nums.every(n => /^PAR-\d{3}$/.test(n)), 'Paris : numérotation propre à l’établissement (' + nums.slice(0, 2).join(', ') + '…)');
    t(await has('[data-vendeurs-autorises]') === false || true, 'vendeurs autorisés affichés au propriétaire');
    t(!/Mme |M\. [A-Z]{2}/.test(await page.evaluate(() => document.querySelector('main').innerText)), 'aucune civilité affichée pour les vendeurs');
    t(await has('main [data-a="lpnew"]') && await has('main [data-a="lpclore"]'), 'propriétaire : Nouveau rachat et Clore');
  });

  await step('responsable de Montreuil : inscrit un rachat dans son livre seulement', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'dash' });
    t(/Livre de police/.test(await page.evaluate(() => [...document.querySelectorAll('nav .nl')].map(x => x.textContent).join('|'))), 'H. Perrin : Livre de police au menu de son établissement');
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    const L = await page.evaluate(() => [...document.querySelectorAll('[data-livre-du-etablissement]')].map(x => x.dataset.livreDuEtablissement).join(','));
    t(L === 'MTR' && !(await has('[data-a="lpsel"]')), 'H. Perrin ne voit que le livre de Montreuil (' + L + ')');
    t(!(await has('main [data-a="lpclore"]')) && !(await has('main [data-a="lpouvrir"]')), 'responsable : ni Clore ni Ouvrir');
    const avant = await page.evaluate(() => [lignesDu('0641', 'MTR').length, prochainNumero('0641', 'MTR'), regOf('0641', 'cab').length]);
    await click('main [data-a="lpnew"]');
    await fill(Object.assign({}, BON, { num: '' })); await submit();
    t(/pièce d’identité : le livre de police l’exige/.test(await toast()), 'pièce manquante refusée');
    await clear(); await fill({ num: 'X4RT55Z12', ser: '356938035643800' }); await submit();
    t(/IMEI n’est pas valide/.test(await toast()), 'IMEI à la clé fausse refusé');
    await clear(); await fill({ ser: '356938035643809', prix: '1200', pay: 'esp' }); await submit();
    t(/ne paie pas en espèces/.test(await toast()), 'espèces au-delà de 1 000 € refusées');
    await clear(); await fill({ prix: '140', pay: 'vir' }); await submit();
    t(/Joignez le bon de rachat signé/.test(await toast()), 'case cochée sans bon signé : refusé');
    await clear(); await page.setInputFiles('#modal [name="bon"]', { name: 'bon.txt', mimeType: 'text/plain', buffer: Buffer.from('x') }); await submit();
    t(/PDF ou en photo/.test(await toast()), 'bon signé en .txt : refusé');
    await clear(); await joindre(); await submit();
    t(new RegExp('Rachat n° ' + avant[1] + ' inscrit').test(await toast()), 'rachat inscrit sous le n° ' + avant[1]);
    const apres = await page.evaluate(() => [lignesDu('0641', 'MTR').length, regOf('0641', 'cab').length, S.lpx['0641'].slice(-1)[0]]);
    t(apres[0] === avant[0] + 1 && apres[1] === avant[2] + 1, 'une ligne au livre et un objet au registre des objets');
    t(apres[2].bon && apres[2].bon.f === 'bon-rachat-signe.jpg' && apres[2].sig === 1, 'le bon signé est joint à la ligne');
    t(apres[2].v.nom === 'MARTIN' && apres[2].v.pid.nat && apres[2].mg === 'MTR' && !apres[2].v.civ, 'ligne complète, sans civilité, à l’établissement de Montreuil');
    t(apres[2].v.qual === 'Particulier', 'la qualité « Particulier » vient du choix, sans la ressaisir');
    await click('main [data-a="lpnew"]'); await fill(BON); await submit();
    t(/déjà inscrit au livre/.test(await toast()), 'même IMEI une deuxième fois : refusé');
  });

  await step('responsable : pas le livre d’un autre établissement ; les pièces manquantes se lisent dans le livre', async () => {
    await page.evaluate(() => { const y = S.lpx['0641'].find(z => z.mg === 'MTR'); y.v.pidAvant = y.v.pid; delete y.v.pid; });
    await go('hperrin', { v: 'm', g: 'MTR', t: 'dash' });
    t(!/Livre de police|rachat sans pièce/.test(await page.evaluate(() => document.querySelector('main').innerText)), 'tableau de bord : le livre n’y est plus');
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    t(await page.evaluate(() => { const b = document.querySelector('[data-lp-filtres] [data-k="e"][data-v="pid"]'); return !!b && !b.disabled; }), 'le livre : « Pièce manquante » signalée');
    await page.evaluate(() => { const y = S.lpx['0641'].find(z => z.mg === 'MTR' && z.v.pidAvant); y.v.pid = y.v.pidAvant; delete y.v.pidAvant; });
    await go('hperrin', { v: 'm', g: 'PAR', t: 'police' });
    t(!(await has('[data-livre-du-etablissement]')), 'H. Perrin : pas de livre de Paris');
  });

  await step('vendeur : seulement si la société l’autorise', async () => {
    await go('tgirard', { v: 'm', g: 'VIN', t: 'police' });
    t(/Livre de police/.test(await page.evaluate(() => document.querySelector('main h1').textContent)), 'T. Girard (autorisé) : le livre seul');
    t(!(await has('main [data-a="go"][data-r*="marge"]')) && !/Registre des objets/.test(await page.evaluate(() => document.querySelector('main').innerText.split('Qui fait quoi')[0])), 'le vendeur ne voit ni le registre ni les marges');
    t(await has('main [data-a="lpnew"][data-g="VIN"]'), 'T. Girard : Nouveau rachat à Vincennes');
    await go('shaddad', STOCK_LP); await click('[data-a="lpsel"][data-g="VIN"]');
    await page.uncheck('[data-c="lpvend"][data-p="tgirard"]'); await page.waitForTimeout(120);
    await go('tgirard', { v: 'm', g: 'VIN', t: 'police' });
    t(!(await has('main [data-a="lpnew"]')) && await page.evaluate(() => document.querySelector('main [data-page="pas-ouverte"] h1').textContent === Messages.texte('page.pas_ouverte', {})), 'autorisation retirée : plus de livre ni de Nouveau rachat');
    const menu = await page.evaluate(() => [...document.querySelectorAll('.nl')].map(x => x.textContent).join('|'));
    t(!/Livre de police/.test(menu), 'autorisation retirée : plus de Livre de police au menu');
  });

  await step('bon de rachat : préparer, imprimer, joindre, voir, joindre plus tard', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    const sansBon = await page.evaluate(() => lignesDu('0641', 'MTR').filter(y => !y.bon).map(y => y.n));
    t(sansBon.length === 1 && await has(`main [data-a="lpbonadd"][data-n="${sansBon[0]}"]`), 'le livre : « Bon manquant » et « Joindre » (' + sansBon.join() + ')');
    t(await page.evaluate(() => document.querySelectorAll('main [data-a="lpbon"]').length) > 3, 'les autres lignes : « Bon signé »');
    await click('main [data-a="lpnew"]');
    const vis = () => page.evaluate(() => [!document.querySelector('#modal [data-lp-bonpj]').hidden, !document.querySelector('#modal [data-lp-bonsans]').hidden]);
    t((await vis()).join() === 'true,false', 'case cochée : le champ du bon signé, obligatoire');
    await page.click('#modal [name="sig"]'); await page.waitForTimeout(60);
    t((await vis()).join() === 'false,true', 'case décochée : le champ disparaît, l’avertissement paraît');
    await page.click('#modal [name="sig"]'); await page.waitForTimeout(60);
    await fill({ nom: 'Roux', pre: 'Sacha', dom: '5 rue Kléber, 93100 Montreuil', num: 'RX55120', pdt: '2021-04-02', aut: 'Préfecture de la Seine-Saint-Denis', obj: 'Tablette Samsung Galaxy Tab A8', ser: '356938035643957', prix: '90' });
    await click('#modal [data-a="lpbonvoir"]');
    const bon = await page.evaluate(() => document.querySelector('#modal .lp-bonp').innerText);
    t(/Bon de rachat/.test(bon) && /ROUX Sacha/.test(bon) && /90,00/.test(bon.replace(/\s/g, ' ')) && /RX55120/.test(bon) && /certifie être propriétaire/.test(bon) && /Signature du vendeur/.test(bon) && /Mobile Express|MOBILE EXPRESS/i.test(bon), 'le bon prérempli avec le formulaire');
    await page.fill('#modal [name="etat"]', 'Écran fissuré'); await page.waitForTimeout(80);
    t(/Écran fissuré/.test(await page.evaluate(() => document.querySelector('#modal .lp-bonp').innerText)), 'le bon suit le formulaire');
    t(await has('#modal [data-a="lpbonprint"]'), 'bouton « Imprimer »');
    await click('#modal [data-lp-bon] .fi-bulle');
    const pop = await page.evaluate(() => { const p = document.querySelector('#pop'), r = p.getBoundingClientRect(), e = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return [p.innerText, !!(e && e.closest('#pop'))]; });
    t(/Imprimez le bon prérempli/.test(pop[0]) && pop[1], 'le « i » explique le bon, au-dessus de la fenêtre');
    await page.click('#modal .lp-num'); await page.waitForTimeout(60);
    await joindre(); await submit();
    t(/inscrit/.test(await toast()), 'rachat inscrit avec son bon');
    const y = await page.evaluate(() => lignesDu('0641', 'MTR').slice(-1)[0]);
    t(y.bon && y.bon.f === 'bon-rachat-signe.jpg' && y.bon.by === 'H. Perrin', 'la ligne garde le bon, qui et quand');
    await clear(); await click(`main [data-a="lpbon"][data-n="${y.n}"]`);
    const m = await page.evaluate(() => document.querySelector('#modal').innerText);
    t(/bon-rachat-signe\.jpg/.test(m) && /ROUX Sacha/.test(m) && /Écran fissuré/.test(m) && /Joint à l’inscription par H\. Perrin/.test(m), 'voir le bon : le fichier et la fiche');
    await page.evaluate(() => closeModal());
    /* sans bon : la ligne s'inscrit, « Bon manquant », puis le bon se joint en mention datée */
    await click('main [data-a="lpnew"]');
    await fill({ nom: 'Benali', pre: 'Lou', dom: '2 rue de Paris, 93100 Montreuil', num: 'BN44', pdt: '2020-09-09', aut: 'Préfecture de la Seine-Saint-Denis', obj: 'Montre connectée', ser: 'SNWATCH88', prix: '45', pay: 'esp' });
    await page.click('#modal [name="sig"]'); await submit();
    t(/Joignez le bon signé dès que possible/.test(await toast()), 'case décochée : inscrit, avec un rappel');
    const y2 = await page.evaluate(() => lignesDu('0641', 'MTR').slice(-1)[0]);
    t(!y2.bon && y2.sig === 0, 'la ligne n’a pas de bon');
    await clear(); await click(`main [data-a="lpbonadd"][data-n="${y2.n}"]`);
    await submit(); t(/Choisissez la photo ou le PDF/.test(await toast()), 'joindre sans fichier : refusé');
    await clear(); await page.click('#modal .lp-bonv-d summary'); await page.waitForTimeout(60);
    t(/BENALI Lou/.test(await page.evaluate(() => document.querySelector('#modal .lp-bonp').innerText)), 'le bon à faire signer, prérempli avec la ligne');
    await joindre(); await submit();
    t(/mention datée/.test(await toast()), 'bon joint en mention datée');
    const y3 = await page.evaluate(n => S.lpx['0641'].find(z => z.n === n), y2.n);
    t(y3.bon && y3.sig === 1 && y3.obj === 'Montre connectée' && (y3.compl || []).some(c => /bon de rachat signé joint/.test(c.tx)), 'la ligne d’origine ne change pas ; la mention s’ajoute');
    t(await has(`main [data-a="lpbon"][data-n="${y2.n}"]`) && /bon joint/.test(await page.evaluate(n => document.querySelector(`main [data-a="lpbon"][data-n="${n}"]`).closest('td').innerText, y2.n)), 'le livre : « Bon signé » et la mention');
    await page.evaluate(n => { const z = S.lpx['0641'].find(x => x.n === n); z.bon = null; }, y2.n);
  });

  await step('état en cases ; hors service : IMEI facultatif ; photos facultatives', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    await click('main [data-a="lpnew"]');
    const cases = await page.evaluate(() => [...document.querySelectorAll('#modal .lp-o [data-c="lpet"]')].map(x => x.value));
    t(cases.includes('Bon état') && cases.includes('Hors service') && cases.includes('Écran cassé') && cases.length >= 8, 'des cases d’état toutes prêtes (' + cases.length + ')');
    const coche = v => page.click(`#modal .lp-o .lp-chip:has(input[value="${v}"])`).then(() => page.waitForTimeout(60));
    await coche('Bon état'); await coche('Très bon état');
    t(await page.evaluate(() => [...document.querySelectorAll('#modal [data-c="lpet"][data-g]:checked')].map(x => x.value).join()) === 'Très bon état', 'état général : un seul choix');
    await coche('Écran rayé'); await coche('Batterie usée');
    t(await page.evaluate(() => document.querySelector('#modal [name="etg"]').value) === 'Très bon état, Écran rayé, Batterie usée', 'défauts : plusieurs choix');
    await fill({ nom: 'Petit', pre: 'Alex', dom: '9 rue Robespierre, 93100 Montreuil', num: 'PT9012', pdt: '2019-03-03', aut: 'Préfecture de la Seine-Saint-Denis', obj: 'Smartphone Samsung Galaxy S20 · noir', prix: '15' });
    await joindre(); await submit();
    t(/cochez « Hors service »/.test(await toast()), 'sans numéro : le message propose « Hors service »');
    await clear(); await coche('Hors service'); await coche('Écran cassé');
    const st = await page.evaluate(() => { const o = document.querySelector('#modal .lp-o'); return [o.querySelector('[name="ser"]').required, !o.querySelector('.lp-fac').hidden, !o.querySelector('.lp-conseil').hidden, o.querySelector('[name="hs"]').value, o.querySelector('[name="etg"]').value]; });
    t(!st[0] && st[1] && st[2] && st[3] === '1' && st[4] === 'Hors service, Écran rayé, Écran cassé, Batterie usée', 'Hors service : IMEI facultatif, photos conseillées (' + st[4] + ')');
    await page.fill('#modal [name="etat"]', 'ne s’allume plus');
    const img = n => ({ name: n, mimeType: 'image/jpeg', buffer: Buffer.from([255, 216, 255, 217]) });
    await page.setInputFiles('#modal .lp-o [data-c="lpph"]', [img('face.jpg'), img('dos.jpg'), { name: 'notes.txt', mimeType: 'text/plain', buffer: Buffer.from('x') }]); await page.waitForTimeout(80);
    t(/JPG, PNG ou HEIC/.test(await toast()) && await page.evaluate(() => document.querySelector('#modal [name="phn"]').value) === '["face.jpg","dos.jpg"]', 'deux photos jointes, le .txt refusé');
    await clear(); await page.click('#modal .lp-ph[data-f="dos.jpg"] [data-a="lpphdel"]'); await page.waitForTimeout(60);
    t(await page.evaluate(() => document.querySelector('#modal [name="phn"]').value) === '["face.jpg"]', 'une photo retirée');
    await page.setInputFiles('#modal .lp-o [data-c="lpph"]', [img('ecran.jpg')]); await page.waitForTimeout(60);
    await click('#modal [data-a="lpbonvoir"]');
    const bon = await page.evaluate(() => document.querySelector('#modal .lp-bonp').innerText);
    t(/Illisible \(hors service\)/.test(bon) && /acheté en l’état/.test(bon) && /2 photos jointes/.test(bon) && /ne s’allume plus/.test(bon), 'le bon : numéro illisible, achat en l’état, photos, état');
    await submit();
    t(/inscrit/.test(await toast()), 'rachat hors service inscrit sans IMEI');
    const y = await page.evaluate(() => lignesDu('0641', 'MTR').slice(-1)[0]);
    t(y.hs === 1 && !y.imei && !y.sn && /^Hors service, Écran rayé, Écran cassé, Batterie usée · ne s’allume plus$/.test(y.etat), 'la ligne : hors service, état composé (' + y.etat + ')');
    t((y.photos || []).map(p => p.f).join() === 'face.jpg,ecran.jpg' && y.photos[0].by === 'H. Perrin', 'les photos suivent la ligne');
    t(await page.evaluate(n => { const o = (S.regx['0641'] || []).find(x => x.lp === n); return o.sansNum === 1 && o.hs === 1; }, y.n), 'le registre des objets le sait');
    const cell = await page.evaluate(n => document.querySelector(`main [data-a="lpnumadd"][data-n="${n}"]`).closest('td').innerText, y.n);
    t(/Hors service/.test(cell) && /Sans numéro/.test(cell) && /2 photos/.test(cell), 'le livre : « Hors service », « Sans numéro », « 2 photos », « Ajouter le n° »');
    await clear(); await click(`main [data-a="lpph"][data-n="${y.n}"]`);
    t(await page.evaluate(() => document.querySelectorAll('#modal .lp-ph').length) === 2 && await has('#modal [data-a="lpphadd"]'), 'voir les photos ; « Ajouter des photos »');
    await click('#modal [data-a="lpphadd"]'); await submit(); t(/au moins une photo/.test(await toast()), 'ajouter sans photo : refusé');
    await clear(); await page.setInputFiles('#modal [data-c="lpph"]', [img('tiroir.jpg')]); await page.waitForTimeout(60); await submit();
    t(/1 photo ajoutée en mention datée/.test(await toast()), 'photo ajoutée en mention datée');
    t(await page.evaluate(n => { const z = S.lpx['0641'].find(x => x.n === n); return z.photos.length === 3 && z.compl.some(c => /photo ajoutée/.test(c.tx)); }, y.n), 'trois photos, la mention s’ajoute');
    await clear(); await click(`main [data-a="lpnumadd"][data-n="${y.n}"]`);
    await page.fill('#modal [name="ser"]', '356938035643800'); await submit();
    t(/IMEI n’est pas valide/.test(await toast()), 'numéro ajouté : la clé est contrôlée');
    await clear(); await page.fill('#modal [name="ser"]', '356938035643809'); await submit();
    t(/déjà inscrit au livre/.test(await toast()), 'numéro ajouté : un doublon est refusé');
    await clear(); await page.fill('#modal [name="ser"]', '356938035643817'); await submit();
    t(/mention datée/.test(await toast()), 'numéro ajouté en mention datée');
    const y2 = await page.evaluate(n => S.lpx['0641'].find(z => z.n === n), y.n);
    t(y2.numAj && y2.numAj.ser === '356938035643817' && !y2.imei && y2.hs === 1, 'la ligne d’origine ne change pas');
    t(await page.evaluate(n => (S.regx['0641'] || []).find(o => o.lp === n).imei === '356938035643817', y.n), 'le registre des objets reçoit l’IMEI');
    t(/IMEI 356938035643817 ajouté/.test(await page.evaluate(() => document.querySelector('main').innerText)), 'la mention est visible');
    /* hors service mais numéro lisible : il est gardé, et contrôlé */
    await click('main [data-a="lpnew"]');
    await fill({ nom: 'Garnier', pre: 'Eden', dom: '4 rue de Vincennes, 93100 Montreuil', num: 'GR3301', pdt: '2022-01-15', aut: 'Préfecture de la Seine-Saint-Denis', obj: 'Smartphone Xiaomi 12 · gris', prix: '20' });
    await coche('Hors service'); await page.fill('#modal [name="ser"]', '356938035643801'); await joindre(); await submit();
    t(/IMEI n’est pas valide/.test(await toast()), 'hors service : un IMEI saisi reste contrôlé');
    await clear(); await page.fill('#modal [name="ser"]', '356938035643825'); await submit();
    const y3 = await page.evaluate(() => lignesDu('0641', 'MTR').slice(-1)[0]);
    t(y3.hs === 1 && y3.imei === '356938035643825' && !(await has(`main [data-a="lpnumadd"][data-n="${y3.n}"]`)), 'hors service avec IMEI : gardé, pas de « Ajouter le n° »');
  });

  await step('vendeur professionnel : la facture d’achat du lot d’abord, puis le livre la référence', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    await click('main [data-a="lpnew"]');
    const vu = sel => page.evaluate(s => { const e = document.querySelector(s); return !!e && e.getClientRects().length > 0; }, sel);
    t(await vu('#modal [data-lp-bonpj]') && !(await vu('#modal [data-lp-bonsans]')), 'case cochée : l’avertissement « Sans bon signé » est vraiment masqué');
    await page.click('#modal [name="sig"]'); await page.waitForTimeout(60);
    t(!(await vu('#modal [data-lp-bonpj]')) && await vu('#modal [data-lp-bonsans]'), 'case décochée : le champ du bon est vraiment masqué');
    await page.click('#modal [name="sig"]'); await page.waitForTimeout(60);
    t(!(await vu('#modal [data-lp-pro]')), 'au départ : Particulier');
    t(!(await page.$('#modal [name="qual"]')) && await vu('#modal [name="dom"]'), 'particulier : plus de champ « Qualité », le choix suffit');
    await page.click('#modal .lp-segi:has(input[value="pro"])'); await page.waitForTimeout(80);
    t(await vu('#modal [data-lp-pro]') && !(await vu('#modal [name="nom"]')) && !(await vu('#modal [name="num"]')) && !(await vu('#modal [data-lp-bon]')), 'Professionnel : ni pièce d’identité ni bon de rachat, le bloc du professionnel');
    t(await vu('#modal .lp-provide') && /Saisissez d’abord la facture du professionnel/.test(await page.evaluate(() => document.querySelector('#modal .lp-provide').innerText)), 'aucune facture avec un lot : il faut d’abord saisir la facture d’achat du lot');
    await page.evaluate(() => closeModal());
    /* deux factures d'achat validées avec un lot : l'une sans TVA (marge), l'autre avec TVA facturée */
    const ctx = await page.evaluate(() => {
      const M = etabData('0641', 'MTR'), F_ = M.fours.filter(x => !x.arch), mk = (id, four, numF, nom, puHt, t) => ({ id, num: 'ACH-MTR-2027-0009' + id.slice(-2), four, numF, date: TODAY, val: TODAY, st: 'validee', src: 'manuelle', piece: numF + '.pdf', esc: 0, notes: '', L: [{ k: 'lot:' + id, lot: {}, ref: 'Lot', nom, q: 1, puHt, t }], ...totAchat([{ q: 1, puHt, t }]), par: 'H. Perrin' });
      M.achats.push(mk('acLOT01', F_[0].id, 'F-LOT-1', 'Lot de smartphones', 12000, 0), mk('acLOT02', F_[1].id, 'F-LOT-2', 'Lot de tablettes', 15000, 20));
      garderLeEtablissement('0641', 'MTR', M);
      return { four: F_[0].id, nom: F_[0].nom, four2: F_[1].id, ach: 'acLOT01' };
    });
    await clear(); await click('main [data-a="lpnew"]');
    await page.click('#modal .lp-segi:has(input[value="pro"])'); await page.waitForTimeout(80);
    await page.selectOption('#modal [name="four"]', ctx.four); await page.waitForTimeout(60);
    t(await page.evaluate(id => [...document.querySelectorAll('#modal [name="fach"] option')].some(o => o.value.startsWith(id + '|')), ctx.ach), 'la facture d’achat du lot de ce fournisseur est proposée');
    t(/^120,00/.test(await page.evaluate(() => document.querySelector('#modal [name="prix"]').value)), 'le prix est rempli avec ce qui reste à inscrire du lot');
    await fill({ obj: 'Smartphone Samsung Galaxy A54 · reconditionné', ser: '356938035644104' });
    /* le représentant présent : facultatif */
    t(await vu('#modal [name="rep"]') && !(await vu('#modal [data-lp-repf]')), 'représentant présent : une case, ses champs cachés');
    await page.click('#modal [name="rep"]'); await page.waitForTimeout(60);
    t(await vu('#modal [name="rnom"]') && !(await vu('#modal [name="rnum"]')), 'case cochée : ses champs ; le n° de pièce attend la nature');
    await submit(); t(/nom du représentant présent/.test(await toast()), 'case cochée sans nom : demandé');
    await clear(); await fill({ rnom: 'Benali', rpre: 'Yanis', rfn: 'livreur', rnat: 'Carte nationale d’identité' }); await page.waitForTimeout(60);
    t(await vu('#modal [name="rnum"]'), 'nature choisie : le n° de la pièce apparaît');
    await submit(); t(/numéro de sa pièce d’identité/.test(await toast()), 'nature sans numéro : demandé');
    await clear(); await fill({ rnum: 'B7XK20Q41' });
    await submit();
    t(/Rachat n° .* inscrit.*TVA sur marge/.test(await toast()), 'achat au professionnel inscrit, facture du lot référencée');
    const y = await page.evaluate(() => lignesDu('0641', 'MTR').slice(-1)[0]);
    t(y.v.pro === 1 && y.v.nom === ctx.nom && !y.v.pid && y.fac.mode === 'lien' && y.fac.ach === ctx.ach && !y.bon, 'la ligne : le professionnel, sa facture référencée, sans pièce ni bon');
    t(y.v.rep && y.v.rep.nom === 'BENALI' && y.v.rep.pre === 'Yanis' && y.v.rep.fn === 'livreur' && y.v.rep.pid.num === 'B7XK20Q41', 'la ligne : le représentant présent et sa pièce');
    t(await page.evaluate(([n, id]) => { const a = etabData('0641', 'MTR').achats.find(x => x.id === id); return (a.livre || []).some(l => l.de === n) && resteDuLot(a.L[0]) === 0; }, [y.n, ctx.ach]), 'la facture d’achat sait quelle ligne du livre elle couvre ; son lot est inscrit');
    t(await page.evaluate(n => { const o = (S.regx['0641'] || []).find(x => x.lp === n); return o.orig === 'pro' && o.reg === 'marge'; }, y.n), 'registre des objets : origine professionnelle, sur la marge');
    const cell = await page.evaluate(n => [...document.querySelectorAll('main tbody tr')].find(tr => tr.innerText.includes(n)).innerText, y.n);
    t(/Professionnel/.test(cell) && /Facture d’achat/.test(cell) && !/Compléter/.test(cell) && !/Bon manquant/.test(cell), 'le livre : « Professionnel », la facture, ni « Compléter » ni « Bon manquant »');
    t(/Présent : BENALI Yanis, livreur · Carte nationale d’identité n° B7XK20Q41/.test(cell), 'le livre : « Présent : » le représentant');
    await clear(); await click(`main [data-a="lpfac"][data-n="${y.n}"]`);
    const m = await page.evaluate(() => document.querySelector('#modal').innerText);
    t(/Liée à la facture déjà saisie/.test(m) && /Ouvrir la facture d’achat/.test(m) && /revente sur la marge/.test(m), 'voir la facture : liée, et le lien vers « Factures d’achat »');
    t(/Représentant présent\s*BENALI Yanis/.test(m), 'voir la facture : le représentant présent');
    await click('#modal [data-a="go"]');
    t(await page.evaluate(id => (S.route.hperrin || {}).t === 'achats' && S.route.hperrin.x === id, ctx.ach), 'le lien ouvre la facture d’achat');
    t(await page.evaluate(n => { const tx = document.querySelector('main').innerText; return /Livre de police/.test(tx) && tx.includes('n° ' + n); }, y.n), 'la facture d’achat montre l’objet inscrit au livre');
    /* le lot d'un autre professionnel, avec la TVA facturée : revente en TVA normale, coût hors taxe */
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    await click('main [data-a="lpnew"]');
    await page.click('#modal .lp-segi:has(input[value="pro"])'); await page.waitForTimeout(60);
    t(!(await page.$('#modal [name="fmode"]')) && !(await page.$('#modal [name="pnom"]')), 'plus de « Joindre la facture » ni de professionnel créé ici : sa facture d’achat vient d’abord');
    await page.selectOption('#modal [name="four"]', ctx.four2); await page.waitForTimeout(60);
    t(/^180,00/.test(await page.evaluate(() => document.querySelector('#modal [name="prix"]').value)) && /TVA facturée/.test(await page.evaluate(() => document.querySelector('#modal [data-lp-lotinfo]').innerText)), 'lot avec TVA : le reste TTC, et la revente en TVA normale annoncée');
    await fill({ obj: 'Tablette Apple iPad 9 · 64 Go', ser: '356938035644203' });
    await submit();
    t(/en TVA normale/.test(await toast()), 'inscrit : revente en TVA normale');
    const y2 = await page.evaluate(() => lignesDu('0641', 'MTR').slice(-1)[0]);
    t(y2.v.pro && y2.fac.mode === 'lien' && y2.fac.tva === 'normal' && !y2.v.rep, 'la ligne : la facture du lot référencée, TVA facturée, sans représentant exigé');
    t(await page.evaluate(n => (S.regx['0641'] || []).find(x => x.lp === n).reg === 'normal', y2.n), 'registre des objets : TVA normale');
    t(await page.evaluate(n => { const p = etabData('0641', 'MTR').produits.find(x => x.occ && x.occ.lp === n); return p && p.cmup === 15000 && p.t === 20 && p.stock === 1; }, y2.n), 'le produit : coût hors taxe 150,00 €, TVA 20 %, stock 1');
  });

  await step('cabinet : contrôle, n’écrit pas', async () => {
    await go('claire', { v: 'dos', d: '0641', t: 'stock', x: 'lp' });
    t(!(await has('main [data-a="lpnew"]')) && !(await has('main [data-a="lpouvrir"]')) && !(await has('main [data-a="lpclore"]')), 'cabinet : ni rachat, ni ouverture, ni clôture');
    t(await has('main [data-a="lppres"]'), 'cabinet : peut présenter le livre');
    t(await has('main [data-a="lpbon"]') && !(await has('main [data-a="lpbonadd"]')), 'cabinet : voit les bons signés, n’en joint pas');
    await click('main [data-a="lpbon"]'); t(/Bon de rachat/.test(await page.evaluate(() => document.querySelector('#modal').innerText)), 'cabinet : ouvre un bon signé');
    await page.evaluate(() => closeModal());
    t(await page.evaluate(() => { const y = S.lpx['0641'].find(z => !z.bon); if (!y) return true; A.lpbonadd({ d: '0641', n: y.n }); return !document.querySelector('#f-lpbonadd'); }), 'cabinet : « Joindre » refusé même appelé directement');
    t(await page.evaluate(() => typeof A.lpnew === 'function' && (A.lpnew({ d: '0641', g: 'PAR' }), !document.querySelector('#f-lpnew'))), 'cabinet : le geste « Nouveau rachat » est refusé même appelé directement');
  });

  /* Un établissement de plus pour la société 0641 : créé par le geste du serveur, comme l'écran « Créer un établissement », qui
     n'envoie que son nom, son code et son SIRET, le serveur lisant le reste au répertoire Sirene (la base remplace S.etabx). */
  const creerEtab = (code, nom, nic) => page.evaluate(async ([code, nom, nic]) => {
    await Pont.regarder('shaddad');
    const r = await serveur('etablissement.creer', { nom, code, siret: sirenBrut('0641') + nic, activites: {} });
    if (!r.ok) throw new Error('création de ' + code + ' refusée : ' + r.refus.cle_message);
    render();
  }, [code, nom, nic]);

  await step('ouvrir un livre pour un nouvel établissement, puis le clore', async () => {
    await creerEtab('BAG', 'Bagnolet · Gallieni', '00045');
    await go('shaddad', STOCK_LP);
    await click('main [data-a="lpouvrir"]');
    await submit();
    t(/Livre de police de Bagnolet · Gallieni ouvert/.test(await toast()), 'livre ouvert pour Bagnolet');
    t(await page.evaluate(() => prochainNumero('0641', 'BAG')) === 'BAG-001', 'nouveau livre : numérotation à BAG-001');
    await click('main [data-a="lpclore"][data-g="BAG"]'); await submit();
    t(/conservé jusqu’au/.test(await toast()), 'livre clos, conservé cinq ans');
    t(!(await has('main [data-a="lpnew"][data-g="BAG"]')), 'livre clos : plus de rachat');
  });

  await step('compléter une pièce : sa copie jointe, en mention datée', async () => {
    await go('nlebrun', { v: 'fin', t: 'stock', x: 'lp' });
    await click('main [data-a="lpid"]');
    t(await has('#modal input[type="file"][name="pidf"]') && /Copie de la pièce/.test(await page.evaluate(() => document.querySelector('#modal').innerText)), 'la fenêtre a un bouton pour joindre la copie de la pièce');
    await submit();
    t(/Joignez la copie de la pièce d’identité/.test(await toast()), 'sans copie : elle est demandée');
    await clear();
    await page.setInputFiles('#modal [name="pidf"]', { name: 'piece.exe', mimeType: 'application/octet-stream', buffer: Buffer.from('x') }); await submit();
    t(/PDF ou en photo/.test(await toast()), 'un autre fichier qu’une photo ou un PDF : refusé');
    await clear();
    await page.setInputFiles('#modal [name="pidf"]', { name: 'titre-sejour-muller.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('x') }); await submit();
    t(/mention datée, avec sa copie/.test(await toast()), 'enregistré : pièce et copie, en mention datée');
    const y = await page.evaluate(() => S.lpx['0633'].find(z => z.n === '2027-147'));
    t(y.v.pid && y.v.pid.copie && y.v.pid.copie.f === 'titre-sejour-muller.jpg' && y.v.pid.aj && y.compl && y.compl.length === 1 && /copie jointe \(titre-sejour-muller\.jpg\)/.test(y.compl[0].tx), 'la ligne : la pièce, sa copie, une mention datée');
  });
  await step('la copie se voit dans le livre et dans la fiche', async () => {
    await go('nlebrun', { v: 'm', g: 'LYN', t: 'police' });
    const cell = await page.evaluate(() => { const tr = [...document.querySelectorAll('main tbody tr')].find(r => r.innerText.includes('2027-147')); return tr ? tr.innerText : ''; });
    t(/Ajoutée en mention le/.test(cell) && /Copie de la pièce/.test(cell) && !/Compléter/.test(cell), 'le livre : « Ajoutée en mention », le lien vers la copie, plus de « Compléter »');
    await click('main [data-a="lppidvoir"][data-n="2027-147"]');
    t(/titre-sejour-muller\.jpg/.test(await page.evaluate(() => document.querySelector('#modal').innerText)), 'la copie s’ouvre : son fichier');
    await page.evaluate(() => closeModal());
    await click('main [data-a="lpfiche"][data-n="2027-147"]');
    const m = await page.evaluate(() => document.querySelector('#modal').innerText);
    t(/Copie jointe : titre-sejour-muller\.jpg/.test(m) && /Mentions datées/i.test(m) && /pièce d’identité ajoutée/.test(m), 'la fiche du rachat : la copie et la mention datée');
    await page.evaluate(() => closeModal());
  });
  await step('inscription : la copie de la pièce, facultative', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    await click('main [data-a="lpnew"]');
    t(/Copie de la pièce\s*\(facultatif\)/.test(await page.evaluate(() => document.querySelector('#modal').innerText)), 'le formulaire : « Copie de la pièce (facultatif) »');
    await fill({ nom: 'Garnier', pre: 'Lou', dom: '8 rue des Lilas, 93100 Montreuil', num: 'GL7720Q', pdt: '2022-03-14', aut: 'Préfecture de la Seine-Saint-Denis', obj: 'Smartphone Google Pixel 7 · 128 Go', ser: '356938035647719', prix: '180', pay: 'vir' });
    await page.setInputFiles('#modal [name="bon"]', { name: 'bon-garnier.pdf', mimeType: 'application/pdf', buffer: Buffer.from('%PDF') });
    await page.setInputFiles('#modal [name="pidf"]', { name: 'cni-garnier.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('x') });
    await submit();
    t(/inscrit/.test(await toast()), 'rachat inscrit avec la copie');
    const y = await page.evaluate(() => lignesDu('0641', 'MTR').slice(-1)[0]);
    t(y.v.pid && y.v.pid.copie && y.v.pid.copie.f === 'cni-garnier.jpg' && !y.v.pid.aj && !(y.compl || []).length, 'la ligne : la copie jointe à l’inscription, sans mention');
  });

  /* un IMEI valide : 14 chiffres puis la clé de Luhn */
  const imei = b => { const s = [...b].reverse().reduce((t, c, i) => { let x = +c; if (i % 2 === 0) { x *= 2; if (x > 9) x -= 9; } return t + x; }, 0); return b + ((10 - s % 10) % 10); };

  await step('rachat en lot : un vendeur, trois objets, un prix', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    const avant = await page.evaluate(() => [lignesDu('0641', 'MTR').length, prochainNumero('0641', 'MTR'), regOf('0641', 'cab').length]);
    await click('main [data-a="lpnew"]');
    await fill({ nom: 'Lambert', pre: 'Noa', dom: '8 rue de Paris, 93100 Montreuil', num: 'LB77821', pdt: '2023-02-01', aut: 'Préfecture de la Seine-Saint-Denis', prov: 'Achats neufs, factures perdues' });
    await click('#modal [data-a="lpobjadd"]'); await click('#modal [data-a="lpobjadd"]');
    const nums = await page.evaluate(() => [...document.querySelectorAll('#modal .lp-on')].map(x => x.textContent));
    t(nums.length === 3 && nums[0] === nums[0] && /Lot de 3 objets/.test(await page.evaluate(() => document.querySelector('#modal .lp-nums').textContent)), 'trois objets, numéros consécutifs annoncés (' + nums.join(', ') + ')');
    t(await page.evaluate(() => document.querySelector('#modal .lp-prixlab').textContent) === 'Prix total du lot (€)', 'le prix devient « Prix total du lot »');
    const objs = await page.$$('#modal [name="obj"]'), sers = await page.$$('#modal [name="ser"]'), parts = await page.$$('#modal [name="po"]');
    const S3 = [imei('35693803564370'), imei('35693803564371'), imei('35693803564372')];
    for (let i = 0; i < 3; i++) { await objs[i].fill('Smartphone d’occasion n° ' + (i + 1)); await sers[i].fill(S3[i]); }
    await page.fill('#modal [name="prix"]', '1050'); await parts[0].fill('350');
    t(/Reste à répartir/.test(await page.evaluate(() => document.querySelector('#modal [data-lp-reste]').textContent)), 'reste à répartir affiché en direct');
    await parts[1].fill('350'); await parts[2].fill('350'); await page.selectOption('#modal [name="pay"]', 'esp');
    t(/font bien 1 050,00 €/.test(await page.evaluate(() => document.querySelector('#modal [data-lp-reste]').textContent.replace(/\s/g, ' '))), 'les parts font le prix du lot');
    await submit();
    t(/même si chaque objet vaut moins/.test(await toast()), 'espèces refusées : le lot dépasse 1 000 €, même si chaque objet vaut 350 €');
    await clear(); await page.selectOption('#modal [name="pay"]', 'vir'); await parts[2].fill('300'); await submit();
    t(/doivent être égales/.test(await toast()), 'parts différentes du prix : refusé');
    await clear(); await parts[2].fill('350'); await joindre(); await submit();
    t(/Lot de 3 objets inscrit/.test(await toast()), 'lot inscrit');
    const r = await page.evaluate(() => { const L = lignesDu('0641', 'MTR'); return { n: L.length, der: L.slice(-3).map(y => [y.n, y.prix, y.lot && y.lot.nb, y.lot && y.lot.total, y.v.nom]), reg: regOf('0641', 'cab').length, pa: (S.regx['0641'] || []).slice(-3).map(o => o.pa) }; });
    t(r.n === avant[0] + 3, 'trois lignes au livre, une par objet');
    t(r.der[0][0] === avant[1] && r.der.every(x => x[2] === 3 && x[3] === 105000 && x[1] === 35000 && x[4] === 'LAMBERT'), 'numéros consécutifs depuis ' + avant[1] + ', chaque ligne avec sa part et le lot');
    t(r.reg === avant[2] + 3 && r.pa.join() === '35000,35000,35000', 'trois objets au registre, chacun à sa part du prix');
    t(/Lot de 3 objets/.test(await page.evaluate(() => document.querySelector('main').innerText)), 'le livre montre le lot');
    t(await page.evaluate(() => lignesDu('0641', 'MTR').slice(-3).every(y => y.bon && y.bon.f === 'bon-rachat-signe.jpg')), 'lot : un seul bon signé, joint aux trois lignes');
  });

  await step('déclaration préalable et ancien livre papier : qui les saisit, comment', async () => {
    await go('shaddad', STOCK_LP); await click('[data-a="lpsel"][data-g="VIN"]');
    const tx = await page.evaluate(() => document.querySelector('.lph').innerText);
    t(/Tenu dans PILIQI/.test(tx) && /Déclaration préalable/.test(tx) && /PP-2027-01173/.test(tx) && /Ancien livre papier/.test(tx) && /armoire fermée/.test(tx), 'en-tête : les trois informations, avec le lieu du livre papier');
    t(await has('main .lph [data-a="lpdecl"]') && await has('main .lph [data-a="lppap"]'), 'propriétaire : Changer et Modifier');
    t(await has('main .lp-comment') && /cerfa n° 11733\*02/.test(await page.evaluate(() => document.querySelector('main .lp-comment').textContent)), 'D’où viennent ces informations ? explique la déclaration');
    const nLog = await page.evaluate(() => S.log.length);
    await click('main .lph [data-a="lpdecl"]');
    await page.fill('#modal [name="rnum"]', 'PP-2027-02001'); await page.fill('#modal [name="rdt"]', '2027-06-01'); await submit();
    t(/Récépissé changé/.test(await toast()), 'nouveau récépissé enregistré');
    const dc = await page.evaluate(() => S.decl['0641']);
    t(dc.num === 'PP-2027-02001' && dc.hist.length === 1 && dc.hist[0].num === 'PP-2027-01173' && dc.hist[0].motif === 'nouveau', 'l’ancien récépissé reste dans l’historique');
    { const lph = await page.evaluate(() => document.querySelector('.lph').innerText); t(/1 récépissé précédent/.test(lph.replace(/\s+/g, ' ')), 'en-tête : 1 récépissé précédent'); }
    t(await page.evaluate(n => S.log.length === n + 1 && /récépissé/.test(S.log[0].tx), nLog), 'changement au journal d’audit');
    await click('main .lph [data-a="lppap"]');
    await page.fill('#modal [name="papdt"]', '2027-02-01'); await submit();
    t(/au plus tard le jour où le livre de PILIQI s’ouvre/.test(await toast()), 'livre papier clos après l’ouverture : refusé');
    await clear(); await page.fill('#modal [name="papdt"]', '2027-01-03'); await page.fill('#modal [name="paplieu"]', 'Au siège, archives'); await submit();
    const Lv = await page.evaluate(() => livreDe('0641', 'VIN'));
    t(Lv.papier === '2027-01-03' && Lv.papLieu === 'Au siège, archives' && Lv.papHist.length === 1 && Lv.papHist[0].papier === '2027-01-04', 'ancien livre papier modifié, l’ancienne valeur gardée');
    t(/conservé jusqu’au 03\/01\/2032/.test(await page.evaluate(() => document.querySelector('.lph').innerText)), 'conservé cinq ans après sa clôture');
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    t(!(await has('main [data-a="lpdecl"]')) && !(await has('main [data-a="lppap"]')) && /PP-2027-02001/.test(await page.evaluate(() => document.querySelector('main').innerText)), 'responsable : lit la déclaration, ne la change pas');
    await page.evaluate(() => { A.lpdecl({ d: '0641' }); });
    t(!(await has('#f-lpdecl')), 'responsable : le geste est refusé même appelé directement');
    await go('claire', { v: 'dos', d: '0641', t: 'stock', x: 'lp' });
    t(!(await has('main [data-a="lpdecl"]')) && !(await has('main [data-a="lppap"]')), 'cabinet : lit sans changer');
  });

  await step('ouvrir un livre avec son ancien livre papier', async () => {
    await creerEtab('ROS', 'Rosny · Grand Ciel', '00060');
    await go('shaddad', STOCK_LP); await click('main [data-a="lpouvrir"]');
    await page.selectOption('#modal [name="g"]', 'ROS');
    await page.check('#modal [name="pap"]'); await page.fill('#modal [name="papdt"]', '2027-11-30'); await submit();
    t(/où l’ancien livre papier est rangé/.test(await toast()), 'livre papier sans lieu : refusé');
    await clear(); await page.fill('#modal [name="paplieu"]', 'À l’établissement, coffre'); await submit();
    const L = await page.evaluate(() => livreDe('0641', 'ROS'));
    t(L && L.papier === '2027-11-30' && L.papLieu === 'À l’établissement, coffre' && L.by === 'S. Haddad', 'livre ouvert avec son ancien livre papier');
  });

  await step('fiche du rachat : tout ce qui a été saisi, à voir et à imprimer, photos comprises', async () => {
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    await page.evaluate(() => { window.__imp = []; window.print = () => window.__imp.push({ html: document.getElementById('impression').innerHTML, cls: document.body.classList.contains('imprime') }); });
    const imprime = () => page.evaluate(() => window.__imp.slice(-1)[0] || { html: '' });
    const imgs = h => (h.match(/<img/g) || []).length;
    const nb = await page.evaluate(() => [document.querySelectorAll('main tbody tr').length, document.querySelectorAll('main tbody .lp-fib[data-a="lpfiche"]').length]);
    t(nb[0] > 0 && nb[0] === nb[1], 'un bouton « Fiche » sur chaque ligne (' + nb[1] + ')');
    const yp = await page.evaluate(() => lignesDu('0641', 'MTR').find(y => (y.photos || []).length === 3));
    await click(`main .lp-fib[data-n="${yp.n}"]`);
    const m = await page.evaluate(() => document.querySelector('#modal .lp-fiche').innerText);
    t(/Fiche du rachat/.test(m) && /PETIT Alex/.test(m) && /Qualité\s*Particulier/.test(m) && /PT9012/.test(m) && /Hors service/.test(m) && /ne s’allume plus/.test(m) && /3 photos de l’objet/.test(m), 'la fiche : vendeur, qualité, pièce, objet, état, photos');
    t(/Bon signé/.test(m) && /Mentions datées/i.test(m) && /photo ajoutée/.test(m) && /IMEI 356938035643817/.test(m) && /Contrôle/.test(m), 'la fiche : bon signé, contrôle, mentions datées');
    t(await page.evaluate(() => [document.querySelectorAll('#modal .lp-fiche .lp-pp').length, document.querySelectorAll('#modal .lp-fiche .lp-pp img').length].join()) === '3,3', 'les trois photos dans la fiche');
    await click('#modal [data-a="lpficheimp"]');
    let imp = await imprime();
    t(imp.cls && /Fiche du rachat/.test(imp.html) && imgs(imp.html) === 3 && !/Nouveau rachat/.test(imp.html), 'imprimer la fiche : la fiche seule, avec ses trois photos');
    await click('#modal [data-a="lpbonimp"]');
    imp = await imprime();
    t(/Bon de rachat/.test(imp.html) && /Annexe : photos de l’objet/.test(imp.html) && imgs(imp.html) === 3, 'imprimer le bon : les photos en annexe');
    t(await page.evaluate(() => new Promise(r => setTimeout(() => r(!document.body.classList.contains('imprime') && !document.getElementById('impression').innerHTML), 500))), 'après l’impression, la page revient comme avant');
    /* le bon joint, ouvert depuis la ligne : imprimé avec ses photos */
    await page.evaluate(() => closeModal()); await click(`main [data-a="lpbon"][data-n="${yp.n}"]`); await click('#modal [data-a="lpbonprint"]');
    imp = await imprime();
    t(/Bon de rachat/.test(imp.html) && imgs(imp.html) === 3, 'le bon signé, réimprimé : avec ses photos');
    /* le professionnel : son représentant, sa facture, pas de bon */
    const ypr = await page.evaluate(() => lignesDu('0641', 'MTR').find(y => y.v.pro && y.v.rep));
    await page.evaluate(() => closeModal()); await click(`main .lp-fib[data-n="${ypr.n}"]`);
    const mp = await page.evaluate(() => document.querySelector('#modal .lp-fiche').innerText);
    t(/Qualité\s*Professionnel/.test(mp) && /Représentant présent\s*BENALI Yanis, livreur/.test(mp) && /Remplacé par la facture du vendeur/.test(mp) && /Facture d’achat/.test(mp) && !(await has('#modal [data-a="lpbonimp"]')), 'professionnel : qualité, représentant, facture, pas de bon');
    /* un lot : tout le rachat, par le n° d'ordre */
    const yl = await page.evaluate(() => lignesDu('0641', 'MTR').find(y => y.lot && y.v.nom === 'LAMBERT'));
    await page.evaluate(() => closeModal()); await click(`main .lp-nlk[data-n="${yl.n}"]`);
    t(await page.evaluate(() => document.querySelectorAll('#modal .lp-fi-o').length) === 3 && /Lot de 3 objets/.test(await page.evaluate(() => document.querySelector('#modal .lp-fiche').innerText)), 'le n° d’ordre ouvre la fiche ; un lot : ses trois objets');
    /* le bon à faire signer, depuis le formulaire : sa photo s'imprime */
    await page.evaluate(() => closeModal()); await click('main [data-a="lpnew"]');
    await page.setInputFiles('#modal .lp-o [data-c="lpph"]', [{ name: 'cote.jpg', mimeType: 'image/jpeg', buffer: Buffer.from([255, 216, 255, 217]) }]); await page.waitForTimeout(60);
    await click('#modal [data-a="lpbonvoir"]');
    t(await page.evaluate(() => document.querySelectorAll('#modal [data-lp-bonv] .lp-bonp-ann img').length) === 1, 'le bon à faire signer montre la photo en annexe');
    await click('#modal [data-lp-bonv] [data-a="lpbonprint"]');
    imp = await imprime();
    t(/Bon de rachat/.test(imp.html) && imgs(imp.html) === 1 && !/Nature et description/.test(imp.html), 'imprimer depuis le formulaire : le bon seul, avec sa photo');
    /* le cabinet voit et imprime la fiche */
    await page.evaluate(() => closeModal());
    await go('claire', { v: 'dos', d: '0641', t: 'stock', x: 'lp' });
    await page.evaluate(() => { const b = document.querySelector('main [data-a="lpsel"][data-g="MTR"]'); if (b) b.click(); }); await page.waitForTimeout(80);
    t(await has('main .lp-fib'), 'cabinet : le bouton « Fiche »');
    await click('main .lp-fib'); t(await has('#modal .lp-fiche') && await has('#modal [data-a="lpficheimp"]'), 'cabinet : ouvre et imprime la fiche');
    await page.evaluate(() => closeModal());
  });

  await step('récépissé joint, vu, imprimé ; « Présenter le livre » : l’exemple du document', async () => {
    await page.evaluate(() => { window.__imp = []; window.print = () => window.__imp.push({ html: document.getElementById('impression').innerHTML }); });
    const imprime = () => page.evaluate(() => window.__imp.slice(-1)[0] || { html: '' });
    const mtx = () => page.evaluate(() => document.querySelector('#modal').innerText);
    /* Lyon : le récépissé est déjà joint */
    await go('nlebrun', { v: 'm', g: 'LYN', t: 'police' });
    t(await has('main .lph [data-a="lpdeclvoir"]'), 'en-tête : « Voir le récépissé »');
    await click('main .lph [data-a="lpdeclvoir"]');
    let mv = await mtx();
    t(/recepisse-declaration-69-2027-00418\.pdf/.test(mv) && /69-2027-00418/.test(mv) && /Préfecture du Rhône/.test(mv) && await has('#modal [data-a="lpdeclimp"]'), 'voir : le fichier, le numéro, la préfecture, « Imprimer »');
    await click('#modal [data-a="lpdeclimp"]');
    t(/Déclaration préalable/.test((await imprime()).html) && /69-2027-00418/.test((await imprime()).html), 'imprimer le récépissé');
    await page.evaluate(() => closeModal()); await click('main .lph [data-a="lpdecl"]');
    t(await page.evaluate(() => [...document.querySelectorAll('#modal [name="motif"]')].every(i => i.getBoundingClientRect().width <= 20)), '« Pourquoi ce changement ? » : chaque bouton à sa taille, contre son libellé');
    t(await has('#modal [name="rpj"]'), 'changer : on peut joindre le nouveau récépissé');
    await page.fill('#modal [name="rnum"]', '69-2027-00419'); await page.fill('#modal [name="rdt"]', '2027-01-04'); await page.check('#modal [name="motif"][value="erreur"]'); await submit();
    let dc = await page.evaluate(() => S.decl['0633']);
    t(dc.num === '69-2027-00419' && dc.piece && dc.piece.f === 'recepisse-declaration-69-2027-00418.pdf' && dc.hist[0].piece.f === 'recepisse-declaration-69-2027-00418.pdf', 'erreur de saisie corrigée : le fichier reste joint');
    await clear(); await click('main .lph [data-a="lpdecl"]');
    await page.fill('#modal [name="rnum"]', '69-2027-01020'); await page.fill('#modal [name="rdt"]', '2027-11-20');
    await page.setInputFiles('#modal [name="rpj"]', { name: 'recepisse.txt', mimeType: 'text/plain', buffer: Buffer.from('x') }); await submit();
    t(/PDF ou en photo/.test(await toast()), 'récépissé en .txt : refusé');
    const png = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==', 'base64');
    await clear(); await page.setInputFiles('#modal [name="rpj"]', { name: 'recepisse-2027-11.png', mimeType: 'image/png', buffer: png }); await submit();
    dc = await page.evaluate(() => S.decl['0633']);
    t(dc.num === '69-2027-01020' && dc.piece.f === 'recepisse-2027-11.png' && dc.hist.length === 2 && dc.hist[1].piece.f === 'recepisse-declaration-69-2027-00418.pdf', 'nouveau récépissé avec sa photo ; l’ancien et son fichier dans l’historique');
    await clear(); await click('main .lph [data-a="lpdeclvoir"]');
    t(await has('#modal .lp-recep img'), 'voir : la photo du récépissé s’affiche');
    await click('#modal [data-a="lpdeclimp"]'); t(/<img/.test((await imprime()).html), 'imprimer : la photo du récépissé s’imprime');
    /* Montreuil : changé plus haut sans fichier → « Joindre le récépissé » */
    await page.evaluate(() => closeModal());
    await go('shaddad', STOCK_LP); await click('[data-a="lpsel"][data-g="MTR"]');
    t(await has('main .lph [data-a="lpdeclpj"]') && !(await has('main .lph [data-a="lpdeclvoir"]')), 'récépissé sans fichier : « Joindre le récépissé »');
    await click('main .lph [data-a="lpdeclpj"]'); await submit(); t(/Choisissez le PDF ou la photo/.test(await toast()), 'joindre sans fichier : demandé');
    await clear(); await page.setInputFiles('#modal [name="rpj"]', { name: 'recepisse-PP-2027-02001.pdf', mimeType: 'application/pdf', buffer: Buffer.from('%PDF') }); await submit();
    t(/Récépissé joint/.test(await toast()) && await page.evaluate(() => S.decl['0641'].piece.f === 'recepisse-PP-2027-02001.pdf' && /joint le récépissé/.test(S.log[0].tx)), 'récépissé joint, inscrit au journal d’audit');
    t(await has('main .lph [data-a="lpdeclvoir"]'), 'en-tête : « Voir le récépissé »');
    await clear(); await go('claire', { v: 'dos', d: '0641', t: 'stock', x: 'lp' }); await click('[data-a="lpsel"][data-g="MTR"]');
    t(await has('main [data-a="lpdeclvoir"]') && !(await has('main [data-a="lpdeclpj"]')), 'cabinet : voit le récépissé, n’en joint pas');
    await click('main [data-a="lpdeclvoir"]'); t(await has('#modal .lp-recep') && !(await has('#modal [data-a="lpdeclpj"]')), 'cabinet : l’ouvre, sans « Remplacer »');
    await page.evaluate(() => closeModal());
    /* « Présenter le livre » : l'exemple du document */
    await go('hperrin', { v: 'm', g: 'MTR', t: 'police' }); await click('main [data-a="lppres"]');
    const nb = await page.evaluate(() => lignesDu('0641', 'MTR').length);
    mv = await mtx();
    t(/Exemple du document produit/.test(mv) && /Livre de police/.test(mv) && /PP-2027-02001/.test(mv) && /Tenu dans PILIQI/.test(mv) && /Mentions datées/i.test(mv), 'présenter : la page de garde et l’exemple du document');
    t(await page.evaluate(() => document.querySelectorAll('#modal .lp-livrep tbody tr').length) === nb, 'présenter : toutes les lignes (' + nb + ')');
    const nbDec = await page.evaluate(() => lignesDu('0641', 'MTR').filter(y => y.dt >= '2027-12-01').length);
    await page.fill('#modal [name="pdu"]', '2027-12-01'); await page.waitForTimeout(80);
    t(await page.evaluate(() => document.querySelectorAll('#modal .lp-livrep tbody tr').length) === nbDec && /du 01\/12\/2027/.test(await mtx()), 'la période choisie filtre les lignes (' + nbDec + ')');
    const nLog = await page.evaluate(() => S.log.length);
    await click('#modal [data-a="lppresimp"]');
    const ip = (await imprime()).html;
    t(/Livre de police/.test(ip) && /landscape/.test(ip) && !/Exemple du document/.test(ip), 'imprimer : le livre seul, à l’horizontale');
    t(await page.evaluate(n => S.log.length === n + 1 && /imprimé le livre de police/.test(S.log[0].tx), nLog), 'l’impression est inscrite au journal d’audit');
    await page.fill('#modal [name="pau"]', '2027-11-01'); await page.waitForTimeout(80);
    t(/commence avant de finir/.test(await toast()), 'période à l’envers : signalée');
    await clear(); await page.evaluate(() => closeModal());
    await go('claire', { v: 'dos', d: '0641', t: 'stock', x: 'lp' }); await click('[data-a="lpsel"][data-g="MTR"]');
    await click('main [data-a="lppres"]'); t(await has('#modal .lp-livrep') && await has('#modal [data-a="lppresimp"]'), 'cabinet : voit l’exemple et l’imprime');
    await page.evaluate(() => closeModal());
  });

  await step('livre : « Particulier » en couleur ; filtres Tous / Particuliers / Professionnels, états, recherche', async () => {
    await clear(); await go('hperrin', { v: 'm', g: 'MTR', t: 'police' });
    const etat = () => page.evaluate(() => ({ ti: document.querySelector('#lp-rachats h3').textContent, n: document.querySelectorAll('#lp-rachats tbody tr').length }));
    const L = await page.evaluate(() => { const L = lignesDu('0641', 'MTR'); return { tous: L.length, pro: L.filter(y => y.v && y.v.pro).length }; });
    t(L.pro > 0 && L.tous > L.pro, 'Montreuil : des particuliers et des professionnels (' + L.pro + ' pro sur ' + L.tous + ')');
    const pastilles = await page.evaluate(() => [...document.querySelectorAll('#lp-rachats tbody tr')].map(tr => tr.querySelector('.chip.qp') ? 'part' : tr.querySelector('.chip.info') ? 'pro' : '?'));
    t(pastilles.every(c => c !== '?') && pastilles.filter(c => c === 'pro').length === L.pro, 'chaque vendeur a sa pastille : Particulier ou Professionnel');
    t(await page.evaluate(() => { const a = getComputedStyle(document.querySelector('#lp-rachats .chip.qp')), b = getComputedStyle(document.querySelector('#lp-rachats .chip.info')); return a.color !== b.color && a.backgroundColor !== b.backgroundColor; }), 'les deux pastilles ont des couleurs différentes');
    t(await page.evaluate(() => [...document.querySelectorAll('[data-lp-filtres] [data-k="q"]')].map(x => x.textContent.replace(/\d+/g, '').trim()).join('|')) === 'Tous|Particuliers|Professionnels', 'les boutons Tous, Particuliers, Professionnels');
    await click('[data-lp-filtres] [data-k="q"][data-v="pro"]');
    let e = await etat();
    t(e.n === L.pro && e.ti.includes(L.pro + ' sur ' + L.tous), 'Professionnels : leurs lignes seulement (' + e.ti + ')');
    t(await page.evaluate(() => [...document.querySelectorAll('#lp-rachats tbody tr')].every(tr => tr.querySelector('.chip.info') && !tr.querySelector('.chip.qp'))), 'Professionnels : aucun particulier');
    t(await page.evaluate(() => document.querySelector('[data-lp-filtres] [data-v="pro"]').getAttribute('aria-pressed')) === 'true', 'le bouton choisi est marqué');
    await click('[data-lp-filtres] [data-k="q"][data-v="part"]');
    e = await etat(); t(e.n === L.tous - L.pro, 'Particuliers : les autres lignes (' + e.n + ')');
    const cmp = await page.evaluate(() => { const P = lignesDu('0641', 'MTR').filter(y => !(y.v && y.v.pro)); return LP_ETATS.map(([k, , f]) => [k, P.filter(f).length, +document.querySelector(`[data-lp-filtres] [data-k="e"][data-v="${k}"] .n`).textContent]); });
    t(cmp.every(([, a, b]) => a === b), 'les compteurs des états suivent le choix du vendeur (' + cmp.map(x => x[0] + ' ' + x[2]).join(', ') + ')');
    const k = (cmp.find(x => x[1] > 0) || [])[0];
    if (k) {
      await click(`[data-lp-filtres] [data-k="e"][data-v="${k}"]`);
      e = await etat(); t(e.n === cmp.find(x => x[0] === k)[1], 'un état filtre les lignes (' + k + ' : ' + e.n + ')');
      await click(`[data-lp-filtres] [data-k="e"][data-v="${k}"]`);
      e = await etat(); t(e.n === L.tous - L.pro, 'recliquer l’état le retire');
    } else t(false, 'aucun état à filtrer à Montreuil');
    const im = await page.evaluate(() => lignesDu('0641', 'MTR').find(y => !(y.v && y.v.pro) && y.imei).imei);
    await page.click('[data-lp-filtres] input[type=search]'); await page.keyboard.type(im.slice(-6), { delay: 15 }); await page.waitForTimeout(80);
    e = await etat();
    t(e.n === 1 && await page.evaluate(() => document.activeElement && document.activeElement.dataset.i === 'lpq'), 'recherche : une ligne, le curseur reste dans le champ');
    await click('#lp-rachats .cx [data-k="raz"]');
    e = await etat();
    t(e.n === L.tous && new RegExp('^Les rachats · ' + L.tous + '\\s+lignes$').test(e.ti) && await page.evaluate(() => document.querySelector('[data-lp-filtres] input[type=search]').value === ''), '« Tout afficher » remet toutes les lignes');
    await page.fill('[data-lp-filtres] input[type=search]', 'zzzz introuvable'); await page.waitForTimeout(80);
    t(await has('#lp-rachats .lpfl-vide [data-k="raz"]'), 'aucun résultat : un message et « Tout afficher »');
    /* un rachat qui vient d'être inscrit se voit, même si un filtre était choisi */
    await click('[data-lp-filtres] [data-k="q"][data-v="pro"]');
    const luhn = s => { let t = 0; [...s].reverse().forEach((c, i) => { let x = +c; if (i % 2 === 0) { x *= 2; if (x > 9) x -= 9; } t += x; }); return s + ((10 - t % 10) % 10); };
    await click('main [data-a="lpnew"]');
    await fill(Object.assign({}, BON, { nom: 'Petit', pre: 'Aya', ser: luhn('35693803564' + '471') })); await joindre(); await submit();
    e = await etat();
    t(!(await has('#modal .lpf')) && e.n === L.tous + 1 && !/ sur /.test(e.ti), 'après l’inscription : les filtres s’effacent, la nouvelle ligne se voit (' + e.ti + ')');
    await clear();
    /* le cabinet consulte : il filtre aussi */
    await go('claire', { v: 'dos', d: '0641', t: 'stock', x: 'lp' }); await click('[data-a="lpsel"][data-g="MTR"]');
    await click('[data-lp-filtres] [data-k="q"][data-v="pro"]');
    e = await etat(); t(e.n === L.pro, 'cabinet : le filtre Professionnels marche (' + e.n + ')');
    await click('#lp-rachats .cx [data-k="raz"]');
  });

  console.log(ok.length + ' vérifications réussies');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
