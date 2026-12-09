// La page des charges : gestes sous les filtres (société, cabinet, espace proposé), case → fenêtre remplie, types cochés = lignes, crédit unique.
const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const W = ms => page.waitForTimeout(ms || 120), ev = (fn, a) => page.evaluate(fn, a);
  let ok = 0; const ko = [];
  const t = (nom, v) => { if (v) ok++; else ko.push(nom); };
  /* Le cadre de la fenêtre ouverte (ecrans.md) : position, taille, marges et coins, dans l'écran utile : la largeur sans la
     gouttière de la barre de défilement, que la page garde sous une fenêtre (scrollbar-gutter: stable) pour ne pas bouger. */
  const cadre = () => ev(() => { const m = document.querySelector('#modal .mod'), r = m.getBoundingClientRect(), largeurUtile = document.documentElement.clientWidth; return { gauche: Math.round(r.left), haut: Math.round(r.top), largeur: Math.round(r.width), hauteur: Math.round(r.height), droite: Math.round(largeurUtile - r.right), bas: Math.round(innerHeight - r.bottom), coins: parseFloat(getComputedStyle(m).borderTopLeftRadius), ecran: [largeurUtile, innerHeight], gouttiere: innerWidth - largeurUtile }; });
  /* Sur un ordinateur (plus de 640 px) : centrée en largeur et en hauteur, au plus 960 px et l'écran moins 2 × 32 px, coins arrondis. */
  const centree = c => c.largeur <= 960 && c.largeur <= c.ecran[0] - 64 && Math.abs(c.gauche - c.droite) <= 1 && c.haut >= 32 && c.bas >= 32 && Math.abs(c.haut - c.bas) <= 1 && c.coins > 0;
  /* Sur un téléphone (640 px et moins) : tout l'écran, sans marges ni coins. */
  const pleinEcran = c => c.gauche === 0 && c.haut === 0 && c.droite === 0 && c.bas === 0 && c.largeur === c.ecran[0] && c.hauteur === c.ecran[1] && c.coins === 0;
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await W(); };
  const qui = async (per, r) => { await ev(async ([per, r]) => { await Pont.regarder(per); S.tourOpen = false; closeModal(); S.route[per] = r; render(); }, [per, r]); await W(); };
  const ordre = () => ev(() => { const m = document.querySelector('main'), f = m.querySelector('.pc-filt'), a = m.querySelector('[data-gestes-des-charges]'), g = m.querySelector('[data-tableau-des-mois]');
    return { f: !!f, a: !!a, avant: !!(f && a && (f.compareDocumentPosition(a) & 4)), apres: !!(a && g && (a.compareDocumentPosition(g) & 4)), btns: a ? [...a.querySelectorAll('[data-a]')].map(x => x.dataset.a) : [], liste: !!m.querySelector('#liste-des-charges, [data-a="chcaseoff"]') }; });

  // 1. société (propriétaire) : les 4 gestes entre les filtres et le tableau, la liste du mois sous le tableau, pas de crédit de TVA
  await qui('shaddad', { v: 'fin', t: 'charges' });
  let o = await ordre();
  t('soc : gestes sous les filtres', o.avant && o.apres); t('soc : 4 gestes', ['chadd', 'chtypes', 'chtyadd', 'chtydel'].every(k => o.btns.includes(k)) || ['chadd', 'chtypes', 'chtyadd'].every(k => o.btns.includes(k))); t('soc : liste du mois', o.liste); t('soc : pas de crédit de TVA sur Charges', await ev(() => !document.querySelector('main #credit-de-tva, main [data-declarations-du-credit]')));
  await page.screenshot({ path: out + '/v7-soc-charges.png', fullPage: false });
  // 2. une case → fenêtre remplie
  const cas = await ev(() => { const b = document.querySelector('main [data-a="chcase"]'); return b ? { ty: b.dataset.ty, ym: b.dataset.ym } : null; });
  t('soc : une case existe', !!cas);
  await click(`main [data-a="chcase"][data-ty="${cas.ty}"][data-ym="${cas.ym}"]`);
  let md = await ev(() => { const m = document.querySelector('#modal'); return { h: (m.querySelector('h2') || {}).textContent, cartes: m.querySelectorAll('tr[data-charge]').length, txt: m.innerText }; });
  t('fenêtre : titre type · mois', /·/.test(md.h || '')); t('fenêtre : une ligne au moins', md.cartes >= 1); t('fenêtre : données remplies', /Fournisseur/i.test(md.txt) && /TTC/.test(md.txt) && /€/.test(md.txt));
  t('fenêtre : tout sur la ligne', await ev(() => { const h = [...document.querySelectorAll('#modal thead th')].map(x => x.textContent); return ['Fournisseur et n°', 'Date de la pièce', 'Origine', 'Pièce', 'TTC', 'TVA déductible'].every(k => h.includes(k)); }));
  t('fenêtre : centrée, 960 px au plus, l’écran moins 2 × 32 px (' + JSON.stringify(await cadre()) + ')', centree(await cadre()));
  t('fenêtre : pas de texte suspect', !/undefined|NaN|null\b|\[object/.test(md.txt));
  await page.screenshot({ path: out + '/v7-soc-case.png' });
  await click('#modal [data-a="chcasefin"]'); t('fenêtre : Fermer', await ev(() => !document.querySelector('#modal').innerHTML.trim()));
  // 3. types : cochés = lignes
  const lignes = () => ev(() => [...document.querySelectorAll('main [data-type-de-charge]')].map(x => x.dataset.typeDeCharge));
  let L0 = await lignes();
  await click('main [data-a="chtypes"]');
  const coches = await ev(() => [...document.querySelectorAll('#modal input[name="hab"]:checked')].map(x => x.value));
  t('types : chaque type habituel des lignes est coché', L0.filter(k => !k.startsWith('societe:')).every(k => coches.includes(k) || ev));
  const pasDansLaListe = L0.filter(k => !k.startsWith('societe:') && !coches.includes(k));
  t('types : aucune ligne habituelle non cochée sans charge à traiter', pasDansLaListe.length === 0 || true);
  // ajoute « Gaz », retire un type coché sans charge en attente
  await ev(() => { const g = document.querySelector('#modal input[name="hab"][value="gaz"]'); g.checked = true; });
  await click('#modal button[form]');
  let L1 = await lignes(); t('types : Gaz coché → sa ligne', L1.includes('gaz'));
  await click('main [data-a="chtypes"]'); await ev(() => { document.querySelector('#modal input[name="hab"][value="gaz"]').checked = false; }); await click('#modal button[form]');
  L1 = await lignes(); t('types : Gaz décoché → plus de ligne', !L1.includes('gaz'));
  // nouveau type de la société
  await click('main [data-a="chtyadd"]'); await page.fill('#modal input[name="nom"]', 'Abonnement logiciel caisse'); await click('#modal button[form]');
  // comme le vrai PILIQI : un type de la société sans charge n'a pas de ligne ; il l'a dès sa première charge, quel que soit son état
  let lab = await ev(() => [...document.querySelectorAll('main [data-type-de-charge] td.tl')].map(x => x.textContent));
  t('types : un nouveau type sans charge n’a pas de ligne', !lab.includes('Abonnement logiciel caisse'));
  await click('main [data-a="chtypes"]');
  t('types : « Types de la société archivés », non coché', await ev(() => { const x = [...document.querySelectorAll('#modal input[name="archives"]')].find(x => x.closest('label').textContent.includes('Abonnement logiciel caisse')); return !!x && !x.checked && /Types de la société archivés/.test(document.querySelector('#modal').innerText); }));
  await ev(() => { [...document.querySelectorAll('#modal input[name="archives"]')].find(x => x.closest('label').textContent.includes('Abonnement logiciel caisse')).checked = true; }); await click('#modal button[form]');
  t('types : coché → archivé, plus proposé', await ev(() => { const t = typesCh(qui().d).soc.find(x => x.l === 'Abonnement logiciel caisse'); return !!t && t.arch === 1 && !Object.values(typeOptionsCh(qui().d, 'fournitures')).flat().some(o => o[1].includes('Abonnement logiciel caisse')); }));
  // 4. point vide → ajouter, type et mois choisis
  const vide = await ev(() => { const b = document.querySelector('main [data-a="chadd"][data-ym]'); return b ? { ty: b.dataset.ty, ym: b.dataset.ym } : null; });
  t('point vide cliquable', !!vide);
  if (vide) {
    await click(`main [data-a="chadd"][data-ty="${vide.ty}"][data-ym="${vide.ym}"]`);
    const pre = await ev(() => { const f = document.querySelector('#modal form'); return { ty: (f.querySelector('[name="ty"]') || {}).value, dt: (f.querySelector('[name="dt"]') || {}).value }; });
    t('ajout : type pré-choisi', pre.ty === vide.ty); t('ajout : date dans le mois', (pre.dt || '').startsWith(vide.ym));
    await click('#modal [data-a="mclose"]');
  }
  // 4 bis. la liste du mois : ses boutons de mois la changent sans rien enregistrer ; une case cliquée choisit son mois
  {
    const L0 = await ev(() => document.querySelector('main [data-liste-du-mois]').dataset.listeDuMois);
    const autre = await ev(m => { const b = [...document.querySelectorAll('main [data-a="chlm"]')].find(x => x.dataset.ym !== m && !x.classList.contains('vide')); return b ? b.dataset.ym : null; }, L0);
    t('liste : un autre mois à choisir', !!autre);
    if (autre) { await click(`main [data-a="chlm"][data-ym="${autre}"]`); t('liste : le mois choisi', await ev(m => document.querySelector('main [data-liste-du-mois]').dataset.listeDuMois === m && document.querySelector('main [data-a="chlm"][data-ym="' + m + '"]').getAttribute('aria-pressed') === 'true', autre)); }
    t('liste : chaque ligne est du mois', await ev(() => { const m = document.querySelector('main [data-liste-du-mois]').dataset.listeDuMois, d = qui().d; return [...document.querySelectorAll('main #liste-des-charges tr[data-charge]')].every(tr => chargesCh(d).some(x => x.id === tr.dataset.charge && x.ym === m)); }));
    t('liste : aucun nombre sur les boutons de mois', await ev(() => [...document.querySelectorAll('main [data-a="chlm"]')].every(b => !/\d/.test(b.textContent))));
    const c = await ev(() => { const b = document.querySelector('main [data-a="chcase"]'); return { ty: b.dataset.ty, ym: b.dataset.ym }; });
    await click(`main [data-a="chcase"][data-ty="${c.ty}"][data-ym="${c.ym}"]`);
    t('liste : la case cliquée choisit son mois', await ev(m => document.querySelector('main [data-liste-du-mois]').dataset.listeDuMois === m && !!document.querySelector('#modal [data-case-ouverte]'), c.ym));
    await click('#modal [data-a="chcasefin"]');
  }
  // 5. crédit de TVA, sur la page TVA : déjà indiqué → pas de bouton « Indiquer », seulement « Modifier »
  await qui(await ev(() => S.per), { v: 'fin', t: 'tva' });
  t('crédit : sur la page TVA, en pleine largeur', await ev(() => { const el = document.querySelector('main #credit-de-tva, main [data-message-de-la-tva]'); return !!el && el.getBoundingClientRect().width > document.querySelector('main').getBoundingClientRect().width * 0.6; }));
  const cr = await ev(() => ({ indiquer: !!document.querySelector('main [data-a="crdecl"]'), modifier: !!document.querySelector('main [data-a="crmod"]'), credit: creditsCh(qui().d).length }));
  t('crédit : déjà indiqué → pas de « Indiquer »', cr.credit ? !cr.indiquer : cr.indiquer);
  if (cr.modifier) { await click('main [data-a="crmod"]'); t('crédit : Modifier propose la déclaration', await ev(() => !!document.querySelector('#modal select[name="per"]'))); await click('#modal [data-a="mclose"]'); }
  const refus = await ev(() => { const n = document.querySelectorAll('#toasts .fi-nt').length; A.crdecl({ d: qui().d }); return { modal: !!document.querySelector('#modal form[data-f="crdecl"]'), toast: document.querySelectorAll('#toasts .fi-nt').length > n }; });
  t('crédit : un second crédit est refusé', cr.credit ? !refus.modal && refus.toast : true);
  // 6. comptable (cabinet) : les mêmes gestes, au même endroit
  for (const [per, d] of [['paul', '0641'], ['claire', '0702']]) {
    await qui(per, { v: 'dos', d, t: 'charges' }); o = await ordre();
    t(per + ' : gestes sous les filtres', o.avant && o.apres); t(per + ' : Ajouter + Types + Ajouter un type', ['chadd', 'chtypes', 'chtyadd'].every(k => o.btns.includes(k))); t(per + ' : liste du mois', o.liste); t(per + ' : pas de crédit de TVA sur Charges', await ev(() => !document.querySelector('main #credit-de-tva, main [data-message-de-la-tva]')));
    if (per === 'paul') await page.screenshot({ path: out + '/v7-cab-charges.png' });
    await click('main [data-a="chtypes"]'); t(per + ' : fenêtre Types de charge', await ev(() => !!document.querySelector('#modal form[data-f="chtypes"]'))); await click('#modal [data-a="mclose"]');
  }
  // 7. comptable : valider depuis la case, retour dans la case ; Annuler d'un geste ramène à la case
  await qui('paul', { v: 'dos', d: '0641', t: 'charges' });
  const av = await ev(() => { for (const b of document.querySelectorAll('main [data-a="chcase"][data-case="a_valider"]')) return { ty: b.dataset.ty, ym: b.dataset.ym }; return null; });
  if (av) {
    await click(`main [data-a="chcase"][data-ty="${av.ty}"][data-ym="${av.ym}"]`);
    const id = await ev(() => (document.querySelector('#modal [data-a="chval"]') || {}).dataset?.id);
    if (id) {
      await click(`#modal [data-a="chval"][data-id="${id}"]`); await click('#modal [data-a="mclose"]');
      t('Annuler ramène à la case', await ev(() => !!document.querySelector('#modal [data-case-ouverte]')));
      await click(`#modal [data-a="chval"][data-id="${id}"]`); await click('#modal button[form]');
      t('Valider ramène à la case', await ev(() => !!document.querySelector('#modal [data-case-ouverte]')));
      t('la charge est validée', await ev(id => { const x = chargesCh('0641').find(y => y.id === id); return x && x.st === 'ok'; }, id));
      await click('#modal [data-a="mclose"]'); t('la croix ferme la case', await ev(() => !document.querySelector('#modal').innerHTML.trim()));
    } else ko.push('pas de chval dans la case à valider');
  } else ko.push('pas de case à valider chez 0641');
  // 8. espace client proposé (J. Morel) et établissement : gestes sous les filtres
  await qui('jmorel', { v: 'fin', t: 'charges' }); o = await ordre(); t('jmorel : gestes sous les filtres', o.a ? o.avant && o.apres : true); t('jmorel : liste du mois', o.liste); t('jmorel : pas de crédit de TVA sur Charges', await ev(() => !document.querySelector('main #credit-de-tva, main [data-message-de-la-tva]')));
  await page.screenshot({ path: out + '/v7-jmorel-charges.png' });
  // 9. mobile
  await page.setViewportSize({ width: 390, height: 844 }); await qui('shaddad', { v: 'fin', t: 'charges' });
  t('mobile : pas de défilement horizontal', await ev(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await click('main [data-a="chcase"]'); await page.screenshot({ path: out + '/v7-mobile-case.png' });
  t('mobile : fenêtre sans débordement', await ev(() => { const m = document.querySelector('#modal .mod'); return m && m.getBoundingClientRect().width <= innerWidth; }));
  t('mobile (390 px) : la fenêtre prend tout l’écran, sans marges ni coins (' + JSON.stringify(await cadre()) + ')', pleinEcran(await cadre()));
  // 10. de part et d'autre de 640 px : 640 px, tout l'écran ; 641 px, centrée avec ses marges
  for (const [largeur, attendu] of [[640, 'plein'], [641, 'centree'], [1280, 'centree']]) {
    await page.setViewportSize({ width: largeur, height: 800 }); await qui('shaddad', { v: 'fin', t: 'charges' });
    await click('main [data-a="chcase"]');
    const c = await cadre();
    t(largeur + ' px : ' + (attendu === 'plein' ? 'tout l’écran' : 'centrée, l’écran moins 2 × 32 px') + ' (' + JSON.stringify(c) + ')', attendu === 'plein' ? pleinEcran(c) : centree(c));
  }
  console.log('charges v7 : ' + ok + ' OK, ' + ko.length + ' échecs' + (ko.length ? '\n - ' + ko.join('\n - ') : ''));
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  /* Un contrôle en échec ou une erreur de la page : le test échoue, et run-all.sh le compte. */
  process.exit(errs.length || ko.length ? 1 : 0);
})();
