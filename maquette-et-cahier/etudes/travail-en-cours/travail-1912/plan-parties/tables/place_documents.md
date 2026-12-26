### place_documents

- Niveau : Société
- Partie : societe/abonnement
- Reprend : nouvelle
- Rôle : place utilisée par les documents déposés d'une société, et état de ses deux alertes ; la ligne naît avec la société et ne se change que par trois fonctions de la base, qui ajoutent un envoi, retirent un fichier effacé ou réévaluent les seuils.
- Règles : PLD12-18, PLD21-25, VIT18, VIT97, TAB226, ISC33, ABO98
- Droits : lecture seule
- Lecture : hors établissement — la politique exige aussi que les établissements lisibles soient tous ceux de la société, et que le contexte ne soit pas posé par le geste d'un compte d'un cabinet
- Formulaire : aucune
- Conservation : jamais supprimée ; à l'effacement de la société, la place et ses alertes reviennent à zéro
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| place_utilisee | grand(0,9223372036854775807) | non | 0 | place utilisée, en octets |
| seuil_80_le | instant | oui | — | instant où la place a atteint 80 % de la place comprise ; vidé, et l'alerte prête à repartir, quand elle repasse dessous ou que « Stockage » est ajouté |
| seuil_plein_le | instant | oui | — | instant où la place a été dite pleine ; vidé de même |
| seuil_plein_cause | liste(envoi_refuse, envoi_du_comptable, fin_de_stockage) | oui | — | ce qui l'a dite pleine, dont dépend le texte de l'alerte |

- Unique : (societe_id)
- Contrôle : `place_documents_plein_motive` : `(seuil_plein_le IS NULL) = (seuil_plein_cause IS NULL)` — une place pleine a sa cause
