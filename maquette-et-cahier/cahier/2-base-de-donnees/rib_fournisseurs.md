# rib_fournisseurs

- Niveau : Société
- Partie : societe/fournisseurs
- Reprend : nouvelle
- Rôle : comptes bancaires d'un fournisseur, celui en cours, celui à confirmer et ceux remplacés ou refusés, lus et écrits dans le seul espace de la société.
- Règles : catalogue.md:102-105, developpement.md:45, conservation-et-effacements.md:40, tableau-de-bord.md:44, vitesse-et-tables-de-totaux.md:63,65,66, demandes-repetees.md:29
- Lecture : hors établissement
- Droits : ajouter, modifier (statut, decide_par_id, decide_le, motif_refus, fin_le)
- Formulaire : titulaire, bic, motif_refus
- Conservation : jamais supprimé ; l'IBAN chiffré s'efface dix ans après le remplacement ou le refus

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| fournisseur_id | → fournisseurs | non | — | fiche du fournisseur |
| titulaire | texte(1,150) | non | — | titulaire écrit tel que sur le RIB |
| iban_chiffre | texte(1,1000) | oui | — | IBAN chiffré par la clé de l'application ; vide une fois effacé |
| iban_fin | texte(4) | non | — | quatre derniers caractères de l'IBAN |
| iban_empreinte | texte(64) | non | — | empreinte de l'IBAN par une clé propre à la société, qui sert seule à le comparer |
| bic | texte(8,11) | oui | — | BIC |
| statut | liste(a_confirmer, en_cours, remplace, refuse) | non | — | état du compte |
| piece_jointe_id | → pieces_jointes_fournisseurs | oui | — | RIB reçu, document de la même fiche |
| enregistre_par_id | → users | non | — | propriétaire ou administrateur qui a saisi le compte, après l'appel au fournisseur |
| decide_par_id | → users | oui | — | propriétaire qui a confirmé ou refusé le compte |
| decide_le | instant | oui | — | instant de cette confirmation ou de ce refus ; celui de la saisie quand le propriétaire l'a faite |
| motif_refus | texte(1,500) | oui | — | motif du refus |
| fin_le | instant | oui | — | instant du remplacement ou du refus |

- Clé : (societe_id, fournisseur_id, piece_jointe_id) → pieces_jointes_fournisseurs (societe_id, fournisseur_id, id)
- Unique : `rib_fournisseurs_un_en_cours` : (societe_id, fournisseur_id) où `statut = 'en_cours'`
- Unique : `rib_fournisseurs_un_a_confirmer` : (societe_id, fournisseur_id) où `statut = 'a_confirmer'`
- Contrôle : `rib_fournisseurs_titulaire_ecrit` : `titulaire ~ '\S'`
- Contrôle : `rib_fournisseurs_iban_forme` : `iban_fin ~ '^[0-9A-Z]{4}$' AND iban_empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `rib_fournisseurs_bic_forme` : `bic IS NULL OR bic ~ '^[A-Z0-9]{4}[A-Z]{2}[A-Z0-9]{2}([A-Z0-9]{3})?$'`
- Contrôle : `rib_fournisseurs_decision_signee` : `num_nonnulls(decide_par_id, decide_le) = CASE WHEN statut = 'a_confirmer' THEN 0 ELSE 2 END`
- Contrôle : `rib_fournisseurs_refus_motive` : `(statut = 'refuse') = (motif_refus IS NOT NULL) AND (motif_refus IS NULL OR motif_refus ~ '\S')`
- Contrôle : `rib_fournisseurs_fin_datee` : `(statut IN ('remplace', 'refuse')) = (fin_le IS NOT NULL)`
- Contrôle : `rib_fournisseurs_iban_garde` : `iban_chiffre IS NOT NULL OR fin_le IS NOT NULL` — un compte en cours ou à confirmer garde son IBAN
- Index : (societe_id, created_at, id) où `statut = 'a_confirmer'` — carte « Comptes bancaires à vérifier », groupe « À confirmer »
- Index : (societe_id, fournisseur_id, id DESC) — historique des comptes de la fiche
- Index : (societe_id, iban_empreinte) — IBAN déjà celui d'un autre fournisseur, « Comparer un IBAN », compte d'une facture reçue
- Index : (societe_id, fin_le) où `iban_chiffre IS NOT NULL AND fin_le IS NOT NULL` — tâche de nuit, IBAN à effacer après dix ans
- Figé : toujours : fournisseur_id, titulaire, iban_chiffre, iban_fin, iban_empreinte, bic, piece_jointe_id, enregistre_par_id — un autre compte est une autre ligne
- Figé : quand `statut IN ('remplace', 'refuse')` : toute la ligne — un compte remplacé ou refusé ne revient pas
- Déclencheur : `rib_fournisseurs_20_decide_par_le_proprietaire` : refuse une ligne née « en cours », confirmée ou refusée par un autre compte que le propriétaire, et une saisie par un compte qui n'est ni le propriétaire ni un administrateur
- Déclencheur : `rib_fournisseurs_20_etats_suivis` : refuse tout passage autre que d'« À confirmer » à « en cours » ou « refusé », et d'« en cours » à « remplacé » dans la transaction où un autre compte de la même fiche passe en cours
- Déclencheur : `rib_fournisseurs_20_espace_de_la_societe` : refuse une écriture dans le contexte d'un établissement
