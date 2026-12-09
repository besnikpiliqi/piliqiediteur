// Les dates d'un devis (documents-de-vente.md, « Devis, états » : « Un devis n'accepte ni une date de validité ni une
// date prévue de la livraison ou de la prestation antérieure au jour de sa saisie, au calendrier de l'établissement,
// avec un message clair » ; règle G8, correction 7) :
// - sur « Créer Devis », les champs « Valide jusqu’au », « Date prévue de la livraison ou de la prestation » et
//   « Premier jour de la prestation » ont pour minimum (attribut min) le jour de l'établissement, que l'affichage pose
//   sans appel au serveur ; ceux de « Créer Facture » n'en ont pas, et une facture garde une date de la livraison ou de
//   la prestation d'hier (la règle ne vaut que pour le devis) ;
// - « Créer » refuse une date d'hier, sous son champ, avec son message, et ne crée rien : la validité (« La date de
//   validité ne peut pas être passée. »), le dernier jour de la prestation ou son premier jour (« La date prévue de la
//   livraison ou de la prestation ne peut pas être passée. ») ; de même pour une date écrite sans le minimum (une
//   saisie forgée : le navigateur ne garantit rien) ;
// - le jour même est permis, et le devis créé garde ses dates ;
// - le jour est celui du calendrier de l'établissement : quand il est 3 heures du matin le 4 décembre à Paris et
//   22 heures le 3 décembre en Martinique, le 3 décembre est passé à Lyon et permis à Fort-de-France.
// Usage : node tests/devis-dates.js piliqi-demo.html
const { ouvrir } = require('./m1-outils');
(async () => {
  const t = await ouvrir(process.argv[2]);
  const { page } = t;
  const VALIDITE_PASSEE = 'La date de validité ne peut pas être passée.';
  const DATE_PREVUE_PASSEE = 'La date prévue de la livraison ou de la prestation ne peut pas être passée.';
  const CHAMPS = ['val', 'dfin', 'ddeb'];

  /** Le jour « AAAA-MM-JJ » de l'instant de la démonstration dans un fuseau, calculé par le test, sans le calendrier de la page. */
  const jourDans = zone => page.evaluate(z => {
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-CA', { timeZone: z, year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(new Date(__piliqi.horloge.maintenant())).map(x => [x.type, x.value]));
    return `${p.year}-${p.month}-${p.day}`;
  }, zone);
  const veille = jour => new Date(Date.parse(jour + 'T12:00:00Z') - 86400000).toISOString().slice(0, 10);
  /** Affiche une route sans reconnecter le compte (un geste d'affichage). */
  const afficher = route => page.evaluate(r => { S.route[qui().cle] = r; S.tourOpen = false; closeModal(); closePop(); render(); }, route).then(() => t.attendre());
  /** Le minimum de chaque champ de date du formulaire affiché (null : aucun attribut min). */
  const minimums = () => page.evaluate(noms => Object.fromEntries(noms.map(n => { const i = document.querySelector(`main form[data-f="pvcree"] input[name="${n}"]`); return [n, i === null ? 'absent' : i.getAttribute('min')]; })), CHAMPS);
  /** Le refus écrit sous chaque champ de date (null : aucun). */
  const refusSousLesChamps = () => page.evaluate(noms => Object.fromEntries(noms.map(n => { const i = document.querySelector(`main form[data-f="pvcree"] input[name="${n}"]`); const er = i === null ? null : i.closest('label').querySelector('.er'); return [n, er === null ? null : er.textContent]; })), CHAMPS);
  const nombreDeDevis = () => page.evaluate(() => ctxEtab().M.devis.length);
  /** Un devis (ou une facture, cle « fact:new ») prêt à créer, hors ses dates : un client et une ligne. */
  const preparer = async (cle = 'devis:new') => {
    await page.evaluate(c => { const { M } = ctxEtab(); A.pvclset({ cle: c, id: M.clients.find(x => !x.arch).id }); }, cle);
    await t.attendre();
    if (await page.evaluate(() => document.querySelectorAll('main .pv-item').length) === 0) {
      await t.clic('main [data-a="pvprod"]');
      await t.clic('#modal tr[data-a="pvpadd"]:not(.pv-gris)');
      await t.clic('#modal [data-a="pvpok"]');
    }
  };
  /** Écrit les dates dans le formulaire (une date absente vide son champ), comme une personne au clavier. */
  const ecrireLesDates = async dates => {
    for (const n of CHAMPS) await page.fill(`main form[data-f="pvcree"] input[name="${n}"]`, dates[n] || '');
  };
  const creer = async () => { await t.clic('main .pg-btns button[type="submit"]'); await page.waitForTimeout(80); };

  await t.step('« Créer Devis » : les trois champs de date ont pour minimum le jour de l’établissement, posé par l’affichage sans appel au serveur ; « Créer Facture » n’en pose aucun et garde une date de la livraison d’hier (documents-de-vente.md, « Devis, états » ; correction 7, G8)', async () => {
    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'devis', x: 'new' });
    const aujourdhui = await jourDans('Europe/Paris');
    t.expect(aujourdhui === '2027-12-03', 'le jour de la démonstration à Lyon (' + aujourdhui + ')');
    t.expect(await t.sansAppel(() => afficher({ v: 'm', g: 'LYO', t: 'devis', x: 'new' })), 'le formulaire du devis s’affiche sans appel au serveur');
    const m = await minimums();
    t.expect(CHAMPS.every(n => m[n] === aujourdhui), 'Lyon, devis : chaque champ de date a pour minimum le jour de l’établissement (' + JSON.stringify(m) + ')');
    await afficher({ v: 'm', g: 'LYO', t: 'factures', x: 'new' });
    const f = await minimums();
    t.expect(f.val === 'absent' && f.dfin === null && f.ddeb === null, 'Lyon, facture : aucun minimum sur les dates de la livraison ou de la prestation (' + JSON.stringify(f) + ')');
    await preparer('fact:new');
    const hier = veille(aujourdhui);
    const factures = () => page.evaluate(() => ctxEtab().M.docs.filter(x => x.ty === 'facture').length);
    const avant = await factures();
    await page.fill('main form[data-f="pvcree"] input[name="dfin"]', hier);
    await creer();
    const derniere = await page.evaluate(() => { const l = ctxEtab().M.docs.slice(-1)[0]; return { ty: l.ty, dfin: l.dfin, st: l.st }; });
    t.expect(await factures() === avant + 1 && derniere.dfin === hier && derniere.st === 'brouillon', 'Lyon, facture : une date de la livraison d’hier est permise, la facture brouillon est créée (' + JSON.stringify(derniere) + ')');
  });

  await t.step('« Créer » refuse une date d’hier dans un devis, sous son champ, avec le message de la règle, sans rien créer : la validité, le dernier jour de la prestation, son premier jour (correction 7, G8)', async () => {
    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'devis', x: 'new' });
    await preparer();
    const aujourdhui = await jourDans('Europe/Paris'), hier = veille(aujourdhui);
    const cas = [
      [{ val: hier }, { val: VALIDITE_PASSEE, dfin: null, ddeb: null }, 'validité d’hier'],
      [{ dfin: hier }, { val: null, dfin: DATE_PREVUE_PASSEE, ddeb: null }, 'dernier jour d’hier'],
      [{ dfin: aujourdhui, ddeb: hier }, { val: null, dfin: null, ddeb: DATE_PREVUE_PASSEE }, 'premier jour d’hier, dernier jour aujourd’hui'],
      [{ val: hier, dfin: hier, ddeb: hier }, { val: VALIDITE_PASSEE, dfin: DATE_PREVUE_PASSEE, ddeb: DATE_PREVUE_PASSEE }, 'les trois dates d’hier'],
      [{ val: '2000-01-01', dfin: '2026-12-31' }, { val: VALIDITE_PASSEE, dfin: DATE_PREVUE_PASSEE, ddeb: null }, 'des dates plus anciennes'],
    ];
    for (const [dates, attendu, nom] of cas) {
      const avant = await nombreDeDevis();
      await ecrireLesDates(dates);
      await creer();
      const vu = await refusSousLesChamps();
      t.expect(JSON.stringify(vu) === JSON.stringify(attendu), 'Lyon, ' + nom + ' : le refus sous chaque champ (' + JSON.stringify(vu) + ')');
      t.expect(await nombreDeDevis() === avant, 'Lyon, ' + nom + ' : aucun devis créé');
      t.expect(await t.existe('main form[data-f="pvcree"]'), 'Lyon, ' + nom + ' : le formulaire reste ouvert');
    }
  });

  await t.step('Une date d’hier écrite sans le minimum du champ (saisie forgée, le navigateur ne garantissant rien) est refusée de même (correction 7, G8)', async () => {
    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'devis', x: 'new' });
    await preparer();
    const hier = veille(await jourDans('Europe/Paris'));
    const avant = await nombreDeDevis();
    await page.evaluate(([noms, jour]) => noms.forEach(n => { const i = document.querySelector(`main form[data-f="pvcree"] input[name="${n}"]`); i.removeAttribute('min'); i.value = jour; }), [CHAMPS, hier]);
    await creer();
    const vu = await refusSousLesChamps();
    t.expect(vu.val === VALIDITE_PASSEE && vu.dfin === DATE_PREVUE_PASSEE && vu.ddeb === DATE_PREVUE_PASSEE, 'saisie forgée : les trois refus (' + JSON.stringify(vu) + ')');
    t.expect(await nombreDeDevis() === avant, 'saisie forgée : aucun devis créé');
  });

  await t.step('Le jour même est permis : le devis se crée avec ses trois dates (correction 7, G8)', async () => {
    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'devis', x: 'new' });
    await preparer();
    const aujourdhui = await jourDans('Europe/Paris');
    const avant = await nombreDeDevis();
    await ecrireLesDates({ val: aujourdhui, dfin: aujourdhui, ddeb: aujourdhui });
    await creer();
    const cree = await page.evaluate(() => { const l = ctxEtab().M.devis.slice(-1)[0]; return { val: l.val, dfin: l.dfin, ddeb: l.ddeb, st: l.st }; });
    t.expect(await nombreDeDevis() === avant + 1, 'le jour même : le devis est créé');
    t.expect(cree.val === aujourdhui && cree.dfin === aujourdhui && cree.ddeb === aujourdhui && cree.st === 'brouillon', 'le devis garde ses dates (' + JSON.stringify(cree) + ')');
    t.expect(!(await t.existe('main form[data-f="pvcree"]')), 'le jour même : retour à la liste des devis');
  });

  await t.step('Le jour est celui du calendrier de l’établissement : le 4 décembre à 3 heures à Paris, 22 heures le 3 en Martinique, le 3 décembre est passé à Lyon et permis à Fort-de-France (correction 7, G8)', async () => {
    const minutes = await page.evaluate(() => Math.round((Date.parse('2027-12-04T02:00:00.000Z') - Date.parse(__piliqi.horloge.maintenant())) / 60000));
    t.expect(minutes > 0, 'l’horloge de la démonstration est avant le 4 décembre à 2 heures UTC (' + minutes + ' minutes)');
    await page.evaluate(m => __piliqi.horloge.avancer(m), minutes);
    const paris = await jourDans('Europe/Paris'), martinique = await jourDans('America/Martinique');
    t.expect(paris === '2027-12-04' && martinique === '2027-12-03', 'le jour à Paris et en Martinique (' + paris + ', ' + martinique + ')');

    await t.aller('mjoseph', { v: 'm', g: 'LYO', t: 'devis', x: 'new' });
    const lyon = await minimums();
    t.expect(CHAMPS.every(n => lyon[n] === '2027-12-04'), 'Lyon : le minimum est le 4 décembre (' + JSON.stringify(lyon) + ')');
    await preparer();
    const avantLyon = await nombreDeDevis();
    await ecrireLesDates({ val: '2027-12-03', dfin: '2027-12-03' });
    await creer();
    const vuLyon = await refusSousLesChamps();
    t.expect(vuLyon.val === VALIDITE_PASSEE && vuLyon.dfin === DATE_PREVUE_PASSEE, 'Lyon : le 3 décembre est passé (' + JSON.stringify(vuLyon) + ')');
    t.expect(await nombreDeDevis() === avantLyon, 'Lyon : aucun devis créé');

    await t.aller('plucien', { v: 'm', g: 'FDF', t: 'devis', x: 'new' });
    const fdf = await minimums();
    t.expect(CHAMPS.every(n => fdf[n] === '2027-12-03'), 'Fort-de-France : le minimum est le 3 décembre (' + JSON.stringify(fdf) + ')');
    await preparer();
    const avantFdf = await nombreDeDevis();
    await ecrireLesDates({ val: '2027-12-03', dfin: '2027-12-03' });
    await creer();
    t.expect(await nombreDeDevis() === avantFdf + 1, 'Fort-de-France : le 3 décembre est permis, le devis est créé');
  });

  t.bilan(); await t.fermer();
  process.exit(t.erreurs.length ? 1 : 0);
})();
