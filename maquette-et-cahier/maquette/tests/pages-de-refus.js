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
  const textes = await page.evaluate(() => ({ introuvable: Messages.texte('page.introuvable', {}), nonOuverte: Messages.texte('page.pas_ouverte', {}) }));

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

  await t.step('« Cette page n’est pas ouverte à votre compte. » : un écran de son espace que le compte n’ouvre pas', async () => {
    const cas = [
      ['L. Ferrand (responsable d’un établissement) sur l’identité de la société', 'lferrand', { v: 'soc', t: 'id' }],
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

  t.bilan();
  await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
