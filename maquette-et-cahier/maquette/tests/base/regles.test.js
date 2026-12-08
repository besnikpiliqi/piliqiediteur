/* Les règles de chaque table en service (plan, 1.17) : pour chaque règle de cahier/2 (unicité, clé, contrôle,
   déclencheur), chaque cas refusé de tests/base/cas/<table>.js est refusé par cette règle, avec sa clé de message et
   son motif, sans rien changer aux tables, pas même une écriture faite avant lui dans la même transaction (tout ou
   rien) ; chaque cas permis passe. Le fichier de cas nomme toutes les règles de la table et rien d'autre. Une règle
   qu'aucune écriture ne peut atteindre seule le dit (sans_refus), et le test vérifie pourquoi. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { monde, photo, leModele, TABLES_DU_MODULE_1 } = require('./contexte.js');

const { base } = leModele();
const { SCHEMA, DECLENCHEURS } = base;

const MOTIFS_DES_CLES = ['cible_absente', 'ligne_visee'];

/** Les tables que vise une clé d'une autre table : PostgreSQL refuse leur vidage avant leurs déclencheurs. */
const TABLES_VISEES = new Set();
Object.entries(SCHEMA.tables).forEach(([source, definition]) => {
  definition.cles.forEach((cle) => {
    if (cle.table !== source) {
      TABLES_VISEES.add(cle.table);
    }
  });
});

function reglesDeLaTable(definition) {
  return [
    ...definition.unicites.map((unicite) => unicite.nom),
    ...definition.cles.map((cle) => cle.nom),
    ...definition.controles.map((controle) => controle.nom),
    ...definition.declencheurs,
  ];
}

function sorteDeRegle(definition, regle) {
  if (definition.unicites.some((unicite) => unicite.nom === regle)) {
    return 'unicite';
  }
  if (definition.cles.some((cle) => cle.nom === regle)) {
    return 'cle';
  }
  if (definition.controles.some((controle) => controle.nom === regle)) {
    return 'controle';
  }
  return 'declencheur';
}

/** Les raisons permises de ne pas avoir de cas refusé, chacune vérifiée. */
const RAISONS_SANS_REFUS = {
  vidage_d_une_table_visee(table, regle) {
    assert.ok(TABLES_VISEES.has(table), `${table} n'est visée par aucune clé : son vidage atteint ${regle}`);
    const declencheur = DECLENCHEURS.resoudre(table, regle, SCHEMA.tables[table]);
    assert.deepEqual([...declencheur.moments], ['vidage']);
    assert.throws(() => declencheur.verifier(null, null, { lire: () => [], un: () => null, maintenant: () => '2027-12-03T08:12:00.000Z' }), (erreur) => {
      assert.equal(erreur.name, 'RefusBase');
      assert.equal(erreur.regle, regle);
      assert.equal(erreur.cle_message, `refus.${table}.${regle}`);
      assert.equal(erreur.parametres.motif, 'vidage');
      return true;
    });
    const { moteur } = monde();
    assert.throws(() => moteur.transaction((tx) => tx.vider(table)), (erreur) => erreur.name === 'RefusBase' && erreur.parametres.motif === 'vidage' && erreur.table !== table);
  },
  unicite_impliquee_par_la_cle_primaire(table, regle) {
    const definition = SCHEMA.tables[table];
    const unicite = definition.unicites.find((candidate) => candidate.nom === regle);
    const cle = definition.unicites[0].colonnes;
    assert.ok(unicite !== undefined && unicite.ou === null && unicite.nom !== definition.unicites[0].nom, `${regle} est une unicité sans prédicat`);
    assert.ok(cle.every((colonne) => unicite.colonnes.includes(colonne)), `${regle} contient toute la clé primaire (${cle.join(', ')})`);
  },
  registre_vide_au_module_1(table, regle) {
    assert.equal(regle, 'etablissements_activite_gardee_par_ses_documents');
    DECLENCHEURS.ACTIVITES.forEach((activite) => assert.equal(DECLENCHEURS.documentsDUneActivite(activite).length, 0, activite));
  },
};

/**
 * Une notification écrite avant le cas, dans la même transaction (ou le même chargement) : un refus doit l'emporter
 * avec lui (tout ou rien). La table notifications n'a ni clé étrangère, ni identité, ni déclencheur : elle ne change
 * pas la règle qui refuse.
 */
function ecritureDejaFaite(ctx) {
  return { id: ctx.uuidFictif(999), type: 'App\\Notifications\\Essai', notifiable_type: 'users', notifiable_id: ctx.ids.pA, data: {} };
}

function executer(ctx, cas, { apresUneEcriture = false } = {}) {
  if (typeof cas.ecrire === 'function') {
    return ctx.moteur.transaction((tx) => {
      if (apresUneEcriture) {
        tx.inserer('notifications', ecritureDejaFaite(ctx));
      }
      return cas.ecrire(tx, ctx);
    });
  }
  if (typeof cas.charger === 'function') {
    const lots = cas.charger(ctx);
    return ctx.moteur.charger(apresUneEcriture ? [['notifications', [ecritureDejaFaite(ctx)]], ...lots] : lots, { declencheurs: cas.sans_declencheurs !== true });
  }
  throw new Error(`le cas « ${cas.titre} » n'a ni ecrire ni charger`);
}

TABLES_DU_MODULE_1.forEach((table) => {
  const fichier = require(`./cas/${table}.js`);
  const definition = SCHEMA.tables[table];

  test(`${table} : le fichier de cas nomme chaque règle de cahier/2, et rien d'autre`, () => {
    assert.equal(fichier.table, table);
    assert.deepEqual(Object.keys(fichier.regles).sort(), reglesDeLaTable(definition).sort());
  });

  test(`${table} : la ligne valide s'insère`, () => {
    const ctx = monde();
    ctx.moteur.transaction((tx) => tx.inserer(table, fichier.valide(ctx)));
  });

  Object.entries(fichier.regles).forEach(([regle, cas]) => {
    const sorte = sorteDeRegle(definition, regle);
    test(`${table}.${regle} : des cas refusés et des cas permis`, () => {
      assert.ok(Array.isArray(cas.permises) && cas.permises.length > 0, 'au moins un cas permis');
      if (cas.sans_refus === undefined) {
        assert.ok(Array.isArray(cas.refusees) && cas.refusees.length > 0, 'au moins un cas refusé');
      } else {
        assert.ok(Object.prototype.hasOwnProperty.call(RAISONS_SANS_REFUS, cas.sans_refus), `raison connue : ${cas.sans_refus}`);
        assert.equal(cas.refusees, undefined);
      }
    });
    if (cas.sans_refus !== undefined) {
      test(`${table}.${regle} : aucune écriture ne l'atteint seule (${cas.sans_refus})`, () => RAISONS_SANS_REFUS[cas.sans_refus](table, regle));
    }
    (cas.refusees || []).forEach((refusee) => {
      test(`${table}.${regle} refuse : ${refusee.titre}`, () => {
        if (sorte === 'cle') {
          assert.ok(MOTIFS_DES_CLES.includes(refusee.motif), `motif d'une clé : ${MOTIFS_DES_CLES.join(' ou ')}`);
        } else if (sorte === 'declencheur') {
          assert.equal(typeof refusee.motif, 'string', 'un déclencheur refuse avec un motif');
        } else {
          assert.equal(refusee.motif, undefined, 'une unicité ou un contrôle refuse sans motif');
        }
        const ctx = monde();
        if (typeof refusee.avant === 'function') {
          refusee.avant(ctx);
        }
        const avant = photo(ctx.moteur);
        const compteurs = ctx.moteur.compteurs();
        assert.throws(() => executer(ctx, refusee, { apresUneEcriture: true }), (erreur) => {
          assert.equal(erreur.name, 'RefusBase', erreur.stack);
          assert.equal(erreur.regle, regle);
          assert.equal(erreur.table, table);
          assert.equal(erreur.cle_message, `refus.${table}.${regle}`);
          assert.equal(erreur.parametres.motif, refusee.motif);
          Object.entries(refusee.parametres || {}).forEach(([nom, valeur]) => assert.equal(erreur.parametres[nom], valeur, nom));
          return true;
        });
        assert.equal(photo(ctx.moteur), avant, 'un refus ne change rien aux tables, pas même l\'écriture faite avant lui');
        assert.equal(ctx.moteur.un('notifications', ctx.uuidFictif(999)), null, 'l\'écriture faite avant le refus est annulée');
        Object.entries(ctx.moteur.compteurs()).forEach(([nomDeTable, valeur]) => assert.ok(valeur >= compteurs[nomDeTable], `le compteur de ${nomDeTable} ne recule pas`));
      });
    });
    cas.permises.forEach((permise) => {
      test(`${table}.${regle} permet : ${permise.titre}`, () => {
        const ctx = monde();
        if (typeof permise.avant === 'function') {
          permise.avant(ctx);
        }
        const resultat = executer(ctx, permise);
        if (typeof permise.apres === 'function') {
          permise.apres(ctx, resultat);
        }
      });
    });
  });
});

test('les SIREN et SIRET du monde ont le format réel et ne passent pas la clé de Luhn (données fictives)', () => {
  const { passeLuhn, SIRENS, SIRETS } = require('./contexte.js');
  Object.values(SIRENS).forEach((siren) => {
    assert.match(siren, /^[0-9]{9}$/);
    assert.equal(passeLuhn(siren), false, siren);
  });
  Object.values(SIRETS).forEach((siret) => {
    assert.match(siret, /^[0-9]{14}$/);
    assert.equal(passeLuhn(siret), false, siret);
  });
});
