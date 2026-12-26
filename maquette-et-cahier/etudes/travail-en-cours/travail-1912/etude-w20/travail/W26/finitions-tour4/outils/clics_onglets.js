// Finitions W26, tour 4 : clics réels (Playwright, sans clic forcé ni clic en JS, un contexte neuf par clic) sur les
// onglets « Registre des objets », « Livre de police » et « TVA sur marge » des huit pages du tour, dans publie-tout servi
// sur le port donné. Pour chaque clic : adresse avant et après, bulle, documents chargés, réponses HTTP >= 400, erreurs JS,
// et le verdict contre la destination attendue (adresse « #p-NN-i » d'une page, « même page » pour un geste d'affichage,
// ou la bulle d'un écran non relié).
//   node clics_onglets.js <port> <essai.html|page.html> <sortie.json>
const { chromium } = require('playwright');
const fs = require('fs');
const PORT = process.argv[2], PAGE = process.argv[3], SORTIE = process.argv[4];
const BASE = 'http://127.0.0.1:' + PORT + '/';
const man = JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json', 'utf8'));
const idx = {};
for (const [nn, p] of Object.entries(man.parties)) p.pages.forEach((x, i) => { idx[nn + ':' + x[0]] = i; });
const h = k => '#p-' + k.split(':')[0] + '-' + idx[k];
const MEME = 'même page', BULLE = 'bulle non relié';
const P = [
  ['21', 'F21.1-077-livre-de-police-completer-la-piece-d-identite', h('22:F21b.4-stock-et-occasions-phrase-du-cabinet'), MEME, h('12:E12.5-globalisation')],
  ['21', 'F21.1-206-livre-de-police-completer-la-piece-d-identite', MEME, MEME, BULLE],
  ['21', 'N21.1-cloture-livre-police-etablissement', h('22:F21b.4-stock-et-occasions-phrase-du-cabinet'), MEME, h('12:E12.5-globalisation')],
  ['22', 'F21b.3-livre-de-police-phrase-du-cabinet', h('22:F21b.4-stock-et-occasions-phrase-du-cabinet'), MEME, h('12:E12.5-globalisation')],
  ['22', 'N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph', h('22:F21b.4-stock-et-occasions-phrase-du-cabinet'), MEME, h('12:E12.5-globalisation')],
  ['22', 'N21b.3-cloture-livre-police-etablissement-confirmation', h('22:F21b.4-stock-et-occasions-phrase-du-cabinet'), MEME, h('12:E12.5-globalisation')],
  ['22', 'N21b.3-cloture-livre-police-etablissement-confirmation-apres', h('22:F21b.4-stock-et-occasions-phrase-du-cabinet'), MEME, h('12:E12.5-globalisation')],
  ['22', 'F21b.4-stock-et-occasions-phrase-du-cabinet', MEME, h('22:F21b.3-livre-de-police-phrase-du-cabinet'), h('12:E12.5-globalisation')],
];
const ONGLETS = [['reg', 'Registre des objets'], ['lp', 'Livre de police'], ['marge', 'TVA sur marge']];

(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const [nn, nom, ...att] of P) {
    for (let k = 0; k < 3; k++) {
      const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
      const pg = await ctx.newPage();
      const errs = [], http = [], docs = [];
      pg.on('pageerror', e => errs.push(String(e.message || e)));
      pg.on('response', r => { if (r.status() >= 400) http.push(r.status() + ' ' + r.url().replace(BASE, '/')); });
      const depart = '#p-' + nn + '-' + idx[nn + ':' + nom];
      await pg.goto(BASE + PAGE + depart);
      await pg.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'), null, { timeout: 15000 });
      await pg.waitForTimeout(300);
      pg.on('request', r => { if (r.isNavigationRequest() && r.frame() === pg.mainFrame()) docs.push(r.url().replace(BASE, '/')); });
      const [x, lib] = ONGLETS[k];
      const loc = pg.locator(`[data-r*='"x":"${x}"']`).filter({ hasText: lib }).first();
      const r = { partie: nn, page: nom, onglet: lib, attendu: att[k] };
      if (!(await loc.count())) { r.verdict = 'ERREUR onglet introuvable'; out.push(r); await ctx.close(); continue; }
      r.texte = (await loc.textContent()).replace(/\s+/g, ' ').trim();
      try { await loc.scrollIntoViewIfNeeded({ timeout: 4000 }); await loc.click({ timeout: 4000 }); r.clic = 'ok'; } catch (e) { r.clic = 'refusé'; r.message = String(e.message || e); }
      if (r.clic !== 'ok') {
        // clic refusé : le journal de Playwright nomme les éléments qui reçoivent le clic (« intercepts pointer events ») ;
        // l'onglet, mis au milieu de l'écran, est-il couvert par la fenêtre ouverte de la page (voile « .ov », fenêtre
        // role=dialog / aria-modal, etc.) ? Seul ce cas est accepté comme « clic impossible, voulu ».
        r.intercepte = [...new Set([...r.message.matchAll(/(<[^\n]*?>)[^\n]*? intercepts pointer events/g)].map(m => m[1]))];
        const hit = await loc.evaluate(el => {
          el.scrollIntoView({ block: 'center' });
          const q = el.getBoundingClientRect();
          const top = document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2);
          if (!top) return { couvert: 'rien au point' };
          if (el.contains(top)) return { couvert: 'non' };
          const f = top.closest('.ov,.voile,.pile-m__voile,.modal-fige,[role=dialog],[role=alertdialog],[aria-modal=true],dialog[open]');
          const ch = []; for (let x = top; x && ch.length < 8; x = x.parentElement) ch.push(x.tagName + (x.id ? '#' + x.id : '') + (typeof x.className === 'string' && x.className ? '.' + x.className.trim().split(/\s+/).join('.') : '') + (x.getAttribute('role') ? '[role=' + x.getAttribute('role') + ']' : ''));
          return { couvert: f ? 'fenêtre' : 'autre', chaine: ch };
        });
        r.dessus = hit.couvert; r.chaine = hit.chaine || [];
      }
      await pg.waitForTimeout(1500);
      const ap = await pg.evaluate(() => { const c = document.getElementById('charge'); return { chemin: location.pathname, hash: location.hash, bulle: c ? c.textContent : '' }; });
      Object.assign(r, { depart, apres: ap, documents: docs, http, erreurs_js: errs });
      if (r.clic !== 'ok') r.verdict = r.dessus === 'fenêtre' && !docs.length && !errs.length ? 'clic impossible (fenêtre ouverte : le voile ou la fenêtre reçoit le clic, voulu)' : 'ERREUR clic';
      else if (docs.length || ap.chemin !== '/' + PAGE || http.length || errs.length) r.verdict = 'ERREUR sortie, HTTP ou JS';
      else if (att[k] === MEME) r.verdict = ap.hash === depart ? 'ok' : 'ERREUR destination';
      else if (att[k] === BULLE) r.verdict = /pas encore relié/.test(ap.bulle) && ap.hash === depart ? 'ok' : 'ERREUR destination';
      else r.verdict = ap.hash === att[k] ? 'ok' : 'ERREUR destination';
      out.push(r);
      await ctx.close();
    }
  }
  await b.close();
  fs.writeFileSync(SORTIE, JSON.stringify(out, null, 1));
  for (const r of out) console.log(r.verdict, r.partie + ':' + r.page.slice(0, 48), '«' + (r.texte || '') + '»', '->', r.apres ? r.apres.hash + (r.apres.bulle ? ' [' + r.apres.bulle + ']' : '') : '', 'attendu', r.attendu, r.chaine && r.chaine.length ? 'couvert par ' + r.chaine.join(' < ').slice(0, 170) : '');
  const n = out.filter(r => r.verdict.startsWith('ERREUR')).length;
  const aboutis = out.filter(r => r.verdict === 'ok').length, impossibles = out.filter(r => r.verdict.startsWith('clic impossible')).length;
  console.log(PAGE, 'onglets', out.length, ': clics aboutis', aboutis, '; impossibles (fenêtre ouverte)', impossibles, '; erreurs', n);
  process.exit(n ? 1 : 0);
})();
