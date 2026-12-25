# qualites_membres_cabinet

- Niveau : Cabinet
- Partie : cabinet/equipe
- Reprend : nouvelle
- Rôle : la qualité professionnelle d'un membre ou du propriétaire du cabinet, déclarée puis vérifiée ; chaque changement est une ligne nouvelle.
- Règles : equipe-du-cabinet.md:18-23,26,27,71, cabinets.md:21,22,30, emails-audit-fichiers.md:120,121, isolation-cabinets.md:51, demandes-repetees.md:25
- Droits : ajouter, modifier (finie_le)
- Formulaire : qualite, numero_ordre, conseil_regional
- Conservation : dix ans avec les documents signés ; la preuve de la vérification, tant que la personne est membre, puis cinq ans après son retrait, son fichier effacé par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| user_id | → users | non | — | membre du cabinet, ou son propriétaire |
| qualite | liste(expert_comptable_inscrit, salarie_autorise, acces_partiel, stagiaire, aucune) | non | — | qualité de la personne ; stagiaire et aucune n'ouvrent aucun droit |
| numero_ordre | texte(1,30) | oui | — | n° d'inscription au tableau de l'Ordre |
| numero_ordre_cle | compacte(numero_ordre) | oui | — | ce numéro, lettres et chiffres seuls |
| conseil_regional | texte(1,100) | oui | — | conseil régional de l'Ordre |
| etat | liste(declaree, verifiee, refusee, retiree) | non | declaree | déclarée par le propriétaire, vérifiée, refusée, ou retirée après une radiation ou une suspension constatée |
| voie | liste(annuaire, editeur_annuaire, editeur_attestation) | oui | — | voie de la décision : accès automatique à l'annuaire de l'Ordre, ou l'éditeur, sur l'annuaire ou sur l'attestation |
| decidee_le | instant | oui | — | vérification, refus ou retrait |
| motif | texte(1,500) | oui | — | raison d'un refus ou d'un retrait |
| preuve_chemin | texte(1,255) | oui | — | clé du fichier : attestation jointe à la déclaration, ou preuve gardée avec la décision |
| preuve_empreinte | texte(64) | oui | — | empreinte SHA-256 de ce fichier |
| declaree_par_id | → users | non | — | propriétaire qui l'a déclarée |
| declaree_par_nom | texte(1,255) | non | — | son nom à cet instant |
| finie_le | instant | oui | — | remplacée par la ligne suivante, ou compte retiré |

- Unique : `qualites_membres_cabinet_une_en_cours` : (societe_id, user_id) où `finie_le IS NULL`
- Unique : `qualites_membres_cabinet_numero_ordre` : (societe_id, numero_ordre_cle) où `finie_le IS NULL AND numero_ordre IS NOT NULL`
- Contrôle : `qualites_membres_cabinet_inscription` : `(numero_ordre IS NULL) = (conseil_regional IS NULL) AND (qualite <> 'expert_comptable_inscrit' OR numero_ordre IS NOT NULL) AND (qualite <> 'aucune' OR numero_ordre IS NULL)` — un expert-comptable inscrit a son numéro et son conseil
- Contrôle : `qualites_membres_cabinet_ce_qui_se_verifie` : `etat = 'declaree' OR qualite IN ('expert_comptable_inscrit', 'salarie_autorise', 'acces_partiel')` — ni stagiaire ni aucune ne se vérifie
- Contrôle : `qualites_membres_cabinet_decision_entiere` : `CASE WHEN etat = 'declaree' THEN num_nonnulls(voie, decidee_le, motif) = 0 ELSE num_nonnulls(voie, decidee_le) = 2 AND (etat = 'verifiee') = (motif IS NULL) END` — une décision a sa voie et sa date, un refus ou un retrait sa raison
- Contrôle : `qualites_membres_cabinet_preuve_entiere` : `(preuve_chemin IS NULL) = (preuve_empreinte IS NULL)` — un fichier a son empreinte
- Index : (societe_id, user_id, created_at DESC, id DESC) — fiche du membre et historique de ses qualités
- Index : (created_at) où `etat = 'declaree' AND finie_le IS NULL AND qualite IN ('expert_comptable_inscrit', 'salarie_autorise', 'acces_partiel')` — file « À traiter » de l'éditeur
- Figé : toujours : user_id, qualite, numero_ordre, conseil_regional, etat, voie, decidee_le, motif, preuve_chemin, preuve_empreinte, declaree_par_id, declaree_par_nom — une qualité enregistrée ne se réécrit pas
- Figé : quand `finie_le IS NOT NULL` : toute la ligne — une qualité finie ne revient pas
- Déclencheur : `qualites_membres_cabinet_20_compte_du_cabinet` : refuse une qualité d'un compte qui n'est ni le propriétaire ni un membre du cabinet, ou qui est retiré
- Déclencheur : `qualites_membres_cabinet_20_etats_dans_l_ordre` : refuse une vérification ou un refus qui ne suit pas la même qualité déclarée, et un retrait qui ne suit pas la même qualité vérifiée
- Déclencheur : `qualites_membres_cabinet_20_decision_hors_du_cabinet` : refuse au rôle de PILIQI d'ajouter une qualité autre que « Déclarée » ; vérification, refus et retrait s'ajoutent par la seule fonction de la base des procédures de l'éditeur, qui sert aussi l'accès automatique à l'annuaire
- Déclencheur : `qualites_membres_cabinet_90_sans_role_de_signataire` : en fin de transaction, refuse qu'un compte sans qualité vérifiée d'expert-comptable inscrit ou de salarié autorisé reste signataire d'un dossier
