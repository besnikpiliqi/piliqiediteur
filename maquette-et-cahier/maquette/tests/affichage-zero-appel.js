// Les gestes d'affichage du module 1 n'appellent jamais le serveur (règle 8 du protocole) : pour chaque personne et chaque
// écran du module (Comptes, fiche d'un compte, Établissements, fiche, création, journal d'audit et sa fiche, équipe de
// chaque établissement), chaque contrôle visible dont le gestionnaire est marqué « affichage » est essayé une fois :
//  - un bouton du registre A est cliqué, un champ du registre I est rempli ;
//  - une case, un rond ou une liste qui déclenche un gestionnaire de changement (registre CH, par data-c ou par son nom
//    dans un formulaire) est changé ;
//  - ce qu'un geste fait apparaître (une fenêtre, l'étape suivante de l'assistant, un bouton qui n'apparaît qu'après une
//    case changée) est essayé à son tour, sans revenir en arrière, tant qu'il reste un contrôle jamais essayé.
// Après chaque essai, le compteur du serveur reste à zéro et aucune requête réseau ne part. Un contrôle marqué « ecrit »
// n'est jamais essayé ici : ses tests sont ceux de son geste.
// Chaque gestionnaire des registres A, CH, I et F est enveloppé d'un compteur qui garde sa marque. La liste des
// gestionnaires d'affichage du module 1 vient des marques : chaque A.x, CH.x, I.x ou F.x écrit « = affichage( » dans
// demo/app-m1.js et marqué « affichage » dans la page. Le test échoue si l'un d'eux n'a jamais été essayé.
// Usage : node tests/affichage-zero-appel.js piliqi-demo.html
const fs = require('fs');
const path = require('path');
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t;
  let requetes = 0;
  page.on('request', r => { if (!/^(file|data|blob|about):/.test(r.url())) requetes += 1; });

  /* Les gestionnaires d'affichage du module 1, d'après leurs marques : écrits « R.x = affichage( » dans app-m1.js. */
  const source = fs.readFileSync(path.join(__dirname, '..', 'demo', 'app-m1.js'), 'utf8');
  const ecritsAffichage = [...new Set([...source.matchAll(/^(A|CH|I|F)\.([A-Za-z0-9_$]+)\s*=\s*affichage\(/gm)].map(m => m[1] + '.' + m[2]))];
  const requis = await page.evaluate(liste => {
    const registres = { A, CH, I, F };
    return liste.filter(n => { const [r, k] = n.split('.'), m = marqueDe(registres[r][k]); return m !== null && m.mode === 'affichage'; });
  }, ecritsAffichage);
  t.expect(requis.length === ecritsAffichage.length && requis.length > 30, `les ${ecritsAffichage.length} gestionnaires écrits « = affichage( » dans app-m1.js sont marqués « affichage » dans la page (${requis.length})`);

  /* Chaque gestionnaire d'affichage, enveloppé d'un compteur qui garde sa marque (reprendreLaMarque). */
  await page.evaluate(() => {
    window.__essayes = {};
    const registres = { A, CH, I, F };
    for (const [r, R] of Object.entries(registres)) {
      for (const k of Object.keys(R)) {
        const fn = R[k], m = typeof fn === 'function' ? marqueDe(fn) : null;
        if (m === null || m.mode !== 'affichage') continue;
        R[k] = reprendreLaMarque(fn, function (...args) { window.__essayes[r + '.' + k] = (window.__essayes[r + '.' + k] || 0) + 1; return fn.apply(this, args); });
      }
    }
  });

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

  /**
   * Les contrôles d'affichage visibles de la page (#app et #modal), un par clé : « a:x » (bouton du registre A),
   * « i:x » (champ du registre I), « ch:… » (case, rond, liste ou champ dont le changement va au registre CH ; la clé dit
   * son data-c, ou son formulaire et son nom). Un contrôle dont le gestionnaire est marqué « ecrit » n'en fait jamais
   * partie. Chacun est repéré par la place de son élément dans la page (rang parmi « #app *, #modal * »).
   */
  const controles = () => page.evaluate(() => {
    const visible = e => (e.getClientRects().length > 0 || (e.labels && e.labels.length > 0 && e.labels[0].getClientRects().length > 0)) && !e.closest('[hidden]') && !e.disabled && !e.readOnly;
    const tous = [...document.querySelectorAll('#app *, #modal *')];
    const vus = new Map();
    /* La clé fine distingue, pour les suites, deux boutons du même gestionnaire par leurs données (un uuid compté pour un)
       et deux ronds d'un même groupe par leur valeur : l'étape 3 de l'assistant après l'étape 2, la saisie à la main
       après un établissement de la liste. */
    const fine = (cle, e) => {
      if (e.dataset.a) return cle + '|' + JSON.stringify(Object.entries(e.dataset).filter(([k]) => k !== 'a').map(([k, v]) => [k, /^[0-9a-f-]{36}$/.test(v) ? '*' : v.length > 40 ? '…' : v]));
      return e.type === 'radio' ? cle + '=' + e.value : cle;
    };
    const ajouter = (cle, e, type, dans) => { const f = fine(cle, e); if (!vus.has(f)) vus.set(f, { cle, cleFine: f, type, rang: tous.indexOf(e), fenetre: dans }); };
    for (const e of tous) {
      if (!visible(e)) continue;
      const dans = !!e.closest('#modal');
      if (e.dataset.a) {
        const m = typeof A[e.dataset.a] === 'function' ? marqueDe(A[e.dataset.a]) : null;
        if (m && m.mode === 'affichage') ajouter('a:' + e.dataset.a, e, 'clic', dans);
        continue;
      }
      if (e.dataset.i && /^(INPUT|TEXTAREA)$/.test(e.tagName) && /^(text|search|email|tel|textarea|)$/.test(e.type || '')) {
        const m = typeof I[e.dataset.i] === 'function' ? marqueDe(I[e.dataset.i]) : null;
        if (m && m.mode === 'affichage') ajouter('i:' + e.dataset.i, e, 'saisie', dans);
        continue;
      }
      const changeable = e.tagName === 'SELECT' || (e.tagName === 'INPUT' && /^(checkbox|radio|text|search|email|tel)$/.test(e.type)) || e.tagName === 'TEXTAREA';
      if (!changeable) continue;
      /* Un changement va au registre CH par le data-c de l'élément ou d'un parent, ou par son nom dans un formulaire du
         module 1 (f-m1…) : seuls ceux-là sont essayés, et jamais un CH marqué « ecrit ». */
      const porteur = e.closest('[data-c]');
      if (porteur) {
        const m = typeof CH[porteur.dataset.c] === 'function' ? marqueDe(CH[porteur.dataset.c]) : null;
        if (!m || m.mode !== 'affichage') continue;
      } else if (!(e.form && /^f-m1/.test(e.form.id))) continue;
      if (e.type === 'radio' && e.checked) continue;
      const cle = 'ch:' + (porteur ? porteur.dataset.c : (e.form && e.form.id ? e.form.id : '')) + '|' + (e.name || '') + '|' + (e.type || e.tagName.toLowerCase());
      ajouter(cle, e, 'changement', dans);
    }
    return [...vus.values()];
  });
  /** Essaie un contrôle : un clic, une saisie ou un changement, comme une personne. */
  const essayer = async (c, dit) => {
    const el = await page.evaluateHandle(rang => [...document.querySelectorAll('#app *, #modal *')][rang] || null, c.rang);
    if (!el.asElement()) { t.erreurs.push(`${dit} : le contrôle ${c.cle} a disparu`); return false; }
    /* Un menu « ⋯ » resté ouvert par l'essai d'avant se referme, comme quand la personne clique ailleurs (affichage seul). */
    await el.evaluate(x => document.querySelectorAll('details[open]').forEach(d => { if (!d.contains(x)) d.open = false; }));
    /* Un geste rangé dans un menu « ⋯ » fermé : la personne ouvre d'abord le menu (un geste d'affichage aussi). */
    const menuFerme = await el.evaluateHandle(e => { const d = e.closest('details:not([open])'); return d ? d.querySelector('summary') : null; });
    if (menuFerme.asElement()) { await menuFerme.asElement().click({ timeout: 4000 }).catch(() => undefined); await t.attendre(); }
    const e = el.asElement();
    const rate = err => { t.erreurs.push(`${dit} : « ${c.cle} » ne s'essaie pas (${err.message.split('\n')[0]})`); };
    if (c.type === 'clic') await e.click({ timeout: 4000 }).catch(rate);
    else if (c.type === 'saisie') await e.fill('a', { timeout: 4000 }).catch(rate);
    else {
      const sorte = await e.evaluate(x => (x.tagName === 'SELECT' ? 'liste' : /^(checkbox|radio)$/.test(x.type) ? 'case' : 'texte'));
      /* Une case ou un rond caché sous son étiquette (une tuile) se coche, comme le fait une personne, par l'étiquette. */
      if (sorte === 'case') { const cible = await e.evaluateHandle(x => (x.getClientRects().length > 0 && getComputedStyle(x).opacity !== '0' && x.offsetWidth > 1 ? x : (x.labels && x.labels[0]) || x)); await cible.asElement().click({ timeout: 4000 }).catch(rate); }
      else if (sorte === 'liste') await e.evaluate(x => { const autre = [...x.options].findIndex((o, i) => i !== x.selectedIndex && !o.disabled); if (autre >= 0) { x.selectedIndex = autre; x.dispatchEvent(new Event('change', { bubbles: true })); } });
      else { await e.fill('a', { timeout: 4000 }).catch(rate); await e.evaluate(x => x.dispatchEvent(new Event('change', { bubbles: true }))); }
    }
    await t.attendre(); await page.waitForTimeout(40);
    return true;
  };

  const essayees = new Set();
  let ecransLus = 0, gestes = 0, suites = 0;
  /** Essaie un contrôle et vérifie qu'il n'a rien demandé au serveur. */
  const essayerSansAppel = async (c, dit) => {
    await t.remettre();
    const avant = requetes, erreursAvant = t.erreurs.length;
    if (!(await essayer(c, dit))) return;
    const appels = await page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste));
    gestes += 1;
    essayees.add(c.cleFine);
    t.expect(appels.length === 0 && requetes === avant && t.erreurs.length === erreursAvant, `${dit} : « ${c.cle} »${c.fenetre ? ' (dans la fenêtre)' : ''} ne passe pas par le serveur (appels : ${appels.join(',') || 'aucun'}, requêtes : ${requetes - avant})`);
  };
  /**
   * Ce que l'essai a fait apparaître : chaque contrôle jamais essayé encore, essayé à son tour sans revenir en arrière ;
   * ceux de la fenêtre avant ceux de la page, les boutons qui ferment la fenêtre en dernier ; jusqu'à trois niveaux.
   */
  const ferme = c => /^a:(mclose|mclose-bg|m1fermerfenetre)$/.test(c.cle);
  /* Une suite ne va qu'aux gestionnaires du module 1 (et aux boutons qui ferment une fenêtre) : un changement par data-c
     ou dans un formulaire f-m1, un bouton ou un champ dont le gestionnaire est l'un des requis. */
  const duModule1 = c => (c.type === 'changement' && /^ch:(m1|f-m1)/.test(c.cle)) || requis.includes((c.type === 'clic' ? 'A.' : 'I.') + c.cle.slice(2)) || ferme(c);
  const suivre = async (dit, niveau) => {
    if (niveau > 6) return;
    /* Une fenêtre ouverte couvre la page : seuls ses contrôles se suivent. */
    const ouverte = await page.evaluate(() => document.querySelector('#modal').childElementCount > 0);
    const neufs = (await controles()).filter(c => !essayees.has(c.cleFine) && duModule1(c) && (!ouverte || c.fenetre)).sort((x, y) => Number(y.fenetre) - Number(x.fenetre) || Number(ferme(x)) - Number(ferme(y)));
    for (const c of neufs) {
      const encore = (await controles()).find(x => x.cleFine === c.cleFine);
      if (!encore || essayees.has(c.cleFine)) continue;
      /* Une suite n'essaie que ce qu'une personne peut atteindre là où elle est : un contrôle couvert (par une fenêtre, un
         menu, une bulle) attend un autre passage, depuis un écran tout juste affiché. */
      const libre = await page.evaluate(rang => {
        const el = [...document.querySelectorAll('#app *, #modal *')][rang];
        if (!el) return false;
        const cible = el.getClientRects().length > 0 && el.offsetWidth > 1 ? el : (el.labels && el.labels[0]) || el;
        cible.scrollIntoView({ block: 'center', inline: 'center' });
        const r = cible.getBoundingClientRect(), dessus = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        return !!dessus && (dessus === cible || cible.contains(dessus) || dessus.contains(cible));
      }, encore.rang);
      if (!libre) continue;
      suites += 1;
      await essayerSansAppel(encore, dit + ' › suite');
      await suivre(dit, niveau + 1);
    }
  };

  for (const cle of ['cferrand', 'shaddad', 'lferrand', 'lfontaine', 'hperrin']) {
    await t.step(`${cle} : les gestes d'affichage de chaque écran du module 1 n'appellent pas le serveur`, async () => {
      for (const route of await ecrans(cle)) {
        await afficher(route);
        ecransLus += 1;
        /* Un contrôle par gestionnaire et par écran (la clé simple), chacun depuis l'écran tout juste affiché. */
        const liste = [...new Map((await controles()).filter(c => !c.fenetre).map(c => [c.cle, c])).values()];
        const dit = `${cle} ${JSON.stringify(route).slice(0, 60)}`;
        for (const c of liste) {
          await afficher(route);
          const encore = (await controles()).find(x => x.cle === c.cle);
          if (!encore) { t.erreurs.push(`${dit} : le contrôle ${c.cle} a disparu`); continue; }
          await essayerSansAppel(encore, dit);
          await suivre(dit, 1);
        }
      }
    });
  }
  const essayes = await page.evaluate(() => window.__essayes);
  const manquants = requis.filter(n => !essayes[n]);
  t.expect(manquants.length === 0, `chaque gestionnaire d'affichage du module 1 a été essayé (${requis.length - manquants.length} sur ${requis.length}${manquants.length ? ' ; jamais essayés : ' + manquants.join(', ') : ''})`);
  t.expect(ecransLus > 40 && gestes > 150, `${ecransLus} écrans lus, ${gestes} gestes d'affichage essayés, dont ${suites} apparus après un autre`);
  console.log('gestionnaires d\'affichage du module 1 essayés : ' + requis.filter(n => essayes[n]).sort().join(' '));
  console.log('autres gestionnaires d\'affichage essayés : ' + Object.keys(essayes).filter(n => !requis.includes(n)).sort().join(' '));
  t.bilan();
  await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
