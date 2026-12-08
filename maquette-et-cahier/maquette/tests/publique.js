/* La construction publique (build.py --publique, plan 1.2) : la page se charge sans erreur, PUBLIQUE vaut vrai, aucun
   encadré « Écran proposé », aucun menu « Proposé · cahier des charges » ; la construction de travail (piliqi-demo.html)
   garde les deux ; window.__piliqi n'existe qu'avec ?test=1, dans les deux constructions. Usage : node tests/publique.js piliqi-demo-publique.html piliqi-demo.html */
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
  async function accesDesTests(fichier, adresse) {
    const page = await browser.newPage();
    page.on('pageerror', e => erreurs.push(fichier + ' pageerror: ' + e.message));
    await page.goto('file://' + fichier + adresse);
    await page.waitForTimeout(300);
    const r = await page.evaluate(() => ({ piliqi: typeof window.__piliqi, horloge: typeof window.__piliqi === 'object' && typeof window.__piliqi.horloge === 'object' }));
    await page.close();
    return r;
  }
  for (const [nom, fichier] of [['publique', publique], ['de travail', travail]]) {
    verif(`la page ${nom} n'ouvre pas window.__piliqi hors du mode test`, (await accesDesTests(fichier, '')).piliqi === 'undefined');
    verif(`la page ${nom} n'ouvre pas window.__piliqi avec un autre paramètre que test=1`, (await accesDesTests(fichier, '?test=0')).piliqi === 'undefined');
    verif(`la page ${nom} ouvre window.__piliqi (et son horloge) en mode test`, (await accesDesTests(fichier, '?test=1')).horloge === true);
  }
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
