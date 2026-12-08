/* Cas de la table referentiel_autorisations_etablissement (regles.test.js). */
'use strict';

const ligne = (surcharges = {}) => ({ cle: 'essai.voir', libelle: 'Voir les essais', famille: 'commune', ...surcharges });
const nouveau = (surcharges = {}) => (tx) => tx.inserer('referentiel_autorisations_etablissement', ligne(surcharges));

module.exports = {
  table: 'referentiel_autorisations_etablissement',
  valide: () => ligne(),
  regles: {
    referentiel_autorisations_etablissement_pkey: {
      refusees: [{ titre: 'une clé déjà au référentiel', ecrire: nouveau({ cle: 'client.view' }) }],
      permises: [
        { titre: 'une clé nouvelle', ecrire: nouveau() },
        { titre: 'une clé qui ne diffère que par la casse', ecrire: nouveau({ cle: 'Client.view' }) },
      ],
    },
    referentiel_autorisations_etablissement_famille_connue: {
      refusees: [
        { titre: 'une famille inconnue', ecrire: nouveau({ famille: 'autre' }) },
        { titre: 'une famille en majuscules', ecrire: nouveau({ famille: 'Articles' }) },
        { titre: 'une famille vide', ecrire: nouveau({ famille: '' }) },
      ],
      permises: [
        { titre: 'la famille articles', ecrire: nouveau({ famille: 'articles' }) },
        { titre: 'la famille commune', ecrire: nouveau({ famille: 'commune' }) },
      ],
    },
  },
};
