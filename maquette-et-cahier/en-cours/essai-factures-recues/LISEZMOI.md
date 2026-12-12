# Essai cliquable : « Factures d'achat » et son onglet « Reçues »

Décision de l'éditeur du 12/12/2026 : les factures reçues se lisent dans l'onglet « Reçues » de la page « Factures d'achat ».

- Page publiée : https://claude.ai/artifact/DY2oqbK6jzdyrxdBEBxhVM
- `modele.html` : l'écran et son script ; `construire.py` y ajoute les styles et la coque de `images-module-09/N9.4-facture-recue-a-traiter.html`, sans l'entrée « Factures reçues » du menu ; `test.js` joue chaque geste dans Chromium (1 280 px, 390 px, sombre).
- Données fictives. Les remarques des personnes qui essaient s'enregistrent dans la base de la page (collection `remarques`).
- Quatre propositions de Claude, à trancher par l'éditeur : « Importer en charge », pas d'import en charge d'une facture contestée, charge d'une facture refusée jamais validée, « Rattacher à une facture d'achat » pour un transporteur.
