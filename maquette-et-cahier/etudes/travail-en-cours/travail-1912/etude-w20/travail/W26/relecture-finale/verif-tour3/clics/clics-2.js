// Clics réels dans publie-tout, second passage (vérification du tour 3) : un contexte neuf par cas, adresse et fenêtres
// relevées après le clic. Lecture seule, aucun clic forcé ni en JS.
const { chromium } = require('playwright');
const fs = require('fs');
const D = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour3/clics/';
const PAGE = process.argv[2] || 'essai.html';
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const cas = JSON.parse(fs.readFileSync(D + (process.argv[3] || 'cas-2.json'), 'utf8'));
const idx = {}; const nom = {};
for (const [nn, p] of Object.entries(man.parties)) p.pages.forEach((x, i) => { idx[nn + ':' + x[0]] = i; nom['#p-' + nn + '-' + i] = nn + ':' + x[0] + ' | ' + x[3] + ' ' + x[4]; });
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const [code, nn, page, zone, texte, n, attendu] of cas) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const pg = await ctx.newPage(); const errs = [], e404 = [];
    pg.on('pageerror', e => errs.push(e.message));
    pg.on('response', r => { if (r.status() >= 400) e404.push(r.status() + ' ' + r.url().replace('http://127.0.0.1:8793', '')); });
    const i = idx[nn + ':' + page];
    if (i === undefined) { out.push({ code, page, erreur: 'page absente du manifeste' }); await ctx.close(); continue; }
    const dep = '#p-' + nn + '-' + i;
    await pg.goto('http://127.0.0.1:8793/' + PAGE + dep);
    await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
    await pg.waitForTimeout(400);
    const avant = await pg.evaluate(() => ({ role: (document.getElementById('qr-role') || {}).value, fen: !!document.querySelector('#qr-page [role=dialog], [role=dialog]') }));
    let loc = pg.locator(zone);
    if (texte) loc = loc.filter({ hasText: new RegExp('^\\s*' + texte.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*$') });
    const nb = await loc.count();
    if (nb <= n) { out.push({ code, depart: nom[dep], texte, erreur: 'élément introuvable (' + nb + ')' }); await ctx.close(); continue; }
    const el = loc.nth(n);
    const info = await el.evaluate(e => ({ tag: e.tagName, href: e.getAttribute('href'), cls: e.getAttribute('class'), da: e.getAttribute('data-a'), de: e.getAttribute('data-essai'), dansFenetre: !!e.closest('[role=dialog]') }));
    let clic = 'ok';
    try { await el.scrollIntoViewIfNeeded(); await el.click({ timeout: 4000 }); } catch (e) { clic = 'clic impossible : ' + e.message.split('\n')[0]; }
    await pg.waitForTimeout(1000);
    const arr = await pg.evaluate(() => {
      const a = document.querySelector('#qr-bande .qr-autre');
      return { url: location.pathname + location.hash, hash: location.hash, titre: document.title, role: (document.getElementById('qr-role') || {}).value || null, autre: a ? a.textContent.trim().slice(0, 90) : null,
        entete: !!document.querySelector('.qr-entete'), fen: !!document.querySelector('[role=dialog]'), h1: ((document.querySelector('h1') || {}).textContent || '').trim().slice(0, 60) };
    });
    out.push({ code, depart: nom[dep], role_depart: avant.role, fenetre_avant: avant.fen, element: (texte || zone), info, clic,
      arrivee: arr.hash === dep ? 'AUCUN CHANGEMENT' : (nom[arr.hash] || arr.url), titre: arr.titre, h1: arr.h1, role_arrivee: arr.role, autre_exemple: arr.autre,
      entete_ouverte: arr.entete, fenetre_apres: arr.fen, attendu, erreurs_js: errs, erreurs_http: e404 });
    await ctx.close();
  }
  fs.writeFileSync(D + 'clics-2-' + PAGE.replace('.html', '') + '.json', JSON.stringify(out, null, 1));
  for (const o of out) console.log(JSON.stringify(o));
  await b.close();
})();
