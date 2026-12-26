### estimations_is

- Niveau : Société
- Partie : societe/impots-et-taxes
- Reprend : nouvelle
- Rôle : l'estimation de l'impôt sur les sociétés et de ses acomptes préparée et enregistrée pour un exercice par le comptable de la société ou par le propriétaire qui tient sa comptabilité.
- Règles : MIS43-45,48, CCB51,53, CPT19, DRE27, VIT76, TBS27
- Droits : ajouter, modifier (resultat, resultat_saisi, resultat_mois_restants, amortissements, reintegrations, deductions, taux_reduit_ca, taux_reduit_capital_libere, taux_reduit_detention, ca_250_millions_au_moins, impot, impot_precedent, acomptes_verses, solde_le, proposition, dernier_acompte_limite, message_client, etat, enregistree_le, etablie_par_nom, lien_id, cabinet_id, etablie_par_id, etablie_par_cabinet_id)
- Formulaire : exercice_id, resultat, resultat_saisi, resultat_mois_restants, amortissements, reintegrations, deductions, taux_reduit_ca, taux_reduit_capital_libere, taux_reduit_detention, ca_250_millions_au_moins, impot_precedent, acomptes_verses, message_client
- Conservation : dix ans, sans effacement
- Lecture : comptable
- Auteurs : etablie_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice estimé |
| remplace_id | → estimations_is | oui | — | estimation enregistrée que celle-ci remplace, qui reste lisible |
| resultat | centimes(-999999999999,999999999999) | non | — | résultat comptable des mois tenus, lu dans la comptabilité, ou résultat saisi |
| resultat_saisi | booléen | non | false | résultat saisi, la comptabilité n'étant pas tenue dans PILIQI |
| resultat_mois_restants | centimes(-999999999999,999999999999) | oui | — | part estimée du résultat des mois pas encore tenus ; vide quand tout l'exercice est tenu |
| amortissements | centimes(0,999999999999) | non | 0 | amortissements de l'exercice pas encore comptés dans ce résultat, qui le baissent |
| reintegrations | centimes(0,999999999999) | non | 0 | réintégrations saisies |
| deductions | centimes(0,999999999999) | non | 0 | déductions saisies |
| taux_reduit_ca | booléen | non | false | case cochée : chiffre d'affaires de l'exercice, ramené à douze mois, d'au plus 10 millions d'euros, celui du groupe pour une société détenue par une société |
| taux_reduit_capital_libere | booléen | non | false | case cochée : capital entièrement libéré |
| taux_reduit_detention | booléen | non | false | case cochée : capital détenu de manière continue pour 75 % au moins par des personnes physiques ou une société qui remplit les mêmes conditions |
| ca_250_millions_au_moins | booléen | non | false | chiffre d'affaires d'au moins 250 millions d'euros |
| impot | centimes(0,999999999999) | non | — | impôt estimé, aux taux de la table datée de l'exercice, le taux réduit seulement avec ses trois cases |
| impot_precedent | centimes(0,999999999999) | oui | — | impôt du dernier exercice clos, lu au compte 695 ou saisi, dont chaque acompte est le quart ; vide pendant le premier exercice |
| acomptes_verses | centimes(0,999999999999) | non | 0 | acomptes versés, lus dans la comptabilité ou notés |
| solde | calculé centimes : `impot - acomptes_verses` | oui | — | solde estimé |
| solde_le | jour | non | — | date du solde, lue au calendrier fiscal |
| proposition | liste(aucune, dispense, limitation) | non | aucune | ne pas verser les acomptes suivants, ou limiter le dernier |
| dernier_acompte_limite | centimes(0,999999999999) | oui | — | montant auquel se limite le dernier acompte, case « minoration » du relevé cochée |
| message_client | texte(1,4000) | oui | — | message du comptable à la société, lu avec l'estimation enregistrée ; jamais quand le propriétaire la prépare |
| etat | liste(brouillon, enregistree) | non | brouillon | enregistrée, elle se montre à la société et ne change plus |
| enregistree_le | instant | oui | — | enregistrement |
| etablie_par_nom | texte(1,500) | non | — | nom de qui l'a préparée, puis de qui l'a enregistrée, à cet instant, suivi, pour un comptable, de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, remplace_id)
- Unique : `estimations_is_un_brouillon_par_exercice` : (societe_id, exercice_id) où `etat = 'brouillon'`
- Unique : `estimations_is_une_premiere_par_exercice` : (societe_id, exercice_id) où `remplace_id IS NULL`
- Clé : (societe_id, remplace_id, exercice_id) → estimations_is (societe_id, id, exercice_id)
- Contrôle : `estimations_is_enregistrement_date` : `(etat = 'enregistree') = (enregistree_le IS NOT NULL)`
- Contrôle : `estimations_is_grande_entreprise_sans_proposition` : `proposition = 'aucune' OR NOT ca_250_millions_au_moins` — à 250 millions d'euros de chiffre d'affaires, la feuille ne propose rien
- Contrôle : `estimations_is_proposition_fondee` : `CASE proposition WHEN 'dispense' THEN acomptes_verses >= impot AND dernier_acompte_limite IS NULL WHEN 'limitation' THEN acomptes_verses < impot AND dernier_acompte_limite IS NOT NULL AND dernier_acompte_limite = impot - acomptes_verses ELSE dernier_acompte_limite IS NULL END`
- Index : (societe_id, exercice_id, enregistree_le DESC) où `etat = 'enregistree'` — dernière estimation de « Impôts et taxes », et les précédentes
- Figé : toujours : exercice_id, remplace_id
- Figé : quand `etat = 'enregistree'` : toute la ligne — une estimation enregistrée ne change plus, une nouvelle la remplace
- Déclencheur : `estimations_is_20_de_qui_la_prepare` : refuse une estimation écrite par un autre compte que le cabinet lié, l'expert-comptable déclaré ou, pour un exercice « Tenue dans PILIQI », le propriétaire de la société ; refuse un message à la société sur l'estimation que prépare son propriétaire ; refuse l'enregistrement, dans le cabinet, par un autre que le chef de mission ou le signataire
- Déclencheur : `estimations_is_20_remplace_une_enregistree` : refuse de remplacer une estimation au brouillon, ou une autre que la dernière de l'exercice ; refuse une société qui n'est pas soumise à l'impôt sur les sociétés
