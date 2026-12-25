# moyens_paiement_abonnement

- Niveau : Société
- Partie : societe/abonnement
- Reprend : nouvelle
- Rôle : mandat de prélèvement ou carte que le propriétaire enregistre sur la page du prestataire pour payer les factures de PILIQI ; ni IBAN ni numéro de carte ne se garde.
- Règles : abonnements.md:36, abonnements.md:55, abonnements.md:58, abonnements.md:59, abonnements.md:63, abonnements.md:64, abonnements.md:93, abonnements-formules.md:27, tables-de-la-base.md:226, vitesse-et-tables-de-totaux.md:92, tableau-de-bord.md:59, demandes-repetees.md:32, conservation-et-effacements.md:48
- Droits : ajouter, modifier (nature, reference_prestataire, rum, quatre_derniers, expiration_mois, statut, statut_le, retire_par_id)
- Lecture : hors établissement
- Formulaire : aucune
- Conservation : dix ans après la fin de l'exercice de l'éditeur où il cesse de servir, même après « Effacer maintenant »

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(mandat_sepa, carte) | oui | — | mandat de prélèvement SEPA ou carte ; vide tant que la société n'a pas fini sur la page du prestataire |
| reference_prestataire | texte(1,255) | oui | — | référence du moyen chez le prestataire, reçue par sa notification signée |
| rum | texte(1,35) | oui | — | référence unique du mandat |
| quatre_derniers | texte(4,4) | oui | — | quatre derniers caractères de l'IBAN ou de la carte, seule partie montrée |
| expiration_mois | jour | oui | — | premier jour du mois d'expiration d'une carte |
| statut | liste(en_attente, actif, expire, refuse, revoque, caduc, retire) | non | en_attente | état ; seul un moyen actif paie ; actif dans une société qui n'a pas encore pris son SIREN, il dit un premier paiement en cours, et refusé, que ce paiement a échoué |
| statut_le | instant | non | — | instant du dernier changement d'état |
| ajoute_par_id | → users | non | — | propriétaire qui l'ajoute |
| retire_par_id | → users | oui | — | propriétaire qui le retire ou le remplace |

- Unique : (societe_id, reference_prestataire)
- Unique : `moyens_paiement_abonnement_un_actif` : (societe_id) où `statut = 'actif'`
- Contrôle : `moyens_paiement_abonnement_references` : `statut IN ('en_attente', 'refuse') OR (num_nonnulls(nature, reference_prestataire, quatre_derniers) = 3 AND (nature = 'mandat_sepa') = (rum IS NOT NULL) AND (nature = 'carte') = (expiration_mois IS NOT NULL))` — un moyen enregistré a toutes ses références
- Contrôle : `moyens_paiement_abonnement_quatre_derniers_forme` : `quatre_derniers IS NULL OR quatre_derniers ~ '^[0-9A-Z]{4}$'`
- Contrôle : `moyens_paiement_abonnement_expiration_forme` : `expiration_mois IS NULL OR extract(day FROM expiration_mois) = 1` — un mois se garde par son premier jour
- Contrôle : `moyens_paiement_abonnement_retrait` : `(statut = 'retire') = (retire_par_id IS NOT NULL)` — un retrait a son auteur
- Index : (uuid) — moyen que nomme une notification du prestataire, lu par sa fonction avant tout contexte
- Index : (expiration_mois) où `statut = 'actif' AND expiration_mois IS NOT NULL` — tâche qui annonce une carte qui expire et passe une carte expirée
- Figé : toujours : ajoute_par_id
- Figé : quand `reference_prestataire IS NOT NULL` : nature, reference_prestataire, rum — un autre mandat ou une autre carte est une autre ligne
- Figé : quand `statut IN ('expire', 'refuse', 'revoque', 'caduc', 'retire')` : toute la ligne — un moyen fini ne ressert jamais
- Déclencheur : `moyens_paiement_abonnement_20_par_le_proprietaire` : refuse un ajout ou un retrait par un autre compte que le propriétaire
- Déclencheur : `moyens_paiement_abonnement_20_jamais_un_cabinet` : refuse tout moyen de paiement à une société de type cabinet
