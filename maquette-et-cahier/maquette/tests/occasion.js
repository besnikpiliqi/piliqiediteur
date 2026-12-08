// Objets d'occasion : le livre de police fait naître ou référence la facture d'achat, chaque objet entre en stock une seule fois,
// se vend comme un produit (unique, prix à fixer), sort des produits une fois vendu ; le lot d'un professionnel s'inscrit en une ou plusieurs fois.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(), ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1440, height: 900 } }), page = await ctx.newPage();
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(300);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; S.tourOpen = false; closeModal(); document.querySelectorAll('.toast').forEach(t => t.remove()); render(); }, [per, r]);
  const t = (c, m) => (c ? ok : errs).push((c ? '' : 'ÉCHEC : ') + m);
  const has = sel => page.evaluate(s => !!document.querySelector(s), sel);
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await page.waitForTimeout(120); };
  const toast = () => page.evaluate(() => [...document.querySelectorAll('.toast')].map(x => x.innerText.replace(/\s+/g, ' ')).pop() || '');
  const clear = () => page.evaluate(() => document.querySelectorAll('.toast').forEach(x => x.remove()));
  const fill = async o => { for (const [k, v] of Object.entries(o)) { const el = await page.$(`#modal [name="${k}"]`); if (!el) throw new Error('champ absent : ' + k); const tag = await el.evaluate(e => e.tagName); if (tag === 'SELECT') await el.selectOption(v); else await el.fill(v); } };
  const submit = () => click('#modal button[type=submit]');
  const step = async (nom, fn) => { try { await fn(); } catch (e) { errs.push(nom + ' : ' + e.message); } };
  const scan = async code => { await page.fill('main input[data-scan="caisse"]', code); await page.press('main input[data-scan="caisse"]', 'Enter'); await page.waitForTimeout(150); };
  const lire = f => JSON.parse(require('child_process').execFileSync('python3', ['-I', path.join(__dirname, '..', 'zipchk', 'lire.py'), f], { encoding: 'utf-8', maxBuffer: 64 << 20 }));
  const FIC = { name: 'bon-rachat-signe.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('bon') };
  const R = (t, o = {}) => Object.assign({ v: 'm', g: 'MTR', t }, o);
  const stockTotal = () => page.evaluate(() => etabData('0641', 'MTR').produits.reduce((s, p) => s + Math.max(0, p.stock), 0));
  let n1 = '', pid = '';

  await step('particulier : l’inscription crée la facture d’achat et le produit', async () => {
    const s0 = await stockTotal(), a0 = await page.evaluate(() => etabData('0641', 'MTR').achats.length);
    await go('hperrin', R('police'));
    await click('main [data-a="lpnew"]');
    await fill({ nom: 'Roux', pre: 'Sacha', dom: '5 rue Kléber, 93100 Montreuil', num: 'RX55120', pdt: '2021-04-02', aut: 'Préfecture de la Seine-Saint-Denis', obj: 'Smartphone Apple iPhone 13 · 128 Go · bleu', ser: '356938035643809', prix: '210', pay: 'vir' });
    await page.setInputFiles('#modal [name="bon"]', FIC); await submit();
    const tx = await toast();
    t(/inscrit/.test(tx) && /en stock dans « Produits »/.test(tx) && /ACH-MTR-2027-/.test(tx), 'inscrit : l’objet entre en stock, la facture d’achat est créée (' + tx.slice(0, 160) + ')');
    const r = await page.evaluate(() => { const M = etabData('0641', 'MTR'), y = lignesDu('0641', 'MTR').slice(-1)[0], a = M.achats.find(x => x.id === y.ach), p = M.produits.find(x => x.occ && x.occ.lp === y.n), o = S.regx['0641'].find(x => x.lp === y.n); return { y: { n: y.n, ach: y.ach }, a, p, o }; });
    n1 = r.y.n; pid = r.p && r.p.id;
    t(r.a && r.a.src === 'livre' && r.a.st === 'validee' && r.a.numF === n1 && r.a.vend === 'Particulier · ROUX Sacha' && !r.a.four, 'facture d’achat : validée, n° de facture = n° de police (' + n1 + '), vendeur particulier, sans fiche fournisseur');
    t(r.a.L.length === 1 && r.a.L[0].ref === n1 && /iPhone 13/.test(r.a.L[0].nom) && r.a.L[0].t === 0 && r.a.ttc === 21000 && r.a.tva === 0 && r.a.piece === 'bon-rachat-signe.jpg', 'une ligne : réf. = n° de l’objet, l’objet, 210,00 € sans TVA ; le bon signé en pièce');
    t(r.p && r.p.ref === n1 && r.p.stock === 1 && r.p.pu == null && r.p.cmup === 21000 && r.p.occ.reg === 'marge' && r.p.cb === '356938035643809', 'le produit : réf. = n° de l’objet, stock 1, prix à fixer, coût 210,00 €, sur la marge');
    t(r.o.prod === pid && await page.evaluate(() => etabData('0641', 'MTR').achats.length) === a0 + 1, 'le registre des objets connaît son produit ; une seule facture d’achat de plus');
    t(await stockTotal() === s0 + 1, 'le stock monte de 1, une seule fois');
    await click(`main [data-a="lpfiche"][data-n="${n1}"]`);
    t(/Facture d’achat\s*ACH-MTR-2027-\d+\s*Créée par l’inscription/.test(await page.evaluate(() => document.querySelector('#modal').innerText)), 'la fiche du rachat cite la facture d’achat créée');
    await page.evaluate(() => closeModal());
  });

  await step('le produit : prix à fixer, puis à vendre', async () => {
    await go('hperrin', R('produits'));
    const row = await page.evaluate(n => { const tr = [...document.querySelectorAll('main tbody tr')].find(x => x.innerText.includes(n)); return tr ? tr.innerText : ''; }, n1);
    t(/Occasion · livre de police/.test(row) && /Prix à fixer/.test(row) && /Marge/.test(row), 'Produits : l’objet, « Occasion », « Prix à fixer », TVA « Marge »');
    t(/Prix à fixer/.test(await page.evaluate(() => document.querySelector('main').innerText)), 'une tuile « Prix à fixer »');
    await go('hperrin', R('caisse'));
    await scan(n1);
    t(/Fixez d’abord le prix de vente/.test(await page.evaluate(() => document.body.innerText)) && await page.evaluate(id => !panier(etabData('0641', 'MTR')).L.some(l => l.k === id), pid), 'la douchette refuse un objet sans prix');
    await go('hperrin', R('produits', { x: pid }));
    const fiche = await page.evaluate(() => document.querySelector('main').innerText);
    t(/Objet d’occasion/.test(fiche) && fiche.includes(n1) && /TVA sur la marge/.test(fiche) && /créée par l’inscription au livre/.test(fiche) && !(await has('main [data-a="go"][data-r*="\\"e\\":1"]')), 'la fiche : l’objet, sa facture d’achat ; pas de « Modifier » (la ligne du livre ne change pas)');
    await click('main [data-a="occprix"]'); await fill({ pu: '329' }); await submit();
    t(await page.evaluate(id => etabData('0641', 'MTR').produits.find(p => p.id === id).pu === 32900, pid), 'prix de vente fixé : 329,00 €');
  });

  await step('vendu une fois, puis il sort des produits à vendre', async () => {
    await go('hperrin', R('caisse'));
    await page.evaluate(() => { const M = etabData('0641', 'MTR'); M.pan[S.per] = null; render(); });
    await scan('356938035643809');
    t(await page.evaluate(id => panier(etabData('0641', 'MTR')).L.some(l => l.k === id && l.q === 1), pid), 'la douchette trouve l’objet par son IMEI');
    await scan(n1);
    t(/est unique/.test(await page.evaluate(() => document.body.innerText)) && await page.evaluate(id => panier(etabData('0641', 'MTR')).L.find(l => l.k === id).q === 1, pid), 'scanné deux fois : refusé, quantité 1');
    await click('[data-a="caenc"]');
    const tx = await toast();
    t(/Vente encaissée/.test(tx), 'vente encaissée (' + tx.slice(0, 80) + ')');
    const r = await page.evaluate(id => { const M = etabData('0641', 'MTR'), p = M.produits.find(x => x.id === id), o = S.regx['0641'].find(x => x.id === p.occ.o), doc = M.docs.slice(-1)[0]; return { stock: p.stock, o, doc: { id: doc.id, num: doc.num, L: doc.L, tva: doc.tva } }; }, pid);
    t(r.stock === 0 && r.o.st === 'vendu' && r.o.pv === 32900 && r.o.doc === r.doc.num, 'stock 0 ; registre : vendu, au ticket ' + r.doc.num);
    t(r.o.tva === Math.round((32900 - 21000) * 20 / 120) && r.doc.tva === 0, 'TVA sur la marge : (329 − 210) × 20/120 = ' + (r.o.tva / 100).toFixed(2) + ' € ; le ticket n’affiche pas de TVA');
    await go('hperrin', R('produits'));
    t(!(await page.evaluate(n => document.querySelector('main').innerText.includes(n), n1)), 'vendu : il sort de « Produits »');
    await go('hperrin', R('caisse'));
    await scan(n1);
    t(/déjà vendu/.test(await page.evaluate(() => document.body.innerText)), 'la douchette : « déjà vendu »');
    await go('hperrin', R('factures', { x: r.doc.id }));
    const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 5000 }), page.click('main button[data-a="pdf"]')]);
    const p = await dl.path(), txt = require('child_process').execFileSync('pdftotext', ['-layout', p, '-'], { encoding: 'utf-8' });
    t(/Marge/.test(txt) && /Régime particulier – Biens d’occasion/.test(txt), 'le ticket PDF : TVA « Marge » et la mention « Régime particulier – Biens d’occasion »');
  });

  await step('professionnel : la facture d’achat du lot d’abord, sans stock', async () => {
    await go('hperrin', R('achats', { x: 'new' }));
    const four = await page.evaluate(() => etabData('0641', 'MTR').fours.find(f => !f.arch).id);
    await page.selectOption('main [name="four"]', four);
    await page.fill('main [name="numF"]', 'LOT-2027-55');
    await page.fill('main [name="lotnom"]', 'Lot de téléphones');
    await page.fill('main [name="lottot"]', '300');
    await click('main [data-a="achlot"]');
    t(await has('main tr[data-lot]') && /Lot d’occasion · Lot de téléphones/.test(await page.evaluate(() => document.querySelector('main tr[data-lot]').innerText)), 'la ligne de lot : sa description et son total, sans nombre d’objets');
    await click('main button[type=submit]');
    const a = await page.evaluate(() => etabData('0641', 'MTR').achats.slice(-1)[0]);
    t(a.numF === 'LOT-2027-55' && a.L.length === 1 && a.L[0].lot && a.L[0].puHt === 30000 && a.L[0].t === 0 && a.ttc === 30000, 'facture d’achat créée : un lot de 300,00 €, sans TVA');
    const s0 = await stockTotal(), np0 = await page.evaluate(() => etabData('0641', 'MTR').produits.length);
    await click('main [data-a="achval"]');
    t(/Le lot d’occasion n’entre pas en stock ici/.test(await page.evaluate(() => document.querySelector('#modal').innerText)), 'la validation le dit : le lot n’entre pas en stock ici');
    await submit();
    t(await stockTotal() === s0 && await page.evaluate(() => etabData('0641', 'MTR').produits.length) === np0, 'validée : ni produit ni stock de plus');
    t(/Reste à inscrire au livre de police : 300,00 €/.test(await page.evaluate(() => document.querySelector('main').innerText)), 'la facture : « Reste à inscrire au livre de police : 300,00 € »');
  });

  await step('le livre référence la facture : chaque objet entre en stock, en une ou plusieurs fois', async () => {
    const s0 = await stockTotal();
    await go('hperrin', R('police'));
    await click('main [data-a="lpnew"]');
    await page.click('#modal .lp-segi:has(input[value="pro"])'); await page.waitForTimeout(80);
    const pre = await page.evaluate(() => ({ prix: document.querySelector('#modal [name="prix"]').value, info: document.querySelector('#modal [data-lp-lotinfo]').innerText, opts: [...document.querySelectorAll('#modal [name="fach"] option')].map(o => o.textContent) }));
    t(/^300,00/.test(pre.prix) && /Reste à inscrire sur ce lot : 300,00/.test(pre.info) && pre.opts.some(o => /LOT-2027-55/.test(o) && /Lot de téléphones/.test(o)), 'Professionnel : la facture du lot proposée, le prix rempli avec le reste (' + pre.prix + ')');
    t(!(await page.$('#modal [name="fmode"]')) && !(await page.$('#modal [name="pnom"]')), 'plus de « Joindre la facture » ni de professionnel créé ici : la facture vient d’abord');
    await click('#modal [data-a="lpobjadd"]');
    await page.fill('#modal [name="prix"]', '400');
    const objs = await page.$$('#modal .lp-o');
    await objs[0].$eval('[name="obj"]', (e, v) => { e.value = v; }, 'Smartphone Samsung Galaxy S20');
    await objs[0].$eval('[name="ser"]', (e, v) => { e.value = v; }, '356938035643825');
    await objs[0].$eval('[name="po"]', (e, v) => { e.value = v; }, '250');
    await objs[1].$eval('[name="obj"]', (e, v) => { e.value = v; }, 'Smartphone Xiaomi Redmi Note 11');
    await objs[1].$eval('[name="ser"]', (e, v) => { e.value = v; }, '356938035643957');
    await objs[1].$eval('[name="po"]', (e, v) => { e.value = v; }, '150');
    await submit();
    t(/Il reste 300,00 € à inscrire/.test(await toast()), 'un prix au-delà du reste du lot : refusé');
    await clear();
    await page.fill('#modal [name="prix"]', '200');
    await objs[0].$eval('[name="po"]', (e, v) => { e.value = v; }, '120');
    await objs[1].$eval('[name="po"]', (e, v) => { e.value = v; }, '80');
    await submit();
    const tx = await toast();
    t(/Lot de 2 objets inscrit/.test(tx) && /Les 2 objets entrent en stock/.test(tx), 'deux objets inscrits sur ce lot (' + tx.slice(0, 120) + ')');
    const r = await page.evaluate(() => { const M = etabData('0641', 'MTR'), a = M.achats.find(x => x.numF === 'LOT-2027-55'), l = a.L[0], P = M.produits.filter(p => p.occ && p.occ.ach === a.id); return { ins: l.ins, reste: resteDuLot(l), P: P.map(p => ({ ref: p.ref, stock: p.stock, cmup: p.cmup, lot: p.occ.lot })), achats: M.achats.filter(x => x.numF === 'LOT-2027-55').length }; });
    t(r.P.length === 2 && r.P.every(p => p.stock === 1 && p.lot) && r.P.reduce((s, p) => s + p.cmup, 0) === 20000, 'deux produits, stock 1 chacun, coûts 120 + 80 = la part inscrite');
    t(r.reste === 10000 && r.ins.length === 1 && r.achats === 1, 'la facture : reste 100,00 € à inscrire ; aucune autre facture créée');
    t(await stockTotal() === s0 + 2, 'le stock monte de 2 : les objets, pas la facture');
    await click('main [data-a="lpnew"]');
    await page.click('#modal .lp-segi:has(input[value="pro"])'); await page.waitForTimeout(80);
    t(/^100,00/.test(await page.evaluate(() => document.querySelector('#modal [name="prix"]').value)), 'la suite du lot : le prix rempli avec le reste, 100,00 €');
    await fill({ obj: 'Smartphone Oppo A57 · hors service', ser: '356938035644104' });
    await submit();
    const r2 = await page.evaluate(() => { const M = etabData('0641', 'MTR'), a = M.achats.find(x => x.numF === 'LOT-2027-55'), l = a.L[0]; return { reste: resteDuLot(l), n: M.produits.filter(p => p.occ && p.occ.ach === a.id).length, offert: lotsAInscrire(M).some(x => x.a.id === a.id) }; });
    t(r2.reste === 0 && r2.n === 3 && !r2.offert, 'le lot est entièrement inscrit : 3 objets, plus proposé au livre');
    t(await stockTotal() === s0 + 3, 'au total : +3 en stock pour une facture de lot, comptés une seule fois');
    await go('hperrin', R('achats', { x: await page.evaluate(() => etabData('0641', 'MTR').achats.find(x => x.numF === 'LOT-2027-55').id) }));
    const vue = await page.evaluate(() => document.querySelector('main tr[data-lot]').innerText);
    t((vue.match(/Inscrit au livre de police/g) || []).length === 2 && !/Reste à inscrire/.test(vue) && /3 objets/.test(vue), 'la facture : les deux inscriptions, 3 objets, plus rien à inscrire');
    t(!(await has('main [data-a="avfnew"][data-k^="lot:"]')), 'pas de « Retourner » sur une ligne de lot');
    const tab = await page.evaluate(() => [...document.querySelectorAll('main tr[data-objet-livre]')].map(tr => tr.innerText.replace(/\s+/g, ' ')));
    t(tab.length === 3 && tab.every(x => /^n° MTR-\d+/.test(x) && /MTR-\d+ En stock$/.test(x)) && /Galaxy S20 120,00 €/.test(tab.join('|')), 'la facture : un tableau, une ligne par objet (n° de police, objet, prix payé, produit en stock)');
    if (process.env.SHOT) {
      await page.setViewportSize({ width: 1280, height: 900 });
      await page.screenshot({ path: process.env.SHOT + '/occ-lot.png', fullPage: true });
      await go('hperrin', R('achats', { x: await page.evaluate(n => lignesDu('0641', 'MTR').find(y => y.n === n).ach, n1) }));
      await page.screenshot({ path: process.env.SHOT + '/occ-part.png', fullPage: true });
      await page.setViewportSize({ width: 1440, height: 900 });
    }
  });

  await step('cabinet : le rachat au particulier est une pièce du journal des achats, avec le bon signé', async () => {
    await go('claire', { v: 'dos', d: '0641', t: 'vach' });
    await page.evaluate(() => { const F = cptF('0641'); F.j = 'achats'; F.g = 'MTR'; F.ym = '2027-12'; render(); });
    const row = await page.evaluate(() => { const tr = [...document.querySelectorAll('.cpt-t tbody tr')].find(x => /Particulier · ROUX Sacha/.test(x.innerText)); return tr ? tr.innerText : ''; });
    t(/Particulier · ROUX Sacha/.test(row), 'journal des achats : « Particulier · ROUX Sacha », le nom écrit sur le bon');
    const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 5000 }), page.click('[data-a="cptzip"]')]);
    const z = lire(await dl.path()), bon = Object.keys(z.textes).find(f => /_bon-de-rachat\.pdf$/.test(f));
    t(!!bon && /BON DE RACHAT/.test(z.textes[bon].texte) && /ROUX Sacha/.test(z.textes[bon].texte) && !/RX55120/.test(z.textes[bon].texte), 'le ZIP des achats : le bon de rachat, sans le n° de la pièce d’identité');
    t(/bon de rachat signé joint/.test(z.sommaire), 'le sommaire : « bon de rachat signé joint »');
  });

  console.log(ok.length + ' vérifications réussies');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
