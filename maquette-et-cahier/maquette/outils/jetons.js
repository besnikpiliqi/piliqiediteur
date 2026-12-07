// Relève les jetons de style effectifs de la maquette (après toutes les feuilles CSS), par espace, en clair et en sombre.
//   node outils/jetons.js piliqi-demo.html > jetons.md
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const file = process.argv[2];
  const css = fs.readdirSync(path.join(__dirname, '..', 'demo')).filter(f => f.endsWith('.css')).map(f => fs.readFileSync(path.join(__dirname, '..', 'demo', f), 'utf-8')).join('\n');
  const noms = [...new Set([...css.matchAll(/(--[a-z0-9-]+)\s*:/gi)].map(m => m[1]))];
  const b = await chromium.launch(); const R = {};
  for (const [theme, cs] of [['clair', 'light'], ['sombre', 'dark']]) {
    const page = await b.newPage({ viewport: { width: 1440, height: 900 }, colorScheme: cs });
    await page.goto('file://' + path.resolve(file)); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(300);
    for (const [esp, per, r] of [['cabinet', 'claire', { v: 'home' }], ['société', 'jmorel', { v: 'acc' }], ['etablissement', 'hperrin', { v: 'm', g: 'MTR', t: 'dash' }]]) {
      R[esp + ' · ' + theme] = await page.evaluate(([per, r, noms]) => {
        S.per = per; S.route[per] = r; S.tourOpen = false; render();
        const cs = getComputedStyle(document.body), h1 = document.querySelector('main h1'), card = document.querySelector('main .card, main section, main .fi-section');
        const o = { 'police du texte': cs.fontFamily, 'taille du texte': cs.fontSize, 'fond de page': cs.backgroundColor };
        if (h1) { const h = getComputedStyle(h1); o['titre h1'] = h.fontFamily.split(',')[0] + ' ' + h.fontWeight + ' ' + h.fontSize; }
        for (const n of noms) { const v = cs.getPropertyValue(n).trim(); if (v) o[n] = v; }
        return o;
      }, [per, r, noms]);
    }
    await page.close();
  }
  const cles = [...new Set(Object.values(R).flatMap(o => Object.keys(o)))];
  const cols = Object.keys(R);
  const L = ['| Jeton | ' + cols.join(' | ') + ' |', '| --- |' + cols.map(() => ' --- |').join('')];
  for (const k of cles) { const vals = cols.map(c => (R[c][k] || '').replace(/\|/g, '\\|')); if (vals.every(v => !v)) continue; L.push(`| \`${k}\` | ` + vals.map(v => v.length > 60 ? v.slice(0, 57) + '…' : v).join(' | ') + ' |'); }
  console.log(L.join('\n'));
  await b.close();
})();
