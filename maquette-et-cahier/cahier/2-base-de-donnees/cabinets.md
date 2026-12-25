# cabinets

- Niveau : Cabinet
- Partie : cabinet/verification
- Reprend : `database/migrations/2026_10_02_100021_create_cabinets_table.php`
- Rôle : ce qu'une société de type cabinet a de plus qu'une autre : sa vérification à l'Ordre et son responsable du dispositif anti-blanchiment ; la ligne naît avec la société, par la fonction de la base qui la crée.
- Règles : cabinets.md:20-23,30,31,33,34, equipe-du-cabinet.md:24, isolation-cabinets.md:46,47,51,81, cabinets-suite.md:47,48,50, emails-audit-fichiers.md:120, production-comptable-du-cabinet.md:29, comptes-et-equipe.md:96, tables-de-la-base.md:39, demandes-repetees.md:25
- Droits : modifier (responsable_dispositif_id, activite_controlee_le, ordre_etat, ordre_numero, ordre_conseil_regional, ordre_declare_le, ordre_preuve_chemin, ordre_preuve_empreinte, ordre_voie, ordre_decide_le, ordre_reverifie_le, ordre_motif)
- Formulaire : ordre_numero, ordre_conseil_regional
- Conservation : jamais supprimé ; la preuve de la vérification, toute la relation puis cinq ans après sa fin, son fichier effacé par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| responsable_dispositif_id | → users | oui | — | responsable du dispositif anti-blanchiment, membre du cabinet ; vide : le propriétaire |
| activite_controlee_le | instant | oui | — | code d'activité 69.20Y ou 69.20Z contrôlé ; vidé par une correction du SIREN |
| ordre_etat | liste(a_declarer, declaree, verifiee, refusee, radiee) | non | a_declarer | inscription du cabinet au tableau de l'Ordre |
| ordre_numero | texte(1,30) | oui | — | n° d'inscription déclaré par le propriétaire |
| ordre_conseil_regional | texte(1,100) | oui | — | conseil régional déclaré |
| ordre_declare_le | instant | oui | — | déclaration du propriétaire |
| ordre_preuve_chemin | texte(1,255) | oui | — | clé du fichier : attestation jointe par le propriétaire, ou preuve gardée avec la décision |
| ordre_preuve_empreinte | texte(64) | oui | — | empreinte SHA-256 de ce fichier |
| ordre_voie | liste(annuaire, editeur_annuaire, editeur_attestation) | oui | — | voie de la décision : accès automatique à l'annuaire de l'Ordre, ou l'éditeur, sur l'annuaire ou sur l'attestation |
| ordre_decide_le | instant | oui | — | vérification, refus ou radiation constatée |
| ordre_reverifie_le | instant | oui | — | dernière revérification de l'année, « Revérifiée le … » |
| ordre_a_reverifier_le | jour | oui | — | date de la prochaine revérification annuelle |
| ordre_motif | texte(1,500) | oui | — | raison d'un refus ou d'une radiation, montrée au propriétaire du cabinet |

- Unique : (societe_id)
- Contrôle : `cabinets_inscription_declaree` : `(ordre_etat = 'a_declarer') = (num_nonnulls(ordre_numero, ordre_conseil_regional, ordre_declare_le) = 0) AND num_nonnulls(ordre_numero, ordre_conseil_regional, ordre_declare_le) IN (0, 3)` — une déclaration a son numéro, son conseil et sa date
- Contrôle : `cabinets_decision_entiere` : `CASE WHEN ordre_etat IN ('a_declarer', 'declaree') THEN num_nonnulls(ordre_voie, ordre_decide_le, ordre_motif, ordre_reverifie_le, ordre_a_reverifier_le) = 0 ELSE num_nonnulls(ordre_voie, ordre_decide_le) = 2 AND (ordre_etat = 'verifiee') = (ordre_motif IS NULL) AND (ordre_etat = 'verifiee') = (ordre_a_reverifier_le IS NOT NULL) END` — une décision a sa voie et sa date, un refus ou une radiation sa raison
- Contrôle : `cabinets_preuve_entiere` : `(ordre_preuve_chemin IS NULL) = (ordre_preuve_empreinte IS NULL)` — un fichier a son empreinte
- Index : (ordre_declare_le) où `ordre_etat = 'declaree'` — file « À traiter » de l'éditeur, inscriptions à vérifier
- Index : (ordre_a_reverifier_le) où `ordre_etat = 'verifiee'` — file de l'éditeur, revérification de chaque année, et recherche des cabinets vérifiés
- Déclencheur : `cabinets_20_etats_dans_l_ordre` : refuse une décision qui ne suit pas une déclaration, et une radiation qui ne suit pas une vérification
- Déclencheur : `cabinets_20_decision_hors_du_cabinet` : refuse au rôle de PILIQI de changer l'état autrement que vers « Déclarée », jamais depuis « Vérifiée », et d'écrire une voie, une date ou une raison de décision, qu'une nouvelle déclaration vide seulement ; vérification, refus, radiation, revérification et retour à « À déclarer » s'écrivent par la seule fonction de la base des procédures de l'éditeur, qui sert aussi l'accès automatique à l'annuaire
- Déclencheur : `cabinets_20_responsable_du_dispositif` : refuse un responsable du dispositif qui n'est pas un compte actif du cabinet
- Déclencheur : `cabinets_90_sans_lien_apres_la_radiation` : en fin de transaction, refuse un cabinet radié qui garde un lien actif
