// Une page par compte de la maquette : son rôle, ses droits (tels que la maquette les calcule), son menu exact dans l'ordre,
// chaque écran tel que ce compte le voit, et les écrans qui lui sont refusés. Écrit COMPTES.md et modeles/comptes/<clé>.md.
// À lancer après outils/ecrans.js (il relit ECRANS.md pour réutiliser une image quand l'écran est identique).
//   node outils/comptes.js piliqi-demo.html .. [dossier-png]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [file, racine, pngdir] = process.argv.slice(2);
  const canon = fs.readFileSync(path.join(racine, 'ECRANS.md'), 'utf-8').split('\n').map(l => l.match(/^\| (\d{3}) \| (.*?) \| \[ordinateur\]\(([^)]+)\).*? \| `([a-z]+)` \| `(\{.*?\})` \|/)).filter(Boolean)
    .map(m => ({ num: m[1], titre: m[2], img: m[3], per: m[4], route: m[5] }));
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + path.resolve(file)); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const res = await page.evaluate(canon => {
    const vue = (per, r) => {
      S.per = per; S.route[per] = r; S.tourOpen = false; if (typeof closeModal === 'function') closeModal(); render();
      const m = document.querySelector('main') || document.querySelector('#main'); const h = m && m.querySelector('h1');
      const titre = h ? h.textContent.replace(/\s+/g, ' ').trim() : '';
      const menu = []; let grp = '';
      for (const x of document.querySelectorAll('.ng, button.ni[data-r]')) { if (x.matches('.ng')) grp = x.textContent.trim(); else menu.push({ grp, lab: (x.querySelector('.nl') || x).textContent.trim(), r: x.getAttribute('data-r') }); }
      // signature de structure : intertitres, boutons, colonnes, champs ; sans chiffres ni noms (les données changent d'une société à l'autre)
      let sig = m ? [...m.querySelectorAll('h2,h3,h4,button,th,label,legend,[role=tab]')].filter(x => x.offsetParent !== null).map(x => x.tagName + ':' + x.textContent.replace(/\s+/g, ' ').trim()).join('|') : '';
      for (const k of Object.keys(PER)) sig = sig.split(PER[k].n).join('¤');
      for (const k of Object.keys(DOS)) { if (DOS[k].nom) sig = sig.split(DOS[k].nom).join('§'); if (DOS[k].court) sig = sig.split(DOS[k].court).join('§'); }
      sig = sig.replace(/\d[\d\s.,]*/g, '#');
      return { titre, refus: titre === 'Accès refusé' || /indisponible/.test(titre), txt: sig, menu };
    };
    const ref = {}; for (const c of canon) ref[c.route] = vue(c.per, JSON.parse(c.route)).txt;
    const RKL = Object.fromEntries(RK);
    const out = [];
    for (const per of Object.keys(PER)) {
      const p = PER[per], o = { per, nom: p.n, role: p.r, sp: p.sp, menus: [], ecrans: [], refus: [], droits: [] };
      S.per = per;
      if (p.sp === 'cab') {
        const R = (RIGHTS[per] || {}); o.droits.push(['Droits au cabinet (2 = modifier, 1 = consulter)', RK.map(([k, l]) => l + ' : ' + (R[k] === 2 ? 'modifier' : R[k] === 1 ? 'consulter' : 'non')).join(' · ')]);
      } else {
        const sc = scope();
        o.droits.push(['Rôle dans la société', sc.lab + (sc.mgs ? ' (établissements : ' + sc.mgs.join(', ') + ')' : '')]);
        o.droits.push(['Société', 'finances : ' + (sc.fin ? 'oui' : 'non') + ' · TVA : ' + (sc.tva ? 'oui' : 'non') + ' · page Cabinet comptable : ' + (sc.cab ? 'oui' : 'non') + ' · donner son accord : ' + (sc.accord ? 'oui' : 'non') + ' · charges : ' + ({ all: 'toutes', etab: 'celles de ses établissements', own: 'les siennes' }[sc.chg] || 'non') + ' · stock : ' + ({ all: 'tous les établissements', etab: 'ses établissements' }[sc.stock] || 'non')]);
      }
      const depart = p.sp === 'cab' ? { v: 'home' } : { v: 'acc' };
      const t0 = vue(per, depart); o.menus.push({ ou: p.sp === 'cab' ? 'Menu du cabinet' : 'Menu de la société', items: t0.menu });
      const etabs = [...new Set(t0.menu.map(x => JSON.parse(x.r)).filter(r => r.v === 'm' && r.g).map(r => r.g))];
      // le propriétaire et les administrateurs entrent dans un établissement par « Mes établissements » (menu du compte), pas par le menu de gauche
      if (p.sp !== 'cab' && !etabs.length) for (const g of ((p.mgs && p.mgs.length) ? p.mgs : etablissementsDe(p.d).map(m => m[0]))) if (!vue(per, { v: 'm', g, t: 'dash' }).refus) etabs.push(g);
      o.etabs = etabs.slice();
      for (const g of etabs.slice(0, 1)) {
        const t = vue(per, { v: 'm', g, t: 'dash' });
        if (!t.refus) o.menus.push({ ou: 'Menu de l’établissement ' + g, items: t.menu.filter(x => JSON.parse(x.r).v === 'm') });
        try { const D = droitsEtab(p.d, g); const L = { vente: 'vendre (caisse, factures)', toutes: 'voir les documents de toute l’équipe', remise: 'accorder des remises', contre: 'contre-passer un paiement', achats: 'voir et saisir les achats', valideAchats: 'valider les factures d’achat', params: 'régler les paramètres de l’établissement', equipe: 'créer des comptes dans l’équipe', equipeVoit: 'voir l’équipe', nommer: 'nommer les responsables', redonne: 'redonner un accès', graph: 'voir les graphiques du tableau de bord', dl: 'télécharger les documents', charges: 'ajouter les charges de l’établissement', cloture: 'clôturer la caisse', archive: 'archiver' };
          o.droits.push(['Dans l’établissement ' + g, Object.entries(L).map(([k, l]) => (D[k] ? '✓ ' : '✗ ') + l).join(' · ')]); } catch (e) { }
      }
      o.menus = o.menus.filter((M, i) => o.menus.findIndex(N => JSON.stringify(N.items.map(x => x.r)) === JSON.stringify(M.items.map(x => x.r))) === i);
      if (o.menus.length && o.menus[0].items.length && o.menus[0].items.every(x => JSON.parse(x.r).v === 'm')) o.menus[0].ou = 'Menu de l’établissement ' + JSON.parse(o.menus[0].items[0].r).g;
      const vus = new Set();
      for (const M of o.menus) for (const x of M.items) {
        if (vus.has(x.r)) continue; vus.add(x.r);
        const t = vue(per, JSON.parse(x.r)); if (t.refus) continue;
        // l'écran de la galerie : la même route, sinon le même écran dans un autre établissement (même v, t, x)
        const rx = JSON.parse(x.r), cle = r => JSON.stringify([r.v, r.t || '', r.x || '', r.v === 'm' ? '' : (r.d || '')]);
        const c = canon.find(c => c.route === x.r) || canon.find(c => cle(JSON.parse(c.route)) === cle(rx));
        o.ecrans.push({ ou: M.ou, grp: x.grp, lab: x.lab, titre: t.titre, r: x.r, meme: c && ref[c.route] === t.txt ? c : null, canon: c || null });
      }
      // écrans refusés : chaque écran de son espace, ramené à son établissement pour l’établissement
      const types = new Set();
      for (const c of canon) {
        const r = JSON.parse(c.route);
        if (p.sp === 'cab' ? PER[c.per].sp !== 'cab' : PER[c.per].sp === 'cab') continue;
        if (r.v === 'm') { if (!etabs.length || r.x) continue; const k = r.t; if (types.has(k)) continue; types.add(k); const rr = { v: 'm', g: etabs[0], t: r.t }; if (vue(per, rr).refus) o.refus.push(c.titre.replace(/ · établissement .*/, '') + ' (établissement)'); continue; }
        if (vue(per, r).refus) o.refus.push(c.titre);
      }
      out.push(o);
    }
    return out;
  }, canon);
  const slug = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 50) || 'ecran';
  let propres = 0;
  for (const o of res) { let n = 0; for (const e of o.ecrans) { n++; if (!e.meme) { e.img = `modeles/comptes/${o.per}/${String(n).padStart(2, '0')}-${slug(e.titre)}.webp`; propres++; } else e.img = e.meme.img; } }
  if (pngdir) {
    for (const o of res) for (const e of o.ecrans) if (!e.meme) {
      await page.evaluate(([per, r]) => { S.per = per; S.route[per] = JSON.parse(r); S.tourOpen = false; if (typeof closeModal === 'function') closeModal(); render(); window.scrollTo(0, 0); }, [o.per, e.r]);
      await page.waitForTimeout(100);
      const out = path.join(pngdir, e.img.replace(/\.webp$/, '.png')); fs.mkdirSync(path.dirname(out), { recursive: true });
      await page.screenshot({ path: out, fullPage: true });
    }
  }
  const ESP = { cab: 'cabinet', soc: 'société et établissements' };
  fs.mkdirSync(path.join(racine, 'modeles', 'comptes'), { recursive: true });
  for (const o of res) {
    const L = [`# ${o.nom} · ${o.role}`, '', `Compte \`${o.per}\` de la maquette · espace ${ESP[o.sp] || o.sp}. Dans la maquette : « Qui regarde » → ${o.nom}.`, '', '## Ses droits', '', 'Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsEtab()` dans `app-etab.js` pour la société et les établissements).', ''];
    for (const [k, v] of o.droits) L.push(`- **${k}** : ${v}`);
    L.push('', '## Son menu, dans l’ordre', '');
    if (o.etabs && o.etabs.length > 1) L.push(`Il a accès à ${o.etabs.length} établissements (${o.etabs.join(', ')}). Le menu et les écrans d’établissement ci-dessous sont ceux du premier, ${o.etabs[0]} ; les autres sont pareils, avec leurs propres données.`, '');
    for (const M of o.menus) { L.push(`**${M.ou}**`, ''); let g = null; for (const x of M.items) { if (x.grp !== g) { g = x.grp; if (g) L.push(`- *${g}*`); } L.push(`${g ? '  ' : ''}- ${x.lab}`); } L.push(''); }
    L.push('## Ses écrans, tels qu’il les voit', '', 'Quand l’écran est identique pour toutes les personnes qui y ont accès, l’image est celle de la galerie (son numéro est indiqué). Quand ce compte voit autre chose (son nom, ses seuls documents, des boutons en moins…), l’image est la sienne.', '');
    for (const e of o.ecrans) {
      const rel = e.img.startsWith('modeles/comptes/') ? e.img.replace(`modeles/comptes/`, '') : '../' + e.img.replace(/^modeles\//, '');
      L.push(`### ${e.lab}${e.titre && e.titre !== e.lab ? ' — ' + e.titre : ''}`, '', `${e.ou}${e.grp ? ' › ' + e.grp : ''} · route \`${e.r}\` · ${e.meme ? 'identique à l’écran ' + e.meme.num + ' de la galerie' : e.canon ? '**vue propre à ce compte** (comparer avec l’écran ' + e.canon.num + ')' : '**vue propre à ce compte**'}`, '', `<img src="${rel}" width="760" alt="${e.titre}">`, '');
    }
    L.push('## Ce qui lui est refusé', '', o.refus.length ? 'Ces écrans affichent « Accès refusé » pour ce compte, et n’apparaissent pas dans son menu : ' + [...new Set(o.refus)].join(' · ') + '.' : 'Rien, dans son espace.', '');
    fs.writeFileSync(path.join(racine, 'modeles', 'comptes', o.per + '.md'), L.join('\n'));
  }
  const T = ['| Compte | Nom | Rôle | Espace | Menu (entrées) | Vues propres | Refusés | Page |', '| --- | --- | --- | --- | --- | --- | --- | --- |',
    ...res.map(o => `| \`${o.per}\` | ${o.nom} | ${o.role} | ${ESP[o.sp] || o.sp} | ${o.menus.reduce((s, M) => s + M.items.length, 0)} | ${o.ecrans.filter(e => !e.meme).length} | ${new Set(o.refus).size} | [ouvrir](modeles/comptes/${o.per}.md) |`)];
  fs.writeFileSync(path.join(racine, 'modeles', 'comptes', '_tableau.md'), T.join('\n') + '\n');
  console.log(res.length + ' comptes · ' + propres + ' vues propres à capturer' + (errs.length ? ' · erreurs : ' + errs.slice(0, 5).join(' | ') : ' · aucune erreur'));
  await b.close();
})();
