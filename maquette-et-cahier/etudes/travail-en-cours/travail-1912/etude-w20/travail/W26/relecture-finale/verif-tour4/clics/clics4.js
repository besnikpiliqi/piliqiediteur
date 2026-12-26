// Clics réels dans publie-tout (vérification indépendante du tour 4 du lot W26) : un contexte neuf par cas, clics à la
// souris de Playwright (sans clic forcé ni clic en JS). Relevés : adresse, rôle « Qui regarde », « Autre exemple », bulle,
// fenêtre ouverte, documents chargés après le premier, réponses HTTP >= 400, erreurs JS. Lecture seule.
//   node clics4.js <port> <essai.html|page.html> <cas.json> <sortie.json>
const { chromium } = require('playwright');
const fs = require('fs');
const [PORT, PAGE, CAS, SORTIE] = process.argv.slice(2);
const BASE = 'http://127.0.0.1:' + PORT + '/';
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const cas = JSON.parse(fs.readFileSync(CAS, 'utf8'));
const idx = {}, nom = {};
for (const [nn, p] of Object.entries(man.parties)) p.pages.forEach((x, i) => { idx[nn + ':' + x[0]] = i; nom['#p-' + nn + '-' + i] = nn + ':' + x[0]; });
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/ /g, '\\s*');
const etat = () => {
  const vis = e => !!e && !e.closest('[hidden]') && (e.offsetParent !== null || e.getClientRects().length > 0);
  const a = document.querySelector('#qr-bande .qr-autre'), b = document.getElementById('charge');
  return { hash: location.hash, chemin: location.pathname, role: (document.getElementById('qr-role') || {}).value || null,
    autre: a ? a.textContent.trim().slice(0, 100) : null, bulle: b ? b.textContent.trim() : '',
    fenetre: [...document.querySelectorAll('[role=dialog]')].some(vis) };
};
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const [code, nn, page, etapes, attendu] of cas) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const pg = await ctx.newPage();
    const errs = [], http = [], docs = [];
    pg.on('pageerror', e => errs.push(e.message));
    pg.on('response', r => { if (r.status() >= 400) http.push(r.status() + ' ' + r.url().replace(BASE, '/')); });
    pg.on('request', r => { if (r.resourceType() === 'document') docs.push(r.url().replace(BASE, '/')); });
    const i = idx[nn + ':' + page];
    if (i === undefined) { out.push({ code, page: nn + ':' + page, erreur: 'page absente du manifeste' }); await ctx.close(); continue; }
    const dep = '#p-' + nn + '-' + i;
    await pg.goto(BASE + PAGE + dep);
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(500);
    const nDocs = docs.length;
    const avant = await pg.evaluate(etat);
    const traces = [];
    let ok = true;
    for (const et of etapes) {
      if (et[0] === 'voile') {
        const pt = await pg.evaluate(() => {
          const vis = e => !!e && !e.closest('[hidden]') && e.getClientRects().length > 0;
          const v = [...document.querySelectorAll('.voile,.ov,.pile-m__voile')].find(x => vis(x) && x.querySelector('[role=dialog]'));
          if (!v) return null;
          const rv = v.getBoundingClientRect(), rd = v.querySelector('[role=dialog]').getBoundingClientRect();
          for (const [x, y] of [[rv.left + 6, rv.top + 6], [rv.right - 6, rv.bottom - 6], [rv.left + 6, rv.bottom - 6], [rv.right - 6, rv.top + 6]]) {
            if (x >= rd.left && x <= rd.right && y >= rd.top && y <= rd.bottom) continue;
            const h = document.elementFromPoint(x, y);
            return { x, y, cible: h === v ? 'le voile' : (h ? h.tagName + '.' + h.className : null) };
          }
          return null;
        });
        if (!pt) { traces.push('voile introuvable'); ok = false; break; }
        await pg.mouse.click(pt.x, pt.y);
        await pg.waitForTimeout(500);
        traces.push('voile cliqué en ' + Math.round(pt.x) + ',' + Math.round(pt.y) + ' (' + pt.cible + ') ; fenêtre ouverte après : ' + (await pg.evaluate(etat)).fenetre);
      } else {
        const [, sel, texte, n] = et;
        let loc = pg.locator(sel);
        if (texte) loc = loc.filter({ hasText: new RegExp('^\\s*' + esc(texte) + '\\s*$') });
        const nb = await loc.count();
        if (nb <= n) { traces.push('élément introuvable : ' + sel + ' « ' + texte + ' » (' + nb + ')'); ok = false; break; }
        const el = loc.nth(n);
        const info = await el.evaluate(e => (e.tagName + ' « ' + e.textContent.trim().replace(/\s+/g, ' ').slice(0, 50) + ' » href=' + e.getAttribute('href') + ' essai=' + e.getAttribute('data-essai')));
        try { await el.scrollIntoViewIfNeeded({ timeout: 3000 }); await el.click({ timeout: 4000 }); traces.push('clic ok : ' + info); }
        catch (e) { traces.push('clic impossible : ' + info + ' : ' + e.message.split('\n')[0]); ok = false; break; }
        await pg.waitForTimeout(1200);
      }
    }
    const apres = await pg.evaluate(etat);
    out.push({ code, depart: nn + ':' + page, attendu, etapes: traces, clic_abouti: ok,
      arrivee: apres.hash === dep ? 'MÊME ADRESSE' : (nom[apres.hash] || apres.chemin + apres.hash), chemin: apres.chemin,
      role_avant: avant.role, role_apres: apres.role, autre_exemple: apres.autre, bulle: apres.bulle,
      fenetre_avant: avant.fenetre, fenetre_apres: apres.fenetre, documents_charges: docs.slice(nDocs), http_4xx_5xx: http, erreurs_js: errs });
    await ctx.close();
  }
  fs.writeFileSync(SORTIE, JSON.stringify(out, null, 1));
  for (const o of out) console.log(JSON.stringify(o));
  await b.close();
})();
