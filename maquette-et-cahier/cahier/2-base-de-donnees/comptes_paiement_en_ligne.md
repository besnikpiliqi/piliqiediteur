# comptes_paiement_en_ligne

- Niveau : Société et établissement
- Partie : societe/integrations
- Reprend : nouvelle
- Rôle : compte Stripe que la société connecte à PILIQI ; celui de la société, dont se servent ses établissements, ou celui d'un seul établissement quand la ligne en porte un.
- Règles : integrations-et-paiement-en-ligne.md:23,25-29, vitesse-et-tables-de-totaux.md:84,87,88, isolation-et-lectures.md:91, tableau-de-bord.md:58
- Droits : ajouter, modifier (nom_lu, statut, statut_le, statut_avant, confirmer_avant, confirme_le, coupe_le)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| identifiant_stripe | texte(6,255) | non | — | identifiant du compte chez Stripe (`acct_…`), jamais montré dans un établissement ; aucune clé, aucun jeton ni aucun secret ne se garde |
| nom_lu | texte(1,255) | oui | — | nom du titulaire lu chez Stripe à la connexion ; vide quand Stripe n'en donne aucun |
| statut | liste(a_confirmer, a_completer, connecte, a_reconnecter, en_erreur, coupe, debranche, abandonne) | non | a_confirmer | état du compte ; seul « connecte » ouvre un lien ou un passage |
| statut_le | instant | non | — | instant du dernier changement d'état |
| statut_avant | liste(a_completer, connecte, a_reconnecter, en_erreur, coupe, debranche, abandonne) | oui | — | état d'avant une reconnexion qui attend sa confirmation, rendu au compte si elle est abandonnée |
| confirmer_avant | instant | oui | — | fin des trente minutes laissées pour confirmer ; vide hors de l'état « à confirmer » |
| confirme_le | instant | oui | — | dernière confirmation, par le propriétaire, que le compte est celui de la société |
| coupe_le | instant | oui | — | coupure du compte, départ des quinze mois où ses paiements passés se suivent encore |

- Unique : `comptes_paiement_en_ligne_encore_connecte` : (identifiant_stripe) où `statut IN ('a_confirmer', 'a_completer', 'connecte', 'en_erreur', 'coupe')`
- Unique : `comptes_paiement_en_ligne_un_par_societe` : (societe_id) où `etablissement_id IS NULL AND statut NOT IN ('coupe', 'debranche', 'abandonne')`
- Unique : `comptes_paiement_en_ligne_un_par_etablissement` : (societe_id, etablissement_id) où `etablissement_id IS NOT NULL AND statut NOT IN ('coupe', 'debranche', 'abandonne')`
- Unique : `comptes_paiement_en_ligne_meme_compte_meme_ligne` : (societe_id, etablissement_id, identifiant_stripe) nuls égaux
- Contrôle : `comptes_paiement_en_ligne_identifiant` : `identifiant_stripe ~ '^acct_[A-Za-z0-9]+$'`
- Contrôle : `comptes_paiement_en_ligne_attente` : `(statut = 'a_confirmer') = (confirmer_avant IS NOT NULL) AND (statut_avant IS NULL OR statut = 'a_confirmer')` — l'attente a son terme, et l'état d'avant ne se garde que pendant elle
- Contrôle : `comptes_paiement_en_ligne_confirme` : `statut IN ('a_confirmer', 'abandonne') OR confirme_le IS NOT NULL` — aucun compte ne sert sans la confirmation du propriétaire
- Contrôle : `comptes_paiement_en_ligne_coupure` : `(statut <> 'coupe' OR coupe_le IS NOT NULL) AND (coupe_le IS NULL OR statut IN ('coupe', 'debranche') OR coalesce(statut_avant IN ('coupe', 'debranche'), false))` — une reconnexion confirmée efface la date de coupure
- Index : (societe_id) où `statut IN ('a_completer', 'a_reconnecter', 'en_erreur', 'debranche')` — « À faire » du propriétaire et page « Intégrations »
- Index : (confirmer_avant) où `statut = 'a_confirmer'` — tâche qui abandonne une connexion sans confirmation
- Index : (coupe_le) où `statut = 'coupe'` — tâche qui débranche chez Stripe un compte coupé depuis quinze mois
- Figé : toujours : identifiant_stripe — un autre compte fait une ligne nouvelle
