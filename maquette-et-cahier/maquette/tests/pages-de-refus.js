// Les deux pages qu'un écran montre quand il ne s'ouvre pas (décision de l'éditeur du 08/12/2026, ecrans.md), une
// vérification chacune ; aucune ne s'intitule « Accès refusé » :
//  - « Page introuvable. » (data-page="introuvable") : un établissement, un compte ou une entrée du journal qui n'existe
//    pas, qui est d'une autre société ou hors de la portée du compte : la même page, mot pour mot, dans tous ces cas ;
//  - « Cette page n'est pas ouverte à votre compte. » (data-page="pas-ouverte") : un écran de son espace que le compte
//    n'a pas le droit d'ouvrir, jamais confondu avec la première.
// Usage : node tests/pages-de-refus.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t;
  const AUCUN_UUID = '00000000-0000-4000-8000-000000000000';
  const vue = () => page.evaluate(() => {
    const el = document.querySelector('main [data-page]');
    return { genre: el ? el.dataset.page : null, titre: el ? (el.querySelector('h1') || { textContent: '' }).textContent : '', alerte: !!(el && el.querySelector('[role="alert"]')), html: el ? el.outerHTML : '', page: document.getElementById('app').innerText };
  });
  const textes = await page.evaluate(() => ({ introuvable: Messages.texte('page.introuvable', {}), nonOuverte: Messages.texte('page.pas_ouverte', {}), indisponible: Messages.texte('page.ecran_indisponible', {}) }));

  await t.step('« Page introuvable. » : établissement, compte et entrée du journal absents, d’une autre société ou inexistants, la même page', async () => {
    const autre = await page.evaluate(() => {
      const ici = new Set(Lire.ici('etablissements').map(e => e.uuid));
      const hors = __piliqi.lire('etablissements').find(e => !ici.has(e.uuid));
      const compte = __piliqi.lire('users').find(u => !Lire.ici('users').some(x => x.uuid === u.uuid));
      return { etab: hors.uuid, compte: compte.uuid };
    });
    const cas = [
      ['fiche d’un établissement d’une autre société', { v: 'soc', t: 'etabs', x: autre.etab }],
      ['fiche d’un établissement inexistant', { v: 'soc', t: 'etabs', x: AUCUN_UUID }],
      ['fiche d’un compte d’une autre société', { v: 'soc', t: 'roles', x: autre.compte }],
      ['fiche d’un compte inexistant', { v: 'soc', t: 'roles', x: AUCUN_UUID }],
      ['entrée du journal inexistante', { v: 'soc', t: 'audit', x: AUCUN_UUID }],
    ];
    const pages = [];
    for (const [nom, route] of cas) {
      await t.aller('cferrand', route);
      const v = await vue();
      pages.push(v.html);
      t.expect(v.genre === 'introuvable' && v.titre === textes.introuvable && v.alerte, nom + ' : la page « ' + textes.introuvable + ' » (' + v.genre + ' ; ' + v.titre + ')');
      t.expect(!/Accès refusé/i.test(v.page), nom + ' : aucun titre « Accès refusé »');
    }
    t.expect(new Set(pages).size === 1, 'les cinq cas donnent exactement la même page (ils ne disent pas lequel est le vrai)');
    await t.aller('cferrand', { v: 'm', g: 'ZZZ', t: 'dash' });
    const v = await vue();
    t.expect(v.genre === 'introuvable' && v.html === pages[0], 'un établissement dont le code n’existe pas : la même page');
    await t.aller('lferrand', { v: 'm', g: 'LYO', t: 'equipe' });
    const hors = await vue();
    t.expect(hors.genre === 'introuvable' && hors.html === pages[0], 'L. Ferrand sur un établissement qui n’est pas le sien : la même page');
  });

  await t.step('« Page introuvable. » : la fiche absente de chaque écran hors du module 1 (établissement, cabinet), jamais « pas ouverte » ni un texte propre à l’écran (m7)', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles', x: AUCUN_UUID });
    const reference = (await vue()).html;
    const ABSENT = 'zz-fiche-absente';
    const ecrans = ['clients', 'devis', 'factures', 'avoirs', 'paiements', 'clotures', 'ereporting', 'registre', 'produits', 'services', 'fournisseurs', 'achats', 'avf', 'inventaire'];
    for (const ecran of ecrans) {
      await t.aller('cferrand', { v: 'm', g: 'LYO', t: ecran, x: ABSENT });
      const v = await vue();
      t.expect(v.genre === 'introuvable' && v.titre === textes.introuvable && v.html === reference, 'C. Ferrand, LYO, « ' + ecran + ' » d’une fiche absente : la page « ' + textes.introuvable + ' », la même (' + v.genre + ' ; ' + v.page.replace(/\s+/g, ' ').slice(0, 80) + ')');
      t.expect(!/n’existe pas|pas ouvert|Accès refusé/i.test(v.page), 'C. Ferrand, LYO, « ' + ecran + ' » : ni « n’existe pas », ni « pas ouvert », ni « Accès refusé »');
    }
    /* Une fiche qui existe s'ouvre toujours : la page de refus ne vient que de la fiche absente. */
    await t.aller('cferrand', { v: 'm', g: 'LYO', t: 'services' });
    const service = await page.evaluate(() => { const b = document.querySelector('main [data-a="go"][data-r*="\\"services\\""][data-r*="\\"x\\""]'); return b ? JSON.parse(b.dataset.r) : null; });
    t.expect(service !== null, 'C. Ferrand, LYO : la liste des services donne la fiche d’un service');
    if (service !== null) {
      await t.aller('cferrand', service);
      t.expect((await vue()).genre === null && /Proposé à la caisse/.test(await t.texte()), 'C. Ferrand, LYO : la fiche d’un service qui existe s’ouvre');
    }
    /* Un document d'un autre vendeur, hors de la portée de T. Girard (vendeur de VIN) : la même page qu'un document absent. */
    await t.aller('tgirard', { v: 'm', g: 'VIN', t: 'factures' });
    const docs = await page.evaluate(() => { const M = etabData(qui().d, 'VIN'), [a, b] = M.docs.filter(x => x.par === 'T. Girard'); a.par = 'S. Haddad'; return { autre: a.id, sien: b.id }; });
    await t.aller('tgirard', { v: 'm', g: 'VIN', t: 'factures', x: docs.autre });
    const autre = await vue();
    t.expect(autre.genre === 'introuvable' && autre.html === reference, 'T. Girard, le document d’un autre vendeur : la page « ' + textes.introuvable + ' », la même (' + autre.genre + ')');
    await t.aller('tgirard', { v: 'm', g: 'VIN', t: 'factures', x: ABSENT });
    t.expect((await vue()).html === reference, 'T. Girard, un document absent : la même page');
    await t.aller('tgirard', { v: 'm', g: 'VIN', t: 'factures', x: docs.sien });
    t.expect((await vue()).genre === null, 'T. Girard, son propre document : il s’ouvre');
    /* Le cabinet : un collaborateur et une entrée de son journal absents. */
    for (const [nom, route] of [['un collaborateur absent', { v: 'c', t: 'collab', x: ABSENT }], ['une entrée absente du journal du cabinet', { v: 'c', t: 'audit', x: ABSENT }]]) {
      await t.aller('claire', route);
      const v = await vue();
      t.expect(v.genre === 'introuvable' && v.html === reference, 'Claire (cabinet), ' + nom + ' : la page « ' + textes.introuvable + ' », la même (' + v.genre + ' ; ' + v.page.replace(/\s+/g, ' ').slice(0, 80) + ')');
      t.expect(!/n’existe pas|pas ouvert|Accès refusé/i.test(v.page), 'Claire (cabinet), ' + nom + ' : ni « n’existe pas », ni « pas ouvert », ni « Accès refusé »');
    }
    /* L'écran d'un établissement de client vu par le cabinet, appelé hors de sa route (le cabinet n'y entre plus : toute
       adresse d'établissement le mène au dossier du client) : un établissement absent donne la même page. */
    const cabinet = await page.evaluate(() => {
      const avant = clientOuvert();
      ouvrirLeClient('0641');
      try {
        const lu = document.createElement('template');
        lu.innerHTML = viewEtab({ v: 'm', g: 'ZZZ', t: 'dash' });
        const refus = lu.content.querySelector('[data-page]');
        return { html: refus ? refus.outerHTML : '', texte: lu.content.textContent.replace(/\s+/g, ' ').trim(), ouvert: etablissementsOuverts('0641').map(m => m[0]) };
      } finally { S.cabCtx[S.per] = avant; }
    });
    t.expect(cabinet.ouvert.length >= 1 && cabinet.html === reference && !/Accès refusé|pas ouvert/.test(cabinet.texte), 'Claire (cabinet), un établissement absent d’un client lié : la page « ' + textes.introuvable + ' », la même, sans « Accès refusé » (' + cabinet.texte.slice(0, 80) + ')');
  });

  await t.step('« Page introuvable. » : la route d’un écran d’une activité que l’établissement n’a pas cochée (fournisseurs, factures d’achat, avoirs fournisseur, inventaire d’ouverture sans « Revente d’articles »), liste ou fiche, sans la page ni le bandeau, sans appel au serveur ; le même écran d’un établissement qui l’a cochée s’affiche (correction 7, A3)', async () => {
    await t.aller('cferrand', { v: 'soc', t: 'roles', x: AUCUN_UUID });
    const reference = (await vue()).html;
    const activites = await page.evaluate(() => Object.fromEntries(Lire.ici('etablissements').filter(e => ['SPM', 'GUS', 'FDF'].includes(e.code)).map(e => [e.code, { revente: e.revente_articles, statut: e.statut }])));
    t.expect(activites.SPM && activites.SPM.revente === false && activites.GUS && activites.GUS.revente === false && activites.GUS.statut !== 'actif' && activites.FDF && activites.FDF.revente === true, 'SPM (ouvert) et GUS (fermé) n’ont pas coché « Revente d’articles », FDF l’a cochée (' + JSON.stringify(activites) + ')');
    const ECRANS = ['fournisseurs', 'achats', 'avf', 'inventaire'];
    for (const g of ['SPM', 'GUS']) {
      await t.aller('cferrand', { v: 'm', g, t: 'dash' });
      for (const ecran of ECRANS) {
        for (const x of [undefined, 'zz-fiche-absente', 'new']) {
          const route = x === undefined ? { v: 'm', g, t: ecran } : { v: 'm', g, t: ecran, x };
          t.expect(await t.sansAppel(async () => { await page.evaluate(r => go(r), route); }), g + ', « ' + ecran + (x ? ' » (' + x + ')' : ' »') + ' : la route s’ouvre sans appel au serveur');
          const v = await vue();
          t.expect(v.genre === 'introuvable' && v.titre === textes.introuvable && v.html === reference, g + ', « ' + ecran + (x ? ' » (' + x + ')' : ' »') + ' : la page « ' + textes.introuvable + ' », la même que celle d’une fiche absente (' + v.genre + ' ; ' + v.page.replace(/\s+/g, ' ').slice(0, 80) + ')');
          t.expect(!/Fournisseurs|Factures d’achat|Avoirs fournisseur|Inventaire d’ouverture|lecture seule|pas ouverte|Accès refusé/i.test(await t.texte('main')), g + ', « ' + ecran + ' » : rien de la page, ni bandeau, ni « pas ouverte »');
        }
      }
    }
    await t.aller('cferrand', { v: 'm', g: 'FDF', t: 'dash' });
    for (const ecran of ECRANS) {
      await page.evaluate(r => go(r), { v: 'm', g: 'FDF', t: ecran });
      const v = await vue();
      t.expect(v.genre === null && (await t.texte('main h1')).length > 0, 'FDF, « ' + ecran + ' » : la page s’affiche (' + v.genre + ' ; ' + (await t.texte('main h1')) + ')');
    }
  });

  await t.step('« Cette page n’est pas ouverte à votre compte. » : un écran de son espace que le compte n’ouvre pas', async () => {
    /* Le libellé de ses cas dit ce qu'est L. Ferrand (m4 de la revue) : il se lit dans la base, pas dans le test. */
    const ferrand = await page.evaluate(() => {
      const u = __piliqi.lire('users').find(x => x.name === 'L. Ferrand'), a = __piliqi.lire('affectations').filter(x => x.user_id === u.id);
      return { role: u.role_societe, selection: a.length > 0 && a.every(x => x.etablissement_id !== null) };
    });
    t.expect(ferrand.role === 'administrateur' && ferrand.selection, 'L. Ferrand est administratrice d’une sélection d’établissements, comme ses cas le disent (' + JSON.stringify(ferrand) + ')');
    const cas = [
      ['L. Ferrand (administratrice d’une sélection d’établissements) sur l’identité de la société', 'lferrand', { v: 'soc', t: 'id' }],
      ['L. Fontaine sur le journal d’audit, réservé au propriétaire', 'lfontaine', { v: 'soc', t: 'audit' }],
      ['L. Ferrand sur « Créer un établissement » (sans l’autorisation de la société)', 'lferrand', { v: 'soc', t: 'etabs', x: 'new' }],
    ];
    for (const [nom, cle, route] of cas) {
      await t.aller(cle, route);
      const v = await vue();
      t.expect(v.genre === 'pas-ouverte' && v.titre === textes.nonOuverte && v.alerte, nom + ' : la page « ' + textes.nonOuverte + ' » (' + v.genre + ' ; ' + v.titre + ')');
      t.expect(!/Accès refusé/i.test(v.page), nom + ' : aucun titre « Accès refusé »');
      t.expect(v.genre !== 'introuvable', nom + ' : jamais confondue avec « Page introuvable. »');
    }
    await t.aller('cferrand', { v: 'soc', t: 'audit' });
    const proprietaire = await vue();
    t.expect(proprietaire.genre === null, 'le propriétaire ouvre le journal d’audit : aucune des deux pages');
  });

  await t.step('une erreur du code d’un écran : « Écran indisponible », le texte du catalogue des messages (page.ecran_indisponible), sans le texte de l’erreur ni aucun détail, l’erreur inscrite à la console ; en clair et en sombre, à 1 280 et à 390 px (correction 7, A1)', async () => {
    t.expect(textes.indisponible === 'Écran indisponible', 'le catalogue des messages a « Écran indisponible » (' + textes.indisponible + ')');
    const MARQUE = 'garde en panne (essai du repli du rendu)';
    for (const [largeur, schema] of [[1280, 'light'], [1280, 'dark'], [390, 'light'], [390, 'dark']]) {
      const u = largeur === 1280 && schema === 'light' ? t : await ouvrir(process.argv[2], largeur, schema);
      await u.aller('cferrand', { v: 'soc', t: 'roles' });
      const avant = u.erreurs.length;
      const vu = await u.page.evaluate(marque => {
        const vrai = pgComptes;
        pgComptes = () => { throw new Error(marque); };
        try { render(); } finally { pgComptes = vrai; }
        const el = document.querySelector('main [data-page="indisponible"]'), titre = el ? el.querySelector('b') : null;
        const fond = getComputedStyle(document.body).backgroundColor, couleur = titre ? getComputedStyle(titre).color : '';
        return { present: !!el, alerte: !!el && el.getAttribute('role') === 'alert', main: document.querySelector('main').innerText.replace(/\s+/g, ' ').trim(), html: document.getElementById('app').outerHTML, visible: !!titre && titre.getBoundingClientRect().width > 0, deborde: document.documentElement.scrollWidth > window.innerWidth, fond, couleur };
      }, MARQUE);
      const nouvelles = u.erreurs.splice(avant);
      const lieu = largeur + ' px, ' + (schema === 'light' ? 'clair' : 'sombre');
      t.expect(vu.present && vu.alerte && vu.main === textes.indisponible && vu.visible && !vu.deborde && vu.couleur !== vu.fond, lieu + ' : « Écran indisponible » seul, lisible, sans débordement (' + JSON.stringify({ main: vu.main, deborde: vu.deborde, couleur: vu.couleur, fond: vu.fond }) + ')');
      t.expect(!vu.html.includes(MARQUE) && !vu.html.includes('Error'), lieu + ' : le texte de l’erreur n’est nulle part dans la page');
      t.expect(nouvelles.length === 1 && nouvelles[0].startsWith('console : ') && nouvelles[0].includes(MARQUE), lieu + ' : l’erreur est inscrite une fois à la console (' + JSON.stringify(nouvelles.map(e => e.split('\n')[0])) + ')');
      await u.page.evaluate(() => render());
      t.expect(!(await u.existe('main [data-page="indisponible"]')) && /Comptes/.test(await u.texte('main h1')), lieu + ' : l’écran revient au rendu suivant');
      if (u !== t) {
        t.erreurs.push(...u.erreurs.map(e => lieu + ' : ' + e));
        await u.fermer();
      }
    }
  });

  t.bilan();
  await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
