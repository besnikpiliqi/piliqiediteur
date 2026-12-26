// Clics réels dans publie-tout (tour 2 des finitions W26, copie de relecture-finale/verif/clics/clics.js, port 8782) : lecture seule, aucun clic forcé ni en JS.
const { chromium } = require('playwright');
const fs = require('fs');
const D = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions-tour2/clics/';
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const cas = JSON.parse(fs.readFileSync(D + 'cas-fenetre.json', 'utf8'));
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
    await pg.goto('http://127.0.0.1:8782/essai.html' + dep);
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(300);
    const roleDep = await pg.evaluate(() => { const s = document.getElementById('qr-role'); return s ? s.value : null; });
    let loc = pg.locator(zone);
    if (texte) loc = loc.filter({ hasText: new RegExp('^\\s*' + texte.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(\\s*\\d+)?\\s*$') });
    const nb = await loc.count();
    if (nb <= n) { out.push({ code, depart: nom[dep], texte, erreur: 'élément introuvable (' + nb + ')' }); await pg.close(); continue; }
    const el = loc.nth(n);
    const info = await el.evaluate(e => ({ tag: e.tagName, href: e.getAttribute('href'), cls: e.getAttribute('class'), titre: e.getAttribute('title') }));
    let clic = 'ok';
    try { await el.scrollIntoViewIfNeeded(); await el.click({ timeout: 4000 }); } catch (e) { clic = 'clic impossible : ' + e.message.split('\n').filter(l => /intercepts pointer events/.test(l)).slice(0, 1).join(' ').trim().slice(0, 300); }
    await pg.waitForTimeout(900);
    const arr = await pg.evaluate(() => {
      const s = document.getElementById('qr-role'), a = document.querySelector('#qr-bande .qr-autre');
      const act = [...document.querySelectorAll('.filtre.is-on, .filtre[aria-current], .filtre.on, .filtre--actif, a.ni.on, a.ni[aria-current], .ni.is-on')].map(x => x.textContent.trim().replace(/\s+/g, ' ')).slice(0, 3);
      return { hash: location.hash, role: s ? s.value : null, autre: a ? a.textContent.trim() : null, actif: act, titre: document.title };
    });
    out.push({ code, depart: nom[dep], role_depart: roleDep, element: texte + (n ? ' #' + (n + 1) : ''), info, clic,
      arrivee: arr.hash === dep ? 'AUCUN CHANGEMENT' : (nom[arr.hash] || arr.hash), role_arrivee: arr.role, autre_exemple: arr.autre, actif: arr.actif, attendu, erreurs_js: errs });
    await pg.close();
  }
  fs.writeFileSync(D + 'clics-fenetre.json', JSON.stringify(out, null, 1));
  for (const o of out) console.log(JSON.stringify(o));
  await b.close();
})();
