// Crée un client de chaque type depuis l'assistant, puis fait toute la mise en place par l'interface.
const { chromium } = require('playwright');
(async () => {
  const [file, outdir] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const W = ms => page.waitForTimeout(ms || 100);
  const ev = (fn, a) => page.evaluate(fn, a);
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await W(); };
  await ev(async () => { S.tourOpen = false; await Pont.regarder('paul'); S.route.paul = { v: 'home' }; render(); });
  const shot = async n => { if (outdir) await page.screenshot({ path: outdir + '/' + n + '.png' }); };
  const n = await ev(() => DIRX.length);
  for (let i = 0; i < n; i++) {
    await ev(() => go({ v: 'home' }));
    await click('main [data-a="newcli"]');
    if (i === 6) { await page.fill('#modal input[name="q"]', 'nova'); await click('#modal [data-a="ncfind"]'); }
    else await click(`#modal [data-a="ncpick"][data-i="${i}"]`);
    if (i === 1) await shot('n-wizard');
    await click('#modal button[form="f-newcli"]');
    const d = await ev(() => S.route.paul.d);
    const ty = await ev(d => DOS[d].ty + ' · ' + DOS[d].nom + ' · TVA ' + DOS[d].tva + ' · ' + DOS[d].honTxt, d);
    if (i === 0) await shot('n-onb-start');
    // étapes
    for (let k = 0; k < 14; k++) {
      const left = await ev(d => onbSteps(d).filter(s => !s.ok).map(s => s.k), d);
      if (!left.length) break;
      const s = left[0];
      if (s === 'mand') { const boxes = await page.$$('main [data-c="onbm"]:not(:checked)'); if (!boxes.length) throw new Error('mandats'); await boxes[0].click(); await W(); continue; }
      if (s === 'fec' && await page.$('main [data-a="onbfec"]')) { await click('main [data-a="onbfec"]'); if (i === 0) await shot('n-fec'); await click('#modal [data-a="onbfecok"]'); continue; }
      const map = { lcb: 'lcb', lm: 'lm', conf: 'conf', fec: 'open', lk: 'inv', bank: 'bank' };
      const order = ['lmsig', 'acc', 'bankon', map[s]];
      let done = false;
      for (const a of order) { const el = await page.$(`main [data-a="onbdo"][data-k="${a}"]:not([disabled])`); if (el) { await el.click(); await W(); done = true; break; } }
      if (!done) throw new Error('aucune action pour ' + s + ' (' + d + ')');
    }
    const left = await ev(d => onbLeft(d), d);
    for (const t of ['fiche', 'mission', 'onb']) await ev(([d, t]) => go({ v: 'dos', d, t }), [d, t]);
    if (i === 0) { await ev(d => go({ v: 'dos', d, t: 'fiche' }), d); await shot('n-fiche-new'); await ev(d => go({ v: 'dos', d, t: 'mission' }), d); await shot('n-lm'); }
    console.log((left ? 'RESTE ' + left : 'OK   ') + ' ' + d + ' ' + ty);
  }
  // persistance : rechargement de la page
  await page.reload(); await W(500);
  const after = await ev(async () => { await Pont.regarder('paul'); S.route.paul = { v: 'home' }; render(); return { nl: NLIST(), side: document.querySelectorAll('#side [data-r*="onb"]').length, home: !!document.querySelector('main').innerText.match(/Dossiers en mise en place/) }; });
  console.log('après rechargement :', JSON.stringify(after));
  await shot('n-home');
  // tous les écrans des nouveaux dossiers, pour chaque personne du cabinet
  const bad = await ev(async () => { const out = []; for (const per of Object.keys(AUTEURS).filter(k => personne(k).sp === 'cab')) for (const d of NLIST()) for (const t of ['onb', 'fiche', 'mission']) { await Pont.regarder(per); S.route[per] = { v: 'dos', d, t }; try { render(); const m = document.querySelector('main').innerText; if (/indisponible|undefined|NaN/.test(m)) out.push(per + ' ' + d + ' ' + t + ' : ' + (m.match(/.{0,40}(indisponible|undefined|NaN).{0,40}/) || [''])[0]); } catch (e) { out.push(per + ' ' + d + ' ' + t + ' : ' + e.message); } } return out; });
  console.log('écrans en défaut :', bad.length); bad.slice(0, 10).forEach(x => console.log('  ' + x));
  // fiche des dossiers existants, côté cabinet et dans le miroir du client
  const fiche = await ev(async () => { const out = []; for (const d of DLIST) { await Pont.regarder('paul'); S.route.paul = { v: 'dos', d, t: 'fiche' }; render(); const m = document.querySelector('main').innerText; if (/undefined|NaN|indisponible/.test(m)) out.push('cab ' + d); } return out; });
  console.log('fiches existantes en défaut :', JSON.stringify(fiche));
  await ev(async () => { await Pont.regarder('paul'); S.route.paul = { v: 'dos', d: '0641', t: 'fiche' }; render(); }); await shot('n-fiche-0641');
  await ev(async () => { await Pont.regarder('shaddad'); S.route.shaddad = { v: 'mir', t: 'fiche' }; render(); });
  const mir = await ev(() => ({ txt: document.querySelector('main').innerText.slice(0, 200), budget: /Budget temps/.test(document.querySelector('main').innerText) }));
  console.log('miroir fiche :', JSON.stringify(mir));
  console.log('erreurs :', errs.length); errs.slice(0, 10).forEach(e => console.log('  ' + e));
  await b.close();
})();
