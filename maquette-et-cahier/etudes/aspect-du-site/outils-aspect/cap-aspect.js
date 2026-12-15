// Capture des treize pages (clair et sombre, 1280 et 390, échelle 2). Les images paresseuses sont chargées avant la capture.
// Une page de plus de 8 190 px CSS de haut se coupe en morceaux de 4 000 px au plus : <page>-<variante>-1.png, -2.png…
// usage : node cap-aspect.js <dossier des pages> <dossier png> <noms sans .html…>
const { chromium } = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs'), path = require('path');
const [dir, pngdir, ...noms] = process.argv.slice(2);
fs.mkdirSync(pngdir, { recursive: true });
(async () => {
  const b = await chromium.launch(); const rapport = {};
  for (const nom of noms) {
    const probs = []; const morceaux = {};
    for (const scheme of ['light', 'dark']) for (const w of [1280, 390]) {
      const v = (scheme === 'light' ? 'clair' : 'sombre') + '-' + w;
      const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2, colorScheme: scheme });
      await ctx.route(/^(?!file:|data:)/, r => { probs.push('requête externe ' + r.request().url()); r.abort(); });
      const p = await ctx.newPage();
      p.on('pageerror', e => probs.push(`[${v}] pageerror: ${e.message}`));
      await p.goto('file://' + path.resolve(dir, nom + '.html')); await p.evaluate(() => document.fonts.ready);
      await p.evaluate(async () => { const h = document.documentElement.scrollHeight; for (let y = 0; y < h; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } window.scrollTo(0, 0); });
      await p.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
      await p.waitForTimeout(900); // fin de l'animation d'entrée du téléphone (0,7 s)
      const nonCharge = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src')));
      if (nonCharge.length) probs.push(`[${v}] image non chargée : ${nonCharge.join(', ')}`);
      const d = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: innerWidth, h: document.documentElement.scrollHeight }));
      if (d.sw > d.iw) probs.push(`[${v}] défilement de côté : ${d.sw} > ${d.iw}`);
      const base = `${nom}-${v}`;
      if (d.h <= 8190) { await p.screenshot({ path: path.join(pngdir, base + '.png'), fullPage: true }); morceaux[v] = 1; }
      else {
        const n = Math.ceil(d.h / 4000); const pas = Math.ceil(d.h / n);
        for (let i = 0; i < n; i++) { const y = i * pas; await p.screenshot({ path: path.join(pngdir, `${base}-${i + 1}.png`), fullPage: true, clip: { x: 0, y, width: w, height: Math.min(pas, d.h - y) } }); }
        morceaux[v] = n;
      }
      await ctx.close();
    }
    rapport[nom] = { alertes: probs, morceaux };
    console.log(nom, probs.length ? probs.length + ' alerte(s) ' + probs.slice(0, 3).join(' | ') : 'ok', JSON.stringify(morceaux));
  }
  fs.writeFileSync(path.join(pngdir, 'rapport.json'), JSON.stringify(rapport, null, 1));
  await b.close();
})();
