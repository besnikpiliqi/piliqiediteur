# totaux_pieces_jour

- Niveau : Établissement
- Sans uuid
- Partie : etablissement/factures-d-achat
- Reprend : nouvelle
- Rôle : nombre de pièces comptables d'un jour par nature, et de celles sans leur fichier, pour l'indicateur « À vérifier » du comptable ; tenus dans la transaction qui fait la pièce ou joint son fichier, et recomptés chaque nuit.
- Règles : vitesse-et-tables-de-totaux.md:18,19,37,38, comptabilite.md:53, isolation-cabinets.md:23,71
- Droits : ajouter, modifier (nombre, sans_fichier)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour de la pièce |
| nature | liste(vente, paiement, avoir, cloture_caisse, facture_achat, avoir_fournisseur, paiement_rachat) | non | — | facture ou ticket, paiement, avoir, clôture de caisse, facture d'achat, avoir fournisseur, paiement d'un rachat ou règlement d'un déposant |
| nombre | entier(0,2147483647) | non | 0 | pièces |
| sans_fichier | entier(0,2147483647) | non | 0 | dont pièces sans leur fichier : achat ou avoir sans pièce jointe, facture du livre de police sans bon signé, facture du dépôt-vente sans contrat signé |

- Unique : (etablissement_id, jour, nature)
- Contrôle : `totaux_pieces_jour_sans_fichier` : `sans_fichier <= nombre AND (sans_fichier = 0 OR nature IN ('facture_achat', 'avoir_fournisseur'))`
- Figé : toujours : jour, nature — une ligne garde sa clé
