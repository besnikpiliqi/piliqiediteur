/* Cas de la table identifiants (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** L'identifiant d'un compte de A qui n'en a pas encore (Alain, administrateur). */
const ligne = (ctx, surcharges = {}) => ({
  identifiant: '10000099', societe_id: ctx.ids.A, user_id: ctx.ids.adminTousA, etablissement_id: null, created_at: ctx.horloge.instant, ...surcharges,
});
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('identifiants', ligne(ctx, valeur(ctx, surcharges)));
const modifier = (cle, valeurs) => (tx, ctx) => tx.modifier('identifiants', ctx.ids[cle], valeur(ctx, valeurs));

/** Un administrateur de B, sans identifiant, affecté à tous les établissements de B dans la même transaction. */
function administrateurDeB(ctx) {
  ecrire(ctx, (tx) => {
    const compte = tx.inserer('users', ctx.compte(ctx.ids.B, 'administrateur', 'Bérénice Admin', { cree_par: ctx.ids.pB }));
    tx.inserer('affectations', { societe_id: ctx.ids.B, user_id: compte.id, etablissement_id: null, role: null });
  });
}
const idDeBerenice = (tx) => tx.lire('users', { name: 'Bérénice Admin' })[0].id;

module.exports = {
  table: 'identifiants',
  valide: (ctx) => ligne(ctx),
  regles: {
    identifiants_pkey: {
      refusees: [{ titre: 'un identifiant chargé avec l\'id d\'un autre', charger: (ctx) => [['identifiants', [{ id: ctx.ids.idPA, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'un identifiant chargé avec un id libre', charger: (ctx) => [['identifiants', [{ id: ctx.ids.idMcC + 1, ...ligne(ctx) }]]] }],
    },
    identifiants_identifiant_unique: {
      refusees: [
        { titre: 'le numéro d\'un compte d\'une autre société (unique dans tout le logiciel)', ecrire: nouveau({ identifiant: '20000001' }) },
        { titre: 'le numéro d\'un compte de la même société', ecrire: nouveau({ identifiant: '10000002' }) },
      ],
      permises: [{ titre: 'un numéro libre', ecrire: nouveau({ identifiant: '10000005' }) }],
    },
    identifiants_user_id_unique: {
      refusees: [{ titre: 'un second identifiant pour le même compte', ecrire: nouveau((c) => ({ user_id: c.ids.pA })) }],
      permises: [{ titre: 'le premier identifiant d\'un compte', ecrire: nouveau() }],
    },
    identifiants_societe_id_jeton_de_creation_unique: {
      refusees: [{
        titre: 'le jeton de création d\'un autre identifiant de la société',
        avant: (ctx) => ecrire(ctx, nouveau((c) => ({ jeton_de_creation: c.uuidFictif(50) }))),
        ecrire: nouveau((c) => ({ identifiant: '10000098', user_id: c.ids.adminSelA, jeton_de_creation: c.uuidFictif(50) })),
      }],
      permises: [
        {
          titre: 'le même jeton dans une autre société',
          avant: (ctx) => { ecrire(ctx, nouveau((c) => ({ jeton_de_creation: c.uuidFictif(50) }))); administrateurDeB(ctx); },
          ecrire: (tx, ctx) => tx.inserer('identifiants', ligne(ctx, { identifiant: '20000099', societe_id: ctx.ids.B, user_id: idDeBerenice(tx), jeton_de_creation: ctx.uuidFictif(50) })),
        },
        { titre: 'deux identifiants sans jeton (NULL distincts)', ecrire: (tx, ctx) => [nouveau()(tx, ctx), nouveau((c) => ({ identifiant: '10000098', user_id: c.ids.adminSelA }))(tx, ctx)] },
      ],
    },
    identifiants_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100 })) }],
      permises: [{ titre: 'la société du compte', ecrire: nouveau() }],
    },
    identifiants_societe_id_user_id_foreign: {
      refusees: [
        {
          titre: 'le compte d\'une autre société',
          motif: 'cible_absente',
          avant: administrateurDeB,
          ecrire: (tx, ctx) => tx.inserer('identifiants', ligne(ctx, { user_id: idDeBerenice(tx) })),
        },
        { titre: 'un compte qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ user_id: c.ids.mcC + 100 })) },
      ],
      permises: [{ titre: 'un compte de la société', ecrire: nouveau() }],
    },
    identifiants_societe_id_etablissement_id_foreign: {
      refusees: [
        { titre: 'l\'établissement d\'une autre société, à la création', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.B1 })) },
        { titre: 'l\'établissement d\'une autre société, posé ensuite', motif: 'cible_absente', ecrire: modifier('idPA', (c) => ({ etablissement_id: c.ids.B1 })) },
      ],
      permises: [
        { titre: 'un établissement de la société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2 })) },
        { titre: 'aucun établissement', ecrire: nouveau({ etablissement_id: null }) },
      ],
    },
    identifiants_forme: {
      refusees: [
        { titre: 'huit chiffres commençant par zéro', ecrire: nouveau({ identifiant: '01234567' }) },
        { titre: 'sept chiffres (complétés d\'une espace)', ecrire: nouveau({ identifiant: '1234567' }) },
        { titre: 'une lettre', ecrire: nouveau({ identifiant: '1234567a' }) },
        { titre: 'une espace devant', ecrire: nouveau({ identifiant: ' 1234567' }) },
      ],
      permises: [
        { titre: 'le plus petit numéro', ecrire: nouveau({ identifiant: '10000000' }) },
        { titre: 'le plus grand numéro', ecrire: nouveau({ identifiant: '99999999' }) },
      ],
    },
    garde_identifiants: {
      refusees: [
        { titre: 'la suppression d\'un identifiant', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('identifiants', ctx.ids.idObsA1) },
        { titre: 'le numéro changé', motif: 'colonne_figee', parametres: { colonne: 'identifiant' }, ecrire: modifier('idPA', { identifiant: '10000099' }) },
        { titre: 'le compte changé', motif: 'colonne_figee', parametres: { colonne: 'user_id' }, ecrire: modifier('idPA', (c) => ({ user_id: c.ids.adminTousA })) },
        { titre: 'le jeton de création posé après coup', motif: 'colonne_figee', parametres: { colonne: 'jeton_de_creation' }, ecrire: modifier('idPA', (c) => ({ jeton_de_creation: c.uuidFictif(51) })) },
        { titre: 'la date de création changée', motif: 'colonne_figee', parametres: { colonne: 'created_at' }, ecrire: modifier('idPA', { created_at: '2027-12-03T08:12:00.001Z' }) },
        { titre: 'un établissement déjà posé changé', motif: 'etablissement_deja_pose', ecrire: modifier('idRespA1', (c) => ({ etablissement_id: c.ids.A2 })) },
        { titre: 'un établissement déjà posé retiré', motif: 'etablissement_deja_pose', ecrire: modifier('idRespA1', { etablissement_id: null }) },
      ],
      permises: [
        { titre: 'la pose de l\'établissement, de vide à un établissement', ecrire: modifier('idPA', (c) => ({ etablissement_id: c.ids.A1 })) },
        { titre: 'l\'établissement déjà posé réécrit tel quel', ecrire: modifier('idRespA1', (c) => ({ etablissement_id: c.ids.A1 })) },
        { titre: 'la date de création réécrite à l\'identique', ecrire: modifier('idPA', (c) => ({ created_at: c.horloge.instant })) },
      ],
    },
    garde_identifiants_vidage: {
      refusees: [{ titre: 'le vidage de la table', motif: 'vidage', ecrire: (tx) => tx.vider('identifiants') }],
      permises: [{ titre: 'une insertion n\'est pas un vidage', ecrire: nouveau() }],
    },
  },
};
