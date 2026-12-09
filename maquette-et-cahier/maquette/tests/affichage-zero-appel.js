// Les gestes d'affichage du module 1 n'appellent jamais le serveur (règle 8 du protocole) : pour chaque personne et chaque
// écran du module (Comptes, fiche d'un compte, Établissements, fiche, création, journal d'audit et sa fiche, équipe de
// chaque établissement), chaque contrôle visible dont le gestionnaire est marqué « affichage » (registre A) est cliqué
// une fois, et chaque champ à gestionnaire d'affichage (registre I) est rempli ; le compteur du serveur reste à zéro et
// aucune requête réseau ne part. Un contrôle marqué « ecrit » n'est jamais cliqué ici : ses tests sont ceux de son geste.
// La liste des gestionnaires d'affichage essayés est affichée, et le test exige qu'il y en ait beaucoup (un test qui ne
// clique rien échoue).
// Usage : node tests/affichage-zero-appel.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t;
  let requetes = 0;
  page.on('request', r => { if (!/^(file|data|blob|about):/.test(r.url())) requetes += 1; });
  /** Les écrans lus par une personne, comme dans m1-mobile : les routes du module 1 qu'elle ouvre. */
  const ecrans = async cle => {
    await t.aller(cle, { v: 'acc' });
    return page.evaluate(() => {
      const r = [{ v: 'acc' }], role = qui().role;
      if (['prop', 'admin', 'adminp'].includes(role)) {
        r.push({ v: 'soc', t: 'roles' }, { v: 'soc', t: 'etabs' }, { v: 'soc', t: 'etabs', x: 'new' });
        Lire.ici('users').forEach(u => r.push({ v: 'soc', t: 'roles', x: u.uuid }));
        Lire.ici('etablissements').forEach(e => r.push({ v: 'soc', t: 'etabs', x: e.uuid }));
      }
      if (role === 'prop') {
        r.push({ v: 'soc', t: 'audit' });
        Lire.ici('journal_audit').slice(0, 3).forEach(j => r.push({ v: 'soc', t: 'audit', x: j.uuid }));
      }
      Lire.ici('etablissements').forEach(e => r.push({ v: 'm', g: e.code, t: 'equipe' }));
      return r;
    });
  };
  /** Affiche un écran par le geste d'affichage de la page (aucun appel au serveur), la fenêtre et les menus fermés. */
  const afficher = async route => { await page.evaluate(r => { closeModal(); closePop(); __piliqi.aller(r); }, route); await t.attendre(); };
  /** Les contrôles d'affichage visibles de l'écran : un par gestionnaire distinct marqué « affichage » (A pour les clics, I pour les champs). */
  const controles = () => page.evaluate(() => {
    const visible = e => e.getClientRects().length > 0 && !e.closest('[hidden]') && !e.disabled;
    const vus = new Map();
    document.querySelectorAll('#app [data-a]').forEach(e => {
      const a = e.dataset.a, m = typeof A[a] === 'function' ? marqueDe(A[a]) : null;
      if (m && m.mode === 'affichage' && visible(e) && !vus.has('a:' + a)) vus.set('a:' + a, { type: 'a', nom: a, rang: [...document.querySelectorAll(`#app [data-a="${a}"]`)].indexOf(e) });
    });
    document.querySelectorAll('#app [data-i]').forEach(e => {
      const i = e.dataset.i, m = typeof I[i] === 'function' ? marqueDe(I[i]) : null;
      if (m && m.mode === 'affichage' && visible(e) && /^(text|search|)$/.test(e.type || '') && !vus.has('i:' + i)) vus.set('i:' + i, { type: 'i', nom: i, rang: [...document.querySelectorAll(`#app [data-i="${i}"]`)].indexOf(e) });
    });
    return [...vus.values()];
  });
  const trouves = new Map();
  let ecransLus = 0, gestes = 0;
  for (const cle of ['cferrand', 'shaddad', 'lferrand', 'lfontaine', 'hperrin']) {
    await t.step(`${cle} : les gestes d'affichage de chaque écran du module 1 n'appellent pas le serveur`, async () => {
      for (const route of await ecrans(cle)) {
        await afficher(route);
        ecransLus += 1;
        const liste = await controles();
        for (const c of liste) {
          await afficher(route);
          await t.remettre();
          const avant = requetes, erreursAvant = t.erreurs.length;
          const sel = c.type === 'a' ? `#app [data-a="${c.nom}"]` : `#app [data-i="${c.nom}"]`;
          const el = (await page.$$(sel))[c.rang];
          const dit = `${cle} ${JSON.stringify(route).slice(0, 60)}`;
          if (!el) { t.erreurs.push(`${dit} : le contrôle ${c.nom} a disparu`); continue; }
          /* Un geste rangé dans un menu « ⋯ » fermé : la personne ouvre d'abord le menu (un geste d'affichage aussi). */
          const menuFerme = await el.evaluateHandle(e => { const d = e.closest('details:not([open])'); return d ? d.querySelector('summary') : null; });
          if (menuFerme.asElement()) { await menuFerme.asElement().click({ timeout: 4000 }).catch(() => undefined); await t.attendre(); }
          if (c.type === 'a') await el.click({ timeout: 4000 }).catch(e => { t.erreurs.push(`${dit} : « ${c.nom} » ne se clique pas (${e.message.split('\n')[0]})`); });
          else await el.fill('a', { timeout: 4000 }).catch(e => { t.erreurs.push(`${dit} : « ${c.nom} » ne se remplit pas (${e.message.split('\n')[0]})`); });
          await t.attendre(); await page.waitForTimeout(40);
          const appels = await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste));
          gestes += 1;
          trouves.set(c.type + ':' + c.nom, (trouves.get(c.type + ':' + c.nom) || 0) + 1);
          t.expect(appels.length === 0 && requetes === avant && t.erreurs.length === erreursAvant, `${dit} : « ${c.nom} » ne passe pas par le serveur (appels : ${appels.join(',') || 'aucun'}, requêtes : ${requetes - avant})`);
        }
      }
    });
  }
  t.expect(ecransLus > 40 && gestes > 150 && trouves.size > 10, `${ecransLus} écrans lus, ${gestes} gestes d'affichage cliqués, ${trouves.size} gestionnaires distincts`);
  console.log('gestionnaires d\'affichage essayés : ' + [...trouves.keys()].sort().join(' '));
  t.bilan();
  await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
