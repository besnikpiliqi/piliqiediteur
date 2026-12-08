/* La construction publique (build.py --publique, plan 1.2) : la page se charge sans erreur, PUBLIQUE vaut vrai, aucun
   encadré « Écran proposé », aucun menu « Proposé · cahier des charges » ; la construction de travail (piliqi-demo.html)
   garde les deux. La page publique n'a jamais de mode test : ni window.__piliqi, ni ?horloge=, ni Horloge.avancer,
   même avec ?test=1 ; la page de travail ouvre les trois avec ?test=1 seulement. Dans les deux, « Qui regarde »
   (Demonstration.comptes) désigne chaque compte et sa société par leur uuid, jamais par un id (isolation-et-lectures.md).
   Usage : node tests/publique.js piliqi-demo-publique.html piliqi-demo.html */
const { chromium } = require('playwright');
(async () => {
  const [, , publique, travail] = process.argv;
  const browser = await chromium.launch();
  let ok = 0, ko = 0;
  const verif = (nom, bien, detail) => { if (bien) ok++; else { ko++; console.log('ÉCHEC', nom, detail || ''); } };
  const erreurs = [];
  async function observer(fichier) {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    page.on('pageerror', e => erreurs.push(fichier + ' pageerror: ' + e.message));
    page.on('console', m => { if (m.type() === 'error') erreurs.push(fichier + ' console: ' + m.text()); });
    await page.goto('file://' + fichier + '?test=1');
    await page.waitForTimeout(400);
    const r = await page.evaluate(() => {
      const vue = (per, route) => { S.per = per; S.route[per] = route; render(); const m = document.querySelector('#main'); const s = document.querySelector('.side'); return { prop: !!m.querySelector('.fi-prop'), menu: s ? s.textContent.includes('Proposé · cahier des charges') : false, texte: m.textContent.includes('Écran proposé') }; };
      const cab = Object.keys(PER).find(k => PER[k].sp === 'cab');
      const soc = Object.keys(PER).find(k => PER[k].sp === 'soc');
      return { publique: PUBLIQUE, cabMenu: vue(cab, { v: 'home' }), cabPropose: vue(cab, { v: 'msgs' }), socPropose: vue(soc, { v: 'rights' }), titre: document.title };
    });
    await page.close();
    return r;
  }
  const HORLOGE_DEMANDEE = '2030-06-01T10:00:00.000Z';
  const ANCRE = '2027-12-03T08:12:00.000Z';
  async function accesDesTests(fichier, adresse) {
    const page = await browser.newPage();
    page.on('pageerror', e => erreurs.push(fichier + ' pageerror: ' + e.message));
    await page.goto('file://' + fichier + adresse);
    await page.waitForTimeout(300);
    const r = await page.evaluate(async () => {
      const etat = await Demonstration.prete();
      let avance = null;
      try { Horloge.avancer(0); avance = true; } catch (e) { avance = false; }
      const interdites = (objet) => Object.keys(objet).filter(cle => cle === 'id' || cle.endsWith('_id'));
      const comptes = Demonstration.comptes();
      return {
        piliqi: typeof window.__piliqi,
        horloge: typeof window.__piliqi === 'object' && typeof window.__piliqi.horloge === 'object',
        modeTest: etat.mode_test,
        maintenant: Horloge.maintenant(),
        avance,
        comptes: comptes.length,
        clesInterdites: [...new Set(comptes.flatMap(interdites))],
        sansUuid: comptes.filter(c => !/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/.test(c.uuid) || !/^[0-9a-f-]{36}$/.test(c.societe)).length,
      };
    });
    await page.close();
    return r;
  }
  for (const [nom, fichier] of [['publique', publique], ['de travail', travail]]) {
    const sans = await accesDesTests(fichier, '');
    verif(`la page ${nom} n'ouvre pas window.__piliqi hors du mode test`, sans.piliqi === 'undefined');
    verif(`la page ${nom} n'avance pas l'horloge hors du mode test`, sans.avance === false && sans.modeTest === false);
    verif(`la page ${nom} n'ouvre pas window.__piliqi avec un autre paramètre que test=1`, (await accesDesTests(fichier, '?test=0')).piliqi === 'undefined');
    verif(`« Qui regarde » de la page ${nom} désigne chaque compte et sa société par leur uuid, sans id`, sans.comptes > 0 && sans.clesInterdites.length === 0 && sans.sansUuid === 0, JSON.stringify(sans));
  }
  const publiqueEnTest = await accesDesTests(publique, `?test=1&horloge=${HORLOGE_DEMANDEE}`);
  verif('la page publique n\'ouvre pas window.__piliqi, même avec ?test=1', publiqueEnTest.piliqi === 'undefined', JSON.stringify(publiqueEnTest));
  verif('la page publique n\'a pas de mode test, même avec ?test=1', publiqueEnTest.modeTest === false);
  verif('la page publique ignore ?horloge=, même avec ?test=1', publiqueEnTest.maintenant === ANCRE, publiqueEnTest.maintenant);
  verif('la page publique n\'avance pas l\'horloge, même avec ?test=1', publiqueEnTest.avance === false);
  const travailEnTest = await accesDesTests(travail, `?test=1&horloge=${HORLOGE_DEMANDEE}`);
  verif('la page de travail ouvre window.__piliqi (et son horloge) en mode test', travailEnTest.horloge === true && travailEnTest.modeTest === true, JSON.stringify(travailEnTest));
  verif('la page de travail suit ?horloge= en mode test', travailEnTest.maintenant === HORLOGE_DEMANDEE, travailEnTest.maintenant);
  verif('la page de travail avance l\'horloge en mode test', travailEnTest.avance === true);
  const p = await observer(publique);
  verif('la page publique a PUBLIQUE = vrai', p.publique === true);
  verif('le menu du cabinet n\'a pas « Proposé · cahier des charges »', !p.cabMenu.menu);
  verif('aucun encadré « Écran proposé » dans l\'espace cabinet', !p.cabPropose.prop && !p.cabPropose.texte);
  verif('aucun encadré « Écran proposé » dans l\'espace de la société', !p.socPropose.prop && !p.socPropose.texte);
  const w = await observer(travail);
  verif('la page de travail a PUBLIQUE = faux', w.publique === false);
  verif('le menu du cabinet a « Proposé · cahier des charges »', w.cabMenu.menu);
  verif('la page de travail montre l\'encadré « Écran proposé »', w.cabPropose.prop || w.socPropose.prop || w.cabPropose.texte || w.socPropose.texte, JSON.stringify(w));
  verif('aucune erreur', erreurs.length === 0, erreurs.join(' | '));
  console.log(`publique : ${ok} OK, ${ko} échecs`);
  console.log(erreurs.length ? erreurs.join('\n') : 'aucune erreur');
  await browser.close();
  process.exit(ko || erreurs.length ? 1 : 0);
})();
