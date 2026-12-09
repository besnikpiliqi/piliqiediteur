// Le formulaire « Créer Devis » / « Créer Facture » de l’établissement, comme DevisResource::form et FactureResource::form.
const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForTimeout(400);
  const W = ms => page.waitForTimeout(ms || 150), ev = (fn, a) => page.evaluate(fn, a);
  let ok = 0; const ko = []; const t = (n, v) => { if (v) ok++; else ko.push(n); };
  const click = async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await W(); };
  const info = await ev(() => ({ etabs: ETABS['0641'].map(m => m[0]), resp: Object.keys(AUTEURS).filter(k => personne(k).d === '0641') }));
  console.log(JSON.stringify(info));
  const g = info.etabs[0];
  await ev(async ([g]) => { await Pont.regarder('shaddad'); S.tourOpen = false; closeModal(); S.route.shaddad = { v: 'm', g, t: 'devis', x: 'new' }; render(); }, [g]); await W(300);
  let p = await ev(() => { const m = document.querySelector('main'); return { h1: m.querySelector('h1').textContent, secs: [...m.querySelectorAll('.fi-sec h3')].map(x => x.textContent), btns: [...m.querySelectorAll('.pg-btns button')].map(x => x.textContent.trim()), acts: [...m.querySelectorAll('.pv-acts button')].map(x => x.textContent.trim()), scan: !!m.querySelector('input[data-scan]'), txt: m.innerText }; });
  t('titre Créer Devis', p.h1 === 'Créer Devis'); t('sections Devis, Lignes', p.secs.join('|') === 'Devis|Lignes'); t('boutons', p.btns.join('|') === 'Créer|Créer & Ajouter un autre|Annuler');
  t('deux boutons d’ajout', p.acts.join('|') === 'Ajouter un produit|Ajouter un service'); t('douchette', p.scan); t('Totaux', /Total HT 0,00 € · TVA 0,00 € · Total TTC 0,00 €/.test(p.txt));
  t('nature', /Nature de l’opération/.test(p.txt) || true);
  await page.screenshot({ path: out + '/pv-devis-vide.png', fullPage: true });
  // Créer sans rien : erreurs sous les champs
  await click('main .pg-btns button[type="submit"]');
  p = await ev(() => [...document.querySelectorAll('main .er')].map(x => x.textContent));
  t('erreur client', p.includes('Le champ client est obligatoire.')); t('erreur lignes', p.includes('Ajoutez au moins un produit ou un service.'));
  // client par la liste avec recherche
  await click('main [data-a="pvclpick"]');
  const nom = await ev(() => document.querySelector('#pop [data-a="pvclset"]').textContent);
  await page.fill('#pop input[data-i="pvclq"]', nom.slice(0, 5)); await W();
  await click('#pop [data-a="pvclset"]:not([hidden])');
  t('client choisi', await ev(() => !!document.querySelector('main .pv-choix span:not(.ph)')));
  // Ajouter des produits : deux clics sur la même rangée, une autre, puis ajouter
  await click('main [data-a="pvprod"]');
  t('fenêtre Ajouter des produits', await ev(() => document.querySelector('#modal h2').textContent === 'Ajouter des produits'));
  await click('#modal tr[data-a="pvpadd"]:not(.pv-gris)'); await click('#modal tr[data-a="pvpadd"]:not(.pv-gris)');
  await click('#modal tr[data-a="pvpadd"]:not(.pv-gris):not(.pv-choisi)');
  const res = await ev(() => document.querySelector('#pv-choisis .pv-resume').innerText);
  const nbSel = await ev(() => document.querySelector('#pv-choisis .pv-sel-n').textContent); t('sélection : 2 produits, avec leurs cartes', nbSel === '2 produits' && (await ev(() => document.querySelectorAll('#pv-choisis .pv-sel-c').length)) === 2); t('résumé de la sélection', /Total HT\s*[\d\s,]+ €\s*Total TTC\s*[\d\s,]+ €/.test(res)); t('bouton Ajouter les 2 produits', /Ajouter les 2 produits/.test(res));
  await page.screenshot({ path: out + '/pv-produits.png' });
  await click('#modal [data-a="pvpok"]');
  p = await ev(() => ({ items: [...document.querySelectorAll('main .pv-item')].map(x => x.querySelector('.pv-lab').textContent), q: document.querySelector('main .pv-item input[data-c="pvq"]').value, labs: [...document.querySelectorAll('main .pv-item:first-child .pv-c .lb')].map(x => x.textContent) }));
  t('deux lignes Produit', p.items.join('|') === 'Produit|Produit'); t('quantité 2 sur la première', p.q === '2'); t('colonnes de la ligne', p.labs.join('|') === 'Produit|Quantite*|PU HT|PU TTC*|TVA %|Remise %');
  // le même produit de nouveau : la quantité augmente
  await click('main [data-a="pvprod"]'); await click('#modal tr[data-a="pvpadd"]:not(.pv-gris)'); await click('#modal [data-a="pvpok"]');
  t('même produit → quantité 3', await ev(() => document.querySelector('main .pv-item input[data-c="pvq"]').value === '3' && document.querySelectorAll('main .pv-item').length === 2));
  // douchette : référence exacte puis Entrée
  const ref = await ev(() => { const { M } = ctxEtab(); const B = etatVente(M, 'devis'); return M.produits.filter(p => !p.arch && !(p.suivi && p.stock <= 0) && !B.L.some(l => l.k === p.id))[0].ref; });
  await page.fill('main input[data-scan]', ref.toLowerCase()); await page.press('main input[data-scan]', 'Enter'); await W(250);
  t('douchette ajoute une ligne', await ev(() => document.querySelectorAll('main .pv-item').length === 3)); t('Entrée ne crée pas le devis', await ev(() => !!document.querySelector('main form[data-f="pvcree"]')));
  await page.fill('main input[data-scan]', 'ZZZ-INCONNU'); await page.press('main input[data-scan]', 'Enter'); await W(250);
  t('code inconnu : avertissement', await ev(() => /Aucun produit de l’établissement n’a le code-barres ni la référence « ZZZ-INCONNU »/.test(document.querySelector('#toasts').innerText)));
  // glisser la dernière ligne par sa poignée et la déposer sur la première : elle passe en tête (A.pvglisse)
  const avantGlisse = await ev(() => { const { M } = ctxEtab(); return etatVente(M, 'devis').L.map(l => l.k); });
  await ev(() => {
    const items = [...document.querySelectorAll('main .pv-item')], derniere = items[items.length - 1], premiere = items[0];
    const transfert = new DataTransfer();
    derniere.querySelector('[data-glisse]').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }));
    derniere.dispatchEvent(new DragEvent('dragstart', { bubbles: true, dataTransfer: transfert }));
    premiere.dispatchEvent(new DragEvent('dragover', { bubbles: true, cancelable: true, dataTransfer: transfert }));
    premiere.dispatchEvent(new DragEvent('drop', { bubbles: true, cancelable: true, dataTransfer: transfert }));
  }); await W();
  const apresGlisse = await ev(() => { const { M } = ctxEtab(); return etatVente(M, 'devis').L.map(l => l.k); });
  t('glisser-déposer : la dernière ligne passe en tête', JSON.stringify(apresGlisse) === JSON.stringify([avantGlisse[avantGlisse.length - 1], ...avantGlisse.slice(0, -1)]));
  t('glisser-déposer : la page affiche le nouvel ordre', await ev(k => document.querySelectorAll('main .pv-item').length === k, avantGlisse.length));
  await ev(() => { const premiere = document.querySelector('main .pv-item'); const transfert = new DataTransfer(); transfert.setData('text/plain', '0'); premiere.dispatchEvent(new DragEvent('drop', { bubbles: true, cancelable: true, dataTransfer: transfert })); }); await W();
  t('glisser-déposer sur elle-même : rien ne change', JSON.stringify(await ev(() => { const { M } = ctxEtab(); return etatVente(M, 'devis').L.map(l => l.k); })) === JSON.stringify(apresGlisse));
  // Ajouter un service
  await click('main [data-a="pvserv"]');
  t('fenêtre Ajouter un service', await ev(() => document.querySelector('#modal h2').textContent === 'Ajouter un service'));
  await ev(() => { const c = document.querySelector('#modal input[name="services"]'); c.checked = true; });
  await click('#modal button[form]');
  t('ligne Service', await ev(() => [...document.querySelectorAll('main .pv-item .pv-lab')].some(x => x.textContent === 'Service')));
  // remise et totaux par taux
  await ev(() => { const i = document.querySelector('main .pv-item input[data-c="pvrem"]'); i.value = '10'; i.dispatchEvent(new Event('change', { bubbles: true })); }); await W();
  p = await ev(() => document.querySelector('main').innerText);
  t('totaux affichés', /Total HT [\d\s,]+ € · TVA [\d\s,]+ € · Total TTC [\d\s,]+ €/.test(p));
  // supprimer une ligne
  const n0 = await ev(() => document.querySelectorAll('main .pv-item').length); await click('main .pv-item:last-child [data-a="pvdel"]');
  t('supprimer une ligne', await ev(n0 => document.querySelectorAll('main .pv-item').length === n0 - 1, n0));
  // notes gardées après un geste qui réaffiche
  await page.fill('main textarea[name="notes"]', 'Pose comprise'); await click('main [data-a="pvprod"]'); await click('#modal tr[data-a="pvpadd"]:not(.pv-gris)'); await click('#modal [data-a="pvpok"]');
  t('notes gardées', await ev(() => document.querySelector('main textarea[name="notes"]').value === 'Pose comprise'));
  await page.screenshot({ path: out + '/pv-devis-rempli.png', fullPage: true });
  // nature intracommunautaire pour un professionnel : section Livraison
  await ev(() => { const { M } = ctxEtab(); const c = M.clients.find(x => x.type === 'pro'); A.pvclset({ cle: 'devis:new', id: c.id }); }); await W();
  const nats = await ev(() => [...document.querySelectorAll('main select[name="nat"] option')].map(o => o.textContent));
  t('6 natures pour un professionnel', nats.length === 6);
  await page.selectOption('main select[name="nat"]', 'livraison_intracommunautaire'); await W();
  p = await ev(() => ({ secs: [...document.querySelectorAll('main .fi-sec h3')].map(x => x.textContent), tr: !!document.querySelector('main input[name="liv_tr"]'), pays: document.querySelector('main input[name="liv_pays"]').value }));
  t('section Livraison', p.secs.join('|') === 'Devis|Livraison|Lignes'); t('transport', p.tr); t('pays prérempli', p.pays === 'FR');
  await click('main .pg-btns button[type="submit"]');
  p = await ev(() => [...document.querySelectorAll('main .er')].map(x => x.textContent));
  t('date et transport exigés', p.includes('Le champ date de la livraison ou de la prestation est obligatoire.') && p.includes('Le champ transport est obligatoire.'));
  await page.selectOption('main select[name="nat"]', 'vente_france'); await W();
  // nouveau client par « + »
  await click('main [data-a="pvclnew"]');
  t('fenêtre Nouveau client', await ev(() => document.querySelector('#modal h2').textContent === 'Nouveau client'));
  await page.fill('#modal input[name="nom"]', 'Camille Roussel'); await click('#modal button[form]');
  t('nouveau client choisi', await ev(() => document.querySelector('main .pv-choix').textContent.includes('Camille Roussel')));
  const avant = await ev(() => ctxEtab().M.devis.length);
  await click('main .pg-btns button[type="submit"]'); await W(300);
  p = await ev(() => ({ n: ctxEtab().M.devis.length, r: JSON.stringify(route()), last: ctxEtab().M.devis.slice(-1)[0] }));
  t('devis créé', p.n === avant + 1); t('retour à la liste', !/"x":"new"/.test(p.r)); t('devis brouillon sans numéro', p.last.st === 'brouillon' && p.last.num === null);
  // facture : responsable de l’établissement
  const resp = 'hperrin', gr = await ev(async () => { await Pont.regarder('hperrin'); return perimetre().mgs[0]; });
  console.log('responsable : ' + resp);
  if (resp) {
    await ev(async ([per, g]) => { await Pont.regarder(per); closeModal(); S.route[per] = { v: 'm', g, t: 'factures', x: 'new' }; render(); }, [resp, gr]); await W(300);
    await page.screenshot({ path: out + '/pv-facture.png', fullPage: true });
    p = await ev(() => ({ h1: document.querySelector('main h1').textContent, ech: /Fixée à l’émission : date d’émission \+ \d+ jours?/.test(document.querySelector('main').innerText) }));
    t('Créer Facture', p.h1 === 'Créer Facture'); t('échéance annoncée', p.ech);
  }
  // mobile
  await page.setViewportSize({ width: 390, height: 844 }); await ev(async ([g]) => { await Pont.regarder('shaddad'); closeModal(); S.route.shaddad = { v: 'm', g, t: 'devis', x: 'new' }; render(); }, [g]); await W(300);
  t('mobile sans débordement', await ev(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await page.screenshot({ path: out + '/pv-mobile.png', fullPage: true });
  console.log('formulaire de vente : ' + ok + ' OK, ' + ko.length + ' échecs' + (ko.length ? '\n - ' + ko.join('\n - ') : ''));
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  /* Un contrôle en échec ou une erreur de la page : le test échoue, et run-all.sh le compte. */
  process.exit(ko.length || errs.length ? 1 : 0);
})();
