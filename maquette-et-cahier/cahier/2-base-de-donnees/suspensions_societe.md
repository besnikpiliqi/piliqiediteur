# suspensions_societe

- Niveau : Société et établissement
- Partie : editeur/societes
- Reprend : nouvelle
- Rôle : suspension d'une société, pour impayé ou par l'éditeur, ou d'un seul de ses établissements par l'éditeur, avec la mise en demeure qui la précède ; un jour suspendu ne se facture pas.
- Règles : abonnements.md:27, abonnements.md:28, abonnements.md:31, abonnements.md:55, abonnements.md:68, abonnements.md:70, abonnements.md:72, abonnements.md:85, administration-de-l-editeur.md:30, administration-de-l-editeur.md:54-60, abonnements-formules.md:52, societe-et-etablissements.md:18-24, vitesse-et-tables-de-totaux.md:90, conservation-et-effacements.md:48
- Droits : ajouter, modifier (debut_le, levee_le, motif_levee)
- Formulaire : aucune
- Conservation : dix ans après la fin de l'exercice de l'éditeur où elle est levée, même après « Effacer maintenant »

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| motif | liste(impaye, securite, fraude, autorite, demande_representant) | non | — | impayé, ou, par l'éditeur, sécurité, fraude ou usage contraire aux conditions, décision d'une autorité ou de justice, demande du représentant légal ; à l'année, seules la fraude et l'impayé, fautes de la société, ne se remboursent pas |
| facture_editeur_id | → factures_editeur | oui | — | facture de PILIQI restée due, pour un impayé ; sa mise en demeure est dans relances_factures_editeur |
| mise_en_demeure_le | instant | oui | — | mise en demeure de huit jours envoyée par l'éditeur ; vide pour un impayé, et pour une suspension sans préavis |
| debut_le | instant | oui | — | début de la suspension ; vide pendant la mise en demeure |
| levee_le | instant | oui | — | levée, ou fin de la mise en demeure restée sans suite |
| motif_levee | liste(paiement, editeur, resolution, revocation, sans_suite) | oui | — | reste dû des factures échues payé, levée par l'éditeur, contrat résolu, société révoquée, ou mise en demeure close sans suspension |

- Unique : `suspensions_societe_une_pour_impaye` : (societe_id) où `motif = 'impaye' AND levee_le IS NULL`
- Unique : `suspensions_societe_une_par_l_editeur` : (societe_id, etablissement_id) nuls égaux où `motif <> 'impaye' AND levee_le IS NULL`
- Contrôle : `suspensions_societe_impaye` : `(motif = 'impaye') = (facture_editeur_id IS NOT NULL) AND (motif <> 'impaye' OR (etablissement_id IS NULL AND mise_en_demeure_le IS NULL AND debut_le IS NOT NULL))` — un impayé suspend toute la société, pour une facture
- Contrôle : `suspensions_societe_preavis` : `(debut_le IS NOT NULL OR mise_en_demeure_le IS NOT NULL) AND (motif <> 'demande_representant' OR mise_en_demeure_le IS NOT NULL)` — seules la sécurité, une autorité et une fraude en cours se passent de mise en demeure
- Contrôle : `suspensions_societe_levee` : `(levee_le IS NULL) = (motif_levee IS NULL) AND (levee_le IS NULL OR levee_le >= coalesce(debut_le, mise_en_demeure_le)) AND (levee_le IS NULL OR (motif_levee = 'sans_suite') = (debut_le IS NULL)) AND (coalesce(motif_levee, '') <> 'paiement' OR motif = 'impaye') AND (coalesce(motif_levee, '') <> 'editeur' OR motif <> 'impaye')` — l'éditeur lève les siennes, le paiement celle d'un impayé
- Index : (societe_id) où `levee_le IS NULL` — bandeau, page « Abonnement », fiche de l'éditeur et tâche du 1er du mois
- Index : (societe_id, debut_le) — jours suspendus d'une période facturée
- Index : (mise_en_demeure_le) où `debut_le IS NULL AND levee_le IS NULL` — mises en demeure au terme de leurs huit jours, « À traiter » de l'éditeur
- Index : (debut_le) où `motif = 'impaye' AND levee_le IS NULL` — suspensions pour impayé de plus de trois mois, que l'éditeur peut résoudre
- Figé : toujours : motif, facture_editeur_id, mise_en_demeure_le
- Figé : quand `debut_le IS NOT NULL` : debut_le
- Figé : quand `levee_le IS NOT NULL` : toute la ligne — une suspension levée ne reprend pas
- Déclencheur : `suspensions_societe_20_apres_mise_en_demeure` : refuse une suspension par l'éditeur moins de huit jours après sa mise en demeure, et une suspension pour impayé avant le trentième jour de retard ou moins de huit jours après la mise en demeure de sa facture
- Déclencheur : `suspensions_societe_20_levee_au_paiement` : refuse la levée par paiement tant qu'une facture échue de la société garde un reste dû
- Déclencheur : `suspensions_societe_20_etat_de_la_societe` : différé à la fin de la transaction, refuse une société active pendant une suspension de toute la société, et une société restée suspendue sans suspension en cours ; une société résiliée ou révoquée garde son état
- Déclencheur : `suspensions_societe_20_etat_de_l_etablissement` : différé à la fin de la transaction, refuse un établissement dont suspendu_le ne suit pas le début ou la levée de sa suspension, ou dont le statut ne passe pas en même temps de actif à suspendu ou l'inverse ; un établissement fermé reste fermé, seul suspendu_le changeant
