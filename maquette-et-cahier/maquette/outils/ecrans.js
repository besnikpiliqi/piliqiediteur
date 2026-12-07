// Dresse la liste de tous les écrans de la maquette en suivant le menu de chaque personne : espace, route, titre affiché,
// personnes qui y ont accès. Écrit ECRANS.md et les trois galeries. Avec un dossier en 3e argument, capture aussi chaque écran
// en PNG (ordinateur 1440 px pour tous, téléphone 390 px pour l’établissement) ; outils/en-webp.py les convertit ensuite.
//   node outils/ecrans.js piliqi-demo.html ..  [dossier-png]
// (le 2e argument est le dossier maquette-et-cahier, où sont écrits ECRANS.md et modeles/GALERIE-*.md)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [file, racine, pngdir] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + path.resolve(file)); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const res = await page.evaluate(() => {
    const vue = (per, r) => {
      S.per = per; S.route[per] = r; S.tourOpen = false; if (typeof closeModal === 'function') closeModal(); render();
      const m = document.querySelector('main') || document.querySelector('#main'); const h = m && m.querySelector('h1');
      const nav = [...document.querySelectorAll('button.ni[data-r]')].map(x => x.getAttribute('data-r'));
      let titre = h ? h.textContent.replace(/\s+/g, ' ').trim() : '';
      const refus = titre === 'Accès refusé' || /indisponible/.test(titre);
      const XL = { reg: 'Registre des objets', lp: 'Livre de police', dep: 'Dépôt-vente', marge: 'TVA sur marge' };
      if (!refus && r.v === 'dos') { const tb = (dosTabs(r.d) || []).find(x => x.k === r.t); titre = ((DOS[r.d] || {}).court || titre) + ' · ' + (tb ? tb.l : r.t); }
      if (!refus && r.x && XL[r.x]) titre += ' · ' + XL[r.x];
      if (!refus && r.v === 'm' && r.g) titre += ' · établissement ' + r.g;
      return { titre, refus, nav };
    };
    const espace = (r, per) => r.v === 'm' ? 'etablissement' : PER[per].sp === 'cab' ? 'cabinet' : 'societe';
    const ecrans = new Map();
    const noter = (per, rs, t) => { const e = ecrans.get(rs) || { route: rs, titre: '', ok: [], non: [], esp: espace(JSON.parse(rs), per) }; if (t.refus) { if (!e.non.includes(per)) e.non.push(per); } else { if (!e.ok.includes(per)) e.ok.push(per); e.titre = e.titre || t.titre; } ecrans.set(rs, e); };
    const departs = per => { const p = PER[per]; if (p.sp === 'cab') { const L = [{ v: 'home' }]; for (const d of DLIST) for (const tb of dosTabs(d)) L.push({ v: 'dos', d, t: tb.k }); for (const d of ['0641', '0655', '0633']) for (const x of ['reg', 'lp', 'dep', 'marge']) L.push({ v: 'dos', d, t: 'stock', x }); return L; }
      const L = [{ v: 'acc' }]; for (const x of ['reg', 'lp', 'dep', 'marge']) L.push({ v: 'fin', t: 'stock', x }); return L; };
    for (const per of Object.keys(PER)) {
      const file = departs(per).map(r => JSON.stringify(r)), vus = new Set();
      while (file.length && vus.size < 400) {
        const rs = file.shift(); if (vus.has(rs)) continue; vus.add(rs);
        const t = vue(per, JSON.parse(rs)); noter(per, rs, t);
        for (const n of t.nav) if (!vus.has(n)) file.push(n);
      }
    }
    for (const t of ['devis', 'factures', 'avoirs', 'paiements', 'produits', 'services', 'fournisseurs', 'achats', 'clients']) { const rs = JSON.stringify({ v: 'm', g: 'MTR', t, x: 'new' }); noter('hperrin', rs, vue('hperrin', JSON.parse(rs))); }
    return { personnes: Object.keys(PER).map(k => [k, PER[k].n, PER[k].r, PER[k].sp]), ecrans: [...ecrans.values()].filter(e => e.ok.length) };
  });
  const ESP = [['etablissement', 'Espace établissement', 'app'], ['societe', 'Espace société', 'societe'], ['cabinet', 'Espace cabinet', 'cabinet']];
  const slug = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 50) || 'ecran';
  let n = 0;
  for (const [esp] of ESP) for (const e of res.ecrans.filter(x => x.esp === esp)) {
    n++; e.num = String(n).padStart(3, '0'); e.per = e.ok[0];
    e.nom = `${e.num}-${slug(e.titre)}`; e.img = `modeles/ecrans/${esp}/${e.nom}.webp`; e.tel = esp === 'etablissement' ? `modeles/ecrans/telephone/${e.nom}.webp` : '';
  }
  if (pngdir) {
    const tel = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    tel.on('pageerror', e => errs.push('téléphone : ' + e.message));
    for (const p of [page, tel]) { await p.goto('file://' + path.resolve(file)); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(400); }
    for (const e of res.ecrans.filter(x => x.num)) {
      for (const [p, cible] of [[page, e.img], [tel, e.tel]]) {
        if (!cible) continue;
        await p.evaluate(([per, r]) => { S.per = per; S.route[per] = JSON.parse(r); S.tourOpen = false; if (typeof closeModal === 'function') closeModal(); render(); window.scrollTo(0, 0); }, [e.per, e.route]);
        await p.waitForTimeout(120);
        const out = path.join(pngdir, cible.replace(/\.webp$/, '.png')); fs.mkdirSync(path.dirname(out), { recursive: true });
        await p.screenshot({ path: out, fullPage: true });
      }
    }
  }
  const P = Object.fromEntries(res.personnes.map(p => [p[0], p]));
  const cap = e => `node outils/capture.js piliqi-demo.html ${e.per} '${e.route}' ecran.png 1440 clair pleine`;
  const L = ['# Les écrans de la maquette', '',
    `${res.ecrans.filter(e => e.num).length} écrans, dans l’ordre des menus, trouvés en suivant le menu de chaque personne (liste produite par \`maquette/outils/ecrans.js\`). Chaque écran a son image dans \`modeles/ecrans/\` : c’est le modèle à reproduire. Les galeries montrent les images à la suite : [établissement](modeles/GALERIE-etablissement.md), [société](modeles/GALERIE-societe.md), [cabinet](modeles/GALERIE-cabinet.md).`, '',
    'Pour revoir un écran en direct, ou à une autre taille, depuis `maquette/` :', '', '```bash', "node outils/capture.js piliqi-demo.html <personne> '<route>' ecran.png 1440 clair pleine", '```', '',
    'La colonne « Accès » liste les personnes à qui l’écran s’ouvre. Aux autres, il affiche « Accès refusé » ou n’apparaît pas dans leur menu.', '',
    '## Les personnes', '', '| Clé | Nom | Rôle | Espace |', '| --- | --- | --- | --- |', ...res.personnes.map(p => `| \`${p[0]}\` | ${p[1]} | ${p[2]} | ${({ cab: 'cabinet', soc: 'société et établissements' })[p[3]] || p[3]} |`), ''];
  for (const [esp, titre, pan] of ESP) {
    const E = res.ecrans.filter(e => e.esp === esp && e.num);
    L.push(`## ${titre} (panneau \`${pan}\` de PILIQI) · ${E.length} écrans`, '', '| N° | Titre affiché | Image | Personne | Route | Accès |', '| --- | --- | --- | --- | --- | --- |',
      ...E.map(e => `| ${e.num} | ${e.titre || '(sans titre)'} | [ordinateur](${e.img})${e.tel ? ` · [téléphone](${e.tel})` : ''} | \`${e.per}\` | \`${e.route}\` | ${e.ok.join(', ')} |`), '');
    const G = [`# Galerie · ${titre}`, '', `Version 31 de la maquette, ${E.length} écrans${esp === 'etablissement' ? ', sur ordinateur (1440 px) et sur téléphone (390 px)' : ', sur ordinateur (1440 px)'}. Chaque image est le modèle à reproduire dans le panneau \`${pan}\` de PILIQI. La liste complète, avec les routes, est dans [ECRANS.md](../ECRANS.md).`, ''];
    for (const e of E) G.push(`## ${e.num} · ${e.titre || '(sans titre)'}`, '', `Vu par ${P[e.per][1]} (${P[e.per][2]}) · route \`${e.route}\``, '', `<img src="${e.img.replace(/^modeles\//, '')}" width="760" alt="${e.titre}">${e.tel ? ` <img src="${e.tel.replace(/^modeles\//, '')}" width="220" alt="${e.titre}, sur téléphone">` : ''}`, '');
    fs.mkdirSync(path.join(racine, 'modeles'), { recursive: true });
    fs.writeFileSync(path.join(racine, 'modeles', `GALERIE-${esp}.md`), G.join('\n'));
  }
  fs.writeFileSync(path.join(racine, 'ECRANS.md'), L.join('\n'));
  console.log(res.ecrans.filter(e => e.num).length + ' écrans' + (errs.length ? ' · erreurs : ' + errs.slice(0, 5).join(' | ') : ' · aucune erreur'));
  await b.close();
})();
