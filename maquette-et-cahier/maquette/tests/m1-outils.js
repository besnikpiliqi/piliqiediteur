/* Les outils communs des tests en navigateur du module 1 (comptes, établissements, « Qui regarde ») : une page en mode
   test, un compte connecté par « Qui regarde » (geste connexion.demonstration), un écran affiché, des clics comme une
   personne, et le compteur des appels au serveur (window.__piliqi.compteur), que chaque geste d'affichage doit laisser à zéro. */
const { chromium } = require('playwright');
const MOT_DE_PASSE = 'PILIQI-demo-2027';
async function ouvrir(fichier, largeur = 1280, schema = 'light', avant = null) {
  const navigateur = await chromium.launch();
  const contexte = await navigateur.newContext({ viewport: { width: largeur, height: 900 }, colorScheme: schema });
  const page = await contexte.newPage();
  const erreurs = [], reussis = [];
  page.on('pageerror', e => erreurs.push('pageerror : ' + e.message));
  page.on('console', m => { if (m.type() === 'error') erreurs.push('console : ' + m.text()); });
  if (avant !== null) await avant(page);
  await page.goto('file://' + fichier + '?test=1');
  await page.evaluate(() => Demonstration.prete());
  const attendre = () => page.waitForFunction(() => !document.body.hasAttribute('data-occupe'), null, { timeout: 8000 });
  const outils = {
    page, erreurs, reussis, MOT_DE_PASSE, contexte,
    expect: (cond, msg) => { if (cond) reussis.push(msg); else erreurs.push('ÉCHEC : ' + msg); },
    step: async (nom, fn) => { try { await fn(); } catch (e) { erreurs.push(nom + ' : ' + e.message); } },
    /** Connecte la personne d'aujourd'hui `cle` et affiche `route` (un geste d'affichage). */
    aller: async (cle, route) => { await page.evaluate(async ([cle, route]) => { await Pont.regarder(cle); S.route[cle] = route; S.tourOpen = false; closeModal(); render(); }, [cle, route]); await attendre(); },
    clic: async sel => { const el = await page.$(sel); if (!el) throw new Error('absent : ' + sel); await el.click(); await attendre(); await page.waitForTimeout(60); },
    remplir: (sel, v) => page.fill(sel, v),
    texte: async (sel = 'main') => (await page.evaluate(s => (document.querySelector(s) || { innerText: '' }).innerText.replace(/\s+/g, ' ').trim(), sel)),
    existe: sel => page.evaluate(s => !!document.querySelector(s), sel),
    compter: sel => page.evaluate(s => document.querySelectorAll(s).length, sel),
    visibles: sel => page.evaluate(s => [...document.querySelectorAll(s)].filter(e => !e.hidden && e.offsetParent !== null).length, sel),
    uuidDe: code => page.evaluate(c => Lire.ici('etablissements').find(e => e.code === c).uuid, code),
    /** L'uuid du compte que la session lit sous ce nom ; deux comptes du même nom rendent la demande ambiguë : elle lève. */
    uuidDuCompte: nom => page.evaluate(n => { const l = Lire.ici('users').filter(u => u.name === n); if (l.length !== 1) throw new Error(l.length + ' comptes nommés ' + n); return l[0].uuid; }, nom),
    toast: () => page.evaluate(() => [...document.querySelectorAll('#toasts .toast')].map(t => t.innerText.replace(/\s+/g, ' ')).join(' | ')),
    attendre,
    /** Les appels au serveur faits par `geste` : le nom des gestes appelés, dans l'ordre. */
    appels: async geste => { await geste(); return page.evaluate(() => __piliqi.compteur.lire().map(a => a.geste)); },
    remettre: () => page.evaluate(() => __piliqi.compteur.remettre()),
    lire: (table, filtre = {}) => page.evaluate(([t, f]) => __piliqi.lire(t, f).length, [table, filtre]),
    /** Vrai quand le geste ne laisse aucun appel au serveur. */
    sansAppel: async function (geste) { await this.remettre(); await geste(); return (await page.evaluate(() => __piliqi.compteur.lire())).length === 0; },
    fermer: () => navigateur.close(),
    bilan: () => { console.log(reussis.join('\n')); console.log(erreurs.length ? 'ERREURS\n' + erreurs.join('\n') : 'aucune erreur'); },
  };
  return outils;
}
module.exports = { ouvrir, MOT_DE_PASSE };
