### paniers_caisse

- Niveau : Établissement
- Partie : etablissement/caisse
- Reprend : `database/migrations/2026_10_14_100003_create_paniers_caisse_table.php`
- Rôle : panier en cours d'un vendeur, ou panier et table mis en attente, qui ne réserve aucun stock et ne fige aucun prix.
- Règles : CAC27, CAC31-34, DRE14-16, TAB60, CAT83, HCL31,45
- Droits : ajouter, modifier, supprimer
- Formulaire : client_id, nom, couverts, remise_fidelite, lignes
- Conservation : supprimé à l'encaissement, à l'abandon ou à la clôture du jour

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| vendeur_id | → users | non | — | vendeur dont c'est le panier, ou qui l'a mis en attente |
| client_id | → clients | oui | — | client choisi ; vide : le client comptoir |
| jeton | uuid | non | — | jeton unique que porte l'encaissement de ce panier |
| nom | texte(1,60) | oui | — | nom libre d'un panier en attente, ou numéro d'une table ; vide : panier en cours du vendeur |
| couverts | petit(1,500) | oui | — | nombre de couverts d'une table |
| remise_fidelite | booléen | non | false | remise de fidélité appliquée au panier ; son montant se calcule à l'encaissement |
| mis_en_attente_le | instant | oui | — | instant de la mise en attente |
| lignes | json | non | — | lignes saisies : uuid de chaque fiche, quantité, mode, remise, prix que le vendeur a saisi à la main et choix « TVA sur le prix total » d'un article d'occasion, et pour un séjour vendu à la caisse son hébergement, son arrivée, ses nuits et leur prix, ses personnes, ses exonérations et sa plateforme ; le prix d'une fiche que personne n'a changé se relit sur elle |

- Unique : `paniers_caisse_un_en_cours_par_vendeur` : (etablissement_id, vendeur_id) où `mis_en_attente_le IS NULL`
- Unique : (etablissement_id, jeton)
- Contrôle : `paniers_caisse_attente_nommee` : `(nom IS NULL) = (mis_en_attente_le IS NULL) AND (nom IS NULL OR nom ~ '\S')` — un panier en attente a un nom
- Contrôle : `paniers_caisse_lignes_liste` : `jsonb_typeof(lignes) = 'array'` — une liste de lignes
- Index : (etablissement_id, mis_en_attente_le, id) où `mis_en_attente_le IS NOT NULL` — paniers en attente et tables ouvertes, et leur abandon à la clôture du jour
