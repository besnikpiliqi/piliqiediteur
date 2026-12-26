const { chromium } = require('playwright');
const fs = require('fs');
// Marques de travail encore visibles sur les écrans de la maquette cliquable (aspect normal, demande du 20/12/2026) :
// contours en tirets ou en points, étiquettes « Ajout », « Nouveau », « Correction proposée », « Changé », « Retiré » posées
// par le dessin (texte seul d'un élément ou contenu ::before / ::after). Usage : node marques-visibles.js liste.json sortie.txt
(async () => {
  const liste = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const out = [];
  const b = await chromium.launch();
  const pg = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  const base = 'http://127.0.0.1:8765/essai.html';
  await pg.goto(base + '#parties');
  await pg.waitForSelector('.parties');
  let n = 0;
  for (const [nn, i, nom] of liste) {
    const h = '#p-' + nn + '-' + i;
    await pg.evaluate(x => { location.hash = x; }, h);
    try {
      await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande') && !document.getElementById('charge'), h, { timeout: 15000 });
    } catch (e) { out.push(['non ouverte', nn, i, nom].join('\t')); continue; }
    const r = await pg.evaluate(() => {
      const TAGS = /^(Ajout|Ajouté|Nouveau|Correction proposée|Changé|Retiré)$/;
      const res = [];
      const vis = el => { const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; const c = getComputedStyle(el); return c.visibility !== 'hidden' && c.display !== 'none' && c.opacity !== '0'; };
      const nomEl = el => el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : '');
      for (const el of document.body.querySelectorAll('*')) {
        if (el.closest('#qr-bande,#essai-pied,.qr-menu,script,style,head')) continue;
        const c = getComputedStyle(el);
        if ((c.outlineStyle === 'dashed' || c.outlineStyle === 'dotted') && parseFloat(c.outlineWidth) > 0 && vis(el)) res.push('contour ' + c.outlineStyle + ' ' + nomEl(el));
        for (const ps of ['::before', '::after']) {
          const k = getComputedStyle(el, ps).content;
          if (k && k !== 'none' && k !== 'normal' && /Ajout|Nouveau|Correction|Changé|Retiré/.test(k) && vis(el)) res.push('pseudo ' + ps + ' ' + k + ' ' + nomEl(el));
        }
        if (el.children.length === 0 && TAGS.test((el.textContent || '').trim()) && vis(el)) res.push('étiquette « ' + el.textContent.trim() + ' » ' + nomEl(el));
      }
      return res;
    });
    for (const x of r) out.push([x, nn, i, nom].join('\t'));
    if (++n % 200 === 0) fs.writeFileSync(process.argv[3], out.join('\n') + '\n# ' + n + ' pages\n');
  }
  fs.writeFileSync(process.argv[3], out.join('\n') + '\n# fin ' + n + ' pages\n');
  await b.close();
})();
