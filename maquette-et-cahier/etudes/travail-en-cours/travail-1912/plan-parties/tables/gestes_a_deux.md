### gestes_a_deux

- Niveau : Éditeur
- Partie : editeur/a-traiter
- Reprend : nouvelle
- Rôle : un geste grave qu'un opérateur prépare et qu'un autre approuve ou refuse dans les 24 heures ; la tâche qui le fait échoir, sans opérateur, passe par sa fonction de la base.
- Règles : ADM26,30-35,38,63,65,72,99, TAB31,94,173, VIT96, CSE51
- Droits : ajouter, modifier (statut, decide_par_id, fini_le, motif_refus)
- Formulaire : justification, motif_refus
- Conservation : dix ans après sa fin, puis vidé par la fonction des effacements avec la ligne du journal de l'éditeur qui l'inscrit, l'action, les opérateurs et les dates restant

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| action | liste(revocation_societe, correction_siren, liberation_siret, annulation_cession, retrait_ticket_z, changement_fin_exercice, correction_territoire, cloture_inscription, refus_inscription, mise_en_demeure, suspension, levee_suspension, decision_recuperation, ouverture, avoir_piliqi, resolution_impaye, remboursement_credit, forfait_propre, adresses_ip, invitation_operateur, role_operateur, desactivation_operateur, cloture_violation) | non | — | geste demandé, de la liste des gestes à deux personnes |
| societe_id | → societes | oui | — | société visée ; vide pour un geste sur l'espace de l'éditeur |
| etablissement_id | → etablissements | oui | — | établissement visé, de cette société |
| contenu | json | oui | — | ce que l'opérateur a saisi ; références json : compte → users, operateur → operateurs_editeur, recuperation → recuperations_propriete, facture → factures_editeur, cloture → clotures_caisse, violation → violations_editeur, adresse → adresses_ip_editeur, chacune par son uuid ; pour les adresses IP, chaque adresse à ajouter avec son libellé, et chaque adresse à retirer |
| apercu | json | oui | — | ce que l'écran a montré : avant, après, et ce que verra la société |
| justification | texte(20,2000) | oui | — | justification de l'opérateur qui prépare, jamais envoyée à la société |
| piece_nom | texte(1,255) | oui | — | nom du fichier de la pièce |
| piece_chemin | texte(1,255) | oui | — | clé tirée au hasard de la pièce chiffrée dans le stockage |
| piece_empreinte | texte(64,64) | oui | — | empreinte SHA-256 du fichier reçu |
| prepare_par_id | → operateurs_editeur | non | — | opérateur qui prépare |
| statut | liste(prepare, fait, refuse, echoue, retire, echu) | non | prepare | préparé ; approuvé et fait ; refusé par le second opérateur ; approuvé mais refusé par un contrôle refait ; retiré par qui l'a préparé ; échu après 24 heures |
| decide_par_id | → operateurs_editeur | oui | — | autre opérateur, qui approuve ou refuse depuis sa propre session |
| fini_le | instant | oui | — | instant de la décision, du retrait ou de l'échéance |
| motif_refus | texte(1,500) | oui | — | motif du second opérateur, ou contrôle qui refuse |
| videe_le | instant | oui | — | instant où la fonction des effacements a vidé le geste |

- Contrôle : `gestes_a_deux_deux_personnes` : `decide_par_id IS NULL OR decide_par_id <> prepare_par_id` — jamais la même personne
- Contrôle : `gestes_a_deux_fin_de_son_statut` : `(statut = 'prepare') = (fini_le IS NULL) AND (statut IN ('fait', 'refuse', 'echoue')) = (decide_par_id IS NOT NULL)` — une décision a son opérateur et son instant
- Contrôle : `gestes_a_deux_vingt_quatre_heures` : `fini_le IS NULL OR CASE WHEN statut = 'echu' THEN fini_le >= created_at + interval '24 hours' ELSE fini_le <= created_at + interval '24 hours' END` — rien ne se décide après 24 heures
- Contrôle : `gestes_a_deux_refus_motive` : `videe_le IS NOT NULL OR (statut IN ('refuse', 'echoue')) = (motif_refus IS NOT NULL)` — un refus a son motif
- Contrôle : `gestes_a_deux_societe_de_son_action` : `(societe_id IS NULL) = (action IN ('adresses_ip', 'invitation_operateur', 'role_operateur', 'desactivation_operateur', 'cloture_violation')) AND (etablissement_id IS NULL OR societe_id IS NOT NULL) AND (action <> 'annulation_cession' OR etablissement_id IS NOT NULL)` — un geste sur une société la nomme, l'annulation d'une cession nomme aussi l'établissement
- Contrôle : `gestes_a_deux_piece_entiere` : `num_nonnulls(piece_nom, piece_chemin, piece_empreinte) IN (0, 3)`
- Contrôle : `gestes_a_deux_entier_ou_vide` : `(videe_le IS NULL AND num_nonnulls(contenu, apercu, justification) = 3 AND justification ~ '\S') OR (videe_le IS NOT NULL AND fini_le IS NOT NULL AND num_nonnulls(contenu, apercu, justification, piece_nom, motif_refus) = 0)`
- Contrôle : `gestes_a_deux_json_objets` : `(contenu IS NULL OR jsonb_typeof(contenu) = 'object') AND (apercu IS NULL OR jsonb_typeof(apercu) = 'object')` — des clés et des valeurs
- Index : (created_at, id) où `statut = 'prepare'` — « À traiter », gestes à approuver, leur compteur, et tâche qui les fait échoir
- Index : (societe_id, created_at DESC, id DESC) où `societe_id IS NOT NULL` — procédures de la fiche d'une société
- Index : (fini_le) où `fini_le IS NOT NULL AND videe_le IS NULL` — fonction des effacements, dix ans après la fin
- Figé : toujours : action, societe_id, etablissement_id, contenu, apercu, justification, piece_nom, piece_chemin, piece_empreinte, prepare_par_id — ce qui est approuvé est ce qui a été préparé
- Figé : quand `statut <> 'prepare'` : toute la ligne — une fin est définitive
- Déclencheur : `gestes_a_deux_20_operateurs_permis` : refuse une préparation et une décision au nom d'un autre opérateur que celui de la session, ou d'un opérateur qui n'est pas actif, une préparation par un compte limité à l'approbation, et un retrait par un autre que celui qui a préparé
