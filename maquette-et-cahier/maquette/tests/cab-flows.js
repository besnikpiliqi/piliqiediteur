// Gestes du panneau du cabinet, cliqués comme une personne : collaborateurs, équipe d’un client, liste des clients, invitations et demandes, fin de lien, téléchargement.
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(400);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => page.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; S.tourOpen = false; closeModal(); document.querySelectorAll('.toast').forEach(t => t.remove()); render(); }, [per, r]);
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await page.waitForTimeout(120); };
  const submit = () => click('#modal button[type=submit]');
  const toast = () => page.evaluate(() => [...document.querySelectorAll('.toast')].map(t => t.innerText.replace(/\s+/g, ' ')).pop() || '');
  const clearToasts = () => page.evaluate(() => document.querySelectorAll('.toast').forEach(t => t.remove()));
  const fill = (name, v) => page.fill(`#modal [name="${name}"]`, v);
  const main = () => page.evaluate(() => document.querySelector('main').innerText);
  const expect = (cond, msg) => { if (cond) ok.push(msg); else errs.push('ÉCHEC : ' + msg); };
  const step = async (nom, fn) => { try { await fn(); } catch (e) { errs.push(nom + ' : ' + e.message); } };
  const C = (t, o = {}) => Object.assign({ v: 'c', t }, o);
  const sirenDe = d => page.evaluate(d => sirenClient(d), d);

  await step('accueil et menu', async () => {
    await go('claire', C('dash'));
    const tx = await main();
    expect(/Propriétaire du cabinet Cabinet Exemple/.test(tx), 'accueil : rôle du propriétaire');
    expect(/Vos clients/.test(tx) && /Atelier Morel|ATELIER MOREL/i.test(tx), 'accueil : tableau des clients');
    const nav = await page.evaluate(() => [...document.querySelectorAll('.nl')].map(x => x.textContent).slice(0, 7).join('|'));
    expect(nav === 'Tableau de bord|Collaborateurs|Vérification|Identité|Clients|Télécharger les documents|Journal d’audit', 'menu réel dans l’ordre : ' + nav);
    expect(await page.evaluate(() => document.querySelectorAll('aside .nb, .fi-side .nb, .nb, .ngc, .tn').length) === 0, 'menu : aucun nombre');
    expect(await page.$('.pg-ng-prop') !== null, 'menu : groupe « Proposé »');
  });

  await step('créer un collaborateur, mot de passe tout de suite', async () => {
    await go('claire', C('collab'));
    await click('[data-a="colcree"]'); await fill('name', 'Jo Martin'); await submit();
    const t0 = await page.evaluate(() => document.querySelector('#modal [data-compte-cree]') ? document.querySelector('#modal [data-compte-cree]').innerText : '');
    expect(/^Identifiant : \d{8}\./.test(t0), 'compte créé : identifiant à 8 chiffres');
    await fill('mdp', '12345678'); await fill('mdp2', '12345678'); await submit();
    expect(/ne convient pas/.test(await toast()), 'mot de passe en suite de chiffres refusé');
    await clearToasts(); await fill('mdp', 'Lampe-verte-9'); await fill('mdp2', 'Lampe-verte-8'); await submit();
    expect(/pas les mêmes/.test(await toast()), 'deux saisies différentes refusées');
    await clearToasts(); await fill('mdp2', 'Lampe-verte-9'); await submit();
    expect(/Son mot de passe est enregistré/.test(await toast()), 'mot de passe choisi enregistré');
    const c = await page.evaluate(() => S.cab.col.find(c => c.n === 'Jo Martin'));
    expect(c && c.mdpId === false && c.st === 'actif', 'Jo Martin actif, mot de passe à lui');
  });

  await step('créer un collaborateur, plus tard', async () => {
    await go('claire', C('collab'));
    await click('[data-a="colcree"]'); await fill('name', 'Ana Lopez'); await submit();
    await page.check('#modal input[name="mode"][value="plus_tard"]');
    const cache = await page.evaluate(() => document.querySelector('#modal [data-mdp]').hidden);
    expect(cache, 'plus tard : champs du mot de passe masqués');
    await submit();
    expect(/Le compte est créé/.test(await toast()), 'plus tard : « Le compte est créé. »');
    const tx = await main();
    expect(/Ana Lopez/.test(tx) && /Mot de passe : l’identifiant/.test(tx), 'liste : signal « Mot de passe : l’identifiant »');
  });

  await step('liste des clients : ouvre le dossier, recherche, filtres', async () => {
    await go('claire', C('clients'));
    const n = await page.evaluate(() => document.querySelectorAll('[data-liste-des-clients] [data-client]').length);
    expect(n === 7, 'liste : 7 clients');
    expect(await page.$('[data-a="cabetab"], [data-a="cabgraph"]') === null, 'liste : ni établissements, ni graphiques');
    await page.fill('[data-i="cclq"]', 'montreuil');
    let vus = await page.evaluate(() => [...document.querySelectorAll('[data-client]:not([hidden])')].map(x => x.dataset.client).join(','));
    expect(vus === '0641', 'recherche « montreuil » : ' + vus);
    await page.fill('[data-i="cclq"]', 'zzz');
    expect(await page.evaluate(() => !document.querySelector('[data-ccl-vide]').hidden), 'recherche sans résultat : message');
    await page.fill('[data-i="cclq"]', '');
    await click('[data-a="cclf"][data-f="attente"]');
    vus = await page.evaluate(() => [...document.querySelectorAll('[data-client]:not([hidden])')].map(x => x.dataset.client).join(','));
    expect(vus === '0388', 'filtre « En attente de liaison » : ' + vus);
    expect(await page.evaluate(() => !/\d/.test([...document.querySelectorAll('[data-a="cclf"]')].map(x => x.textContent).join(''))), 'filtres sans nombres');
    await click('[data-a="cclf"][data-f="tous"]');
    await click('[data-client="0641"] .ccl-nom');
    const r = await page.evaluate(() => S.route.claire);
    expect(r.v === 'dos' && r.d === '0641' && r.t === 'syn', 'un clic ouvre le dossier : ' + JSON.stringify(r));
    await go('claire', C('clients', { x: '0641', s: 'tva' }));
    const r2 = await page.evaluate(() => S.route.claire);
    expect(r2.v === 'dos' && r2.t === 'tva', 'ancienne adresse TVA du client : vers le dossier');
    await go('claire', C('inv'));
    expect(await page.$('#invitations-et-demandes') !== null && await page.$('[data-liste-des-clients]') !== null, 'invitations et demandes rangées dans Clients');
  });

  await step('confier un client : l’équipe du dossier', async () => {
    await go('claire', { v: 'dos', d: '0427', t: 'fiche' });
    await click('[data-a="cabconfier"][data-d="0427"]');
    const id = await page.evaluate(() => S.cab.col.find(c => c.n === 'Jo Martin').id);
    await page.selectOption(`#modal select[name="r_${id}"]`, 'col'); await submit();
    expect(/L’équipe de ce client est enregistrée/.test(await toast()), 'confier : notification');
    const conf = await page.evaluate(id => S.cab.conf[id], id);
    expect(conf.includes('0427'), 'confier : 0427 confié à Jo Martin');
    expect(await page.evaluate(id => [...document.querySelectorAll('[data-equipe-du-dossier] [data-membre]')].some(li => li.dataset.membre === id && /Comptable au quotidien/.test(li.textContent)), id), 'fiche : Jo Martin dans l’équipe, comptable au quotidien');
    expect(await page.evaluate(() => S.aud.cab[0].action) === 'Clients confiés à un collaborateur modifiés', 'confier : au journal du cabinet');
    await go('claire', C('collab', { x: id }));
    expect(/SIREN/.test(await main()), 'fiche du collaborateur : client confié affiché');
  });

  await step('collaborateur : ne voit que ses clients', async () => {
    const [vus, tous] = await page.evaluate(async () => { await Pont.regarder('marc'); const a = liensOuverts().slice(); await Pont.regarder('claire'); return [a, liensActifs()]; });
    expect(vus.length > 0 && vus.length < tous.length, 'Marc voit ' + vus.length + ' client(s) sur ' + tous.length);
    await go('paul', C('collab'));
    expect(/Cette page n’est pas ouverte à votre compte\./.test(await main()) && !/Accès refusé/.test(await main()), 'Paul : Collaborateurs, la page d’un écran non ouvert');
    await go('marc', C('clients'));
    const L = await page.evaluate(() => [...document.querySelectorAll('[data-client]')].map(x => x.dataset.client));
    expect(!L.includes('0655') && L.includes('0641'), 'Marc : liste limitée à son équipe : ' + L.join(','));
    await go('marc', { v: 'dos', d: '0655', t: 'syn' });
    /* Un dossier hors de son équipe : « Page introuvable. », la même page qu'un dossier absent (ecrans.md), ni « Accès réservé » ni « Accès refusé ». */
    const refusDuDossier = () => page.evaluate(() => { const el = document.querySelector('main [data-page]'); return { genre: el ? el.dataset.page : null, html: el ? el.outerHTML : '', main: document.querySelector('main').innerText }; });
    const horsEquipe = await refusDuDossier();
    await go('marc', { v: 'dos', d: '9999', t: 'syn' });
    const absent = await refusDuDossier();
    expect(horsEquipe.genre === 'introuvable' && /Page introuvable\./.test(horsEquipe.main) && horsEquipe.html === absent.html, 'Marc : dossier hors de son équipe refusé par « Page introuvable. », la même page qu’un dossier absent (' + horsEquipe.genre + ' ; ' + absent.genre + ')');
    expect(!/Accès réservé|Accès refusé|pas dans votre équipe/.test(horsEquipe.main), 'Marc : dossier hors de son équipe, ni « Accès réservé », ni « Accès refusé », ni « pas dans votre équipe »');
    await go('paul', { v: 'dos', d: '0641', t: 'fiche' });
    expect(await page.$('[data-a="cabfinlien"]') === null && await page.$('[data-a="cabconfier"]') === null, 'Paul : ni Gérer l’équipe ni Mettre fin au lien');
  });

  await step('suspendre, réactiver, retirer, réintégrer', async () => {
    await go('claire', C('collab', { x: 'k1' }));
    await click('[data-a="colsusp"]'); await submit();
    let st = await page.evaluate(() => S.cab.col.find(c => c.id === 'k1').st); expect(st === 'suspendu', 'Paul suspendu');
    const vus = await page.evaluate(async () => { await Pont.regarder('paul'); const a = liensOuverts().length; await Pont.regarder('claire'); return a; });
    expect(vus === 0, 'Paul suspendu : aucun client');
    await click('[data-a="colreact"]'); await submit();
    st = await page.evaluate(() => S.cab.col.find(c => c.id === 'k1').st); expect(st === 'actif', 'Paul réactivé');
    await click('[data-a="colretire"]'); await submit();
    const r = await page.evaluate(() => [S.cab.col.find(c => c.id === 'k1').st, S.cab.conf.k1.length]); expect(r[0] === 'retire' && r[1] === 0, 'Paul retiré, plus aucun client confié');
    await click('[data-a="colreint"]'); await submit();
    st = await page.evaluate(() => S.cab.col.find(c => c.id === 'k1').st); expect(st === 'actif', 'Paul réintégré');
    const audits = await page.evaluate(() => S.aud.cab.map(x => x.action).slice(0, 4).join('|'));
    expect(audits === 'Compte réintégré|Compte retiré de la société|Compte réactivé|Compte suspendu', 'journal : ' + audits);
  });

  await step('transmettre la propriété', async () => {
    await go('claire', C('collab', { x: 'k5' }));
    await click('[data-a="coltransm"]'); await fill('mdp', 'x'); await submit();
    expect(/doit avoir choisi son propre mot de passe/.test(await toast()), 'transmission refusée à L. Garnier (mot de passe = identifiant)');
    await go('claire', C('collab', { x: 'k2' }));
    await click('[data-a="coltransm"]'); await fill('mdp', 'x'); await submit();
    expect(/Un lien a été envoyé/.test(await toast()), 'transmission demandée à Inès B.');
    expect(await page.$('[data-a="coltrenv"]') !== null && await page.$('[data-a="coltrann"]') !== null, 'renvoyer et annuler proposés');
    await click('[data-a="coltrenv"]'); await submit(); expect(/Un nouveau lien a été envoyé/.test(await toast()), 'lien renvoyé');
    await clearToasts(); await click('[data-a="coltrann"]'); await submit(); expect(/est annulée/.test(await toast()), 'transmission annulée');
  });

  await step('inviter', async () => {
    await go('claire', C('inv'));
    const inviter = async (siren, email) => { await clearToasts(); await click('[data-a="cabinviter"]'); await fill('siren', siren); await fill('email', email); await fill('mdp', 'x'); await submit(); return toast(); };
    let t = await inviter('552100554', 'contact@exemple.example'); expect(/Invitation envoyée à contact@exemple.example/.test(t), 'SIREN libre : ' + t);
    t = await inviter('552100554', 'autre@exemple.example'); expect(/déjà ouverte pour ce SIREN/.test(t), 'invitation en double : ' + t);
    await page.evaluate(() => closeModal());
    t = await inviter(await sirenDe('0427'), 'a@exemple.example'); expect(/déjà votre cliente/.test(t), 'client déjà lié : ' + t);
    await page.evaluate(() => closeModal());
    t = await inviter(await sirenDe('0388'), 'b@exemple.example'); expect(/déjà inscrite sur PILIQI/.test(t), 'SIREN inscrit : ' + t);
    t = await inviter(await sirenDe('0388'), 'b@exemple.example'); expect(/déjà en cours pour ce SIREN/.test(t), 'demande en double : ' + t);
    await page.evaluate(() => closeModal());
    const iv = await page.evaluate(() => S.cab.inv.find(i => i.siren === '552100554').id);
    await clearToasts(); await click(`[data-invitation="${iv}"] [data-a="cabinvret"]`); await submit(); expect(/L’invitation est retirée/.test(await toast()), 'invitation retirée');
    const de = await page.evaluate(() => S.cab.dem.find(x => x.etat === 'En cours' && x.siren === sirenClient('0388')).id);
    await clearToasts(); await click(`[data-demande-envoyee="${de}"] [data-a="cabdemret"]`); await submit(); expect(/La demande est retirée/.test(await toast()), 'demande retirée');
  });

  await step('demande reçue : accepter, puis mettre fin au lien', async () => {
    await go('claire', C('inv'));
    const badge = await page.evaluate(() => demandesRecues().length);
    expect(badge === 1, 'une demande reçue (0388)');
    await click('[data-demande-recue="dr1"] [data-a="cabacc"]'); await submit();
    expect(/Le lien est actif/.test(await toast()), 'demande acceptée');
    const L = await page.evaluate(() => [S.L['0388'].st, liensActifs().includes('0388'), demandesRecues().length, (S.aud['0388'] || [])[0].orig]);
    expect(L[0] === 'liee' && L[1] && L[2] === 0 && L[3] === 'autre_societe', 'lien actif avec 0388, journal du client par l’autre société');
    await go('claire', { v: 'dos', d: '0388', t: 'fiche' });
    expect(/Désignation par le client, actif depuis le/.test(await main()), 'fiche : origine du lien');
    await click('[data-a="cabfinlien"]'); await submit();
    expect(/Le lien avec ce client a pris fin/.test(await toast()), 'fin du lien');
    const r = await page.evaluate(() => [S.L['0388'].st, S.route.claire.v, S.nt.some(n => n.to === 'soc:0388'), !!document.querySelector('[data-origine-du-lien]')]);
    expect(r[0] === 'autonome' && r[1] === 'dos' && r[2] && !r[3], 'fin : autonome, la fiche n’a plus de lien, société prévenue');
  });

  await step('demande envoyée par une société, reçue au cabinet', async () => {
    await page.evaluate(() => { S.demCab = S.demCab || {}; S.demCab['0388'] = [{ id: 'dcX', cid: 'cabex', nom: NOM_CABINET, siren: '009900119', at: TODAY, st: 'envoyee' }]; });
    await go('claire', C('inv'));
    expect(await page.$('[data-demande-recue="dcX"]') !== null, 'la demande de la société apparaît au cabinet');
    await click('[data-demande-recue="dcX"] [data-a="cabref"]'); await submit();
    expect(/La demande est refusée/.test(await toast()), 'demande refusée');
    const st = await page.evaluate(() => S.demCab['0388'][0].st); expect(st === 'refusee', 'la société voit sa demande refusée');
  });

  await step('télécharger les documents', async () => {
    await go('claire', C('dl'));
    const opts = await page.evaluate(() => [...document.querySelectorAll('#client-des-documents option')].map(o => o.textContent));
    expect(opts.length >= 1 && /\(\d{9}\)$/.test(opts[0]), 'sélecteur des clients : ' + opts.join(', '));
    const n0 = await page.evaluate(() => (S.aud['0641'] || []).length);
    await click('[data-a="dltout"]');
    const b = await page.$('[data-a="dlgo"]:not([disabled])');
    if (b) { await b.click(); await page.waitForTimeout(150); if (await page.$('#modal button[type=submit]')) await submit(); }
    const r = await page.evaluate(n0 => { const A = S.aud['0641'] || []; return [A.length > n0, A[0] && A[0].orig, A[0] && A[0].by, S.nt[0] && JSON.stringify(S.nt[0].r)]; }, n0);
    expect(r[0] && r[1] === 'autre_societe' && /Cabinet Exemple/.test(r[2]), 'téléchargement au journal du client : ' + r[2]);
  });

  await step('journal d’audit et filtres', async () => {
    await go('claire', C('audit'));
    const n = await page.evaluate(() => document.querySelectorAll('#journal-audit-cabinet tbody tr').length);
    await page.selectOption('select[data-c="cabaudo"]', 'systeme');
    const n2 = await page.evaluate(() => document.querySelectorAll('#journal-audit-cabinet tbody tr').length);
    expect(n > 10 && n2 >= 1 && n2 < n, 'journal : ' + n + ' entrées, ' + n2 + ' du système');
    await click('#journal-audit-cabinet [data-a="go"]');
    expect(/Empreinte/.test(await main()), 'entrée du journal : empreinte');
  });

  await step('identité du cabinet', async () => {
    await go('claire', C('id'));
    const f = await page.$('form[data-f="cabid"]');
    expect(!!f, 'formulaire d’identité');
  });

  await step('barre du haut : « Qui regarde » change de personne', async () => {
    await go('claire', C('clients'));
    await page.click('[data-a="who"]');
    await page.click('[data-qui-nom="H. Perrin"]');
    await page.waitForFunction(() => !document.body.dataset.occupe && document.querySelector('.who-t b') && document.querySelector('.who-t b').textContent === 'H. Perrin');
    const per = await page.evaluate(() => S.per); expect(per === 'hperrin', '« Qui regarde » change de personne : ' + per);
  });

  console.log(ok.length + ' vérifications réussies');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
