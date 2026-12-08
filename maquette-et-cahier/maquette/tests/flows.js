// Joue les 11 parcours guidés (33 étapes) par l'interface : boutons, fenêtres, formulaires.
const { chromium } = require('playwright');
(async () => {
  const file = process.argv[2];
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const W = ms => page.waitForTimeout(ms || 120);
  // Un élément cherché juste après un geste peut mettre un instant à paraître quand la machine est chargée (plusieurs
  // tests en même temps) : on l'attend jusqu'à `ms` ; s'il ne paraît pas, c'est une absence réelle, jamais un oubli.
  const attendre = (sel, ms) => page.waitForSelector(sel, { state: 'attached', timeout: ms || 4000 }).then(() => true, () => false);
  // `opt` : l'élément peut manquer sans que le parcours échoue (on l'attend alors un court instant seulement).
  const click = async (sel, opt) => { if (!await attendre(sel, opt ? 700 : 4000)) { if (opt) return false; throw new Error('absent : ' + sel); } const el = await page.$(sel); if (!el) { if (opt) return false; throw new Error('absent : ' + sel); } await el.click(); await W(); return true; };
  const submitModal = async () => { await click('#modal button[form]'); };
  // la fenêtre ouverte par le geste précédent : on la valide si elle paraît (court délai), sinon le geste n'en ouvre pas
  const submitSiModal = async () => { if (await attendre('#modal button[form]', 700)) await submitModal(); };
  const ev = (fn, arg) => page.evaluate(fn, arg);
  const go = async (s, i) => { await ev(() => { S.tourOpen = true; S.tourIntro = false; render(); }); await click(`#tour [data-a="tourgo"][data-s="${s}"][data-i="${i}"]`); };
  const route = r => ev(r => { S.route[S.per] = r; render(); }, r);
  const book = async (d, id) => { await route({ v: 'dos', d, t: 'pieces', x: id }); await click('main form[data-f="book"] [type="submit"]'); };
  // les charges s'ouvrent depuis leur case du tableau « type × mois »
  const ouvrirLaCaseDe = async id => {
    await attendre('main [data-a="chcase"]');
    const sel = await ev(id => { for (const b of document.querySelectorAll('main [data-a="chcase"]')) { const x = chargesCh(b.dataset.d).find(y => y.id === id); if (x && x.ty === b.dataset.ty && x.ym === b.dataset.ym) return `main [data-a="chcase"][data-ty="${b.dataset.ty}"][data-ym="${b.dataset.ym}"]`; } return null; }, id);
    if (!sel) throw new Error('case absente pour ' + id); await click(sel);
  };
  const steps = {
    '0.0': async () => {
      await click('main [data-a="chadd"]:not([data-ym])');
      await page.setInputFiles('#modal input[name="piece"]', { name: 'facture-bricoplus-BP2211.pdf', mimeType: 'application/pdf', buffer: Buffer.from('%PDF-1.4 exemple') });
      await page.fill('#modal [name="four"]', 'Brico Plus'); await page.fill('#modal [name="num"]', 'BP-2211');
      await page.fill('#modal [data-ligne] [name^="ht"]', '84,50'); await page.locator('#modal [data-ligne] [name^="ht"]').first().dispatchEvent('input'); await W();
      await submitModal(); if (await page.$('#modal button[form]')) await submitModal();
    },
    '0.1': async () => { const id = await ev(() => S.PC.find(p => p.d === '0427' && p.demo).id); await book('0427', id); },
    '1.0': async () => { const id = await ev(() => S.B.find(x => x.lib.includes('MARKETPLACE')).id); await click(`main [data-a="bkask"][data-id="${id}"]`); await submitModal(); },
    '1.1': async () => { const qid = await ev(() => S.req.find(q => q.d === '0427' && q.ty === 'bank' && q.st === 'open').id); await attendre('main form[data-f="answer"]'); const f = await page.$(`main form[data-f="answer"]:has(input[value="${qid}"])`) || await page.$('main form[data-f="answer"]'); if (!f) throw new Error('absent : main form[data-f="answer"]'); await (await f.$('[type="submit"]')).click(); await W(); await submitSiModal(); },
    '1.2': async () => {
      const ids = await ev(() => S.PC.filter(p => p.d === '0427' && p.st === 'todo' && /marketplace/i.test((p.four || '') + (p.fn || ''))).map(p => p.id));
      for (const id of ids) await book('0427', id);
      await go(1, 2); const bid = await ev(() => S.B.find(x => x.lib.includes('MARKETPLACE')).id);
      if (await ev(id => S.B.find(x => x.id === id).st === 'ok', bid)) return;
      await attendre(`main [data-a="bkok"][data-id="${bid}"], main [data-a="bkman"][data-id="${bid}"]`);
      if (!await click(`main [data-a="bkok"][data-id="${bid}"]`, 1)) { await click(`main [data-a="bkman"][data-id="${bid}"]`); await submitModal(); }
    },
    '2.0': async () => { await click('main [data-a="tvaprep"]'); await click('main [data-a="tvasend"]'); await submitSiModal(); },
    '2.1': async () => { await click('main [data-a="tvaok"]'); if (await attendre('#modal [data-a="tvaok2"],#modal button[form]', 700)) await click('#modal [data-a="tvaok2"],#modal button[form]'); },
    '2.2': async () => { await click('main [data-a="tvaedi"]'); await W(3500); },
    '3.0': async () => { await click('main [data-a="share"]'); await submitSiModal(); },
    '3.1': async () => { await attendre('main [data-c][data-k="banque"], main input[name="banque"][data-c]'); const el = await page.$('main [data-c][data-k="banque"], main input[name="banque"][data-c]'); if (!el) throw new Error('interrupteur banque absent'); await el.click(); await W(); },
    '3.2': async () => { await click('main [data-a="bkall"]'); await submitSiModal(); },
    '4.0': async () => { await click('main [data-a="invite"]'); await submitSiModal(); },
    '4.1': async () => { await attendre('main [data-a="accept"], main [data-a="askinv"]'); if (!await click('main [data-a="accept"]', 1)) await click('main [data-a="askinv"]'); await submitSiModal(); },
    '5.0': async () => { await click('main [data-a="dsn"]'); await submitSiModal(); },
    '5.1': async () => { await click('main form[data-f="vars"] [type="submit"]'); },
    '5.2': async () => { for (let k = 0; k < 6; k++) { await go(5, 2); await attendre('main [data-a^="paie"]:not([data-a="paierel"])', 1500); const a = await page.$('main [data-a="paiecalc"],main [data-a="paiectl"],main [data-a="paiepub"],main [data-a^="paie"]:not([data-a="paierel"])'); if (!a) break; await a.click(); await W(); await submitSiModal(); if (await ev(() => S.paie['0427'].dec.st === 'pub')) break; } },
    '6.0': async () => { const id = await ev(() => S.PC.find(p => p.dup && p.st === 'todo').id); await route({ v: 'dos', d: '0427', t: 'pieces', x: id }); await click('main [data-a="rejpc"]'); await submitModal(); },
    '6.1': async () => { const id = await ev(() => S.PC.find(x => x.num === 'QM-5631').id); await book('0427', id); },
    '6.2': async () => { await click('main form[data-f="ispub"] [type="submit"]'); },
    '7.0': async () => { await ouvrirLaCaseDe('pc35'); await click('#modal [data-a="chsc"][data-id="pc35"]'); await submitModal(); await click('#modal [data-a="chcasefin"]', 1); },
    '7.1': async () => { await ouvrirLaCaseDe('pc32'); await click('#modal [data-a="chval"][data-id="pc32"]'); await submitModal(); await click('#modal [data-a="chcasefin"]', 1); },
    '8.1': async () => { await click('main [data-a="credfix"]'); await submitModal(); },
    '9.0': async () => { await click('main [data-a="lpid"]'); await page.setInputFiles('#modal [name="pidf"]', { name: 'piece-identite.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('x') }); await submitModal(); },
    '9.1': async () => { const ids = await ev(() => S.PC.filter(p => p.d === '0633' && p.kind === 'zt' && p.st !== 'ok').map(p => p.id)); for (const id of ids) await book('0633', id); },
    '10.0': async () => { const ids = await ev(() => S.PC.filter(p => p.d === '0702' && p.kind === 'zt' && p.st !== 'ok').map(p => p.id)); for (const id of ids) await book('0702', id); },
    '10.1': async () => { await click('main [data-a="tvaprep"]'); await click('main [data-a="tvasend"]'); await submitSiModal(); },
    '10.2': async () => { await click('main [data-a="tvaok"]'); await submitSiModal(); },
    '11.0': async () => { await click('main [data-a="newcli"]'); await click('#modal [data-a="ncpick"][data-i="0"]'); await submitModal(); },
    '11.1': async () => { await click('main [data-a="onbdo"][data-k="lcb"]'); await click('main [data-a="onbdo"][data-k="lm"]'); },
    '11.2': async () => {
      const d = await ev(() => NLIST()[0]);
      for (let k = 0; k < 14; k++) {
        const left = await ev(d => onbSteps(d).filter(s => !s.ok).map(s => s.k), d); if (!left.length) break;
        const s = left[0];
        if (s === 'mand') { await attendre('main [data-c="onbm"]:not(:checked)'); const bx = await page.$$('main [data-c="onbm"]:not(:checked)'); if (!bx.length) throw new Error('absent : main [data-c="onbm"]:not(:checked)'); await bx[0].click(); await W(); continue; }
        await attendre('main [data-a="onbdo"], main [data-a="onbfec"]');
        if (s === 'fec' && await page.$('main [data-a="onbfec"]')) { await click('main [data-a="onbfec"]'); await click('#modal [data-a="onbfecok"]'); continue; }
        const a = { lcb: 'lcb', lm: 'lmsig', conf: 'conf', fec: 'open', lk: 'acc', bank: 'bank' }[s];
        const el = await page.$(`main [data-a="onbdo"][data-k="${s === 'bank' ? 'bankon' : a}"]`) || await page.$(`main [data-a="onbdo"][data-k="${a}"]`) || await page.$(`main [data-a="onbdo"][data-k="inv"]`);
        if (!el) throw new Error('absent : main [data-a="onbdo"] pour l\'étape ' + s);
        await el.click(); await W();
      }
    },
  };
  const n = await ev(() => TOUR.map(sc => sc.steps.length));
  let fails = 0;
  for (let s = 0; s < n.length; s++) for (let i = 0; i < n[s]; i++) {
    const k = s + '.' + i, e0 = errs.length;
    try { await go(s, i); if (steps[k]) await steps[k](); await page.evaluate(() => closeModal()); await go(s, i); }
    catch (e) { errs.push(k + ' : ' + e.message.split('\n')[0]); }
    const ok = await ev(([s, i]) => stepDone(TOUR[s], i), [s, i]);
    if (!ok) fails++;
    console.log((ok ? 'OK  ' : 'ÉCHEC ') + k + ' ' + (await ev(([s, i]) => TOUR[s].steps[i].tx, [s, i])).slice(0, 90) + (errs.length > e0 ? '\n     ↳ ' + errs.slice(e0).join('\n     ↳ ') : ''));
  }
  const prog = await ev(() => tourProgress());
  console.log(`\nParcours : ${prog.done}/${prog.total} · échecs ${fails} · erreurs ${errs.length}`);
  // contrôle de rôle : M. Joseph (responsable des Halles) ne voit pas la TVA de Maison Ferrand
  const mj = await ev(async () => { await Pont.regarder('mjoseph'); S.route.mjoseph = { v: 'fin', t: 'tva' }; render(); return { nav: !!document.querySelector('#side [data-r*="\\"tva\\""]'), lock: !!document.querySelector('main .lockbox, main .lock') , txt: document.querySelector('main').innerText.slice(0, 120) }; });
  console.log('M. Joseph / TVA :', JSON.stringify(mj));
  if (process.env.SHOTS) {
    const L = [['a-shaddad-charges', 'shaddad', { v: 'fin', t: 'charges' }], ['a-shaddad-tva', 'shaddad', { v: 'fin', t: 'tva' }], ['a-cferrand-tva', 'cferrand', { v: 'fin', t: 'tva' }], ['a-ines-0633-marge', 'ines', { v: 'dos', d: '0633', t: 'stock', x: 'marge' }], ['a-nlebrun-lp', 'nlebrun', { v: 'fin', t: 'stock', x: 'lp' }]];
    for (const [nm, per, r] of L) { await ev(async ([per, r]) => { S.tourOpen = false; await Pont.regarder(per); S.route[per] = r; render(); window.scrollTo(0, 0); }, [per, r]); await W(200); await page.screenshot({ path: process.env.SHOTS + '/' + nm + '.png', fullPage: true }); }
    await ev(async () => { await Pont.regarder('paul'); S.route.paul = { v: 'dos', d: '0641', t: 'charges' }; render(); });
    await click('main [data-a="chview"][data-id="pc32"], main [data-a="chview"]'); await W(200);
    await page.screenshot({ path: process.env.SHOTS + '/a-paul-chview.png' });
  }
  await b.close();
  process.exit(fails || errs.length ? 1 : 0);
})();
