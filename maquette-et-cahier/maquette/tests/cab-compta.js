// Cabinet : « Ventes et achats » d'un client (trois modèles), sans visite des établissements ni « Voir comme le client » ;
// journaux, totaux, TVA par taux, pièce en lecture, export, ZIP des documents de la société, mois par mois, suivi des pièces, autorisations, redirection, téléphone
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(), ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1440, height: 900 } }), page = await ctx.newPage();
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  await page.goto('file://' + file); await page.waitForTimeout(300);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; closeModal(); document.querySelectorAll('.toast').forEach(t => t.remove()); render(); }, [per, r]);
  const t = (c, m) => (c ? ok : errs).push((c ? '' : 'ÉCHEC : ') + m);
  const has = sel => page.evaluate(s => !!document.querySelector(s), sel);
  const txt = () => page.evaluate(() => document.querySelector('main').innerText);
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await page.waitForTimeout(120); };
  const step = async (nom, fn) => { try { await fn(); } catch (e) { errs.push(nom + ' : ' + e.message); } };
  const VACH = { v: 'dos', d: '0641', t: 'vach' };

  await step('l’onglet, et plus de « Voir comme le client »', async () => {
    await go('claire', VACH);
    const tabs = await page.evaluate(() => [...document.querySelectorAll('.tabs .tab')].map(x => x.textContent.trim()));
    t(tabs.includes('Ventes et achats') && tabs.indexOf('Ventes et achats') === tabs.indexOf('Pièces') + 1, 'onglet « Ventes et achats » après « Pièces » (' + tabs.join(', ') + ')');
    t(await has('.cpt[data-modele="A"]'), 'modèle A par défaut');
    const comme = await page.evaluate(() => { const out = []; for (const d of liensOuverts()) for (const tb of dosTabs(d)) { S.route.claire = { v: 'dos', d, t: tb.k }; render(); if (/comme le client/i.test(document.querySelector('main').innerText) || document.querySelector('main [data-a="as"]')) out.push(d + '/' + tb.k); } return out; });
    t(!comme.length, 'aucun « Voir comme le client » dans les dossiers (' + comme.join(', ') + ')');
    await go('claire', { v: 'dos', d: '0427', t: 'syn' });
    t(!(await page.evaluate(() => [...document.querySelectorAll('.tabs .tab')].some(x => /Ventes et achats/.test(x.textContent)))), 'un client sans établissement : pas d’onglet');
  });

  await step('modèle A : le journal des ventes', async () => {
    await go('claire', VACH);
    const ref = await page.evaluate(() => {
      const ym = cptF('0641').ym; let ht = 0, n = 0;
      for (const [g] of etablissementsOuverts('0641')) { const M = etabData('0641', g); const L = M.docs.filter(x => x.st === 'emise' && x.at.slice(0, 7) === ym); ht += L.reduce((s, x) => s + x.ht, 0); n += L.filter(x => x.ty === 'facture').length + new Set(L.filter(x => x.ty === 'ticket').map(x => x.at)).size; }
      return { ym, ht: enEuros(ht), n };
    });
    t(ref.ym === '2027-11', 'mois par défaut : le dernier mois complet (' + ref.ym + ')');
    const lignes = await page.evaluate(() => document.querySelectorAll('.cpt-t tbody tr').length);
    t(lignes === ref.n, 'une ligne par facture, une par journée de tickets (' + lignes + ' / ' + ref.n + ')');
    const tot = await page.evaluate(() => [...document.querySelectorAll('.cpt-t tfoot td')].map(x => x.textContent.trim()));
    t(tot.includes(ref.ht), 'total HT = factures et tickets du mois (' + ref.ht + ')');
    const ordre = await page.evaluate(() => [...document.querySelectorAll('.cpt-t tbody tr')].map(tr => tr.dataset.piece));
    const dates = await page.evaluate(ids => { const P = piecesDuClient('0641'); return ids.map(id => P.find(p => p.id === id).date); }, ordre);
    t(dates.every((x, i) => !i || dates[i - 1] <= x), 'les établissements mêlés, dans l’ordre des dates');
    t(await has('.cpt-taux .cpt-tx'), 'TVA collectée par taux sous le journal');
    const tx = await txt();
    t(!/@|Tél|téléphone|SIREN du client/i.test(tx.split('Seulement les pièces')[1] || ''), 'aucune coordonnée de client dans le journal');
  });

  await step('modèle A : achats, avoirs, encaissements, clôtures', async () => {
    await click('.cpt-j [data-v="achats"]');
    const nAch = await page.evaluate(() => etablissementsOuverts('0641').reduce((s, [g]) => s + etabData('0641', g).achats.filter(a => a.st === 'validee' && a.date.slice(0, 7) === '2027-11').length, 0));
    t(await page.evaluate(() => document.querySelectorAll('.cpt-t[data-journal="achats"] tbody tr').length) === nAch, 'les factures d’achat validées seulement (' + nAch + '), pas les brouillons');
    t(await page.evaluate(() => [...document.querySelectorAll('.cpt-t th')].some(th => th.textContent === 'Nom sur la pièce')), 'le fournisseur : seulement le nom écrit sur la pièce');
    t(await page.evaluate(() => /Électronique/.test(document.querySelector('.cpt-t').innerText)), 'facture électronique : jamais « manquante »');
    await click('.cpt-j [data-v="avoirs"]');
    t(await page.evaluate(() => [...document.querySelectorAll('.cpt-t tbody td.r')].every(td => !/\d/.test(td.textContent) || /^-/.test(td.textContent.trim()))), 'avoirs en négatif');
    await click('.cpt-j [data-v="enc"]');
    t(await page.evaluate(() => [...document.querySelectorAll('.cpt-t th')].map(x => x.textContent).join('|')).then(h => /Mode de paiement/.test(h)), 'encaissements par mode');
    await click('.cpt-j [data-v="z"]');
    const nZ = await page.evaluate(() => etablissementsOuverts('0641').reduce((s, [g]) => s + cloturesDe('0641', g, etabData('0641', g)).filter(z => z.jour.slice(0, 7) === '2027-11').length, 0));
    t(await page.evaluate(() => document.querySelectorAll('.cpt-t[data-journal="z"] tbody tr').length) === nZ, 'une clôture par journée et par établissement (' + nZ + ')');
    await click('.cpt-etabs [data-v="MTR"]');
    t(await page.evaluate(() => !document.querySelector('.cpt-t').innerText.includes('Paris')) && await page.evaluate(() => cptF('0641').g === 'MTR'), 'filtre établissement : Montreuil seul');
    await click('.cpt-etabs [data-v=""]');
    await click('.cpt-mois [data-v="2027-10"]');
    t(await page.evaluate(() => /octobre 2027/.test(document.querySelector('.cpt-hd2 h3').textContent)), 'filtre mois : octobre');
    await click('.cpt-mois [data-v="2027-11"]');
  });

  await step('la pièce, en lecture, et l’export', async () => {
    await click('.cpt-j [data-v="ventes"]');
    const id = await page.evaluate(() => [...document.querySelectorAll('.cpt-t tbody tr')].find(tr => tr.dataset.piece.startsWith('v:')).dataset.piece);
    await click(`.cpt-t tr[data-piece="${id}"] [data-a="cptvoir"]`);
    t(await has('#modal .cpt-doc') && await page.evaluate(() => /Client, tel qu’écrit sur la pièce/.test(document.querySelector('#modal').innerText)), 'facture ouverte : le nom tel qu’écrit sur la pièce');
    t(!(await has('#modal input, #modal textarea, #modal select')), 'lecture seule : aucun champ');
    await page.evaluate(() => closeModal());
    await click('.cpt-j [data-v="achats"]');
    await click('.cpt-t [data-a="cptvoir"]');
    t(await page.evaluate(() => /Fournisseur, tel qu’écrit sur la pièce/.test(document.querySelector('#modal').innerText) && !!document.querySelector('#modal .cpt-pjv')), 'facture d’achat : la pièce jointe');
    await page.evaluate(() => closeModal());
    const [dl] = await Promise.all([page.waitForEvent('download'), page.click('[data-a="cptcsv"]')]);
    t(/^journal-achats-0641-2027-11\.csv$/.test(dl.suggestedFilename()), 'export CSV (' + dl.suggestedFilename() + ')');
    const p = await dl.path(); const csv = require('fs').readFileSync(p, 'utf-8');
    t(/^﻿?Date;Pièce;Établissement;Nom sur la pièce/.test(csv) && csv.split('\r\n').length > 2, 'CSV : en-têtes et lignes');
  });

  await step('modèle B : le mois, établissement par établissement', async () => {
    await click('.cpt-mod [data-v="B"]');
    t(await page.evaluate(() => document.querySelectorAll('.cpt-etab').length) === 3, 'une carte par établissement');
    const ref = await page.evaluate(() => enEuros(piecesDuClient('0641').filter(p => p.date.slice(0, 7) === '2027-11' && ['facture', 'tickets', 'avoir'].includes(p.k)).reduce((s, p) => s + p.ht, 0)));
    t(await page.evaluate(() => document.querySelector('.cpt-k .v').textContent) === ref, 'Ventes HT du mois, avoirs déduits (' + ref + ')');
    await click('.cpt-etab[data-etablissement="VIN"] [data-a="cptgo"][data-j="achats"]');
    t(await page.evaluate(() => S.cpt.modele === 'A' && cptF('0641').j === 'achats' && cptF('0641').g === 'VIN'), 'un chiffre ouvre le journal, filtré');
    await click('.cpt-etabs [data-v=""]');
  });

  await step('modèle C : le suivi des pièces', async () => {
    await click('.cpt-mod [data-v="C"]');
    const n = () => page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.cpt-card .cx-seg button')].map(b => [b.dataset.v, +b.querySelector('.n').textContent])));
    const a = await n();
    t(a.todo > 0 && a.q === 1 && a.all === a.todo + a.q + a.ok, 'compteurs : à traiter, question, traitées (' + JSON.stringify(a) + ')');
    t(await page.evaluate(() => { const d = [...document.querySelectorAll('.cpt-day')].map(h => h.textContent); return d.length > 1; }), 'regroupées par jour, les plus récentes d’abord');
    await click('.cpt-it [data-a="cptst"][data-s="ok"]');
    t((await n()).todo === a.todo - 1, 'Traitée : une de moins à traiter');
    await click('[data-a="cptall"]');
    const sel = await page.evaluate(() => Object.keys(S.cpt.sel['0641']).length);
    await click('[data-a="cptbulk"][data-s="ok"]');
    t((await n()).todo === Math.max(0, a.todo - 1 - sel), 'Tout sélectionner, puis Marquer traitées (' + sel + ')');
    await click('.cpt-card .cx-seg [data-v="ok"]');
    await click('.cpt-it [data-a="cptq"]');
    await page.fill('#modal textarea[name="q"]', 'Pouvez-vous confirmer le mode de paiement ?');
    const nt0 = await page.evaluate(() => S.nt.length);
    await click('#modal button[type=submit]');
    t((await n()).q === 2 && await page.evaluate(n0 => S.nt.length === n0 + 1 && S.nt[0].to === 'soc:0641', nt0), 'Question : la pièce passe en « Question au client » et le client est prévenu');
  });

  await step('chaque journal suit l’autorisation du client', async () => {
    await page.evaluate(() => { S.cpt.modele = 'A'; const A_ = autorisationsCab('0641'); A_.cons = A_.cons.filter(k => k !== 'Factures d’achat : voir'); render(); });
    t(!(await has('.cpt-j [data-v="achats"]')) && /Non accordé par le client : Factures d’achat/.test(await txt()), 'Factures d’achat non accordées : pas de journal, et c’est dit');
    t(await page.evaluate(() => !piecesDuClient('0641').some(p => p.k === 'achat')), 'aucune facture d’achat ne sort');
    await page.evaluate(() => { autorisationsCab('0641').cons.push('Factures d’achat : voir'); render(); });
  });

  await step('plus de visite des établissements', async () => {
    await page.evaluate(async () => { await Pont.regarder('claire'); ouvrirLeClient('0641'); S.route.claire = { v: 'm', g: 'MTR', t: 'clients' }; render(); });
    t(await page.evaluate(() => JSON.stringify(S.route.claire) === JSON.stringify({ v: 'dos', d: '0641', t: 'vach' }) && cptF('0641').g === 'MTR'), 'une adresse d’établissement mène à « Ventes et achats », sur cet établissement');
    t(!(await page.evaluate(() => /Place de marché en ligne|Distrimobile France/.test(document.querySelector('main').innerText.replace(/Nom sur la pièce[\s\S]*/, '')))), 'ni la liste des clients ni celle des fournisseurs');
    await page.evaluate(() => { S.route.claire = { v: 'c', t: 'clients' }; render(); A.cabetab({ d: '0641', g: 'VIN' }); });
    t(await page.evaluate(() => S.route.claire.t === 'vach' && cptF('0641').g === 'VIN'), 'l’ancien « Ouvrir l’établissement » mène à la comptabilité de cet établissement');
    await page.evaluate(() => { S.route.claire = { v: 'm', g: 'LYN', t: 'dash' }; render(); });
    t(await page.evaluate(() => S.route.claire.v !== 'm'), 'un établissement d’un autre client : jamais ouvert');
  });

  await step('société : la page « Cabinet comptable » ne garde que les cases utiles', async () => {
    await go('shaddad', { v: 's', t: 'cab' });
    const r = await page.evaluate(() => {
      const f = document.querySelector('#f-cabauth'), v = [...f.querySelectorAll('input[type=checkbox]')].map(i => i.name + '|' + i.value);
      return { v, txt: document.querySelector('main').innerText };
    });
    const retirees = ['Clients : voir', 'Fournisseurs : voir', 'Produits : voir', 'Produits : voir la valeur totale du stock', 'Services : voir', 'Devis : voir', 'Caisse sécurisée : consulter le registre et exporter le journal des événements'];
    t(!retirees.some(x => r.v.includes('cons|' + x)), 'les sept cases « Consulter » qui ne servent plus sont retirées');
    t(r.v.filter(x => x.startsWith('cons|')).length === 7, 'sept cases « Consulter » restent (' + r.v.filter(x => x.startsWith('cons|')).length + ')');
    t(!r.v.some(x => x.startsWith('achats|')) && !/Achats et stock/.test(r.txt), 'plus de groupe « Achats et stock »');
    t(r.v.includes('dl|Documents : télécharger les documents par période (ZIP ou CSV)'), 'le téléchargement par période reste');
    t(/ne voit que les pièces comptables de vos établissements/.test(r.txt), 'la page dit ce que voit le cabinet');
    await page.evaluate(() => A.cabdecl());
    const m = await page.evaluate(() => { const b = document.querySelector('.modal, #modal, [role=dialog]'); return b ? b.innerText : ''; });
    t(m && !/Achats et stock|Clients : voir|entre dans vos établissements/.test(m), 'la déclaration de l’expert-comptable suit les mêmes cases');
    await page.evaluate(() => closeModal());
    const L = await page.evaluate(async () => { const A_ = autorisationsCab('0641'); A_.cons.push('Clients : voir'); A_.achats.push('Factures d’achat : créer'); await Pont.regarder('claire'); return autorisationsListe('0641'); });
    t(!L.includes('Clients : voir') && !L.includes('Factures d’achat : créer'), 'une ancienne autorisation enregistrée ne compte plus (' + L.join(', ') + ')');
    const fiche = await page.evaluate(async () => { await Pont.regarder('claire'); return pgFicheClient('0641'); });
    t(!/Ouvrir l’établissement/.test(fiche) && /Ventes et achats/.test(fiche), 'la fiche du client mène à « Ventes et achats », plus à « Ouvrir l’établissement »');
  });

  await step('le bouton du mois : un ZIP des documents de la société', async () => {
    const lire = f => JSON.parse(require('child_process').execFileSync('python3', ['-I', require('path').join(__dirname, '..', 'zipchk', 'lire.py'), f], { encoding: 'utf-8', maxBuffer: 64 << 20 }));
    const zip = async () => { const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 5000 }), page.click('[data-a="cptzip"]')]); return { nom: dl.suggestedFilename(), z: lire(await dl.path()) }; };
    await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
    await go('claire', VACH);
    await page.evaluate(() => { cptF('0641').j = 'ventes'; cptF('0641').g = ''; render(); });
    t(await has('.cpt-act [data-a="cptzip"] + [data-a="cptcsv"]'), 'le bouton est à côté de « Exporter (CSV) »');
    const ref = await page.evaluate(() => { const ym = cptF('0641').ym, F = []; for (const [g] of etablissementsOuverts('0641')) etabData('0641', g).docs.filter(x => x.st === 'emise' && x.ty === 'facture' && x.at.slice(0, 7) === ym).forEach(x => F.push({ num: x.num, cl: nomClient(etabData('0641', g), x.cl) })); return { ym, F, siren: sirenBrut('0641'), rs: identite('0641').rs } ; });
    const n0 = await page.evaluate(() => ((S.aud || {})['0641'] || []).length);
    const v = await zip();
    t(v.nom === 'factures-0641-' + ref.ym + '.zip' && v.z.testzip === null, 'un seul fichier ZIP, sain (' + v.nom + ')');
    t(v.z.fichiers.length === ref.F.length + 1 && ref.F.every(f => v.z.fichiers.includes(f.num + '.pdf')) && v.z.fichiers.includes('sommaire.csv'), 'une facture PDF par facture du mois, et le sommaire (' + (v.z.fichiers.length - 1) + ' / ' + ref.F.length + ')');
    const T = v.z.textes, un = T[ref.F[0].num + '.pdf'].texte;
    t(Object.values(T).every(x => !x.err && /FACTURE/.test(x.texte) && x.texte.includes(ref.siren) && /Page 1 sur \d/.test(x.texte)), 'chaque PDF est la facture émise par la société : son SIREN, « Page x sur y »');
    t(un.includes(ref.F[0].num) && un.includes(ref.F[0].cl) && /Détail des articles et prestations/.test(un) && /Net à payer/.test(un) && /Pénalités de retard/.test(un), 'le modèle de facture : numéro, client, détail, totaux, mentions');
    t(!Object.values(T).some(x => /tel qu’écrit sur la pièce|Seulement les pièces/.test(x.texte)), 'jamais la vue « Voir » du cabinet');
    t(/^﻿?Fichier;Pièce;Date;Établissement;Nom sur la pièce;HT;TVA;TTC/.test(v.z.sommaire), 'le sommaire CSV : une ligne par pièce');
    const g = await page.evaluate(n0 => ({ n: ((S.aud || {})['0641'] || []).length - n0, e: (S.aud['0641'] || [])[0], route: routeBrute(), dep: typeof S.dlDepuis }), n0);
    t(g.n === 1 && g.e.action === 'Documents téléchargés par période' && g.e.orig === 'autre_societe' && /Cabinet/.test(g.e.by) && g.e.apres.format === 'PDF (ZIP)' && g.e.apres.documents === ref.F.length, 'au journal d’audit du client, au nom du compte du cabinet (' + (g.e && g.e.by) + ')');
    t(g.route.v === 'dos' && g.route.t === 'vach' && g.dep === 'undefined', 'on reste sur « Ventes et achats » : la page « Télécharger les documents » n’est pas touchée');
    await page.evaluate(() => { cptF('0641').j = 'achats'; cptF('0641').g = 'PAR'; render(); });
    const a = await zip(), lignesA = a.z.sommaire.split('\r\n').slice(1);
    const nA = await page.evaluate(() => piecesDuZip('0641', cptF('0641')).length);
    t(a.nom === 'factures-achat-0641-' + ref.ym + '-PAR.zip' && lignesA.length === nA && lignesA.every(l => /;Paris 11e;/.test(l)), 'les achats d’un seul établissement (' + nA + ')');
    const manq = lignesA.filter(l => /;manquante$/.test(l));
    t(manq.every(l => l.startsWith('(pas de fichier);')) && a.z.fichiers.length === 1 + nA - manq.length, 'une pièce du fournisseur manquante n’est pas inventée : le sommaire la signale (' + manq.length + ')');
    t(Object.entries(a.z.textes).every(([f, x]) => /^ACH-PAR-\d{4}-\d{6}_.+\.pdf$/.test(f) && /FACTURE/.test(x.texte) && x.texte.includes(ref.rs)), 'le fichier du fournisseur, nommé « n° PILIQI_n° du fournisseur », facturé à la société');
    await page.evaluate(() => { cptF('0641').j = 'avoirs'; cptF('0641').g = ''; render(); });
    const av = await zip();
    t(Object.values(av.z.textes).every(x => /AVOIR/.test(x.texte)) && /;Avoir;Sur$/.test(av.z.sommaire.split('\r\n')[0]), 'les avoirs du mois, avec leur pièce d’origine');
    await go('claire', { v: 'dos', d: '0633', t: 'vach' });
    await page.evaluate(() => { cptF('0633').j = 'ventes'; render(); });
    const lock = await page.evaluate(() => { const b = document.querySelector('[data-a="cptzip"]'); return b ? b.title : null; });
    t(/n’accorde pas/.test(lock || ''), 'sans l’autorisation : le bouton reste, avec un cadenas');
    let parti = false; const ecoute = () => { parti = true; }; page.on('download', ecoute);
    await click('[data-a="cptzip"]'); await page.waitForTimeout(300); page.off('download', ecoute);
    t(!parti && await page.evaluate(() => routeBrute().v === 'dos' && /n’accorde pas le téléchargement/.test(document.body.innerText)), 'et dit pourquoi au clic, sans rien télécharger');
    await page.evaluate(async () => { await Pont.regarder('shaddad'); const M = etabData('0641', 'PAR'), x = M.docs.find(y => y.st === 'emise' && y.ty === 'facture'); S.route.shaddad = { v: 'm', g: 'PAR', t: 'factures', x: x.id }; render(); });
    const [dm] = await Promise.all([page.waitForEvent('download', { timeout: 5000 }), page.click('main button[data-a="pdf"]')]);
    t(/^FAC-PAR-\d{4}-\d{6}\.pdf$/.test(dm.suggestedFilename()), 'dans l’établissement, « Télécharger le PDF » donne le même document (' + dm.suggestedFilename() + ')');
  });

  await step('hors de l’équipe du client : refusé', async () => {
    const per = await page.evaluate(() => { const c = etatCab().col.find(c => c.st === 'actif' && c.per && !liensOuverts(c.per).includes('0641')); return c ? c.per : null; });
    if (!per) return t(true, 'aucun collaborateur hors équipe dans la démonstration');
    await go(per, VACH);
    t(!(await has('.cpt')), per + ' : pas de « Ventes et achats » de Mobile Express');
  });

  await step('téléphone : rien ne déborde', async () => {
    await page.setViewportSize({ width: 390, height: 844 });
    for (const m of ['A', 'B', 'C']) {
      await page.evaluate(async m => { await Pont.regarder('claire'); S.route.claire = { v: 'dos', d: '0641', t: 'vach' }; S.cpt.modele = m; render(); }, m); await page.waitForTimeout(80);
      const w = await page.evaluate(() => document.documentElement.scrollWidth);
      t(w <= 390, 'modèle ' + m + ' : largeur ' + w);
    }
    await page.setViewportSize({ width: 1440, height: 900 });
  });

  console.log(ok.length + ' vérifications réussies');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
