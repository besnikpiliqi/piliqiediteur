/* Clés des numéros (plan, 1.15) : SIREN et SIRET par la clé de Luhn (un SIRET de La Poste, hors celui de son siège, par
   la somme de ses chiffres),
   IBAN par le modulo 97, numéro de TVA intracommunautaire français tiré du SIREN. Chaque saisie d'un numéro passe par
   ces fonctions, dans les gestes comme dans les générateurs des données fictives. */
const Numeros = (() => {
  'use strict';

  const SIREN_DE_LA_POSTE = '356000000';
  /* Le SIRET du siège de La Poste, qui suit la clé de Luhn comme tout autre SIRET (règle de l'INSEE). */
  const SIRET_DU_SIEGE_DE_LA_POSTE = '35600000000048';

  /** Vrai quand la suite de chiffres passe la clé de Luhn. */
  function luhn(chiffres) {
    let total = 0;
    Array.from(chiffres).reverse().forEach((chiffre, rang) => {
      let valeur = Number(chiffre);
      if (rang % 2 === 1) {
        valeur *= 2;
        if (valeur > 9) {
          valeur -= 9;
        }
      }
      total += valeur;
    });
    return total % 10 === 0;
  }

  function sommeDesChiffres(chiffres) {
    return Array.from(chiffres).reduce((total, chiffre) => total + Number(chiffre), 0);
  }

  /** Un SIREN : 9 chiffres qui passent la clé de Luhn. */
  function sirenValide(siren) {
    return typeof siren === 'string' && /^[0-9]{9}$/u.test(siren) && luhn(siren);
  }

  /**
   * Un SIRET : 14 chiffres qui passent la clé de Luhn ; ceux des établissements de La Poste (SIREN 356000000), hors son
   * siège (35600000000048, qui passe la clé de Luhn), dont la somme des chiffres est un multiple de 5.
   */
  function siretValide(siret) {
    if (typeof siret !== 'string' || !/^[0-9]{14}$/u.test(siret)) {
      return false;
    }
    if (siret.startsWith(SIREN_DE_LA_POSTE) && siret !== SIRET_DU_SIEGE_DE_LA_POSTE) {
      return sommeDesChiffres(siret) % 5 === 0;
    }
    return luhn(siret);
  }

  /** Un IBAN : lettres du pays, clé, puis 11 à 30 caractères ; le reste de sa division par 97, réarrangé, vaut 1. */
  function ibanValide(iban) {
    if (typeof iban !== 'string') {
      return false;
    }
    const compact = iban.replace(/ /gu, '').toUpperCase();
    if (!/^[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}$/u.test(compact)) {
      return false;
    }
    const reordonne = `${compact.slice(4)}${compact.slice(0, 4)}`;
    let reste = 0;
    Array.from(reordonne).forEach((caractere) => {
      const valeur = /[0-9]/u.test(caractere) ? caractere : String(caractere.charCodeAt(0) - 55);
      Array.from(valeur).forEach((chiffre) => {
        reste = (reste * 10 + Number(chiffre)) % 97;
      });
    });
    return reste === 1;
  }

  /** Le numéro de TVA intracommunautaire français d'un SIREN valide : FR, la clé (12 + 3 × (SIREN modulo 97)) modulo 97, le SIREN. */
  function tvaDuSiren(siren) {
    if (!sirenValide(siren)) {
      throw new ErreurTechnique('Numeros.tvaDuSiren : SIREN invalide', { motif: 'siren' });
    }
    const cle = (12 + 3 * (Number(siren) % 97)) % 97;
    return `FR${String(cle).padStart(2, '0')}${siren}`;
  }

  return Object.freeze({ luhn, sirenValide, siretValide, ibanValide, tvaDuSiren });
})();
