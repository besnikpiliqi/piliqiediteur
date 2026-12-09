// Captures de référence pour la planche de style : l'ancien design de la maquette et l'écran fidèle à PILIQI.
const { chromium } = require('playwright');
(async () => {
  const [ancien, actuel, out] = process.argv.slice(2);
  const b = await chromium.launch(); const errs = [];
  const ouvrir = async (file, w = 1440, h = 900) => { const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2, locale: 'fr-FR' }); p.on('pageerror', e => errs.push(file.split('/').pop() + ' : ' + e.message)); await p.goto('file://' + file); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(400); return p; };
  const aller = (p, per, r) => p.evaluate(async ([per, r]) => { await Pont.regarder(per); S.tourOpen = false; closeModal(); S.route[per] = r; render(); }, [per, r]);
  const W = p => p.waitForTimeout(250);
  const haut = async (p, path) => { const h = await p.evaluate(() => Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)); await p.setViewportSize({ width: 1440, height: Math.min(h, 4000) }); await p.waitForTimeout(200); await p.screenshot({ path, type: 'jpeg', quality: 82 }); await p.setViewportSize({ width: 1440, height: 900 }); };
  // 1. ancien formulaire de devis, rempli
  let p = await ouvrir(ancien);
  await aller(p, 'hperrin', { v: 'm', g: 'MTR', t: 'devis', x: 'new' }); await W(p);
  await p.evaluate(() => { const s = document.querySelector('select[name=cl]'); const c = etabData('0641', 'MTR').clients.find(x => x.type === 'pro'); if (s) { s.value = c.id; s.dispatchEvent(new Event('change', { bubbles: true })); } });
  for (const i of [3, 7]) await p.evaluate(i => { const s = document.querySelector('[data-c="dladd"]'); if (s) { s.value = etabData('0641', 'MTR').produits[i].id; s.dispatchEvent(new Event('change', { bubbles: true })); } }, i);
  await W(p); await haut(p, out + '/ancien-devis.jpg');
  // 2. ancienne liste des clients
  await aller(p, 'hperrin', { v: 'm', g: 'MTR', t: 'clients' }); await W(p);
  await haut(p, out + '/ancien-clients.jpg');
  // 3. ancienne fenêtre « Nouveau client », professionnel
  await p.click('[data-a="clnew"]'); await W(p); await p.check('#modal input[name=type][value=pro]').catch(() => {}); await W(p);
  await p.screenshot({ path: out + '/ancien-client-nouveau.jpg', type: 'jpeg', quality: 82 });
  await p.close();
  // 4. « Créer Devis » fidèle à PILIQI, rempli
  p = await ouvrir(actuel);
  await aller(p, 'hperrin', { v: 'm', g: 'MTR', t: 'devis', x: 'new' }); await W(p);
  await p.evaluate(() => { const { M } = ctxEtab(); const c = M.clients.find(x => x.type === 'pro'); A.pvclset({ cle: 'devis:new', id: c.id }); }); await W(p);
  await p.click('main [data-a="pvprod"]'); await W(p);
  await p.screenshot({ path: out + '/piliqi-produits.jpg', type: 'jpeg', quality: 82 });
  const ids = await p.$$eval('#modal tr[data-a="pvpadd"]:not(.pv-gris)', L => L.slice(0, 3).map(x => x.dataset.id));
  await p.click(`#modal tr[data-a="pvpadd"][data-id="${ids[0]}"]`); await W(p); await p.click(`#modal tr[data-a="pvpadd"][data-id="${ids[2]}"]`); await W(p);
  await p.screenshot({ path: out + '/piliqi-produits-choisis.jpg', type: 'jpeg', quality: 82 });
  await p.click('#modal [data-a="pvpok"]'); await W(p);
  await haut(p, out + '/piliqi-devis.jpg');
  await p.close(); await b.close();
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
})();
