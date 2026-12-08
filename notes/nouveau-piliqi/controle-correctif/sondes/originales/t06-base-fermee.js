/* F4 · La base fermée, prouvée dans un vrai navigateur (Playwright), sur la page de travail sans ?test=1 et avec, et
   sur la page publique sans et avec ?test=1 : noms internes, accès des tests, scellement, Horloge, propriétés de la
   fenêtre ajoutées par la page, et ce qu'exposent les objets publics.
   Usage : NODE_PATH=/opt/node22/lib/node_modules node t06-base-fermee.js <dossier maquette> */
'use strict';
const path = require('node:path');
const { chromium } = require('playwright');
const racine = process.argv[2];
(async () => {
  const navigateur = await chromium.launch();
  let ecarts = 0;
  const verifier = (nom, bien, detail) => { console.log(`${bien ? 'OK   ' : 'ÉCART'} ${nom}${detail === undefined ? '' : ` — ${JSON.stringify(detail)}`}`); if (!bien) ecarts += 1; };
  const vide = await navigateur.newPage();
  await vide.goto('about:blank');
  const proprietesDuVide = await vide.evaluate(() => Object.getOwnPropertyNames(window));
  await vide.close();
  const NOMS = ['__base', 'Moteur', 'SCHEMA', 'FICTIF', 'Persistance', 'DECLENCHEURS', 'Empreinte', 'Onglets', 'SqlPredicat', 'Numeros', 'REFERENTIELS', 'MESSAGES_FR', 'TABLES_EN_SERVICE', 'NUMEROS_FICTIFS', 'plume', 'D', 'C', 'O'];
  for (const [fichier, adresse, modeTestAttendu] of [
    ['piliqi-demo.html', '', false], ['piliqi-demo.html', '?test=1', true], ['piliqi-demo-publique.html', '', false], ['piliqi-demo-publique.html', '?test=1', false],
  ]) {
    const page = await navigateur.newPage();
    const erreurs = [];
    page.on('pageerror', (e) => erreurs.push(e.message));
    await page.goto(`file://${path.join(racine, fichier)}${adresse}`);
    await page.waitForTimeout(500);
    const r = await page.evaluate(async ({ NOMS, proprietesDuVide }) => {
      await Demonstration.prete();
      const parEval = NOMS.filter((n) => { try { return (0, eval)(`typeof ${n}`) !== 'undefined'; } catch (e) { return true; } });
      const parFunction = NOMS.filter((n) => { try { return Function(`return typeof ${n}`)() !== 'undefined'; } catch (e) { return true; } });
      const ajoutees = Object.getOwnPropertyNames(window).filter((n) => !proprietesDuVide.includes(n));
      let declarer = 'passe';
      try { GESTES.declarer('essai.console', { espace: 'public', action: () => ({}) }); } catch (e) { declarer = (e.detail && e.detail.motif) || e.message; }
      let avancer = 'passe';
      try { Horloge.avancer(0); } catch (e) { avancer = 'refusé'; }
      let plume = 'passe';
      try { Session.prendreLaPlume(); } catch (e) { plume = 'refusé'; }
      let stockage = 'passe';
      try { Session.brancherStockage({ getItem() { return null; }, setItem() {}, removeItem() {} }); } catch (e) { stockage = 'refusé'; }
      /* Ce qu'exposent les objets publics, sur deux niveaux : un objet qui ressemble au moteur ou à la base ? */
      const PUBLICS = { ErreurTechnique, RefusBase, RefusMetier, RefusAutorisation, Introuvable, GESTES, serveur, Lire, LP, Autorisations, Session, Messages, Demonstration, Horloge };
      const suspects = [];
      const vus = new Set();
      const parcourir = (valeur, chemin, profondeur) => {
        if (valeur === null || (typeof valeur !== 'object' && typeof valeur !== 'function') || vus.has(valeur) || profondeur > 2) return;
        vus.add(valeur);
        Object.getOwnPropertyNames(valeur).forEach((cle) => {
          if (['prototype', 'caller', 'arguments', 'length', 'name'].includes(cle)) return;
          let v;
          try { v = valeur[cle]; } catch (e) { return; }
          if (v && typeof v === 'object' && (typeof v.lignes === 'function' || typeof v.preparer === 'function' || typeof v.moteur === 'function' || typeof v.definir === 'function' || typeof v.inserer === 'function')) suspects.push(`${chemin}.${cle}`);
          parcourir(v, `${chemin}.${cle}`, profondeur + 1);
        });
      };
      Object.entries(PUBLICS).forEach(([n, v]) => parcourir(v, n, 0));
      const cles = Object.fromEntries(['GESTES', 'serveur', 'Session', 'Lire', 'LP', 'Autorisations', 'Demonstration', 'Horloge', 'Messages'].map((n) => [n, Object.getOwnPropertyNames(PUBLICS[n]).filter((c) => !['length', 'name', 'prototype'].includes(c)).sort()]));
      return {
        parEval, parFunction, ajoutees, declarer, avancer, plume, stockage, suspects, cles,
        piliqi: typeof window.__piliqi, appels: Array.isArray(window.__appelsServeur), publique: PUBLIQUE,
        comptes: Object.keys(Demonstration.comptes()[0] || {}).sort(),
      };
    }, { NOMS, proprietesDuVide });
    const nom = `${fichier}${adresse || ' (sans paramètre)'}`;
    console.log(`--- ${nom}`);
    console.log(JSON.stringify({ cles: r.cles, ajoutees: r.ajoutees, comptes: r.comptes }));
    verifier(`${nom} : aucun nom interne atteignable par eval`, r.parEval.length === 0, r.parEval);
    verifier(`${nom} : aucun nom interne atteignable par Function`, r.parFunction.length === 0, r.parFunction);
    verifier(`${nom} : window.__piliqi ${modeTestAttendu ? 'présent (mode test)' : 'absent'}`, (r.piliqi !== 'undefined') === modeTestAttendu, r.piliqi);
    verifier(`${nom} : GESTES.declarer refusé (catalogue scellé)`, r.declarer === 'gestes_scelles', r.declarer);
    verifier(`${nom} : Horloge.avancer ${modeTestAttendu ? 'permis' : 'refusé'}`, (r.avancer === 'passe') === modeTestAttendu, r.avancer);
    verifier(`${nom} : plume et stockage de la session déjà pris`, r.plume === 'refusé' && r.stockage === 'refusé', [r.plume, r.stockage]);
    verifier(`${nom} : aucun objet public ne mène au moteur ni à la base`, r.suspects.length === 0, r.suspects);
    verifier(`${nom} : Demonstration.comptes sans identifiant ni état du mot de passe`, !r.comptes.includes('identifiant') && !r.comptes.includes('mot_de_passe_est_l_identifiant'), r.comptes);
    verifier(`${nom} : propriétés de la fenêtre ajoutées par la page, sans nom de la base`, !r.ajoutees.some((n) => NOMS.includes(n) || n === '__piliqi' && !modeTestAttendu), r.ajoutees.filter((n) => NOMS.includes(n) || n.startsWith('__')));
    verifier(`${nom} : aucune erreur de page`, erreurs.length === 0, erreurs.slice(0, 3));
    await page.close();
  }
  await navigateur.close();
  console.log(`--- ${ecarts} écart(s)`);
})();
