# sequences_documents

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : `database/migrations/2026_10_02_100017_create_sequences_documents_table.php`
- Rôle : dernier numéro donné de chaque série de numérotation de l'établissement, année par année, sans trou.
- Règles : documents-de-vente.md:27-37, devis.md:27, catalogue.md:70, achats-et-stock.md:75,104,113, livre-de-police-et-occasion.md:36,87, hebergement-chantiers-location.md:113, caisse-et-clotures.md:65, tables-de-la-base.md:46
- Droits : ajouter, modifier (dernier_numero)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| serie | liste(fac, tk, av, dev, rp, rr, rac, ind, acc, ctr, bc, z, clm, cle, ach, avf, inv, res, cmp, cas, produit, occ) | non | — | série : facture, ticket, avoir, devis, reçus de paiement, de remboursement, d'acompte et d'indemnité, acceptation d'un devis, contrat de location, commande, clôtures du jour, du mois et de l'exercice, facture d'achat, avoir fournisseur, inventaire d'ouverture, document de restitution, fiches de comptage et de casse, référence d'un produit, numéro d'ordre du livre de police |
| annee | petit(2000,2999) | oui | — | année civile de la série au calendrier de l'établissement ; vide pour les références de produits et les numéros d'ordre du livre de police, sans année |
| dernier_numero | entier(0,999999) | non | 0 | dernier numéro donné, verrouillé et avancé dans la transaction qui émet le document |

- Unique : (etablissement_id, serie, annee) nuls égaux
- Contrôle : `sequences_documents_annee_de_la_serie` : `(serie IN ('produit', 'occ')) = (annee IS NULL)` — les références de produits et les numéros d'ordre se suivent d'une année à l'autre
- Figé : toujours : serie, annee — une série ne change ni de nature ni d'année
- Déclencheur : `sequences_documents_20_sans_trou` : refuse une série qui ne naît pas à 0 ou à 1, et tout changement qui n'ajoute pas exactement 1 au dernier numéro
