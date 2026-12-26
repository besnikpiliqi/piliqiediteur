const { chromium } = require('playwright');
// Essai de la maquette cliquable : entrée par rôle (barre « Qui regarde »), tous les écrans par partie, liens, retour.
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  const pg = await ctx.newPage();
  const errs = [];
  const suivre = (p, nom) => {
    p.on('pageerror', e => errs.push(nom + ' pageerror ' + e.message));
    p.on('console', m => { if (m.type() === 'error') errs.push(nom + ' console ' + m.text()); });
  };
  suivre(pg, 'pg');
  const base = 'http://127.0.0.1:8765/essai.html';
  const surPage = p => p.waitForFunction(() => !document.querySelector('.parties') && !!document.getElementById('qr-bande'));
  const etat = p => p.evaluate(() => {
    const s = document.getElementById('qr-role'), a = document.querySelector('#qr-bande .qr-autre');
    return { hash: location.hash, titre: document.title, role: s ? s.value : null, autre: a ? a.textContent : null,
      bandes: document.querySelectorAll('#qr-bande').length };
  });

  // 1. Entrée sans adresse : le menu complet du premier rôle (propriétaire de la société)
  await pg.goto(base);
  await surPage(pg); await pg.waitForTimeout(200);
  let e = await etat(pg);
  console.log('entrée', JSON.stringify(e));
  if (e.role !== 'r1' || !/S\. Haddad/.test(e.titre) || e.bandes !== 1) errs.push('entrée sans adresse : ' + JSON.stringify(e));
  const opts = await pg.$$eval('#qr-role option', os => os.map(o => [o.value, o.textContent, o.parentElement.label]));
  console.log('rôles', opts.length);

  // 2. Chaque rôle : choisir dans « Qui regarde », la page s'ouvre, la barre garde le rôle
  const mesure = [];
  for (const [id, lib, grp] of opts) {
    const h0 = await pg.evaluate(() => location.hash);
    await pg.selectOption('#qr-role', id);
    if (h0 !== '#role-' + id) await pg.waitForFunction(x => location.hash === '#role-' + x, id);
    await pg.waitForFunction(x => { const s = document.getElementById('qr-role'); return s && s.value === x && !document.querySelector('.parties'); }, id);
    await pg.waitForTimeout(150);
    e = await etat(pg);
    const n = await pg.locator('a[data-essai="lien-partie"]').count();
    const nEx = await pg.locator('a[data-essai="lien-partie"].essai-exemple').count();
    const gris = await pg.locator('#side a:not([data-essai="lien-partie"]), nav a:not([data-essai="lien-partie"])').count();
    mesure.push({ id, lib, grp, titre: e.titre, liens: n, exemples: nEx, autres: gris });
    if (e.bandes !== 1 || e.role !== id) errs.push('rôle ' + id + ' : ' + JSON.stringify(e));
  }
  for (const m of mesure) console.log('rôle', m.id, '|', m.grp, '|', m.lib, '|', m.titre, '| liens', m.liens, 'dont autre exemple', m.exemples, '| autres liens du menu', m.autres);

  // 3. Depuis le menu complet de S. Haddad : une entrée mène à son écran, le retour revient au menu
  await pg.selectOption('#qr-role', 'r1');
  await pg.waitForFunction(() => location.hash === '#role-r1' && !document.querySelector('.parties'));
  await pg.waitForTimeout(200);
  const entree = pg.locator('#side a[data-essai="lien-partie"]:visible').first();
  const te = (await entree.innerText()).trim().replace(/\s+/g, ' ').slice(0, 40), he = await entree.getAttribute('href');
  await entree.click();
  await pg.waitForFunction(() => /^#p-/.test(location.hash)); await pg.waitForTimeout(300);
  e = await etat(pg);
  console.log('menu r1', JSON.stringify(te), he, '->', JSON.stringify(e));
  if (e.bandes !== 1 || !e.role) errs.push('entrée du menu r1 : ' + JSON.stringify(e));
  await pg.goBack(); await pg.waitForTimeout(400);
  e = await etat(pg);
  console.log('  goBack ->', JSON.stringify(e));
  if (e.hash !== '#role-r1') errs.push('goBack après le menu r1 : ' + e.hash);

  // 3 bis. Une entrée qui mène à un écran dessiné pour un autre compte ne change pas « Qui regarde »
  for (const rid of ['r9', 'r6', 'r14', 'r10']) {
    await pg.selectOption('#qr-role', rid);
    await pg.waitForFunction(x => location.hash === '#role-' + x && !document.querySelector('.parties'), rid);
    await pg.waitForTimeout(200);
    const ex = pg.locator('#side a[data-essai="lien-partie"].essai-exemple:visible').first();
    if (!(await ex.count())) { console.log('exemple', rid, 'aucune entrée « autre exemple » visible'); continue; }
    const tx = (await ex.innerText()).trim().replace(/\s+/g, ' ').slice(0, 40);
    await ex.click();
    await pg.waitForFunction(() => /^#p-/.test(location.hash)); await pg.waitForTimeout(300);
    e = await etat(pg);
    const menu = await pg.getAttribute('#qr-bande a.qr-b', 'href');
    console.log('exemple', rid, JSON.stringify(tx), '->', JSON.stringify(e), 'menu', menu);
    if (e.role !== rid || !e.autre || menu !== '#role-' + rid) errs.push('rôle changé par une entrée ' + rid + ' : ' + JSON.stringify(e) + ' ' + menu);
    await pg.goBack(); await pg.waitForTimeout(300);
  }

  // 4. Le rôle choisi est gardé à la prochaine ouverture sans adresse
  await pg.selectOption('#qr-role', 'r8');
  await pg.waitForFunction(() => location.hash === '#role-r8' && !document.querySelector('.parties'));
  const p5 = await ctx.newPage(); suivre(p5, 'p5');
  await p5.goto(base); await surPage(p5); await p5.waitForTimeout(200);
  e = await etat(p5);
  console.log('rôle gardé', JSON.stringify(e));
  if (e.role !== 'r8') errs.push('rôle gardé : ' + JSON.stringify(e));
  await p5.close();

  // 5. Tous les écrans, par partie
  await pg.click('#qr-bande a[href="#parties"]');
  await pg.waitForFunction(() => document.querySelectorAll('details[data-nn] li').length > 1000);
  e = await etat(pg);
  console.log('tous les écrans', 'cartes', await pg.locator('.carte').count(), 'liens listes', await pg.locator('details[data-nn] li').count(), JSON.stringify(e));
  if (e.bandes !== 1) errs.push('barre absente de « Tous les écrans »');
  await pg.click('#partie-24 a.go');
  await pg.waitForFunction(() => /^#p-24-/.test(location.hash) && !document.querySelector('.parties'));
  console.log('apres Commencer', await pg.evaluate(() => location.hash), '|', await pg.title());
  // l'en-tête (recherche, cloche, menu du compte) s'ouvre sur place depuis l'option a : on prend le premier lien qui change d'écran
  const lien = pg.locator('a[data-essai="lien"][href$=".html"]:not(.essai-retour)').filter({ hasNotText: 'Index' }).first();
  const txt = (await lien.innerText()).trim().slice(0, 60), href = await lien.getAttribute('href');
  const h0 = await pg.evaluate(() => location.hash);
  await lien.click();
  await pg.waitForFunction(h => location.hash !== h, h0);
  await pg.waitForTimeout(300);
  console.log('clic', JSON.stringify(txt), href, '->', await pg.evaluate(() => location.hash), '|', await pg.title());
  await pg.goBack(); await pg.waitForTimeout(400);
  console.log('goBack ->', await pg.evaluate(() => location.hash), '|', await pg.title());
  const idx = pg.locator('a.essai-retour, a:has-text("Index")').first();
  console.log('index href', await idx.getAttribute('href'));
  await idx.click(); await pg.waitForTimeout(400);
  console.log('Index ->', await pg.evaluate(() => location.hash), 'cartes', await pg.locator('.carte').count(), 'listes', await pg.locator('details[data-nn] li').count());

  // 6. Ouvrir directement une page par adresse
  const p2 = await ctx.newPage(); suivre(p2, 'p2');
  await p2.goto(base + '#p-12-0'); await surPage(p2);
  e = await etat(p2);
  console.log('direct #p-12-0 |', JSON.stringify(e));
  await p2.close();

  // 7. Reliure : entrées de menu vers une autre partie, puis retour du navigateur
  for (const depart of ['#p-03-24', '#p-06-18', '#p-21-0', '#p-13-0']) {
    const p4 = await ctx.newPage(); suivre(p4, 'p4');
    await p4.goto(base + depart); await surPage(p4);
    await p4.waitForTimeout(300);
    const rl = p4.locator('#side a[data-essai="lien-partie"]:visible').first();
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

  // 7 bis. Boutons à l'intérieur des écrans vers une autre partie (ni le menu, ni l'en-tête), puis retour du navigateur
  for (const depart of ['#p-18-0', '#p-08-10', '#p-21-5', '#p-09-exemples-3', '#p-24-20', '#p-13-12']) {
    const p6 = await ctx.newPage(); suivre(p6, 'p6');
    await p6.goto(base + depart); await surPage(p6); await p6.waitForTimeout(300);
    const trouve = await p6.evaluate(() => {
      const voile = document.querySelector('.voile');
      const vus = [...(voile || document).querySelectorAll('a[data-essai="lien-partie"]')].filter(a => !a.closest('#side, .top, header, nav, #qr-bande') && a.offsetParent);
      if (!vus.length) return null;
      vus[0].setAttribute('data-essai-test', '1');
      return { t: vus[0].textContent.trim().replace(/\s+/g, ' ').slice(0, 40), h: vus[0].getAttribute('href') };
    });
    if (!trouve) { console.log('contenu', depart, 'aucun bouton relié visible'); await p6.close(); continue; }
    const m = /^\.\.\/([^\/]+)\//.exec(trouve.h);
    await p6.click('[data-essai-test="1"]');
    await p6.waitForFunction(d => location.hash !== d, depart); await p6.waitForTimeout(300);
    const arr = await p6.evaluate(() => location.hash);
    const bon = m && arr.startsWith('#p-' + m[1] + '-');
    if (!bon) errs.push('contenu ' + depart + ' ' + trouve.h + ' -> ' + arr);
    console.log('contenu', depart, JSON.stringify(trouve.t), trouve.h, '->', arr, '|', await p6.title(), bon ? 'OK' : 'ÉCHEC');
    await p6.goBack(); await p6.waitForTimeout(400);
    const ret = await p6.evaluate(() => location.hash);
    if (ret !== depart) errs.push('contenu goBack ' + depart + ' -> ' + ret);
    console.log('  goBack ->', ret, ret === depart ? 'OK' : 'ÉCHEC');
    await p6.close();
  }

  // 8. Images de la barre : 1280 et 390, clair et sombre ; pas de défilement de côté
  for (const [w, h] of [[1280, 900], [390, 844]]) {
    for (const sch of ['light', 'dark']) {
      const c = await b.newContext({ viewport: { width: w, height: h }, colorScheme: sch });
      const p = await c.newPage(); suivre(p, 'img' + w + sch);
      await p.goto(base + '#role-r6'); await surPage(p); await p.waitForTimeout(400);
      const r = await p.evaluate(() => {
        const q = document.getElementById('qr-bande').getBoundingClientRect();
        return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, haut: q.height, larg: q.width };
      });
      console.log('image', w, sch, JSON.stringify(r));
      if (r.sw > r.cw + 1) errs.push('défilement de côté ' + w + ' ' + sch + ' : ' + r.sw + ' > ' + r.cw);
      await p.screenshot({ path: 'essai-roles-' + w + '-' + sch + '.png' });
      if (w === 390) {
        const ham = p.locator('.ham').first();
        if (await ham.count()) { await ham.click(); await p.waitForTimeout(200); console.log('  ham side.open', await p.evaluate(() => !!document.querySelector('#side.open'))); }
      }
      await c.close();
    }
  }
  await pg.goto(base + '#parties'); await pg.waitForTimeout(500); await pg.screenshot({ path: 'essai-tout-accueil.png' });
  console.log('scrollWidth tous les écrans 1280', await pg.evaluate(() => document.documentElement.scrollWidth));
  console.log('erreurs', errs.length ? errs.join('\n') : 'aucune');
  await b.close();
})();
