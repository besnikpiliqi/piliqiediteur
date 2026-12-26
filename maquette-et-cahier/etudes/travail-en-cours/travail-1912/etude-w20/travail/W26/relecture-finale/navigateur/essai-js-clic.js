const { chromium } = require('playwright');
const fs = require('fs');
const B = 'http://127.0.0.1:8765/';
const essais = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
(async () => {
  const man = await (await fetch(B + 'manifeste.json')).json();
  const nom = {}; const idx = {};
  for (const [nn, v] of Object.entries(man.parties)) { idx[nn] = {}; v.pages.forEach((p, i) => { idx[nn][p[0]] = i; nom[nn + '-' + i] = nn + ':' + p[0]; }); }
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'fr-FR' });
  const p = await ctx.newPage();
  const lire = async () => p.evaluate(() => {
    const t = e => e ? e.textContent.trim().replace(/\s+/g, ' ') : '';
    const vis = e => { if (!e) return false; const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
    const dl = [...document.querySelectorAll('section.fenetre,[role=dialog],.ov,.voile')].filter(vis);
    const ong = document.querySelector('.bloc-onglets13 .filtre--actif, [role=tab][aria-selected=true]');
    const fil = t(document.querySelector('.fil-ariane, nav[aria-label*="Ariane"]'));
    const side = t(document.querySelector('.side .ni.on'));
    const h1 = t(document.querySelector('main h1, h1'));
    const m = (fil + ' ' + side + ' ' + h1).match(/\b(0[3-7]\d\d)\b/);
    return { who: t(document.querySelector('.who-t')), onglet: t(ong), dossier: m ? m[1] : '', fil, side, h1: h1.slice(0, 80), fenetres: dl.length, bulle: t(document.querySelector('.qr-bulle, .bulle-essai, #bulle')) };
  });
  const res = [];
  for (const e of essais) {
    const r = { ...e };
    try {
      const i = idx[e.nn] && idx[e.nn][e.page];
      if (i == null) { r.resultat = 'PAGE ABSENTE DU MANIFESTE'; res.push(r); continue; }
      await p.goto(B + 'page.html#p-' + e.nn + '-' + i); await p.waitForTimeout(1200);
      await p.evaluate(() => location.reload()); await p.waitForTimeout(1500);
      r.source = await lire(); r.hash0 = await p.evaluate(() => location.hash);
      const trouve = await p.evaluate(({ lib, zone, ctxt }) => {
        const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
        let scope;
        if (zone === 'menu') scope = [document.querySelector('.side')];
        else if (zone === 'fenetre') scope = [...document.querySelectorAll('section.fenetre,[role=dialog],.ov')];
        else scope = [document.querySelector('main') || document.body];
        const c = [];
        for (const s of scope) if (s) s.querySelectorAll('a,button,[role=button],summary,label').forEach(el => {
          const tx = el.textContent.trim().replace(/\s+/g, ' ');
          const al = (el.getAttribute('aria-label') || '').trim();
          if ((tx === lib || al === lib || tx.startsWith(lib + ' ') || tx.endsWith(' ' + lib)) && vis(el)) c.push(el);
        });
        let el = c[0];
        if (ctxt) el = c.find(x => { let p = x; for (let k = 0; k < 6 && p; k++, p = p.parentElement) if (p.textContent.includes(ctxt)) return true; return false; }) || el;
        if (!el) return { n: 0 };
        el.setAttribute('data-relecture', '1');
        return { n: c.length, tag: el.tagName, href: el.getAttribute('href') || '', essai: el.getAttribute('data-essai') || '', cls: el.className };
      }, { lib: e.libelle, zone: e.zone, ctxt: e.contexte || '' });
      r.element = trouve;
      if (!trouve.n) { r.resultat = 'BOUTON INTROUVABLE'; res.push(r); continue; }
      await p.evaluate(() => document.querySelector('[data-relecture="1"]').click()).catch(err => { r.erreur_clic = String(err).slice(0, 120); });
      await p.waitForTimeout(1500);
      const h = await p.evaluate(() => location.hash);
      r.hash1 = h;
      const m = /^#p-(.+)-(\d+)$/.exec(h);
      r.arrivee = m ? (nom[m[1] + '-' + m[2]] || h) : h;
      r.cible = await lire();
      r.bulle = await p.evaluate(() => { const x = [...document.querySelectorAll('div,span')].find(d => /n’est pas encore|n’a pas pu|pas dans la maquette/.test(d.textContent) && d.children.length === 0); return x ? x.textContent.trim() : ''; });
      // jugement
      const pb = [];
      const meme = h === r.hash0;
      if (e.attendu === 'affichage') { if (!meme) pb.push('a changé de page (' + r.arrivee + ')'); }
      else if (e.attendu === 'depart') { if (meme) pb.push('pas de navigation'); if (r.cible.fenetres) pb.push('fenêtre encore ouverte'); if (r.cible.who !== r.source.who) pb.push('autre compte'); }
      else if (e.attendu) { if (r.arrivee !== e.attendu) pb.push('cible ' + r.arrivee + ' au lieu de ' + e.attendu); }
      if (e.attendu !== 'affichage' && e.attendu !== 'depart') {
        if (meme) pb.push('aucune navigation' + (r.bulle ? ' (' + r.bulle + ')' : ''));
        if (r.cible.who && r.source.who && r.cible.who !== r.source.who) pb.push('autre compte : ' + r.cible.who);
      }
      if (e.regle === 'synthese') {
        const d = (e.libelle.match(/^(\d{4})/) || [])[1];
        if (r.cible.dossier !== d) pb.push('dossier ' + (r.cible.dossier || '?') + ' au lieu de ' + d);
        if (r.cible.onglet !== 'Synthèse') pb.push('onglet actif « ' + (r.cible.onglet || 'aucun') + ' » au lieu de « Synthèse »');
        if (r.cible.fenetres) pb.push('fenêtre ouverte');
      }
      if (e.regle === 'onglet') {
        if (r.cible.dossier !== r.source.dossier) pb.push('dossier ' + (r.cible.dossier || '?') + ' au lieu de ' + r.source.dossier);
        if (r.cible.onglet !== e.libelle) pb.push('onglet actif « ' + (r.cible.onglet || 'aucun') + ' »');
        if (r.cible.fenetres) pb.push('fenêtre ouverte');
      }
      r.resultat = pb.length ? 'FAUX : ' + pb.join(' ; ') : 'BON';
    } catch (err) { r.resultat = 'ERREUR ' + String(err).slice(0, 150); }
    res.push(r);
    console.log((res.length) + '. [' + e.g + '] ' + e.nn + ':' + e.page + ' « ' + e.libelle + ' » → ' + (r.arrivee || '') + ' :: ' + r.resultat);
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(res, null, 1));
  await b.close();
})();
