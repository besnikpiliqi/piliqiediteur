// La bulle d'information des lignes de vente : un « i » à côté du libellé, le texte quand on appuie
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  let ok = 0, ko = 0; const t = (c, m) => { if (c) ok++; else { ko++; console.log('ÉCHEC', m); } };
  await p.goto('file://' + file); await p.waitForTimeout(300);
  await p.evaluate(() => { localStorage.clear(); S = initState(); S.tourOpen = false; render(); });
  const go = (per, r) => p.evaluate(async ([per, r]) => { await Pont.regarder(per); S.route[per] = r; closeModal(); render(); }, [per, r]);
  const W = () => p.waitForTimeout(120);
  const popTxt = () => p.evaluate(() => { const x = document.querySelector('#pop'); return x && x.classList.contains('pop-bulle') ? x.innerText : ''; });
  /* caisse de Vincennes, T. Girard (vendeur sans droit de remise) : un produit, un service */
  await go('tgirard', { v: 'm', g: 'VIN', t: 'caisse' });
  await p.click('main [data-a="pvprod"]'); await W();
  await p.click('#modal tr[data-a="pvpadd"]:not(.pv-gris)'); await W(); await p.click('#modal [data-a="pvpok"]'); await W();
  await p.click('main [data-a="pvserv"]'); await W();
  const sid = await p.$eval('#modal input[name="services"]', x => x.value); await p.check(`#modal input[name="services"][value="${sid}"]`); await p.click('#modal button[type=submit]'); await W();
  const r = await p.evaluate(() => ({
    hp: [...document.querySelectorAll('main .pv-item .hp')].map(x => x.innerText.trim()),
    bulles: [...document.querySelectorAll('main .pv-item .fi-bulle')].map(x => x.getAttribute('aria-label')),
  }));
  t(!r.hp.some(x => /demandez à un responsable/.test(x)), 'plus aucune aide « demandez à un responsable » sous les champs');
  t(r.hp.every(x => /^Référence/.test(x)), 'seule la référence reste sous le nom du produit : ' + JSON.stringify(r.hp));
  t(r.bulles.filter(x => /PU TTC/.test(x)).length === 2 && r.bulles.filter(x => /Remise/.test(x)).length === 2 && r.bulles.filter(x => /TVA/.test(x)).length === 2, 'une bulle pour PU TTC, TVA % et Remise % de chaque ligne : ' + JSON.stringify(r.bulles));
  t(!(await popTxt()), 'rien ne s’affiche avant d’appuyer');
  const pu = (await p.$$('main .pv-item .fi-bulle[aria-label*="PU TTC"]'))[0];
  await pu.click(); await W();
  t(/Prix de la fiche du produit\. Un autre prix demande l’autorisation « accorder des remises et fixer le prix d’un service » : demandez à un responsable\./.test(await popTxt()), 'appui : la bulle du prix s’affiche');
  t(await pu.getAttribute('aria-expanded') === 'true', 'aria-expanded à true');
  await pu.click(); await W();
  t(!(await popTxt()) && await pu.getAttribute('aria-expanded') === 'false', 'second appui : la bulle se ferme');
  const rem = (await p.$$('main .pv-item .fi-bulle[aria-label*="Remise"]'))[1];
  await rem.click(); await W(); t(/Une remise demande/.test(await popTxt()), 'bulle de la remise');
  const tva = (await p.$$('main .pv-item .fi-bulle[aria-label*="TVA"]'))[1];
  await tva.click(); await W(); t(/Taux du prix de référence du service/.test(await popTxt()), 'un autre « i » remplace la bulle ouverte');
  await p.keyboard.press('Escape'); await W(); t(!(await popTxt()), 'Échap ferme la bulle');
  await tva.click(); await W(); await p.mouse.click(700, 120); await W(); t(!(await popTxt()), 'un clic ailleurs ferme la bulle');
  await tva.click(); await W(); await p.mouse.wheel(0, 300); await p.waitForTimeout(300); t(!(await popTxt()), 'la bulle se ferme quand la page défile');
  await tva.scrollIntoViewIfNeeded();
  /* la bulle s'ouvre au clavier aussi */
  await tva.focus(); await p.keyboard.press('Enter'); await W(); t(/Taux du prix/.test(await popTxt()), 'Entrée sur le « i » ouvre la bulle');
  await p.keyboard.press('Escape');
  /* avec le droit de remise (H. Perrin, responsable de Montreuil) : pas de bulle sur le prix ni la remise */
  await go('hperrin', { v: 'm', g: 'MTR', t: 'factures', x: 'new' });
  const vu = await p.evaluate(() => !!document.querySelector('main [data-a="pvprod"]'));
  if (vu) {
    await p.click('main [data-a="pvprod"]'); await W(); await p.click('#modal tr[data-a="pvpadd"]:not(.pv-gris)'); await W(); await p.click('#modal [data-a="pvpok"]'); await W();
    const b2 = await p.$$eval('main .pv-item .fi-bulle', L => L.map(x => x.getAttribute('aria-label')));
    t(!b2.some(x => /PU TTC|Remise/.test(x)), 'avec l’autorisation : ni bulle de prix ni de remise : ' + JSON.stringify(b2));
  } else t(false, 'formulaire de facture introuvable pour le responsable');
  /* devis : la quantité au-delà du stock garde son avertissement, en bulle orange */
  await go('tgirard', { v: 'm', g: 'VIN', t: 'devis', x: 'new' });
  if (await p.$('main [data-a="pvprod"]')) {
    await p.click('main [data-a="pvprod"]'); await W();
    const id = await p.$$eval('#modal tr[data-a="pvpadd"]:not(.pv-gris)', L => L[0].dataset.id); await p.click(`#modal tr[data-a="pvpadd"][data-id="${id}"]`); await W(); await p.click('#modal [data-a="pvpok"]'); await W();
    await p.fill('main input[name="q0"]', '999'); await p.dispatchEvent('main input[name="q0"]', 'change'); await W();
    const q = await p.$('main .pv-item .fi-bulle[aria-label*="Quantite"]');
    t(q && (await q.getAttribute('class')).includes('wa'), 'devis : la bulle de la quantité passe en orange au-delà du stock');
    if (q) { await q.click(); await W(); t(/dépasse le stock/.test(await popTxt()), 'devis : la bulle dit que la quantité dépasse le stock'); }
  }
  /* téléphone : la bulle reste dans l'écran */
  await p.setViewportSize({ width: 390, height: 844 });
  await go('tgirard', { v: 'm', g: 'VIN', t: 'caisse' });
  const i2 = (await p.$$('main .pv-item .fi-bulle[aria-label*="Remise"]'))[0];
  if (i2) { await i2.scrollIntoViewIfNeeded(); await i2.click(); await W(); const bx = await p.evaluate(() => document.querySelector('#pop').getBoundingClientRect().toJSON()); t(bx.left >= 0 && bx.right <= 390 && bx.width > 100, 'téléphone : la bulle tient dans l’écran ' + JSON.stringify(bx)); }
  else t(false, 'téléphone : pas de bulle trouvée');
  console.log(`bulle : ${ok} OK, ${ko} échecs`); console.log(ko || errs.length ? 'ERREURS\n' + [...errs, ko + ' échecs'].join('\n') : 'aucune erreur');
  await b.close();
  process.exit(ko || errs.length ? 1 : 0);
})();
