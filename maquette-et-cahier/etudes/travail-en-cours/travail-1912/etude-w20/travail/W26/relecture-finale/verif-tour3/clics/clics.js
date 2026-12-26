// Clics réels dans publie-tout (vérification indépendante W26) : lecture seule, aucun clic forcé ni en JS.
const { chromium } = require('playwright');
const fs = require('fs');
const D = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour3/clics/';
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const cas = JSON.parse(fs.readFileSync(D + 'cas.json', 'utf8'));
const idx = {}; const nom = {};
for (const [nn, p] of Object.entries(man.parties)) p.pages.forEach((x, i) => { idx[nn + ':' + x[0]] = i; nom['#p-' + nn + '-' + i] = nn + ':' + x[0] + ' | ' + x[3] + ' ' + x[4]; });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  const out = [];
  for (const [code, nn, page, zone, texte, n, attendu] of cas) {
    const pg = await ctx.newPage(); const errs = [];
    pg.on('pageerror', e => errs.push(e.message));
    const i = idx[nn + ':' + page];
    if (i === undefined) { out.push({ code, page, erreur: 'page absente du manifeste' }); await pg.close(); continue; }
    const dep = '#p-' + nn + '-' + i;
    await pg.goto('http://127.0.0.1:8793/essai.html' + dep);
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(300);
    const roleDep = await pg.evaluate(() => { const s = document.getElementById('qr-role'); return s ? s.value : null; });
    let loc = pg.locator(zone);
    if (texte) loc = loc.filter({ hasText: new RegExp('^\\s*' + texte.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*$') });
    const nb = await loc.count();
    const vis = await loc.evaluateAll(es => es.filter(e => e.offsetParent !== null || e.getClientRects().length).length);
    if (nb <= n) { out.push({ code, depart: nom[dep], texte, erreur: 'élément introuvable (' + nb + ')' }); await pg.close(); continue; }
    const el = loc.nth(n);
    const info = await el.evaluate(e => ({ tag: e.tagName, href: e.getAttribute('href'), cls: e.getAttribute('class'), titre: e.getAttribute('title'), fenetre: !!document.querySelector('[role=dialog],[aria-modal=true]') }));
    let clic = 'ok';
    try { await el.scrollIntoViewIfNeeded(); await el.click({ timeout: 4000 }); } catch (e) { clic = 'clic impossible : ' + e.message.split('\n')[0]; }
    await pg.waitForTimeout(900);
    const arr = await pg.evaluate(() => {
      const s = document.getElementById('qr-role'), a = document.querySelector('#qr-bande .qr-autre');
      const act = [...document.querySelectorAll('.filtre.is-on, .filtre[aria-current], .filtre.on, .filtre--actif, a.ni.on, a.ni[aria-current], .ni.is-on')].map(x => x.textContent.trim().replace(/\s+/g, ' ')).slice(0, 3);
      return { hash: location.hash, role: s ? s.value : null, autre: a ? a.textContent.trim() : null, actif: act, titre: document.title, fenetre_apres: !!document.querySelector('[role=dialog],[aria-modal=true]'), palette: !!document.querySelector('.pal.on, .palette.on, [role=dialog][aria-label*=echerch], .cmdk, #palette:not([hidden])') };
    });
    out.push({ code, depart: nom[dep], role_depart: roleDep, element: (texte || zone) + (n ? ' #' + (n + 1) : ''), texte_el: await el.evaluate(e => e.textContent.trim().replace(/\s+/g,' ').slice(0,60)).catch(() => null), visibles: vis, info, clic,
      arrivee: arr.hash === dep ? 'AUCUN CHANGEMENT' : (nom[arr.hash] || arr.hash), role_arrivee: arr.role, autre_exemple: arr.autre, actif: arr.actif, attendu, erreurs_js: errs });
    await pg.close();
  }
  fs.writeFileSync(D + 'clics.json', JSON.stringify(out, null, 1));
  for (const o of out) console.log(JSON.stringify(o));
  await b.close();
})();
