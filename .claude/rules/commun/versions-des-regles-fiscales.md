---
paths:
  - "app/**"
  - "bootstrap/**"
  - "config/**"
  - "database/**"
  - "lang/**"
  - "resources/**"
  - "routes/**"
  - "tests/**"
  - "**/*{VersionDesRegles,VersionsDesRegles,Seuil,Taux,Bareme,Veille}*"
  - "**/*{VersionDesRegles,VersionsDesRegles,Seuil,Taux,Bareme,Veille}*/**"
---

# Versions des règles fiscales et seuils datés

Versions datées des règles fiscales, seuils datés et ce qu’une version change.

## Règles

### Développement · Sécurité

- [DEV50] Versions des règles fiscales (décision de Claude) : une version (numéro, date de mise en ligne, date d'effet, textes publiés avec leur date au Journal officiel, résumé) réunit des changements datés (taux, taux de la TGCA, seuils, motifs, mentions), chacun avec sa date de début, son ancienne et sa nouvelle valeur et son article ; elle entre dans PILIQI à la publication du texte, après validation par l'éditeur, et chaque changement s'applique de lui-même à sa date.
  - [DEV51] Une valeur se lit au jour de l'opération, dans la liste telle qu'elle est connue à l'émission ; une version programmée se montre « À venir » et s'annule ou se remplace avant sa date ; en vigueur, elle ne change que par une nouvelle version.
  - [DEV52] Une version entre par une livraison du code : ses lignes, gardées dans le dépôt avec leurs textes, s'écrivent par une migration (avant la mise en production, celle de création de sa table), avec ses tests, relue et passée par la CI, puis validée par l'éditeur avant sa mise en ligne, `validee_par_editeur_le` en gardant la date ; aucun écran ne saisit une version (décision de Claude, option recommandée).
  - [DEV53] Trente jours avant sa date d'effet, ou dès sa mise en ligne si elle est plus proche, un changement qui touche la société (territoire d'un de ses établissements, régime, motifs) fait une entrée « Pour information » de l'« À faire » de l'espace de la société, pour le propriétaire et qui modifie les réglages fiscaux, chacun ne lisant que les territoires des établissements de sa portée : « Le 01/01/2028, les règles fiscales 2028.1 changent le taux de … Voir ce qui change. » (décision de Claude, option recommandée).
  - [DEV54] Un changement qui rétroagit ne recalcule rien : les documents émis avant sa mise en ligne gardent l'ancienne valeur, et ceux émis entre sa date d'effet et sa mise en ligne qui portent la valeur changée se listent dans l'« À faire » de l'espace de chaque société concernée, pour vérification, jusqu'à « C'est vérifié » (voir « TVA exigible et régimes »).
- [DEV55] Seuils datés (décision de Claude) : les seuils et montants fixés par les textes (plafonds de la franchise, plafonds du régime micro, seuils du rythme de la CA3, cadeaux dont la TVA se déduit, regroupement du livre des recettes, ventes à distance dans l'Union, seuils agricoles, état trimestriel de la TGCA) sont dans une liste datée, comme les taux, chacun avec son texte, jamais écrits dans le code ; un seuil annuel se lit pour l'année qu'il juge, et une version qui le change ajoute une ligne datée (régime micro : décision de Claude, option recommandée).
