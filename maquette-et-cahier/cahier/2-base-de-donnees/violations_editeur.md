# violations_editeur

- Niveau : Éditeur
- Partie : editeur/violations-et-demandes
- Reprend : nouvelle
- Rôle : une violation de données au registre de l'éditeur ; chaque société touchée a sa ligne de `violations_signalees`, avec l'avis qu'elle a reçu et sa date, seule lue par elle.
- Règles : administration-de-l-editeur.md:65,73,92,98, developpement.md:56, donnees-personnelles.md:41,42,62, tables-de-la-base.md:31
- Droits : ajouter, modifier (faits, donnees_touchees, personnes_touchees, consequences, mesures, donnees_de_l_editeur, donnees_des_societes, cnil_avisee_le, personnes_avisees_le, motif_retard, close_le)
- Formulaire : faits, donnees_touchees, personnes_touchees, consequences, mesures, connue_le, donnees_de_l_editeur, donnees_des_societes, cnil_avisee_le, personnes_avisees_le, motif_retard
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| reference | texte(1,20) | non | — | référence au registre (« V-2027-002 »), jamais montrée à une société |
| connue_le | instant | non | — | instant où l'éditeur l'a connue, d'où courent les 24 et les 72 heures |
| faits | texte(1,5000) | non | — | nature de la violation |
| donnees_touchees | texte(1,2000) | oui | — | catégories et nombre approximatif d'enregistrements ; vide tant qu'ils ne sont pas connus, comme les trois suivantes |
| personnes_touchees | texte(1,2000) | oui | — | catégories et nombre approximatif de personnes |
| consequences | texte(1,2000) | oui | — | conséquences probables |
| mesures | texte(1,5000) | oui | — | mesures prises ou proposées |
| donnees_de_l_editeur | booléen | non | — | elle touche des données dont l'éditeur est responsable : avis à la CNIL dans les 72 heures |
| donnees_des_societes | booléen | non | — | elle touche des données traitées pour des sociétés : avis à chacune dans les 24 heures |
| cnil_avisee_le | instant | oui | — | avis à la CNIL |
| personnes_avisees_le | instant | oui | — | avis aux personnes, en cas de risque élevé |
| motif_retard | texte(1,2000) | oui | — | motif d'un avis tardif, ou de l'absence d'avis à la CNIL |
| close_le | instant | oui | — | clôture |

- Unique : (reference)
- Contrôle : `violations_editeur_donnees_de_qui` : `(donnees_de_l_editeur OR donnees_des_societes) AND (donnees_de_l_editeur OR cnil_avisee_le IS NULL)` — l'éditeur, des sociétés, ou les deux
- Contrôle : `violations_editeur_avis_apres_connaissance` : `(cnil_avisee_le IS NULL OR cnil_avisee_le >= connue_le) AND (personnes_avisees_le IS NULL OR personnes_avisees_le >= connue_le)`
- Contrôle : `violations_editeur_retard_motive` : `cnil_avisee_le IS NULL OR cnil_avisee_le <= connue_le + interval '72 hours' OR motif_retard IS NOT NULL` — un avis tardif a son motif
- Contrôle : `violations_editeur_close_entiere` : `close_le IS NULL OR (num_nonnulls(donnees_touchees, personnes_touchees, consequences, mesures) = 4 AND (NOT donnees_de_l_editeur OR cnil_avisee_le IS NOT NULL OR motif_retard IS NOT NULL))` — une violation close est documentée
- Index : (connue_le DESC, id DESC) — « Registre des violations »
- Index : (connue_le) où `close_le IS NULL` — « À traiter » et alertes des 24 et des 72 heures
- Figé : toujours : reference, connue_le
- Figé : quand `cnil_avisee_le IS NOT NULL` : cnil_avisee_le — un avis donné garde sa date
- Figé : quand `personnes_avisees_le IS NOT NULL` : personnes_avisees_le
- Figé : quand `close_le IS NOT NULL` : toute la ligne — le registre d'une violation close ne change plus
- Déclencheur : `violations_editeur_20_cloture_permise` : refuse une clôture sans son geste à deux « clôture d'une violation », fait dans la même transaction, et celle d'une violation qui touche des données de sociétés sans aucun avis dans `violations_signalees`, lus par leur fonction de la base, qui rend aussi au registre la date de l'avis de chaque société
