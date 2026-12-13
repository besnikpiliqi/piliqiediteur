# Essai cliquable : « Factures d'achat » et son onglet « Reçues »

Décision de l'éditeur du 12/12/2026 : les factures reçues se lisent dans l'onglet « Reçues » de la page « Factures d'achat ».

- Page publiée : https://claude.ai/artifact/DY2oqbK6jzdyrxdBEBxhVM
- L'onglet « Factures d'achat » est l'écran existant 018 de la maquette, repris tel quel (balisage et styles de `app-listes.js`) ; l'essai n'y ajoute que la barre d'onglets, la puce « Facture reçue » et, sur la fiche d'un achat (écran existant `pgAchat`), les frais d'approche. Le volet « Tel qu'il est · ce que je vais faire » du bandeau montre `apercu/img/avant-018-1280.webp` et `apercu/img/avant-018-390.webp`.
- `modele.html` : l'écran et son script ; `construire.py` y ajoute les styles et la coque de `images-module-09/N9.4-facture-recue-a-traiter.html`, sans l'entrée « Factures reçues » du menu ; `test.js` joue chaque geste dans Chromium (1 280 px, 390 px, sombre).
- Données fictives. Les remarques des personnes qui essaient s'enregistrent dans la base de la page (collection `remarques`).
- Six points à trancher ou vérifier : « Importer en charge » (contredit facture-electronique.md, l. 41), pas d’import en charge d’une facture contestée, charge d’une facture refusée jamais validée, « Rattacher à une facture d’achat » pour un transporteur, cadeaux au-delà du seuil dans la charge en cours, motifs permis pour un refus (210) à vérifier dans XP Z12-012.
- N9.3 et N9.4 (images-module-09) montrent encore « Factures reçues » comme page à part : remplacées par la décision du 12/12/2026, à redessiner.
