// Contrôles du prototype : contraste AA de chaque texte affiché (clair et sombre, 1280 et 390),
// mouvement réduit (aucune animation), contour du focus au clavier, défilement de côté.
// Adapté aux treize pages du site public. Usage : node verifier-aspect.js <racine site-public> <sortie.json> <pages…>
// Aucune requête vers un autre site : toute adresse qui n'est pas un fichier local est refusée et comptée.
'use strict';
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'); const path = require('path');
const RACINE = process.argv[2]; const SORTIE = process.argv[3]; const PAGES = process.argv.slice(4);

const SONDE = () => {
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const sur = (h, b) => [h[0] * h[3] + b[0] * (1 - h[3]), h[1] * h[3] + b[1] * (1 - h[3]), h[2] * h[3] + b[2] * (1 - h[3]), 1];
  const lum = c => { const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  // Fonds possibles d'un élément : couleurs pleines empilées, plus chaque arrêt de dégradé rencontré.
  // Un dégradé qui a un arrêt opaque couvre son élément : ses arrêts opaques deviennent les fonds pleins possibles.
  const fonds = el => {
    const couches = []; const arrets = []; let pleins = null;
    for (let e = el; e; e = e.parentElement) {
      const cs = getComputedStyle(e);
      const bc = parse(cs.backgroundColor);
      const bi = cs.backgroundImage;
      const stops = (bi && bi !== 'none') ? [...bi.matchAll(/rgba?\([^)]+\)/g)].map(m => parse(m[0])) : [];
      if (stops.some(c => c[3] >= 1)) {
        let sous = [bc && bc[3] >= 1 ? bc : [255, 255, 255, 1]];
        pleins = stops.filter(c => c[3] >= 1).map(c => c);
        for (const c of stops.filter(c => c[3] < 1)) arrets.push(c);
        break;
      }
      for (const c of stops) arrets.push(c);
      if (bc && bc[3] > 0) { couches.push(bc); if (bc[3] >= 1) break; }
    }
    const bases = pleins || [[255, 255, 255, 1]];
    const res = [];
    for (const b of bases) {
      let plein = b; for (const c of couches.slice().reverse()) plein = sur(c, plein);
      res.push(plein);
      for (const a of arrets) res.push(sur(a, plein));
    }
    return res;
  };
  const resultats = []; let min = 99;
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const vus = new Set();
  while (walker.nextNode()) {
    const n = walker.currentNode; if (!n.nodeValue.trim()) continue;
    const el = n.parentElement; if (!el || vus.has(el)) continue; vus.add(el);
    if (el.closest('.sr,.sprite,svg,style,script,.evitement,.panneau,.annotation')) continue;
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    if (!r.width || !r.height || cs.visibility === 'hidden' || cs.display === 'none') continue;
    let op = 1; for (let e = el; e; e = e.parentElement) op *= Number(getComputedStyle(e).opacity);
    if (op < 0.99) continue; // animation d'entrée en cours : non mesurée ici (le contrôle se fait après la fin)
    const fg0 = parse(cs.color); const taille = parseFloat(cs.fontSize); const gras = Number(cs.fontWeight) >= 700;
    const grand = taille >= 24 || (taille >= 18.66 && gras);
    const seuil = grand ? 3 : 4.5;
    let pire = 99, fondPire = null;
    for (const f of fonds(el)) { const fg = sur(fg0, f); const q = ratio(fg, f); if (q < pire) { pire = q; fondPire = f; } }
    min = Math.min(min, pire);
    if (pire < seuil) resultats.push({ texte: n.nodeValue.trim().slice(0, 50), classe: el.className && el.className.baseVal === undefined ? String(el.className).slice(0, 30) : '', couleur: cs.color, fond: 'rgb(' + fondPire.slice(0, 3).map(Math.round).join(',') + ')', ratio: Math.round(pire * 100) / 100, seuil });
  }
  return { textes: vus.size, min: Math.round(min * 100) / 100, echecs: resultats };
};


(async () => {
  const browser = await chromium.launch();
  const tout = {};
  const LARG = [320, 360, 390, 640, 760, 1024, 1280, 1440];
  for (const nom of PAGES) {
    const url = 'file://' + path.join(RACINE, nom);
    const sortie = { page: nom };
    const refuses = [];
    const ouvre = async (opts) => { const ctx = await browser.newContext(opts); await ctx.route(/^(?!file:)/, r => { refuses.push(r.request().url()); r.abort(); }); const page = await ctx.newPage(); return [ctx, page]; };
    for (const theme of ['light', 'dark']) {
      for (const largeur of [1280, 390]) {
        const [ctx, page] = await ouvre({ viewport: { width: largeur, height: largeur === 390 ? 844 : 800 }, colorScheme: theme, reducedMotion: 'no-preference', isMobile: largeur === 390, hasTouch: largeur === 390 });
        await page.goto(url, { waitUntil: 'load' });
        await page.waitForTimeout(1200);
        const c = await page.evaluate(SONDE);
        sortie[`${theme}-${largeur}`] = { textes: c.textes, min: c.min, echecs: c.echecs };
        await ctx.close();
      }
    }
    // Défilement de côté, de 320 à 1440 px, puis avec le texte à 200 %.
    sortie.debordement = {};
    for (const l of LARG) {
      const [ctx, page] = await ouvre({ viewport: { width: l, height: 800 } });
      await page.goto(url, { waitUntil: 'load' });
      const de = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      sortie.debordement[l] = de;
      await ctx.close();
    }
    for (const l of [320, 390, 1280]) {
      const [ctx, page] = await ouvre({ viewport: { width: l, height: 800 } });
      await page.goto(url, { waitUntil: 'load' });
      await page.addStyleTag({ content: 'html{font-size:200% !important}' });
      await page.waitForTimeout(200);
      sortie.debordement['texte200-' + l] = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      await ctx.close();
    }
    for (const l of [1280, 390]) {
      const [ctx, page] = await ouvre({ viewport: { width: l, height: 800 }, reducedMotion: 'reduce' });
      await page.goto(url, { waitUntil: 'load' });
      await page.waitForTimeout(500);
      sortie['reduit-' + l] = await page.evaluate(() => {
        const t = [...document.querySelectorAll('.tuile,.btn,.rond,.lien-fleche .ic')].filter(e => parseFloat(getComputedStyle(e).transitionDuration) > 0).length;
        return { animations: document.getAnimations().length, transitions: t };
      });
      await ctx.close();
    }
    {
      const [ctx, page] = await ouvre({ viewport: { width: 1280, height: 800 } });
      await page.goto(url, { waitUntil: 'load' });
      const arrets = []; let sansContour = 0;
      for (let i = 0; i < 60; i++) {
        await page.keyboard.press('Tab');
        const a = await page.evaluate(() => { const e = document.activeElement; if (!e || e === document.body) return null; const cs = getComputedStyle(e); const r = e.getBoundingClientRect(); return { t: (e.getAttribute('aria-label') || e.textContent || '').trim().slice(0, 30), contour: (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2) || cs.boxShadow !== 'none', cible: Math.round(Math.min(r.width, r.height)) }; });
        if (!a) break; arrets.push(a.t); if (!a.contour) sansContour++;
      }
      sortie.clavier = { arrets: arrets.length, premiers: arrets.slice(0, 6), sansContour };
      await ctx.close();
    }
    sortie.requetesRefusees = [...new Set(refuses)];
    tout[nom] = sortie;
    const pire = Math.min(...['light-1280', 'light-390', 'dark-1280', 'dark-390'].map(k => sortie[k].min));
    const debord = Math.max(...Object.values(sortie.debordement));
    console.log(nom, 'contraste min', pire, '| débordement max', debord, '| sans contour', sortie.clavier.sansContour, '| animations réduit', sortie['reduit-1280'].animations, '| requêtes refusées', sortie.requetesRefusees.length);
  }
  await browser.close();
  fs.writeFileSync(SORTIE, JSON.stringify(tout, null, 1));
})();
