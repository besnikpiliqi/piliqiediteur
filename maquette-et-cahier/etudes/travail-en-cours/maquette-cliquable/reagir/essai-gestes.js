// Essai des gestes d'affichage : pour chaque sorte de l'échantillon, ouvre la page, touche le premier geste visible de cette
// sorte et regarde si l'écran a changé (DOM, bulle, infobulle, thème). Sortie : reagir/essai-gestes.json et un résumé.
const { chromium } = require('playwright');
const fs = require('fs');
const ech = JSON.parse(fs.readFileSync(__dirname + '/echantillon.json', 'utf8'));
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 } });
  const pg = await ctx.newPage();
  const res = [], erreurs = [];
  pg.on('pageerror', e => erreurs.push(String(e).slice(0, 200)));
  for (const s of ech) {
    const [tag, da, role, dial, cls] = s.sorte;
    for (const p of s.pages) {
      const r = { sorte: s.sorte.join('|'), page: p.nn + ':' + p.page };
      try {
        await pg.goto('about:blank');
        await pg.goto('http://127.0.0.1:8765/essai.html#p-' + p.nn + '-' + p.i);
        await pg.waitForFunction(() => !!document.getElementById('qr-bande') && !document.querySelector('.parties'), null, { timeout: 15000 });
        await pg.waitForTimeout(150);
        const sel = tag + '[data-essai="affichage"]' + (da ? '[data-a="' + da + '"]' : ':not([data-a])') + (role ? '[role="' + role + '"]' : ':not([role])');
        const h = await pg.evaluateHandle(([sel, dial, cls]) => {
          const l = Array.from(document.querySelectorAll(sel)).filter(x => {
            const d = !!x.closest('.voile,.ov,.pile-m__voile,[role="dialog"]') && !x.matches('.voile,.ov,.pile-m__voile');
            if (dial && !d && !x.matches('.voile,.ov,.pile-m__voile')) return false;
            if (!dial && d) return false;
            for (const c of (cls ? cls.split(' ') : [])) if (!x.classList.contains(c)) return false;
            if (x.closest('[inert]')) return false;
            x.scrollIntoView({ block: 'center' });
            const rc = x.getBoundingClientRect(); if (!(rc.width > 0 && rc.height > 0) || getComputedStyle(x).visibility === 'hidden') return false;
            if (x.matches('.voile,.ov,.pile-m__voile,.scrim')) return true;
            const h = document.elementFromPoint(rc.left + rc.width / 2, rc.top + rc.height / 2); return !!h && (h === x || x.contains(h) || h.contains(x) && h.tagName === 'LABEL');
          });
          return l.find(x => !x.classList.contains('on') && x.getAttribute('aria-pressed') !== 'true' && x.getAttribute('aria-selected') !== 'true') || l[0] || null;
        }, [sel, dial, cls]);
        const el = h.asElement();
        if (!el) { r.etat = 'introuvable'; res.push(r); continue; }
        const avant = await pg.evaluate(() => { const c = document.body.cloneNode(true); c.querySelectorAll('#qr-bande,#charge,#qr-info').forEach(x => x.remove()); return (document.documentElement.getAttribute('data-theme') || '') + Array.from(document.querySelectorAll('input')).map(x => x.checked ? 1 : 0).join('') + ':' + c.innerHTML; });
        const url0 = pg.url();
        r.libelle = (await el.evaluate(x => ((x.getAttribute('aria-label') || '') + ' ' + x.textContent).replace(/\s+/g, ' ').trim().slice(0, 50)));
        await el.scrollIntoViewIfNeeded().catch(() => {});
        await el.click({ timeout: 3000, position: (await el.evaluate(x => x.matches('.voile,.ov,.pile-m__voile,.scrim'))) ? { x: 5, y: 5 } : undefined }).catch(e => { r.clic = String(e).slice(0, 120); });
        await pg.waitForTimeout(200);
        const apres = await pg.evaluate(() => { const c = document.body.cloneNode(true); c.querySelectorAll('#qr-bande,#charge,#qr-info').forEach(x => x.remove()); return (document.documentElement.getAttribute('data-theme') || '') + Array.from(document.querySelectorAll('input')).map(x => x.checked ? 1 : 0).join('') + ':' + c.innerHTML; });
        const vu = await pg.evaluate(() => ({ bulle: (document.getElementById('charge') || {}).textContent || '', info: !!document.getElementById('qr-info'), theme: document.documentElement.getAttribute('data-theme') || '', ferme: document.querySelectorAll('.qr-ferme').length, open: !!document.querySelector('#side.open, body.nav-open') }));
        r.change = avant !== apres; r.bulle = vu.bulle; r.info = vu.info; r.ferme = vu.ferme; r.url = pg.url() !== url0 ? pg.url().replace(/^.*#/, '#') : '';
        r.etat = (r.change || r.bulle && r.bulle !== 'Ouverture…' || r.info || r.url) ? 'réagit' : 'rien';
      } catch (e) { r.etat = 'erreur'; r.err = String(e).slice(0, 160); }
      res.push(r);
    }
  }
  fs.writeFileSync(__dirname + '/essai-gestes.json', JSON.stringify({ res, erreurs }, null, 1));
  const parSorte = {};
  for (const r of res) { const k = r.sorte; parSorte[k] = parSorte[k] || { réagit: 0, rien: 0, introuvable: 0, erreur: 0, ex: '' }; parSorte[k][r.etat]++; if (r.etat === 'rien' && !parSorte[k].ex) parSorte[k].ex = r.page + ' « ' + (r.libelle || '') + ' »'; }
  let t = { réagit: 0, rien: 0, introuvable: 0, erreur: 0 };
  for (const [k, v] of Object.entries(parSorte)) { for (const e in t) t[e] += v[e]; if (v.rien || v.erreur) console.log(k, JSON.stringify(v)); }
  console.log('TOTAL', JSON.stringify(t), 'erreurs JS', erreurs.length, erreurs.slice(0, 5));
  await b.close();
})();
