const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  const pg = await ctx.newPage();
  const errs = [];
  pg.on('pageerror', e => errs.push('pageerror ' + e.message));
  pg.on('console', m => { if (m.type() === 'error') errs.push('console ' + m.text()); });
  const base = 'http://127.0.0.1:8765/essai.html';
  await pg.goto(base);
  await pg.waitForFunction(() => document.querySelectorAll('details[data-nn] li').length > 1000);
  console.log('cartes', await pg.locator('.carte').count(), 'liens listes', await pg.locator('details[data-nn] li').count());
  // Commencer partie 24
  await pg.click('#partie-24 a.go');
  await pg.waitForFunction(() => /^#p-24-/.test(location.hash) && !document.querySelector('.parties'));
  console.log('apres Commencer', await pg.evaluate(() => location.hash), '|', await pg.title());
  // cliquer un lien de contenu
  const lien = pg.locator('a[href$=".html"]:not(.essai-retour)').filter({ hasNotText: 'Index' }).first();
  const txt = (await lien.innerText()).trim().slice(0, 60), href = await lien.getAttribute('href');
  const h0 = await pg.evaluate(() => location.hash);
  await lien.click();
  await pg.waitForFunction(h => location.hash !== h, h0);
  await pg.waitForTimeout(300);
  console.log('clic', JSON.stringify(txt), href, '->', await pg.evaluate(() => location.hash), '|', await pg.title());
  // retour navigateur
  await pg.goBack(); await pg.waitForTimeout(400);
  console.log('goBack ->', await pg.evaluate(() => location.hash), '|', await pg.title());
  // ← Index
  const idx = pg.locator('a.essai-retour, a:has-text("Index")').first();
  console.log('index href', await idx.getAttribute('href'));
  await idx.click(); await pg.waitForTimeout(400);
  console.log('Index ->', await pg.evaluate(() => location.hash), 'cartes', await pg.locator('.carte').count(), 'listes', await pg.locator('details[data-nn] li').count());
  // Ouvrir directement une page par adresse (nouvel onglet)
  const p2 = await ctx.newPage(); p2.on('pageerror', e => errs.push('p2 ' + e.message));
  await p2.goto(base + '#p-12-0'); await p2.waitForFunction(() => !document.querySelector('.parties'));
  console.log('direct #p-12-0 |', await p2.title());
  await p2.goBack().catch(()=>{});
  // reliure : entrées de menu vers une autre partie (data-essai="lien-partie"), puis retour du navigateur
  for (const depart of ['#p-03-24', '#p-06-18', '#p-21-0', '#p-13-0']) {
    const p4 = await ctx.newPage(); p4.on('pageerror', e => errs.push('p4 ' + e.message));
    await p4.goto(base + depart); await p4.waitForFunction(() => !document.querySelector('.parties'));
    await p4.waitForTimeout(300);
    const rl = p4.locator('a[data-essai="lien-partie"]:visible').first();
    if (!(await rl.count())) { console.log('reliure', depart, 'aucune entrée reliée visible'); await p4.close(); continue; }
    const t = (await rl.innerText()).trim().replace(/\s+/g, ' ').slice(0, 40), h = await rl.getAttribute('href');
    const m = /^\.\.\/([^\/]+)\//.exec(h);
    await rl.click();
    await p4.waitForFunction(d => location.hash !== d, depart);
    await p4.waitForTimeout(300);
    const arr = await p4.evaluate(() => location.hash);
    const bon = m && arr.startsWith('#p-' + m[1] + '-');
    if (!bon) errs.push('reliure ' + depart + ' ' + h + ' -> ' + arr);
    console.log('reliure', depart, JSON.stringify(t), h, '->', arr, '|', await p4.title(), bon ? 'OK' : 'ÉCHEC');
    await p4.goBack(); await p4.waitForTimeout(400);
    const ret = await p4.evaluate(() => location.hash);
    if (ret !== depart) errs.push('reliure goBack ' + depart + ' -> ' + ret);
    console.log('  goBack ->', ret, ret === depart ? 'OK' : 'ÉCHEC');
    await p4.close();
  }
  // téléphone : menu hamburger
  const tel = await b.newContext({ viewport: { width: 390, height: 844 } });
  const p3 = await tel.newPage(); p3.on('pageerror', e => errs.push('p3 ' + e.message));
  // première page de la partie 24, à partir de la 89e, sans fenêtre ouverte par-dessus (voile)
  let nTel = 89;
  for (; nTel < 400; nTel++) {
    await p3.goto(base + '#p-24-' + nTel); await p3.waitForFunction(() => !document.querySelector('.parties'));
    await p3.waitForTimeout(150);
    if (!(await p3.evaluate(() => !!document.querySelector('.voile')))) break;
  }
  console.log('téléphone : page', '#p-24-' + nTel, '|', await p3.title());
  const ham = p3.locator('.ham').first();
  if (await ham.count()) { await ham.click(); await p3.waitForTimeout(200); console.log('ham side.open', await p3.evaluate(() => !!document.querySelector('#side.open'))); }
  else console.log('pas de .ham');
  await p3.screenshot({ path: 'essai-tout-390.png' });
  await pg.goto(base); await pg.waitForTimeout(500); await pg.screenshot({ path: 'essai-tout-accueil.png' });
  const sw = await pg.evaluate(() => document.documentElement.scrollWidth);
  console.log('scrollWidth accueil 1280', sw);
  console.log('erreurs', errs.length ? errs.join('\n') : 'aucune');
  await b.close();
})();
