# abonnements

- Niveau : Société
- Partie : societe/abonnement
- Reprend : nouvelle
- Rôle : abonnement d'une société, de sa validation à sa fin ; une réactivation en ouvre un autre ; celui d'un cabinet n'a ni prix ni moyen de paiement et porte ses factures des commissions.
- Règles : abonnements.md:23, abonnements.md:33, abonnements.md:55, abonnements.md:72, abonnements.md:73, abonnements.md:78, abonnements.md:80, abonnements.md:81, abonnements.md:91, abonnements-formules.md:27, abonnements-formules.md:41, commission-paiement-en-ligne.md:36, vitesse-et-tables-de-totaux.md:90, vitesse-et-tables-de-totaux.md:93, conservation-et-effacements.md:48, demandes-repetees.md:32
- Droits : ajouter, modifier (statut, fin_prevue_au, fin_demandee_le, fin_demandee_par_id, fin_le, autre_plateforme_le, alerte_factures, alerte_factures_du)
- Lecture : hors établissement
- Formulaire : fin_prevue_au
- Conservation : dix ans après la fin de l'exercice de l'éditeur où il prend fin, même après « Effacer maintenant »

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| conditions_version | texte(1,20) | non | — | version des conditions générales acceptées, dont la partie « Abonnement » |
| debut_le | instant | non | — | validation de la société, ou réactivation |
| statut | liste(en_cours, resilie, resolu, revoque, fin_du_service) | non | en_cours | en cours, ou fini : résilié par la société, résolu pour impayé, révoqué avec la société, ou arrêté par l'éditeur sans faute de la société |
| fin_prevue_au | jour | oui | — | dernier jour demandé, par le propriétaire ou par le préavis de l'éditeur ; vidé quand la demande s'annule |
| fin_demandee_le | instant | oui | — | instant de cette demande |
| fin_demandee_par_id | → users | oui | — | propriétaire qui résilie ; vide pour le préavis de l'éditeur |
| fin_le | instant | oui | — | fin de l'abonnement : la fin de son dernier jour dans tous les territoires de ses établissements, la résolution ou la révocation |
| autre_plateforme_le | instant | oui | — | instant où l'annuaire montre une autre plateforme agréée ; la réception des factures, qui continue au plus un an après la fin, s'arrête |
| alerte_factures | liste(quatre_vingts, atteint, depasse) | oui | — | dernier seuil du nombre de factures annoncé : 80 %, nombre atteint, première facture au-delà ; chacun s'annonce une fois par période |
| alerte_factures_du | jour | oui | — | premier jour du mois, ou de l'année payée, où ce seuil a été annoncé |

- Unique : `abonnements_un_en_cours` : (societe_id) où `fin_le IS NULL`
- Contrôle : `abonnements_fin_datee` : `(statut = 'en_cours') = (fin_le IS NULL) AND (fin_le IS NULL OR fin_le >= debut_le)` — un abonnement fini a son instant
- Contrôle : `abonnements_demande_entiere` : `(fin_prevue_au IS NULL) = (fin_demandee_le IS NULL) AND (fin_demandee_par_id IS NULL OR fin_prevue_au IS NOT NULL)` — une fin demandée a son jour et son instant
- Contrôle : `abonnements_fin_de_qui_la_demande` : `(statut <> 'resilie' OR fin_demandee_par_id IS NOT NULL) AND (statut <> 'fin_du_service' OR (fin_prevue_au IS NOT NULL AND fin_demandee_par_id IS NULL))` — la société résilie, l'éditeur donne son préavis
- Contrôle : `abonnements_reception_apres_la_fin` : `autre_plateforme_le IS NULL OR statut IN ('resilie', 'resolu', 'fin_du_service')` — rien ne se reçoit après une révocation
- Contrôle : `abonnements_alerte_de_sa_periode` : `(alerte_factures IS NULL) = (alerte_factures_du IS NULL)` — un seuil annoncé a sa période
- Index : (fin_prevue_au) où `fin_le IS NULL AND fin_prevue_au IS NOT NULL` — tâche qui applique les fins demandées
- Index : (fin_le) où `fin_le IS NOT NULL` — dernière facture d'un abonnement fini le mois écoulé, et tâche de la réception, un an après la fin
- Figé : toujours : conditions_version, debut_le
- Figé : quand `fin_le IS NOT NULL` : statut, fin_prevue_au, fin_demandee_le, fin_demandee_par_id, fin_le — un abonnement fini ne revit jamais
- Figé : quand `autre_plateforme_le IS NOT NULL` : autre_plateforme_le
- Déclencheur : `abonnements_20_societe_validee` : refuse l'abonnement d'une société jamais validée, révoquée ou effacée
- Déclencheur : `abonnements_20_fin_demandee_dans_les_regles` : refuse une résiliation par un autre compte que le propriétaire, un préavis de l'éditeur de moins de six mois, et l'annulation d'une fin dont le jour est passé
