# comptes_paiement_impots

- Niveau : Société
- Partie : societe/tva
- Reprend : nouvelle
- Rôle : les comptes bancaires de la société que la DGFiP prélève pour la TVA d'une déclaration télétransmise, trois au plus en service ; un changement crée un autre compte et retire l'ancien.
- Règles : declaration-de-tva.md:46-49, isolation-cabinets.md:59,75, isolation-espace-de-la-societe.md:52, comptes-et-equipe.md:98, developpement.md:45, demandes-repetees.md:26, tables-de-la-base.md:89
- Lecture : hors établissement
- Droits : ajouter, modifier (retire_le, retire_par_id)
- Formulaire : titulaire, bic
- Conservation : dix ans, sans effacement ; un compte retiré reste

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| rang | petit(1,3) | non | — | place du compte parmi les trois en service, reprise par celui qui le remplace |
| titulaire | texte(1,150) | non | — | titulaire du compte |
| iban_chiffre | texte(1,1000) | non | — | IBAN chiffré par la clé de l'application, lu en entier par la seule tâche du partenaire EDI |
| iban_fin | texte(4,4) | non | — | quatre derniers caractères de l'IBAN, seuls montrés |
| iban_empreinte | texte(64,64) | non | — | empreinte de l'IBAN par une clé propre à la société, qui sert seule à le comparer |
| bic | texte(8,11) | non | — | BIC |
| enregistre_par_id | → users | non | — | propriétaire qui l'a enregistré |
| retire_le | instant | oui | — | retrait ou remplacement ; vide : le compte est en service |
| retire_par_id | → users | oui | — | propriétaire qui l'a retiré ou remplacé |

- Unique : `comptes_paiement_impots_trois_en_service` : (societe_id, rang) où `retire_le IS NULL`
- Unique : `comptes_paiement_impots_un_iban_en_service` : (societe_id, iban_empreinte) où `retire_le IS NULL`
- Contrôle : `comptes_paiement_impots_titulaire_ecrit` : `titulaire ~ '\S'`
- Contrôle : `comptes_paiement_impots_iban_forme` : `iban_fin ~ '^[0-9A-Z]{4}$' AND iban_empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `comptes_paiement_impots_bic_forme` : `bic ~ '^[A-Z0-9]{4}[A-Z]{2}[A-Z0-9]{2}([A-Z0-9]{3})?$'`
- Contrôle : `comptes_paiement_impots_retrait_entier` : `(retire_le IS NULL) = (retire_par_id IS NULL)` — un retrait a son auteur
- Figé : toujours : rang, titulaire, iban_chiffre, iban_fin, iban_empreinte, bic, enregistre_par_id — un autre compte est une autre ligne
- Figé : quand `retire_le IS NOT NULL` : toute la ligne — un compte retiré ne revient pas en service
- Déclencheur : `comptes_paiement_impots_20_par_le_proprietaire` : refuse un ajout ou un retrait par un autre compte que le propriétaire actif de la société, et une ligne née retirée
