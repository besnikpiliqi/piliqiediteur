// Facture d'achat : sous chaque ligne, en orange, ce qui en a été retourné et par quel avoir ; « Retourner ce produit » dans la limite de ce qui reste
const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 1440, height: 1200 }, deviceScaleFactor: out ? 2 : 1 });
  const errs = [], ok = []; page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  const t = (c, m) => (c ? ok : errs).push((c ? '' : 'ÉCHEC : ') + m);
  await page.goto('file://' + file); await page.waitForTimeout(300);
  const info = await page.evaluate(async () => { localStorage.clear(); S = initState(); S.tourOpen = false; await Pont.regarder('hperrin'); S.route.hperrin = { v: 'm', g: 'MTR', t: 'dash' }; render();
    const M = etabData('0641', 'MTR'), x = M.avf[0], a = M.achats.find(y => y.id === x.achat); return { a: a.id, num: a.num, k: x.L[0].k, ref: x.L[0].ref, q: x.L[0].q, avf: x.num, recu: a.L.find(l => l.k === x.L[0].k).q }; });
  await page.evaluate(id => { S.route.hperrin = { v: 'm', g: 'MTR', t: 'achats', x: id }; render(); }, info.a);
  const ligne = await page.innerText(`main tr[data-ligne-achat="${info.ref}"]`);
  t(new RegExp('Retourné : ' + info.q + ' \\(avoir ' + info.avf + ' du ').test(ligne), 'la ligne ' + info.ref + ' dit « Retourné : ' + info.q + ' (avoir ' + info.avf + ' du …) »');
  t(await page.evaluate(ref => getComputedStyle(document.querySelector(`main tr[data-ligne-achat="${ref}"] .pg-retour`)).color, info.ref) === 'rgb(217, 119, 6)', 'en orange');
  t(await page.$(`main tr[data-ligne-achat="${info.ref}"] .pg-retour [data-a="go"]`) !== null, 'le numéro de l’avoir mène à sa fiche');
  const autres = await page.evaluate(ref => [...document.querySelectorAll('main tr[data-ligne-achat]')].filter(tr => tr.dataset.ligneAchat !== ref && tr.querySelector('.pg-retour')).length, info.ref);
  t(autres === 0, 'rien sous une ligne jamais retournée');
  if (out) { const s = await page.$('main .fi-sec:nth-of-type(2)'); await page.screenshot({ path: out + '/facture-d-achat-retour.png', clip: await page.evaluate(() => { const r = [...document.querySelectorAll('main .fi-sec')].find(x => /Produits reçus/.test(x.innerText)).getBoundingClientRect(); return { x: r.left - 16, y: r.top + scrollY - 16, width: r.width + 32, height: r.height + 32 }; }) }); void s; }
  await page.click(`main tr[data-ligne-achat="${info.ref}"] [data-a="avfnew"]`); await page.waitForTimeout(150);
  const reste = await page.evaluate(() => +document.querySelector('#modal input[name^="q"]').value);
  t(/Retourner ce produit/.test(await page.innerText('#modal h2')) && reste <= info.recu - info.q, 'Retourner ce produit : la quantité proposée est ce qui reste (' + reste + ')');
  await page.fill('#modal [name="numF"]', 'AV-77120'); await page.fill('#modal [name="motif"]', 'Défaut de fabrication');
  await page.fill('#modal input[name^="q"]', String(reste + 1)); await page.click('#modal button[type=submit]'); await page.waitForTimeout(150);
  t(await page.$('#modal input[name^="q"]') !== null, 'au-delà de ce qui reste : refusé');
  await page.fill('#modal input[name^="q"]', '2'); await page.click('#modal button[type=submit]'); await page.waitForTimeout(150);
  const n = await page.evaluate(ref => document.querySelectorAll(`main tr[data-ligne-achat="${ref}"] .pg-retour`).length, info.ref);
  t(n === 2, 'le second retour s’ajoute sous la ligne, dans l’ordre d’émission (' + n + ')');
  console.log(ok.length + ' vérifications réussies'); console.log(errs.length ? errs.join('\n') : 'aucune erreur'); await b.close();
  process.exit(errs.length ? 1 : 0);
})();
