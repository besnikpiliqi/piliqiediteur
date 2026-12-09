// Gestes du panneau d'un établissement, cliqués comme une personne : caisse, devis, facture, avoir, paiement, caisses, clôture, achats, équipe, réglages.
const { chromium } = require('playwright');
const path = require('node:path');
const fs = require('node:fs');
(async () => {
  const [file, sortie] = process.argv.slice(2);
  /* Sans dossier de sortie donné, les captures vont dans maquette/out, jamais dans un dossier « undefined ». */
  const outdir = sortie || path.join(__dirname, '..', 'out');
  fs.mkdirSync(outdir, { recursive: true });
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 }, acceptDownloads: true });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(400);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; S.tourOpen = false; closeModal(); document.querySelectorAll('.toast').forEach(t => t.remove()); render(); }, [per, r]);
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await page.waitForTimeout(120); };
  const submit = () => click('#modal button[type=submit]');
  const toast = () => page.evaluate(() => [...document.querySelectorAll('.toast')].map(t => t.innerText.replace(/\s+/g, ' ')).pop() || '');
  const change = (sel, v) => page.evaluate(([sel, v]) => { const el = document.querySelector(sel); if (!el) throw new Error('absent : ' + sel); el.value = v; el.dispatchEvent(new Event('change', { bubbles: true })); }, [sel, v]);
  const M = (d, g) => page.evaluate(([d, g]) => { const M = etabData(d, g); return { docs: M.docs.length, pays: M.pays.length, avoirs: M.avoirs.length, devis: M.devis.map(x => x.st), achats: M.achats.map(x => x.st), stock: Object.fromEntries(M.produits.map(p => [p.id, p.stock])), clot: M.clotJour, ferm: (M.ferm || []).length }; }, [d, g]);
  const expect = (cond, msg) => { if (cond) ok.push(msg); else errs.push('ÉCHEC : ' + msg); };
  const step = async (nom, fn) => { try { await fn(); } catch (e) { errs.push(nom + ' : ' + e.message); } };
  const R = (t, o = {}) => Object.assign({ v: 'm', g: 'MTR', t }, o);

  await step('caisse vente', async () => {
    await go('hperrin', R('caisse'));
    const avant = await M('0641', 'MTR');
    const pid = await page.evaluate(() => etabData('0641', 'MTR').produits.find(p => p.stock >= 3).id);
    const btns = await page.evaluate(() => [...document.querySelectorAll('main .pv-acts .fi-btn')].map(b => b.textContent.trim()).join('|'));
    expect(btns === 'Ajouter un produit|Ajouter un service', 'caisse : les deux boutons « Ajouter un produit » et « Ajouter un service » (' + btns + ')');
    expect(!(await page.$('main [data-a="caab"]')), 'caisse : pas d’« Abandonner la vente » sans ligne');
    await click('main [data-a="pvprod"]');
    expect(await page.evaluate(() => !!document.querySelector('#modal aside#pv-choisis') && /Votre sélection/.test(document.querySelector('#pv-choisis').innerText)), 'caisse : la fenêtre « Ajouter des produits » a « Votre sélection »');
    await click(`#modal tr[data-a="pvpadd"][data-id="${pid}"]`); await click(`#modal tr[data-a="pvpadd"][data-id="${pid}"]`);
    await click(`#pv-choisis [data-a="pvpn"][data-id="${pid}"][data-n="1"]`);
    expect(await page.evaluate(() => document.querySelector('#pv-choisis input[data-c="pvpq"]').value) === '3', 'caisse : 3 dans la sélection après deux clics et un +');
    await click('#modal [data-a="pvpok"]');
    const q = await page.evaluate(() => panier(etabData('0641', 'MTR')).L[0].q); expect(q === 3, 'caisse : une ligne de quantité 3');
    expect(await page.evaluate(() => document.querySelectorAll('main .pv-item').length === 1 && !!document.querySelector('main [data-a="caab"]')), 'caisse : la ligne au Repeater, « Abandonner la vente » apparaît');
    await click('[data-a="caenc"]');
    const t = await toast(); expect(/Vente encaissée : TK-MTR-2027-/.test(t), 'caisse : ' + t);
    const apres = await M('0641', 'MTR');
    expect(apres.docs === avant.docs + 1 && apres.pays === avant.pays + 1, 'caisse : un ticket et un paiement de plus');
    expect(apres.stock[pid] === avant.stock[pid] - 3, 'caisse : stock baissé de 3');
    const der = await page.evaluate(() => document.querySelector('main').innerText.includes('Dernière vente enregistrée')); expect(der, 'caisse : « Dernière vente enregistrée »');
  });
  await step('caisse espèces + monnaie', async () => {
    await go('hperrin', R('caisse'));
    const pid = await page.evaluate(() => etabData('0641', 'MTR').produits.find(p => p.stock >= 2 && p.pu < 5000).id);
    const ref = await page.evaluate(id => etabData('0641', 'MTR').produits.find(p => p.id === id).ref, pid);
    await page.fill('main input[data-scan="caisse"]', ref); await page.press('main input[data-scan="caisse"]', 'Enter'); await page.waitForTimeout(150);
    expect(await page.evaluate(id => panier(etabData('0641', 'MTR')).L.some(l => l.k === id && l.q === 1), pid), 'caisse : la douchette ajoute le produit');
    await change('[data-c="capm"][data-j="0"]', 'especes'); await change('[data-c="capv"][data-j="0"]', '100');
    const mon = await page.evaluate(() => document.querySelector('main').innerText.match(/Monnaie à rendre : ([^\n]+)/)); expect(!!mon, 'caisse : monnaie à rendre affichée ' + (mon && mon[1]));
    await click('[data-a="caenc"]'); const t = await toast(); expect(/Vente encaissée/.test(t) && /Monnaie à rendre/.test(t), 'caisse espèces : ' + t);
  });
  await step('caisse sans stock', async () => {
    await go('hperrin', R('caisse'));
    const pid = await page.evaluate(() => { const p = etabData('0641', 'MTR').produits[0]; p.stock = 0; return p.id; });
    await click('main [data-a="pvprod"]'); await click(`#modal tr[data-a="pvpadd"][data-id="${pid}"]`); await click('#modal [data-a="pvpok"]'); await click('[data-a="caenc"]');
    const h = await page.evaluate(() => (document.querySelector('#modal h2') || {}).textContent); expect(h === 'Vendre sans stock ?', 'caisse : fenêtre « Vendre sans stock ? »');
    await submit(); expect(/Vente encaissée/.test(await toast()), 'caisse : vente sans stock confirmée');
  });
  await step('caisse abandon', async () => {
    await go('hperrin', R('caisse'));
    const pid = await page.evaluate(() => etabData('0641', 'MTR').produits[3].id);
    await click('main [data-a="pvprod"]'); await click(`#modal tr[data-a="pvpadd"][data-id="${pid}"]`); await click('#modal [data-a="pvpok"]'); await click('[data-a="caab"]');
    expect((await page.evaluate(() => document.querySelector('#modal h2').textContent)) === 'Abandonner la vente ?', 'abandon : fenêtre');
    await submit(); expect((await toast()) === 'Vente abandonnée', 'abandon : notification');
    const j = await page.evaluate(() => etabData('0641', 'MTR').journal.some(x => x.type === 'Abandon de vente')); expect(j, 'abandon : inscrit au journal des événements');
  });
  await step('caisse service', async () => {
    await go('hperrin', R('caisse'));
    const sid = await page.evaluate(() => etabData('0641', 'MTR').services.find(s => s.actif && s.pu != null).id);
    await click('main [data-a="pvserv"]');
    await page.check(`#modal input[name="services"][value="${sid}"]`); await submit();
    const L = await page.evaluate(() => panier(etabData('0641', 'MTR')).L.map(l => l.kind + ':' + l.ref));
    expect(L.join() === 's:Service', 'caisse : « Ajouter un service » ajoute une ligne Service (' + L + ')');
    await click('[data-a="caenc"]'); expect(/Vente encaissée/.test(await toast()), 'caisse : un service encaissé');
  });
  await step('vendeur', async () => {
    await go('tgirard', { v: 'm', g: 'VIN', t: 'factures' });
    const autres = await page.evaluate(() => { const { M } = ctxEtab(); return [...document.querySelectorAll('#liste-factures tbody tr')].filter(tr => (M.docs.find(x => x.id === tr.dataset.id) || {}).par !== 'T. Girard').length; }); expect(autres === 0, 'vendeur : ne voit que ses factures');
    const side = await page.evaluate(() => document.querySelector('aside, nav').innerText); expect(side.includes('Ma caisse') && !side.includes('Fournisseurs'), 'vendeur : « Ma caisse », pas d’achats');
    await go('tgirard', { v: 'm', g: 'VIN', t: 'dash' }); const tx = await page.evaluate(() => document.querySelector('main').innerText); expect(tx.includes('Mes ventes') && tx.includes('Vendeur de l’établissement'), 'vendeur : tableau de bord « Mes ventes »');
  });
  await step('client + devis → facture', async () => {
    await go('hperrin', R('clients')); await click('main [data-a="clnew"]');
    await page.fill('#cx-nom', 'Atelier Test'); await page.check('main input[name=type][value=pro]'); await page.fill('#cx-siren', '123');
    await click('main form[data-f="clsave"] button[type=submit]'); expect(/SIREN/.test(await page.textContent('[data-er="siren"]')), 'client pro : SIREN refusé s’il est faux');
    await page.fill('#cx-siren', '552100554'); await click('main form[data-f="clsave"] button[type=submit]'); expect((await toast()) === 'Créé', 'client créé');
    await go('hperrin', R('devis', { x: 'new' }));
    const cl = await page.evaluate(() => etabData('0641', 'MTR').clients.find(c => c.nom === 'Atelier Test').id);
    await click('main [data-a="pvclpick"]'); await click(`#pop [data-a="pvclset"][data-id="${cl}"]`);
    const pid = await page.evaluate(() => etabData('0641', 'MTR').produits[5].id);
    await click('main [data-a="pvprod"]'); await click(`#modal tr[data-a="pvpadd"][data-id="${pid}"]`); await click('#modal [data-a="pvpok"]');
    await change('main input[data-c="pvrem"][name="rem0"]', '10');
    const nDv = await page.evaluate(() => etabData('0641', 'MTR').devis.length);
    await click('main form[data-f="pvcree"] button[type=submit]'); expect((await toast()) === 'Créé', 'devis créé (notification « Créé »)');
    const dv = await page.evaluate(() => { const L = etabData('0641', 'MTR').devis; return [L.length, L[L.length - 1].id, L[L.length - 1].L[0].rem, S.route.hperrin.x || '']; });
    expect(dv[0] === nDv + 1 && dv[2] === 10 && !dv[3], 'devis : un brouillon de plus, remise 10 %, retour à la liste');
    await go('hperrin', R('devis', { x: dv[1] }));
    await click('[data-a="dvenv"]'); await submit(); expect(/adresse e-mail valide/.test(await toast()), 'devis : adresse e-mail exigée'); await page.fill('#modal [name=email]', 'atelier@test.example'); await submit(); expect(/Le devis DEV-MTR-2027-\d+ est envoyé/.test(await toast()), 'devis envoyé');
    await click('[data-a="dvacc"]'); await submit(); expect(/est accepté/.test(await toast()), 'devis accepté');
    await click('[data-a="dvconv"]'); await submit(); expect(/transformé en facture brouillon/.test(await toast()), 'devis transformé en facture');
    const h1 = await page.evaluate(() => document.querySelector('main h1').textContent); expect(h1 === 'Facture (brouillon)', 'fiche de la facture brouillon');
    await click('[data-a="femet"][data-enc="1"]'); await page.fill('#modal [name=m]', '20'); await submit();
    expect(/La facture FAC-MTR-2027-\d+ est émise/.test(await toast()), 'facture émise et encaissée en partie');
    const st = await page.evaluate(() => document.querySelector('main').innerText.includes('Partiellement payée')); expect(st, 'statut « Partiellement payée »');
    await click('[data-a="fenc"]'); await page.fill('#modal [name=m]', '99999'); await submit(); expect(/ne dépasse jamais le restant dû/.test(await toast()), 'encaisser : refuse plus que le restant dû');
    await click('#modal [data-a="mclose"]');
    await click('[data-a="pacp"]'); await page.fill('#modal [name=motif]', 'Saisie en double'); await submit(); expect(/contre-passé/.test(await toast()), 'paiement contre-passé');
  });
  await step('avoir', async () => {
    await go('hperrin', R('avoirs', { x: 'new' }));
    const num = await page.evaluate(() => etabData('0641', 'MTR').docs.filter(x => x.ty === 'ticket' && x.L.some(l => l.ref !== 'Service')).pop().num);
    await page.fill('input[name=recherche]', num.toLowerCase().replace(/-0+(\d)/, '-$1')); await click('[data-a="avch"]');
    const n = await page.evaluate(() => document.querySelectorAll('[data-c="avq"]').length); expect(n > 0, 'avoir : lignes à créditer trouvées par le numéro abrégé');
    await page.fill('textarea[name=motif]', 'Retour client'); await click('form[data-f="avnew"] button[type=submit]');
    expect(/L’avoir AV-MTR-2027-\d+ est émis/.test(await toast()), 'avoir émis');
  });
  await step('paiement multi-factures', async () => {
    await go('hperrin', R('paiements', { x: 'new' }));
    const cl = await page.evaluate(() => { const M = etabData('0641', 'MTR'); const x = M.docs.find(d => d.ty === 'facture' && d.st === 'emise' && etatFact(M, d).reste > 0); return x.cl; });
    await change('[data-c="pcl"]', cl);
    const f = await page.evaluate(() => { const i = document.querySelector('[data-c="pal"]'); return { id: i.dataset.f }; });
    await change('[data-c="pm"]', '15'); await change(`[data-c="pal"][data-f="${f.id}"]`, '10');
    await click('form[data-f="pnew"] button[type=submit]'); expect(/doit égaler le total imputé/.test(await toast()), 'paiement : refuse un reste à imputer');
    await change(`[data-c="pal"][data-f="${f.id}"]`, '15'); await click('form[data-f="pnew"] button[type=submit]'); expect((await toast()) === 'Paiement enregistré', 'paiement enregistré');
  });
  await step('caisses et clôture', async () => {
    await go('hperrin', R('releves'));
    const ouv = await page.evaluate(() => caissesOuvertes('0641', 'MTR')); expect(ouv.includes('H. Perrin'), 'ma caisse est ouverte après mes ventes');
    await click('[data-a="relfermer"]'); await submit(); expect((await toast()) === 'Votre caisse est fermée.', 'fermer ma caisse');
    const reste = await page.evaluate(() => caissesOuvertes('0641', 'MTR'));
    if (reste.length) { await click('[data-a="relfermerv"]'); await submit(); expect(/Caisse de .* fermée/.test(await toast()), 'fermer la caisse d’un vendeur'); }
    await go('hperrin', R('clotures')); await click('[data-a="zclot"]');
    const txt = await page.evaluate(() => document.querySelector('#modal').innerText); expect(/03\/12\/2027 : \d+ ventes? au comptoir pour un total de/.test(txt), 'clôture : texte de confirmation');
    await submit(); expect(/est clôturée/.test(await toast()), 'journée clôturée');
    await go('hperrin', R('caisse')); const dis = await page.evaluate(() => document.querySelector('[data-a="caenc"]').disabled && document.querySelector('main').innerText.includes('est clôturée')); expect(dis, 'caisse fermée après la clôture');
    await go('hperrin', R('clotures')); const z = await page.evaluate(() => document.querySelector('#liste-clotures tbody tr').innerText); expect(z.includes('03/12/2027') && z.includes('H. Perrin'), 'clôture du jour en tête, à mon nom');
  });
  await step('caisse sécurisée', async () => {
    await go('hperrin', R('registre')); await click('[data-a="regverif"]'); await submit(); expect(/Intégrité vérifiée : aucune anomalie/.test(await toast()), 'intégrité vérifiée');
    await click('[data-a="regexp"]');
    await submit(); expect(/Journal exporté : \d+ lignes/.test(await toast()), 'journal exporté');
  });
  await step('achats', async () => {
    await go('hperrin', R('achats', { x: 'new' }));
    const fo = await page.evaluate(() => etabData('0641', 'MTR').fours[0].id), pid = await page.evaluate(() => etabData('0641', 'MTR').produits[2].id), st0 = (await M('0641', 'MTR')).stock[pid];
    await change('[data-c="achf"]', fo); await page.fill('input[name=numF]', 'F-TEST-1'); await change('[data-c="achadd"]', pid); await change('[data-c="achq"][data-j="0"]', '7');
    await click('form[data-f="achnew"] button[type=submit]'); expect(/Facture d’achat créée/.test(await toast()), 'facture d’achat créée');
    await click('[data-a="achval"]'); await submit(); expect(/est validée : le stock est à jour/.test(await toast()), 'réception validée');
    expect((await M('0641', 'MTR')).stock[pid] === st0 + 7, 'stock augmenté de 7');
    await click('[data-a="avfnew"]'); await page.fill('#modal [name=numF]', 'AV-1'); await page.fill('#modal [name=q0]', '2'); await page.fill('#modal [name=motif]', 'Abîmés'); await submit();
    expect(/Avoir fournisseur AVF-MTR-2027-\d+ émis/.test(await toast()), 'avoir fournisseur émis');
    expect((await M('0641', 'MTR')).stock[pid] === st0 + 5, 'stock baissé de 2 par l’avoir fournisseur');
  });
  await step('catalogue', async () => {
    await go('hperrin', R('produits', { x: 'new' }));
    await page.fill('input[name=nom]', 'Housse test'); await page.fill('input[name=pu]', '14,90'); await click('form[data-f="prsave"] button[type=submit]');
    expect((await toast()) === 'Produit créé', 'produit créé'); const h = await page.evaluate(() => document.querySelector('main h1').textContent); expect(h === 'Housse test', 'fiche du produit');
    await go('hperrin', R('services', { x: 'new' })); await page.fill('input[name=nom]', 'Nettoyage'); await click('form[data-f="svsave"] button[type=submit]'); expect((await toast()) === 'Service créé', 'service créé');
  });
  await step('équipe et postes', async () => {
    await go('hperrin', R('equipe')); await click('[data-a="m1comptenew"]'); await page.fill('#modal [name=nom]', 'Z. Test'); await submit();
    expect(/Vendeur Z\. Test créé\. Son identifiant est \d{8}/.test(await toast()), 'compte créé dans l’établissement');
    const nom = await page.evaluate(() => !!document.querySelector('[data-a="m1nommer"]')); expect(!nom, 'un responsable ne nomme pas de responsable');
    await go('hperrin', R('postes')); await click('[data-a="poret"]'); await submit(); expect((await toast()) === 'Le poste est retiré.', 'poste retiré');
    await click('[data-a="ponew"]'); await page.fill('#modal [name=nom]', 'Caisse 2'); await submit(); expect(/reconnu comme un poste/.test(await toast()), 'navigateur reconnu');
    await go('shaddad', { v: 'm', g: 'MTR', t: 'equipe' }); const ok2 = await page.evaluate(() => !!document.querySelector('[data-a="m1nommer"]')); expect(ok2, 'le propriétaire nomme un responsable');
  });
  await step('réglages', async () => {
    await go('hperrin', R('pfact')); await page.fill('input[name=delai]', '75'); await click('form[data-f="pfact"] button[type=submit]'); expect(/de 0 à 60 jours/.test(await toast()), 'délai plafonné à 60 jours');
    await page.fill('input[name=delai]', '45'); await click('form[data-f="pfact"] button[type=submit]'); expect((await toast()) === 'Enregistré', 'délai enregistré');
    await go('hperrin', R('pprix')); await change('[data-c="ppessai"][data-k="pa"]', '30'); const pv = await page.evaluate(() => document.querySelector('main').innerText.match(/(\d+,\d\d) € TTC/)); expect(pv && /,90$/.test(pv[1]), 'prix de vente proposé arrondi à ,90 : ' + (pv && pv[1]));
    await go('hperrin', R('prel')); await click('[data-a="pradd"]'); const n = await page.evaluate(() => document.querySelectorAll('input[name^=j]').length); expect(n === 4, 'palier de relance ajouté');
    await go('hperrin', R('coord')); await change('[data-c="crefadd"]', 'REF-42'); const tg = await page.evaluate(() => document.querySelector('.pg-tags').innerText.includes('REF-42')); expect(tg, 'référence fournisseur ajoutée');
  });
  await step('télécharger depuis l’établissement', async () => {
    await go('hperrin', R('dl'));
    const t = await page.evaluate(() => document.querySelector('main').innerText); expect(t.includes('Établissement : Montreuil') || /Etablissement : .*\(MTR\)/.test(t), 'un seul établissement, sans la liste des établissements');
    await click('[data-a="dltout"]'); await click('[data-a="dlgo"]'); expect(/se prépare/.test(await toast()), 'téléchargement lancé');
  });
  await step('persistance', async () => {
    const n = (await M('0641', 'MTR')).docs;
    await page.evaluate(() => localStorage.setItem(KEY, JSON.stringify(S)));
    await page.reload(); await page.waitForTimeout(400);
    const n2 = (await M('0641', 'MTR')).docs; expect(n2 === n, 'les ventes de l’établissement touché restent après un rechargement (' + n + ' / ' + n2 + ')');
    const untouched = await page.evaluate(() => !(S.md || {})['0702:FDF']); expect(untouched, 'un établissement non touché n’est pas gardé dans l’état');
  });
  await page.screenshot({ path: outdir + '/etab-flows-fin.png' });
  console.log(ok.length + ' vérifications réussies');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
