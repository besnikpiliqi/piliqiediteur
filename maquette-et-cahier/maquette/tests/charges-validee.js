// Une charge ajoutée puis validée reste dans le tableau « type de charge × mois », comme dans ChargesDeLaSociete::tableauDesMois().
const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const W = ms => page.waitForTimeout(ms || 150), ev = (fn, a) => page.evaluate(fn, a);
  let ok = 0; const ko = [];
  const t = (nom, v) => { if (v) ok++; else ko.push(nom); };
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await W(); };
  const qui = async (per, r) => { await ev(async ([per, r]) => { await Pont.regarder(per); S.tourOpen = false; closeModal(); S.route[per] = r; render(); }, [per, r]); await W(); };
  const laCase = (ty, ym) => ev(([ty, ym]) => { const tr = document.querySelector(`main [data-type-de-charge="${ty}"]`); if (!tr) return null; const c = tr.querySelector(`[data-ym="${ym}"]`); return c ? (c.dataset.case || 'vide') : 'absente'; }, [ty, ym]);
  const remplir = async (ty, four, num, ht) => {
    await ev(ty => { const s = document.querySelector('#modal select[name="ty"]'); s.value = ty; s.dispatchEvent(new Event('change', { bubbles: true })); }, ty); await W();
    await page.fill('#modal input[name="four"]', four); await page.fill('#modal input[name="num"]', num);
    await page.fill('#modal input[name="ht0"]', ht); await page.dispatchEvent('#modal input[name="ht0"]', 'input'); await W();
    await page.setInputFiles('#modal input[name="piece"]', { name: 'facture-' + num + '.pdf', mimeType: 'application/pdf', buffer: Buffer.from('%PDF-1.4\n%%EOF\n') });
  };
  try {
    // un type de la liste de PILIQI qui n'est pas habituel et n'a aucune charge en 2027 : sans charge, il n'a pas de ligne
    const ty = await ev(() => TYPES_PILIQI.find(k => !typesCh('0641').hab.includes(k) && !chargesCh('0641').some(x => x.ty === k)));
    t('un type sans ligne au départ existe', !!ty);
    await qui('shaddad', { v: 'fin', t: 'charges' });
    t('sans charge : pas de ligne', (await laCase(ty, '2027-12')) === null);
    // le propriétaire dépose la charge de décembre : elle attend sa validation
    await click('main [data-a="chadd"]');
    await remplir(ty, 'Cabinet Lemoine Conseil', 'HC-2027-118', '250,00');
    await click('#modal button[type=submit], #modal button[form]');
    t('déposée : sa ligne et sa case « à valider »', (await laCase(ty, '2027-12')) === 'a_valider');
    // le comptable du cabinet la valide depuis sa case
    await qui('paul', { v: 'dos', d: '0641', t: 'charges' });
    t('cabinet : la case « à valider »', (await laCase(ty, '2027-12')) === 'a_valider');
    await click(`main [data-a="chcase"][data-ty="${ty}"][data-ym="2027-12"]`);
    await click('#modal [data-a="chval"]');
    await click('#modal button[type=submit], #modal button[form]');
    await ev(() => { closeModal(); render(); }); await W();
    const st = await ev(ty => chargesCh('0641').filter(x => x.ty === ty).map(x => x.st), ty);
    t('validée en base', st.length === 1 && st[0] === 'ok');
    t('cabinet : validée, toujours dans le tableau (✓)', (await laCase(ty, '2027-12')) === 'validee');
    await page.screenshot({ path: out + '/charge-validee-cabinet.png' });
    // le propriétaire la voit validée, et le doublon est toujours refusé
    await qui('shaddad', { v: 'fin', t: 'charges' });
    t('société : validée, toujours dans le tableau (✓)', (await laCase(ty, '2027-12')) === 'validee');
    await click('main [data-a="chadd"]');
    await ev(ty => { const s = document.querySelector('#modal select[name="ty"]'); s.value = ty; s.dispatchEvent(new Event('change', { bubbles: true })); }, ty); await W();
    t('fenêtre : « déjà saisie pour décembre 2027 »', await ev(() => /déjà saisie pour décembre 2027/i.test(document.querySelector('#modal').innerText)));
    await click('#modal [data-a="mclose"]');
    // un type habituel : la charge validée garde sa case
    const L = await ev(() => chargesCh('0641').filter(x => x.st === 'ok' && x.ym.startsWith('2027')).map(x => [x.ty, x.ym]));
    let toutes = true; for (const [k, ym] of L) { if ((await laCase(k, ym)) === null || (await laCase(k, ym)) === 'vide') toutes = false; }
    t('chaque charge validée de 2027 a sa case', toutes && L.length > 0);
    // la vue « Toutes les charges » au filtre « Toute la société » : la charge de « Toute la société » y reste
    await ev(() => { const f = filtresCh('0641'); f.mg = '_soc'; render(); }); await W();
    t('filtre « Toute la société seulement » : la charge reste', (await laCase(ty, '2027-12')) === 'validee');
    await ev(() => { const f = filtresCh('0641'); f.mg = ''; render(); });
  } catch (e) { errs.push('exception : ' + e.message); }
  await b.close();
  console.log(ok + ' vérifications réussies'); ko.forEach(k => console.log('ÉCHEC : ' + k)); errs.forEach(e => console.log(e));
  if (!ko.length && !errs.length) console.log('aucune erreur');
  process.exit(ko.length || errs.length ? 1 : 0);
})();
