// Les débordements de la page des charges (espace de la société et dossier d'un client du cabinet), à cinq largeurs : la
// page, le tableau des charges et le tableau des répartitions ne défilent jamais en largeur (débord 0), et aucune erreur
// de page. Le code de sortie vaut 1 au moindre débord ou à la moindre erreur. Usage : node debord.js piliqi-demo.html
const { chromium } = require('playwright');
(async () => { const [file] = process.argv.slice(2); const b = await chromium.launch(); const echecs = [];
for (const [per, w] of [['jmorel', 1440], ['jmorel', 1280], ['jmorel', 1024], ['jmorel', 800], ['claire', 1280]]) {
  const page = await b.newPage({ viewport: { width: w, height: 900 } }); const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + file); await page.waitForTimeout(250);
  await page.evaluate(async ([per]) => { localStorage.clear(); S = initState(); S.tourOpen = false; await Pont.regarder(per); S.route[per] = per === 'claire' ? { v: 'c', t: 'clients', x: '0427', s: 'charges' } : { v: 'fin', t: 'charges' }; render(); }, [per]);
  await page.waitForTimeout(200);
  const r = await page.evaluate(() => { const o = {}; for (const s of ['.pcl .chx-tw', '.pc-rep']) { const e = document.querySelector(s); o[s] = e ? e.scrollWidth - e.clientWidth : 'absent'; } o.page = document.documentElement.scrollWidth - innerWidth; o.four = (document.querySelector('.pcl .chx-four') || {}).offsetWidth; return o; });
  const debords = Object.entries(r).filter(([cle, valeur]) => cle !== 'four' && valeur !== 0).map(([cle, valeur]) => cle + ' = ' + valeur);
  if (debords.length || errs.length) echecs.push(per + ' ' + w + ' : ' + [...debords, ...errs].join(' | '));
  console.log(per, w, JSON.stringify(r), errs.join('|') || 'ok'); await page.close(); }
console.log(echecs.length ? 'ERREURS\n' + echecs.join('\n') : 'aucune erreur');
await b.close(); process.exit(echecs.length ? 1 : 0); })();
