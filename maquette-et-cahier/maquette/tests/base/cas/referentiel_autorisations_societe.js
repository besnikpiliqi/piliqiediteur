/* Cas de la table referentiel_autorisations_societe (regles.test.js). */
'use strict';

const ligne = (surcharges = {}) => ({ cle: 'societe.essais.gerer', libelle: 'Gérer les essais', ...surcharges });

module.exports = {
  table: 'referentiel_autorisations_societe',
  valide: () => ligne(),
  regles: {
    referentiel_autorisations_societe_pkey: {
      refusees: [{ titre: 'une clé déjà au référentiel', ecrire: (tx) => tx.inserer('referentiel_autorisations_societe', ligne({ cle: 'societe.paie' })) }],
      permises: [
        { titre: 'une clé nouvelle', ecrire: (tx) => tx.inserer('referentiel_autorisations_societe', ligne()) },
        { titre: 'une clé de l\'autre référentiel', ecrire: (tx) => tx.inserer('referentiel_autorisations_societe', ligne({ cle: 'client.view' })) },
      ],
    },
  },
};
