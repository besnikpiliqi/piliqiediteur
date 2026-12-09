/* La recherche sans casse ni accents de la maquette (plan, 1.2) : l'unique pliage de toutes ses recherches, qui
   reproduit exactement la fonction SQL `sans_casse_ni_accents` de PILIQI (cahier/2-base-de-donnees/
   0-reglages-et-fonctions-de-la-base.md), pour que la maquette trouve ce que PILIQI trouve : « creme » trouve « Crème »,
   « ECRAN » trouve « écran », « oeuf » trouve « Œuf », « l'ile » trouve « L’Île ».

   Les quatre étapes, dans l'ordre de la fonction SQL :
   1. la décomposition canonique (NFD) ;
   2. le retrait des diacritiques combinants des blocs U+0300–U+036F, U+1AB0–U+1AFF, U+1DC0–U+1DFF, U+20D0–U+20FF et
      U+FE20–U+FE2F ;
   3. les minuscules ;
   4. le remplacement des lettres que la décomposition ne sépare d'aucun accent et des apostrophes typographiques :
      æ → ae, œ → oe, ß → ss, ø → o, đ → d, ð → d, ħ → h, ı → i, ł → l, ŀ → l, ŧ → t, þ → th, ’ → ', ‘ → ', ʼ → '.

   Ce fichier n'utilise ni le DOM ni window : il se charge aussi dans Node (tests). */
const Recherche = (() => {
  'use strict';

  const DIACRITIQUES = /[̀-ͯ᪰-᫿᷀-᷿⃐-⃿︠-︯]/gu;
  const REMPLACEMENTS = Object.freeze({
    'æ': 'ae', 'œ': 'oe', 'ß': 'ss', 'ø': 'o', 'đ': 'd', 'ð': 'd', 'ħ': 'h', 'ı': 'i', 'ł': 'l', 'ŀ': 'l', 'ŧ': 't', 'þ': 'th',
    '’': '\'', '‘': '\'', 'ʼ': '\'',
  });
  const LETTRES_A_REMPLACER = /[æœßøđðħıłŀŧþ’‘ʼ]/gu;

  /** Le texte plié : sans casse, sans accents, comme sans_casse_ni_accents(texte). Une valeur absente donne le texte vide. */
  function sansCasseNiAccents(texte) {
    if (texte === null || texte === undefined) {
      return '';
    }
    return String(texte).normalize('NFD').replace(DIACRITIQUES, '').toLowerCase().replace(LETTRES_A_REMPLACER, (lettre) => REMPLACEMENTS[lettre]);
  }

  return Object.freeze({ sansCasseNiAccents });
})();
