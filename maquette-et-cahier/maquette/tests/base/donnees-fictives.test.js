/* Les données fictives du module 1 (plan, 1.15 ; étape 1d) : elles passent tout le moteur déclencheurs compris, chaque
   SIREN et chaque SIRET est valide et connu de numeros-fictifs.json, la chaîne du journal d'audit se recalcule par
   HMAC avec la clé « piliqi-demonstration » et ses têtes la terminent, tout est déterministe, et rien ne lit le hasard
   ni l'heure réelle. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chargerLaPage, DOSSIER_DE_LA_BASE } = require('./charger.js');

const ANCRE = '2027-12-03';
const AUTRE_ANCRE = '2028-03-15';
/** Les deux tables d'actions traitées naissent des gestes (jetons), jamais des données fictives. */
const TABLES_SANS_DONNEES_FICTIVES = ['actions_traitees', 'actions_traitees_de_la_societe'];
const INSTANT = '2027-12-03T08:12:00.000Z';
const CLE_DU_JOURNAL = 'piliqi-demonstration';
const DOSSIER_FICTIF = path.join(DOSSIER_DE_LA_BASE, '..', 'fictif');

/** Les lignes fictives par table, recopiées hors du contexte de la page (pour les comparer et les modifier librement). */
function lignesDe(page, jour = ANCRE) {
  return Object.fromEntries(JSON.parse(JSON.stringify(page.FICTIF.generer(jour))));
}

function moteurChargeDe(page, lignes) {
  const moteur = page.Moteur.creer(page.SCHEMA, [...page.TABLES_EN_SERVICE], {
    maintenant: () => INSTANT,
    uuid: (table, id) => page.Empreinte.uuid(`${table}:${id}`),
  });
  moteur.charger(Object.entries(lignes), { declencheurs: true });
  return moteur;
}

test('les données fictives du module 1 couvrent les 19 tables du module, sauf les deux tables des jetons, qui naissent des gestes', () => {
  const page = chargerLaPage();
  assert.deepEqual([...page.FICTIF.modules()], ['m01']);
  const lignes = lignesDe(page);
  assert.deepEqual(Object.keys(lignes).sort(), [...page.TABLES_EN_SERVICE].filter((table) => !TABLES_SANS_DONNEES_FICTIVES.includes(table)).sort());
  ['societes', 'etablissements', 'users', 'identifiants', 'sirets_etablissements', 'affectations', 'autorisations_affectations',
    'referentiel_autorisations_etablissement', 'referentiel_autorisations_societe', 'journal_audit', 'tetes_journal_audit',
    'traces_audit', 'notifications'].forEach((table) => {
    assert.ok(lignes[table].length > 0, `${table} a des lignes fictives`);
  });
  assert.equal(lignes.societes.length, 9);
  assert.equal(lignes.etablissements.length, 15);
  assert.equal(lignes.users.length, 26);
});

test('toutes les lignes passent le moteur avec ses déclencheurs, et le moteur les relit à l\'identique', () => {
  const page = chargerLaPage();
  const lignes = lignesDe(page);
  const moteur = moteurChargeDe(page, lignes);
  Object.entries(lignes).forEach(([table, rangees]) => {
    assert.equal(moteur.lignes(table).length, rangees.length, `${table} : toutes les lignes sont dans le moteur`);
    const relues = JSON.parse(JSON.stringify(moteur.lignes(table)));
    rangees.forEach((ligne, rang) => {
      Object.entries(ligne).forEach(([colonne, valeur]) => {
        assert.deepEqual(relues[rang][colonne], valeur, `${table} #${rang} : colonne ${colonne} relue telle quelle`);
      });
    });
  });
});

test('chaque SIREN et chaque SIRET fictif passe la clé de Luhn, est cohérent avec sa société et figure dans numeros-fictifs.json', () => {
  const page = chargerLaPage();
  const lignes = lignesDe(page);
  const connus = JSON.parse(fs.readFileSync(path.join(DOSSIER_FICTIF, 'numeros-fictifs.json'), 'utf8'));
  const sirensConnus = new Set(connus.siren.map((numero) => numero.valeur));
  const siretsConnus = new Set(connus.siret.map((numero) => numero.valeur));
  const sirenDeLaSociete = new Map();
  lignes.societes.forEach((societe) => {
    assert.ok(page.Numeros.sirenValide(societe.siren), `SIREN ${societe.siren} valide`);
    assert.ok(sirensConnus.has(societe.siren), `SIREN ${societe.siren} listé`);
    assert.match(societe.siren, /^00/u, 'un SIREN fictif commence par 00 (aucune entreprise réelle)');
    sirenDeLaSociete.set(societe.id, societe.siren);
  });
  lignes.etablissements.forEach((etablissement) => {
    assert.ok(page.Numeros.siretValide(etablissement.siret), `SIRET ${etablissement.siret} valide`);
    assert.ok(siretsConnus.has(etablissement.siret), `SIRET ${etablissement.siret} listé`);
    assert.equal(etablissement.siret.slice(0, 9), sirenDeLaSociete.get(etablissement.societe_id), 'un SIRET commence par le SIREN de sa société');
  });
  lignes.sirets_etablissements.forEach((reservation) => {
    assert.ok(page.Numeros.siretValide(reservation.siret), `SIRET réservé ${reservation.siret} valide`);
    assert.ok(siretsConnus.has(reservation.siret), `SIRET réservé ${reservation.siret} listé`);
  });
  assert.equal(new Set(lignes.societes.map((societe) => societe.siren)).size, lignes.societes.length, 'aucun SIREN en double');
  assert.equal(new Set(lignes.etablissements.map((etablissement) => etablissement.siret)).size, lignes.etablissements.length, 'aucun SIRET en double');
  connus.iban.forEach((iban) => assert.ok(page.Numeros.ibanValide(iban.valeur), `IBAN ${iban.valeur} valide`));
});

test('la chaîne du journal d\'audit se recalcule par HMAC (clé « piliqi-demonstration ») et ses têtes la terminent', () => {
  const page = chargerLaPage();
  const lignes = lignesDe(page);
  const chaines = new Map();
  lignes.journal_audit.forEach((entree) => {
    const cle = `${entree.societe_id}:${entree.etablissement_id}:${entree.categorie}`;
    chaines.set(cle, [...(chaines.get(cle) || []), entree]);
  });
  assert.ok(chaines.size > 0);
  chaines.forEach((entrees, cle) => {
    entrees.sort((a, b) => a.sequence - b.sequence);
    let precedente = null;
    entrees.forEach((entree, rang) => {
      assert.equal(entree.sequence, rang + 1, `${cle} : séquence continue`);
      assert.equal(entree.cle_id, 'demonstration');
      const { empreinte, id, ...contenu } = entree;
      const attendue = page.Empreinte.hmac(CLE_DU_JOURNAL, `${precedente === null ? '' : precedente}\n${page.Empreinte.json(contenu)}`);
      assert.equal(empreinte, attendue, `${cle} #${entree.sequence} : empreinte recalculée`);
      precedente = empreinte;
    });
    const [idSociete, idEtablissement, categorie] = cle.split(':');
    const tetes = lignes.tetes_journal_audit.filter((tete) => tete.societe_id === Number(idSociete)
      && String(tete.etablissement_id) === idEtablissement && tete.categorie === categorie);
    assert.equal(tetes.length, 1, `${cle} : une seule tête`);
    assert.equal(tetes[0].sequence, entrees.length);
    assert.equal(tetes[0].empreinte, precedente);
  });
  assert.equal(lignes.tetes_journal_audit.length, chaines.size, 'aucune tête sans chaîne');
  lignes.traces_audit.forEach((trace) => {
    const entree = lignes.journal_audit.find((candidate) => candidate.id === trace.entree_audit_id);
    assert.ok(entree, 'une trace désigne une entrée du journal');
    assert.equal(trace.societe_id, entree.societe_id);
  });
});

test('modifier une entrée du journal casse la chaîne : le HMAC recalculé ne retombe plus sur l\'empreinte gardée', () => {
  const page = chargerLaPage();
  const entree = lignesDe(page).journal_audit.find((candidate) => candidate.sequence === 1);
  const { empreinte, id, ...contenu } = entree;
  assert.equal(page.Empreinte.hmac(CLE_DU_JOURNAL, `\n${page.Empreinte.json(contenu)}`), empreinte);
  const trafique = { ...contenu, action: `${contenu.action}_modifiee` };
  assert.notEqual(page.Empreinte.hmac(CLE_DU_JOURNAL, `\n${page.Empreinte.json(trafique)}`), empreinte);
  assert.notEqual(page.Empreinte.hmac('autre-cle', `\n${page.Empreinte.json(contenu)}`), empreinte);
});

test('les données sont déterministes : même ancrage, mêmes lignes ; autre ancrage, mêmes identifiants et autres dates', () => {
  const premiere = lignesDe(chargerLaPage());
  const seconde = lignesDe(chargerLaPage());
  assert.deepEqual(premiere, seconde);
  const decalee = lignesDe(chargerLaPage(), AUTRE_ANCRE);
  assert.deepEqual(Object.keys(decalee), Object.keys(premiere));
    Object.keys(premiere).forEach((table) => {
    assert.equal(decalee[table].length, premiere[table].length, `${table} : même nombre de lignes`);
    assert.deepEqual(decalee[table].map((ligne) => ligne.id), premiere[table].map((ligne) => ligne.id), `${table} : mêmes identifiants`);
  });
  assert.notDeepEqual(decalee.journal_audit.map((entree) => entree.created_at), premiere.journal_audit.map((entree) => entree.created_at));
  const soc = decalee.societes[0];
  assert.ok(soc.created_at < '2028-03-15T23:59:59.999Z', 'aucune date après le jour d\'ancrage');
  Object.values(decalee).flat().forEach((ligne) => {
    ['created_at', 'updated_at'].forEach((colonne) => {
      if (typeof ligne[colonne] === 'string') {
        assert.ok(ligne[colonne] <= '2028-03-15T23:59:59.999Z', `${colonne} ${ligne[colonne]} après l'ancrage`);
      }
    });
  });
});

test('numero_des_sessions : 0 pour un compte actif, au moins 1 pour un compte suspendu ou retiré', () => {
  const lignes = lignesDe(chargerLaPage());
  const statuts = new Set(lignes.users.map((compte) => compte.statut));
  assert.ok(statuts.has('actif'));
  assert.ok(statuts.size > 1, 'la démonstration montre aussi des comptes suspendus ou retirés');
  lignes.users.forEach((compte) => {
    if (compte.statut === 'actif') {
      assert.equal(compte.numero_des_sessions, 0, `${compte.email} : actif, numéro 0`);
    } else {
      assert.ok(compte.numero_des_sessions >= 1, `${compte.email} : ${compte.statut}, numéro au moins 1`);
    }
  });
});

test('un identifiant de connexion est unique dans tout le logiciel', () => {
  const lignes = lignesDe(chargerLaPage());
  const identifiants = lignes.identifiants.map((ligne) => ligne.identifiant);
  assert.equal(new Set(identifiants).size, identifiants.length);
  const emails = lignes.users.map((compte) => compte.email).filter((email) => email !== null);
  assert.equal(new Set(emails).size, emails.length);
});

test('aucun fichier fictif ne lit le hasard ni l\'heure réelle, et la génération passe sous le garde de la page', () => {
  ['fictif.js', 'm01.js'].forEach((fichier) => {
    const texte = fs.readFileSync(path.join(DOSSIER_FICTIF, fichier), 'utf8');
    assert.doesNotMatch(texte, /Math\.random|Date\.now|new Date\(\)|crypto\./u, `${fichier} ne lit ni le hasard ni l'heure`);
  });
  const lectures = [];
  const page = chargerLaPage({ console: { error: (...texte) => lectures.push(texte.join(' ')) } });
  assert.doesNotThrow(() => page.FICTIF.generer(ANCRE));
  assert.deepEqual(lectures, []);
});
