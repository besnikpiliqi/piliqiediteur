/* « Écran indisponible » (ecrans.md : une erreur du code d'un écran affiche « Écran indisponible » seul, sans le texte
   de l'erreur ; ce texte est au catalogue des messages, le code n'en gardant une copie que pour le cas où le catalogue
   ne se lit pas ; correction 7, A1). Le code même de l'écran (demo/app-ui.js, de COPIE_DE_L_ECRAN_INDISPONIBLE à la fin
   de repliDuRendu), lu tel quel et évalué avec le Messages de la page des essais, puis avec un catalogue qui ne se lit
   pas : le texte vient du catalogue (page.ecran_indisponible), la copie seulement quand il ne se lit pas, et jamais le
   texte de l'erreur. Un des deux repères absent, ou en double, fait échouer : le test ne garde pas une copie de
   l'écran. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chargerLaPage, leCatalogue, DOSSIER_DE_LA_MAQUETTE } = require('./charger.js');

const DEBUT = 'const COPIE_DE_L_ECRAN_INDISPONIBLE = ';
const DERNIERE_FONCTION = 'function repliDuRendu(err) {';
const SECRET_DE_L_ERREUR = 'pgComptes : la colonne interne users.password est introuvable';

/** Le texte de demo/app-ui.js, du repère DEBUT à l'accolade qui ferme repliDuRendu. */
function codeDuRepli() {
  const source = fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'app-ui.js'), 'utf8');
  const debut = source.indexOf(DEBUT);
  const derniere = source.indexOf(DERNIERE_FONCTION);
  assert.ok(debut >= 0 && source.indexOf(DEBUT, debut + 1) === -1, `app-ui.js : « ${DEBUT} » une seule fois`);
  assert.ok(derniere > debut && source.indexOf(DERNIERE_FONCTION, derniere + 1) === -1, `app-ui.js : « ${DERNIERE_FONCTION} » une seule fois, après la copie`);
  let profondeur = 0;
  let fin = -1;
  for (let rang = derniere + DERNIERE_FONCTION.length - 1; rang < source.length && fin === -1; rang += 1) {
    if (source[rang] === '{') {
      profondeur += 1;
    } else if (source[rang] === '}') {
      profondeur -= 1;
      if (profondeur === 0) {
        fin = rang + 1;
      }
    }
  }
  assert.ok(fin > derniere, 'app-ui.js : la fin de repliDuRendu');
  return source.slice(debut, fin);
}

/**
 * repliDuRendu de l'écran, évalué avec ce Messages (undefined : absent de la page), une console qui garde ce qu'on y
 * écrit, et les ic et esc de l'écran réduits à ce que le repli en lit (une icône vide, l'échappement du HTML).
 */
function repliAvec(messages) {
  const journal = [];
  const consoleDeLEssai = Object.freeze({ error: (...valeurs) => journal.push(valeurs.map(String).join(' ')) });
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fabrique = new Function('Messages', 'console', 'ic', 'esc', `'use strict';\n${codeDuRepli()}\nreturn repliDuRendu;`);
  return { repli: fabrique(messages, consoleDeLEssai, () => '<svg></svg>', esc), journal };
}

/** Le texte du titre de la page rendue (la balise <b> du repli), sans balise. */
function titre(html) {
  const trouve = /<b>([^<]*)<\/b>/u.exec(html);
  assert.ok(trouve !== null, `le repli rend un titre : ${html}`);
  return trouve[1];
}

test('« Écran indisponible » : au catalogue des messages (page.ecran_indisponible), lu par repliDuRendu ; la page dit ce texte seul, jamais celui de l’erreur, qui va à la console (correction 7, A1)', () => {
  const catalogue = leCatalogue();
  assert.equal(catalogue['page.ecran_indisponible'], 'Écran indisponible', 'le catalogue a la clé page.ecran_indisponible et le texte de la règle');
  const page = chargerLaPage();
  const { repli, journal } = repliAvec(page.Messages);
  const html = repli(new Error(SECRET_DE_L_ERREUR));
  assert.equal(titre(html), 'Écran indisponible', 'le texte du catalogue');
  assert.match(html, /data-page="indisponible"/u);
  assert.match(html, /role="alert"/u);
  assert.ok(!html.includes(SECRET_DE_L_ERREUR) && !html.includes('password'), 'le texte de l’erreur n’est jamais à l’écran');
  assert.ok(journal.some((ligne) => ligne.includes(SECRET_DE_L_ERREUR)), 'l’erreur va à la console');
});

test('« Écran indisponible » : le texte vient du catalogue, pas de la copie ; il est échappé (correction 7, A1)', () => {
  const lues = [];
  const temoin = Object.freeze({ texte: (cle, parametres) => { lues.push([cle, parametres]); return 'Texte témoin <du> catalogue'; } });
  const { repli } = repliAvec(temoin);
  const html = repli(new Error(SECRET_DE_L_ERREUR));
  assert.deepEqual(lues, [['page.ecran_indisponible', {}]], 'le repli lit la seule clé page.ecran_indisponible, sans paramètre');
  assert.equal(titre(html), 'Texte témoin &lt;du&gt; catalogue', 'le texte lu au catalogue, échappé ; jamais la copie quand le catalogue se lit');
  assert.ok(!html.includes('Écran indisponible'), 'la copie ne sert pas quand le catalogue se lit');
});

test('« Écran indisponible » : un catalogue qui ne se lit pas (clé inconnue, catalogue manquant, Messages absent) donne la copie du texte, jamais une erreur technique (correction 7, A1)', () => {
  const page = chargerLaPage();
  const cas = [
    ['clé inconnue', Object.freeze({ texte: () => { throw new page.ErreurTechnique('clé de message inconnue : page.ecran_indisponible'); } })],
    ['catalogue manquant', Object.freeze({ texte: () => { throw new TypeError('MESSAGES_FR is not defined'); } })],
    ['Messages absent', undefined],
  ];
  cas.forEach(([nom, messages]) => {
    const { repli, journal } = repliAvec(messages);
    let html = null;
    assert.doesNotThrow(() => { html = repli(new Error(SECRET_DE_L_ERREUR)); }, `${nom} : le repli ne lève pas`);
    assert.equal(titre(html), 'Écran indisponible', `${nom} : la copie du texte`);
    assert.ok(!html.includes(SECRET_DE_L_ERREUR) && !html.includes('MESSAGES_FR') && !html.includes('inconnue'), `${nom} : aucun texte d’erreur à l’écran`);
    assert.ok(journal.length >= 1, `${nom} : les erreurs vont à la console`);
  });
});
