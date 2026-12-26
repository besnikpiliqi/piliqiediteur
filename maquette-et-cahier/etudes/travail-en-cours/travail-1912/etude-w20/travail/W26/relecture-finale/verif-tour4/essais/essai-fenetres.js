const { chromium } = require('playwright');
const fs = require('fs');
// Essai des fenêtres de la maquette cliquable (demande de l'éditeur du 20/12/2026) et de l'aspect normal (aucune marque).
// Usage : node essai-fenetres.js <liste.json> <sortie.txt>
//   liste.json : [[nn, i, nom], …] les pages qui ont une fenêtre ouverte (essai-fenetres-liste.py)
// Pour chaque page, à 1280 × 800 puis à 390 × 844 :
//   - la fenêtre (voile) est fixe, sous la barre « Qui regarde » (haut à 36 px), et la barre reste cliquable ;
//   - la page derrière ne défile pas (la molette sur la fenêtre ne bouge pas la page) ;
//   - en haut du défilement, le haut de la fenêtre se voit ; en bas, le bas de la fenêtre se voit ;
//   - aucune marque de travail visible (contour ni grisé).
(async () => {
  const liste = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const sortie = process.argv[3];
  const lignes = [];
  const errs = [];
  const b = await chromium.launch();
  const base = 'http://127.0.0.1:8765/essai.html';
  for (const vp of [{ width: 1280, height: 800 }, { width: 390, height: 844 }]) {
    const ctx = await b.newContext({ viewport: vp });
    const pg = await ctx.newPage();
    pg.on('pageerror', e => errs.push(vp.width + ' pageerror ' + e.message));
    await pg.goto(base + '#parties');
    await pg.waitForSelector('.parties');
    let n = 0, defile = 0;
    for (const [nn, i, nom] of liste) {
      const h = '#p-' + nn + '-' + i;
      await pg.evaluate(x => { location.hash = x; }, h);
      try {
        await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande') && !document.getElementById('charge'), h, { timeout: 15000 });
      } catch (e) { errs.push(vp.width + ' ' + h + ' ' + nom + ' : page non ouverte'); continue; }
      const r = await pg.evaluate(() => {
        const tous = [...document.querySelectorAll('.voile,.ov,.pile-m__voile')].filter(v => !v.matches('.modal-m>.ov'));
        if (tous.some(v => v.tagName === 'A')) return { pb: 'voile changé en lien' };
        // voile le plus intérieur (une fenêtre de la maquette actuelle posée dans la pile a deux voiles l'un dans l'autre)
        const vs = tous.filter(v => !tous.some(w => w !== v && v.contains(w)));
        if (vs.length !== 1) return { pb: 'voiles : ' + vs.length };
        const v = vs[0], cs = getComputedStyle(v), rv = v.getBoundingClientRect();
        for (const w of tous) { const c = getComputedStyle(w); if (c.position !== 'fixed') return { pb: 'voile extérieur ' + c.position }; }
        const d = v.querySelector('[role="dialog"],[role="alertdialog"],.fenetre,.mod');
        if (!d) return { pb: 'sans fenêtre' };
        const pb = [];
        if (cs.position !== 'fixed') pb.push('position ' + cs.position);
        if (Math.abs(rv.top - 36) > 0.5) pb.push('haut du voile ' + rv.top);
        if (Math.abs(rv.bottom - innerHeight) > 0.5) pb.push('bas du voile ' + rv.bottom);
        if (getComputedStyle(document.documentElement).overflow !== 'hidden') pb.push('page derrière libre');
        const bande = document.elementFromPoint(innerWidth - 30, 18);
        if (!bande || !bande.closest('#qr-bande')) pb.push('barre couverte');
        v.scrollTop = 0;
        const t0 = d.getBoundingClientRect().top;
        if (t0 < 36 - 0.5) pb.push('haut de la fenêtre caché ' + Math.round(t0));
        v.scrollTop = v.scrollHeight;
        const b1 = d.getBoundingClientRect().bottom;
        if (b1 > innerHeight + 0.5) pb.push('bas de la fenêtre caché ' + Math.round(b1 - innerHeight));
        const haut = v.scrollHeight - v.clientHeight;
        v.scrollTop = 0;
        // cible de la molette : le voile s'il défile, sinon la fenêtre elle-même ou un cadre de la fenêtre qui défile en lui-même (grande fenêtre)
        document.querySelectorAll('[data-cible-molette]').forEach(x => x.removeAttribute('data-cible-molette'));
        let cible = haut > 0 ? v : [d, ...d.querySelectorAll('*')].find(x => { const c = getComputedStyle(x); return /auto|scroll/.test(c.overflowY) && x.scrollHeight > x.clientHeight + 1; });
        if (cible) cible.setAttribute('data-cible-molette', '1');
        const marques = [...document.querySelectorAll('.essai-exemple,.essai-manque,.essai-adecider,.essai-hors')]
          .filter(x => { const c = getComputedStyle(x); return c.outlineStyle !== 'none' || c.opacity !== '1'; }).length;
        if (marques) pb.push('marques visibles ' + marques);
        return { pb: pb.join(' ; '), haut: cible ? 1 : 0 };
      });
      n++;
      if (r.haut > 0) {
        defile++;
        // la molette sur la fenêtre fait défiler la fenêtre, jamais la page
        const box = await pg.evaluate(() => { const v = document.querySelector('[data-cible-molette]'); const q = v.getBoundingClientRect(); const t = Math.max(q.top, 36), bt = Math.min(q.bottom, innerHeight); return { x: q.left + q.width / 2, y: (t + bt) / 2 }; });
        await pg.mouse.move(box.x, box.y);
        await pg.mouse.wheel(0, 400);
        await pg.waitForTimeout(60);
        // ce qui défile sous la souris : la cible, ou un cadre de la fenêtre posé sur elle qui défile en lui-même (une liste
        // qui défile dans la fenêtre prend la molette avant le voile) ; jamais un élément hors du voile ni la page derrière
        const m = await pg.evaluate(b => {
          const v = document.querySelector('[data-cible-molette]');
          const voile = v.closest('.voile,.ov,.pile-m__voile') || v;
          const chaine = [];
          for (let x = document.elementFromPoint(b.x, b.y); x && x !== document.documentElement; x = x.parentElement) {
            const c = getComputedStyle(x);
            if (/auto|scroll/.test(c.overflowY) && x.scrollHeight > x.clientHeight + 1) chaine.push(x);
            if (x === v) break;
          }
          const dedans = chaine.length > 0 && chaine.every(x => voile.contains(x));
          return { st: v.scrollTop, autre: dedans && chaine.some(x => x !== v && x.scrollTop > 0), sy: scrollY, de: document.documentElement.scrollTop };
        }, box);
        if (m.st <= 0 && !m.autre) r.pb = (r.pb ? r.pb + ' ; ' : '') + 'la molette ne fait pas défiler la fenêtre';
        if (m.sy !== 0 || m.de !== 0) r.pb = (r.pb ? r.pb + ' ; ' : '') + 'la page derrière a défilé ' + m.sy;
      }
      if (r.pb) errs.push(vp.width + ' ' + h + ' ' + nom + ' : ' + r.pb);
    }
    lignes.push(vp.width + ' : ' + n + ' pages à fenêtre ouvertes, ' + defile + ' fenêtres plus hautes que l’écran ou à corps défilant (molette essayée)');
    await ctx.close();
  }
  await b.close();
  lignes.push('erreurs ' + (errs.length ? errs.length : 'aucune'));
  for (const e of errs.slice(0, 200)) lignes.push('  ' + e);
  fs.writeFileSync(sortie, lignes.join('\n') + '\n');
  console.log(lignes.slice(0, 5).join('\n'));
})();
