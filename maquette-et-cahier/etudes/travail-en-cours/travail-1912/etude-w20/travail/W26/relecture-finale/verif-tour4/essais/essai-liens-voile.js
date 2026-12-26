// Essai des liens placés dans le voile d'une fenêtre (vérification du tour 3 du lot W26, « liens dans le voile ») : chaque
// lien de la liste d'essai-liens-voile-liste.py est cliqué pour de vrai (Playwright, sans clic forcé ni clic en JS), dans
// un contexte neuf, sur la page servie (essai.html ou page.html). Le clic doit rester dans la maquette : aucun chargement
// d'un autre document (le href brut menait à une page 404), aucune réponse HTTP 4xx ou 5xx, et l'écran visé s'ouvre
// (adresse « #p-NN-i » de sa page), ou, si la page visée n'est pas dans la maquette, la bulle le dit. S'y ajoutent les
// liens de la palette « Rechercher » ouverte depuis l'en-tête d'une page d'une autre partie que la 26 (la palette, prise
// dans la partie 26, est une fenêtre « .ov » posée sur la page).
//   node essai-liens-voile.js <port> <essai.html|page.html> <liste.json> <sortie.json>
// Code de sortie 1 s'il reste une erreur.
const { chromium } = require('playwright');
const fs = require('fs');
const PORT = process.argv[2] || '8765';
const PAGE = process.argv[3] || 'essai.html';
const LISTE = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const SORTIE = process.argv[5];
const BASE = 'http://127.0.0.1:' + PORT + '/';
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const idx = {};
for (const [nn, p] of Object.entries(man.parties)) p.pages.forEach((x, i) => { idx[nn + ':' + x[0]] = i; });
const PALETTES = [['04', 'E4.1-clients-exporter-importer-et-statut'], ['11', 'E11.1-tableau-de-bord-du-proprietaire']];

// les liens « dans le voile » de la page montrée, dans l'ordre du document (même règle que la liste)
function liensDuVoile() {
  const SEL = '.voile, .ov, .pile-m__voile, .modal-fige, [data-a="mclose-bg"], [data-a="m1fermerfenetre-fond"]';
  const voiles = new Set(document.querySelectorAll(SEL)), r = [];
  document.querySelectorAll('a[href]').forEach(a => {
    const h = a.getAttribute('href');
    if (/^(#|http|mailto|tel)/.test(h)) return;
    const de = a.getAttribute('data-essai');
    if (['hors', 'manque', 'a-decider'].includes(de) || (a.parentElement && a.parentElement.closest('[data-essai="hors"],[data-essai="manque"],[data-essai="a-decider"]'))) return;
    const g = ['affichage', 'sans-effet'].includes(de) ? a : (a.parentElement && a.parentElement.closest('[data-essai="affichage"],[data-essai="sans-effet"]'));
    if (!g || g === a || g.getAttribute('data-essai') !== 'affichage' || !voiles.has(g)) return;
    r.push(a);
  });
  return r;
}

async function ouvrir(b, nn, nom) {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  const pg = await ctx.newPage();
  const o = { ctx, pg, errs: [], http: [], docs: [] };
  pg.on('pageerror', e => o.errs.push(String(e.message || e)));
  pg.on('response', r => { if (r.status() >= 400) o.http.push(r.status() + ' ' + r.url().replace(BASE, '/')); });
  const i = idx[nn + ':' + nom];
  await pg.goto(BASE + PAGE + '#p-' + nn + '-' + i);
  await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'), null, { timeout: 15000 });
  await pg.waitForTimeout(300);
  pg.on('request', r => { if (r.isNavigationRequest() && r.frame() === pg.mainFrame()) o.docs.push(r.url().replace(BASE, '/')); });
  return o;
}

async function cliquerEtJuger(o, loc, attendu, geste) {
  const avant = await o.pg.evaluate(() => location.pathname + location.hash);
  let clic = 'ok';
  try { await loc.scrollIntoViewIfNeeded({ timeout: 4000 }); await loc.click({ timeout: 4000 }); } catch (e) { clic = 'clic impossible : ' + String(e.message || e).split('\n')[0]; }
  let apres = null;
  for (let t = 0; t < 12; t++) {
    await o.pg.waitForTimeout(250);
    apres = await o.pg.evaluate(() => { const c = document.getElementById('charge'); return { chemin: location.pathname, hash: location.hash, bulle: c ? c.textContent : '' }; }).catch(() => null);
    if (o.docs.length || (apres && ((attendu && apres.hash === attendu) || (!attendu && apres.bulle)))) break;
  }
  const r = { clic, avant, apres, documents: o.docs.slice(), http: o.http.slice(), erreurs_js: o.errs.slice() };
  if (clic !== 'ok') r.verdict = 'ERREUR clic';
  else if (o.docs.length || !apres || apres.chemin !== '/' + PAGE) r.verdict = 'ERREUR sortie de la maquette';
  else if (o.http.length) r.verdict = 'ERREUR http';
  else if (o.errs.length) r.verdict = 'ERREUR js';
  else if (geste) r.verdict = 'ok (geste, reste dans la maquette)';
  else if (attendu && apres.hash === attendu) r.verdict = 'ok';
  else if (!attendu && /pas dans la maquette/.test(apres.bulle)) r.verdict = 'ok (page absente, bulle)';
  else r.verdict = 'ERREUR destination';
  return r;
}

(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const [nn, i, nom, k, lib, href, cible] of LISTE) {
    const o = await ouvrir(b, nn, nom);
    const n = await o.pg.evaluate(f => (new Function('return ' + f))()().length, liensDuVoile.toString());
    let res;
    if (n <= k) res = { verdict: 'ERREUR lien introuvable (' + n + ' liens dans le voile)' };
    else {
      await o.pg.evaluate(([k_, f]) => { const l = (new Function('return ' + f))()(); l[k_].setAttribute('data-qr-essai-voile', '1'); }, [k, liensDuVoile.toString()]);
      const loc = o.pg.locator('[data-qr-essai-voile="1"]');
      const vu = await loc.evaluate(a => ({ texte: (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60), href: a.getAttribute('href') }));
      if (vu.href !== href) res = { verdict: 'ERREUR lien différent', vu };
      else res = await cliquerEtJuger(o, loc, cible ? '#p-' + cible.split(':')[0] + '-' + idx[cible] : null);
    }
    out.push(Object.assign({ sorte: 'voile', partie: nn, page: nom, rang: k, libelle: lib, href, cible }, res));
    await o.ctx.close();
  }
  // palette « Rechercher » ouverte depuis l'en-tête d'une page d'une autre partie
  for (const [nn, nom] of PALETTES) {
    for (let k = 0; k < 3; k++) {
      const o = await ouvrir(b, nn, nom);
      let res;
      const bt = o.pg.locator('header [data-a="palette"], .topbar [data-a="palette"], .hdr [data-a="palette"], .fi-top [data-a="palette"]').first();
      if (!(await bt.count())) res = { verdict: 'ERREUR pas de bouton « Rechercher »' };
      else {
        await bt.click({ timeout: 4000 });
        await o.pg.waitForTimeout(1200);
        // les résultats de la palette sont des liens vers une page, ou des boutons « affichage » (geste sur place)
        const liens = o.pg.locator('.qr-entete a[href]:not([href^="#"])');
        const nb = await liens.count();
        const boutons = o.pg.locator('.qr-entete button[data-essai="affichage"]');
        const nbb = await boutons.count();
        if (nb > k) {
          const l = liens.nth(k);
          const href = await l.getAttribute('href');
          const m = /^(?:\.\.\/([^\/]+)\/)?([^\/#?]+)\.html$/.exec(href || '');
          const cible = m ? (m[1] || nn) + ':' + m[2] : null;
          res = Object.assign({ href, cible }, await cliquerEtJuger(o, l, cible && idx[cible] !== undefined ? '#p-' + cible.split(':')[0] + '-' + idx[cible] : null));
        } else if (nbb > k) {
          const l = boutons.nth(k);
          const libelle = await l.evaluate(x => (x.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60));
          res = Object.assign({ libelle, element: 'bouton affichage' }, await cliquerEtJuger(o, l, null, true));
        } else res = { verdict: 'ERREUR palette sans résultat', liens: nb, boutons: nbb };
      }
      out.push(Object.assign({ sorte: 'palette', partie: nn, page: nom, rang: k }, res));
      await o.ctx.close();
    }
  }
  await b.close();
  fs.writeFileSync(SORTIE, JSON.stringify(out, null, 1));
  const compte = {};
  for (const x of out) { const v = x.verdict.startsWith('ERREUR') ? x.verdict.split(' (')[0] : x.verdict; compte[x.sorte + ' · ' + v] = (compte[x.sorte + ' · ' + v] || 0) + 1; }
  const erreurs = out.filter(x => x.verdict.startsWith('ERREUR'));
  console.log(PAGE, 'liens essayés', out.length, JSON.stringify(compte));
  for (const x of erreurs.slice(0, 40)) console.log('  ', x.verdict, x.partie + ':' + x.page, '«' + (x.libelle || '') + '»', x.href, '→', x.apres ? x.apres.chemin + x.apres.hash : '', (x.documents || []).join(' '), (x.http || []).join(' '));
  console.log('erreurs', erreurs.length);
  process.exit(erreurs.length ? 1 : 0);
})();
