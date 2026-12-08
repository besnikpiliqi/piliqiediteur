/* Le marquage des gestes de l'écran (plan, 1.18 ; étape 1d) : chaque fonction des registres A, F, I et CH est marquée
   « affichage » (elle ne change aucune donnée retenue) ou « ecrit » (elle écrit, par un geste du catalogue, ou par une
   transition.<clé> tant que son écran n'est pas rebranché) ; aucune n'échappe au marquage, y compris celles que les
   enveloppes de app-real2.js et app-cabr2.js ont remplacées ; ecouter ne branche qu'un gestionnaire marqué (affichage,
   ecrit, reprendreLaMarque ou aiguillage). Usage : node tests/marques.js piliqi-demo.html */
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const erreurs = [];
  page.on('pageerror', e => erreurs.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') erreurs.push('console: ' + m.text()); });
  await page.goto('file://' + process.argv[2] + '?test=1');
  await page.waitForTimeout(400);
  const r = await page.evaluate(() => {
    const registres = { A, F, I, CH };
    const out = { total: 0, affichage: 0, ecrit: 0, transitions: 0, geste: 0, non: [], inconnus: [], pasUneFonction: [], sansTransition: [] };
    const connu = nom => GESTES.definition(nom) !== null;
    for (const [nomRegistre, registre] of Object.entries(registres)) {
      for (const [cle, fn] of Object.entries(registre)) {
        const nom = nomRegistre + '.' + cle;
        if (typeof fn !== 'function') { out.pasUneFonction.push(nom); continue; }
        out.total++;
        const marque = marqueDe(fn);
        if (!marque) { out.non.push(nom); continue; }
        if (marque.mode === 'affichage') { out.affichage++; continue; }
        out.ecrit++;
        if (marque.geste.startsWith('transition.')) out.transitions++; else out.geste++;
        if (!connu(marque.geste)) out.inconnus.push(nom + ' → ' + marque.geste);
      }
    }
    return out;
  });
  let ok = 0, ko = 0;
  const verif = (nom, bien, detail) => { if (bien) ok++; else { ko++; console.log('ÉCHEC', nom, detail || ''); } };
  verif('les registres ne contiennent que des fonctions', r.pasUneFonction.length === 0, r.pasUneFonction.join(', '));
  verif('chaque fonction des registres est marquée', r.non.length === 0, r.non.slice(0, 20).join(', '));
  verif('chaque geste d\'une fonction « ecrit » est au catalogue', r.inconnus.length === 0, r.inconnus.slice(0, 20).join(', '));
  verif('les registres ne sont pas vides', r.total > 500, String(r.total));
  verif('les deux sortes de marques existent', r.affichage > 0 && r.ecrit > 0, JSON.stringify(r));
  verif('le total fait la somme des deux sortes', r.total === r.affichage + r.ecrit, JSON.stringify(r));
  const sondes = await page.evaluate(() => {
    const marquee = (fn, mode) => { const m = marqueDe(fn); return !!m && m.mode === mode; };
    const sansMarque = marqueDe(() => 1) === null || marqueDe(() => 1) === undefined;
    let refus = null; try { ecrit('geste.inexistant', () => 1); } catch (e) { refus = e.constructor.name; }
    let deuxFois = null; try { const h = affichage(() => 1); ecrit('transition.md', h); } catch (e) { deuxFois = e.constructor.name; }
    let pasUneFonction = null; try { affichage('texte'); } catch (e) { pasUneFonction = e.constructor.name; }
    const f = () => 1, g = reprendreLaMarque(affichage(f), () => 2);
    const cible = document.createElement('div');
    let ecouteurSansMarque = null; try { ecouter(cible, 'essai-des-marques', () => 1); } catch (e) { ecouteurSansMarque = e.constructor.name; }
    let appels = 0;
    ecouter(cible, 'essai-des-marques', affichage(() => { appels++; }));
    ecouter(cible, 'essai-des-marques', aiguillage(() => { appels++; }));
    cible.dispatchEvent(new Event('essai-des-marques'));
    return { sansMarque, refus, deuxFois, pasUneFonction, copie: marquee(g, 'affichage'), original: marquee(f, 'affichage'), mclose: marquee(A.mclose, 'affichage'), as: marqueDe(A.as) && marqueDe(A.as).geste, ecouteurSansMarque, appels, aiguillage: marquee(aiguillage(() => 1), 'aiguillage') };
  });
  verif('une fonction jamais marquée n\'a pas de marque', sondes.sansMarque);
  verif('ecrit refuse un geste absent du catalogue', sondes.refus === 'ErreurTechnique', String(sondes.refus));
  verif('une fonction déjà marquée autrement refuse une seconde marque', sondes.deuxFois === 'ErreurTechnique', String(sondes.deuxFois));
  verif('une marque sur autre chose qu\'une fonction est refusée', sondes.pasUneFonction === 'ErreurTechnique', String(sondes.pasUneFonction));
  verif('reprendreLaMarque copie la marque sur l\'enveloppe', sondes.copie && sondes.original);
  verif('fermer une fenêtre n\'écrit rien', sondes.mclose);
  verif('changer de compte écrit, par connexion.demonstration', sondes.as === 'connexion.demonstration', String(sondes.as));
  verif('ecouter refuse un gestionnaire non marqué', sondes.ecouteurSansMarque === 'ErreurTechnique', String(sondes.ecouteurSansMarque));
  verif('ecouter branche un gestionnaire marqué affichage ou aiguillage', sondes.appels === 2, String(sondes.appels));
  verif('aiguillage marque son gestionnaire', sondes.aiguillage);
  verif('aucune erreur dans la page', erreurs.length === 0, erreurs.join(' | '));
  console.log(`marques : ${ok} OK, ${ko} échecs · ${r.total} fonctions : ${r.affichage} affichage, ${r.ecrit} écrit (${r.transitions} par transition, ${r.geste} par geste)`);
  console.log(erreurs.length ? erreurs.join('\n') : 'aucune erreur');
  await browser.close();
  process.exit(ko || erreurs.length ? 1 : 0);
})();
