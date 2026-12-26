// Captures en clair et en sombre à 1280, 720 et 390 px, contrôle des débordements, puis images à montrer.
const {chromium} = require('playwright');
const R = __dirname + '/';
const P = ['par-annee', 'par-trimestre', 'ecart-et-tendance', 'detail-d-un-mois'];
(async () => {
  const b = await chromium.launch();
  const ouvre = async (nom, w, sombre, dsf) => {
    const c = await b.newContext({viewport: {width: w, height: 900}, deviceScaleFactor: dsf, colorScheme: sombre ? 'dark' : 'light'});
    const p = await c.newPage();
    await p.goto('file://' + R + 'images-module-11-E11.1-graphiques-' + nom + '.html');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(200);
    return p;
  };
  for (const nom of P) for (const w of [1280, 720, 390]) for (const sombre of [false, true]) {
    const p = await ouvre(nom, w, sombre, 1);
    const pb = await p.evaluate(() => {
      const out = [];
      if (document.documentElement.scrollWidth > innerWidth) out.push('barre latérale ' + document.documentElement.scrollWidth);
      const g = document.querySelector('.pg-graph');
      for (const e of g.querySelectorAll('h3,p,span,label,button,li,select,.gx-mi')) {
        const r = e.getBoundingClientRect();
        if (!r.width || getComputedStyle(e).display === 'none') continue;
        const c = (e.closest('.pg-carte') || g).getBoundingClientRect();
        if (r.left < c.left - 1 || r.right > c.right + 1) out.push('déborde : ' + e.className + ' ' + e.textContent.slice(0, 40));
        if (e.tagName !== 'SELECT' && !e.querySelector?.('.gx-menu') && e.clientWidth && e.scrollWidth > e.clientWidth + 1) out.push('coupé : ' + e.className + ' ' + e.textContent.slice(0, 40));
        if (e.tagName === 'SELECT') {
          const k = document.createElement('canvas').getContext('2d'), s = getComputedStyle(e);
          k.font = s.fontWeight + ' ' + s.fontSize + ' ' + s.fontFamily;
          const t = e.options[e.selectedIndex].text;
          if (k.measureText(t).width > e.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight) + 2) out.push('liste coupée : ' + t);
        }
      }
      // Le menu ouvert ne recouvre aucun texte ; aucun montant de l’axe ne sort de la zone de la carte.
      for (const menu of g.querySelectorAll('.gx-menu')) {
        const m = menu.getBoundingClientRect();
        for (const e of menu.closest('.pg-carte').querySelectorAll('p, .gl span, .gx-v')) {
          const t = e.getBoundingClientRect();
          if (Math.min(m.right, t.right) - Math.max(m.left, t.left) > 0 && Math.min(m.bottom, t.bottom) - Math.max(m.top, t.top) > 0) out.push('menu sur : ' + e.textContent.slice(0, 30));
        }
      }
      for (const e of g.querySelectorAll('.gx .gl span')) {
        const c = e.closest('.pg-carte'), t = e.getBoundingClientRect();
        if (t.left < c.getBoundingClientRect().left + parseFloat(getComputedStyle(c).paddingLeft) - 1) out.push('axe dans la marge : ' + e.textContent);
      }
      // Étiquettes de graphique qui se chevauchent.
      for (const pl of g.querySelectorAll('.gx .plot')) {
        const l = [...pl.querySelectorAll('.gx-x, .gx-v')].map(e => [e, e.getBoundingClientRect()]);
        for (let i = 0; i < l.length; i++) for (let j = i + 1; j < l.length; j++) {
          const [a, ra] = l[i], [c, rc] = l[j];
          if (Math.min(ra.right, rc.right) - Math.max(ra.left, rc.left) > .5 && Math.min(ra.bottom, rc.bottom) - Math.max(ra.top, rc.top) > 2) out.push('chevauche : ' + a.textContent + ' / ' + c.textContent);
        }
      }
      return out;
    });
    if (pb.length) console.log(nom, w, sombre ? 'sombre' : 'clair', pb);
    await p.locator('.pg-graph').screenshot({path: '/dev/shm/gr/' + nom + '-' + w + (sombre ? '-s' : '') + '.png'});
    if (w !== 720) await p.screenshot({path: '/dev/shm/gr/page-' + nom + '-' + w + (sombre ? '-s' : '') + '.png', fullPage: true});
    await p.context().close();
  }
  const images = ['1-par-annee', '2-par-trimestre', '3-ecart-et-tendance', '4-detail-d-un-mois'];
  for (let i = 0; i < 5; i++) {
    const p = await ouvre(P[i % 4], i === 4 ? 390 : 1280, false, 2);
    // L’en-tête collant passerait sur le haut du recadrage : il redevient ordinaire.
    await p.addStyleTag({content: 'body header{position:static!important}'});
    const r = await p.evaluate(() => { const b = document.querySelector('.pg-graph').getBoundingClientRect(); return {x: b.left + scrollX, y: b.top + scrollY, w: b.width, h: b.height}; });
    const m = i === 4 ? 10 : 16;
    await p.screenshot({path: R + 'images/' + (images[i] || '5-telephone') + '.png', fullPage: true, clip: {x: r.x - m, y: r.y - m + 4, width: r.w + 2 * m, height: r.h + 2 * m - 4}});
    await p.context().close();
  }
  await b.close();
})();
