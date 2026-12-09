// Cherche, à une largeur donnée, les boutons cachés derrière un défilement horizontal (hors de la partie visible de leur conteneur).
const { chromium } = require('playwright');
(async () => {
  const [file, w = '800'] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: +w, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + file); await page.waitForTimeout(400);
  await page.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const pers = await page.evaluate(() => Object.keys(AUTEURS));
  const found = {}; let n = 0; const pageOverflow = [];
  for (const per of pers) {
    const start = await page.evaluate(async per => { await Pont.regarder(per); closeModal(); render(); return JSON.stringify(S.route[per] || {}); }, per);
    const todo = [start], seen = new Set();
    while (todo.length && seen.size < 90) {
      const r = todo.shift(); if (seen.has(r)) continue; seen.add(r);
      const res = await page.evaluate(async ([per, r]) => {
        await Pont.regarder(per); S.route[per] = JSON.parse(r); closeModal();
        try { render(); } catch (e) { return { err: e.message }; }
        await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)));
        const main = document.querySelector('main') || document.body;
        const clipped = [];
        for (const el of main.querySelectorAll('button, a, [data-a]')) {
          const rc = el.getBoundingClientRect(); if (!rc.width || !rc.height) continue;
          if (getComputedStyle(el).visibility === 'hidden') continue;
          let p = el.parentElement;
          while (p && p !== main.parentElement) {
            const cs = getComputedStyle(p);
            if (/(auto|scroll|hidden)/.test(cs.overflowX) && p.scrollWidth > p.clientWidth + 1) {
              const pr = p.getBoundingClientRect();
              if (rc.left >= pr.right - 4 || rc.right > pr.right + 2 || rc.right <= pr.left + 4) { clipped.push((el.getAttribute('aria-label') || el.title || el.textContent || el.dataset.a || '').trim().replace(/\s+/g, ' ').slice(0, 40)); }
              break;
            }
            p = p.parentElement;
          }
        }
        const links = [...document.querySelectorAll('[data-a="go"][data-r]')].map(x => x.dataset.r);
        return { clipped, links, over: document.documentElement.scrollWidth > innerWidth + 1 ? document.documentElement.scrollWidth : 0, h1: ((main.querySelector('h1') || {}).textContent || '').trim() };
      }, [per, r]);
      n++;
      if (res.err) { errs.push(per + ' ' + r + ' ' + res.err); continue; }
      if (res.over) pageOverflow.push(per + ' ' + r + ' → ' + res.over);
      if (res.clipped.length) { const k = per + ' ' + r + ' [' + res.h1 + ']'; found[k] = [...new Set(res.clipped)]; }
      for (const l of res.links) if (!seen.has(l) && !/"v":"x"/.test(l)) todo.push(l);
    }
  }
  console.log('écrans vus :', n);
  console.log('pages qui débordent :', pageOverflow.length); pageOverflow.slice(0, 30).forEach(x => console.log('  ' + x));
  const ks = Object.keys(found); console.log('écrans avec boutons cachés à droite :', ks.length);
  ks.forEach(k => console.log('  ' + k + '\n     ' + found[k].slice(0, 12).join(' | ') + (found[k].length > 12 ? ' … (' + found[k].length + ')' : '')));
  console.log(errs.slice(0, 10).join('\n') || 'aucune erreur'); await b.close();
  /* Une page qui déborde ou une erreur de la page : le test échoue, et run-all.sh le compte. La liste des boutons cachés à
     droite d'un tableau qui défile est un inventaire, sans attente : elle ne fait pas échouer le test. */
  process.exit(pageOverflow.length || errs.length ? 1 : 0);
})();
