# decisions_associes

- Niveau : Société
- Partie : societe/associes-et-dividendes
- Reprend : nouvelle
- Rôle : une décision signée, déposée en PDF, avec l'affectation du résultat qu'elle prend.
- Règles : missions-du-cabinet.md:18,32,34,35,37,42,49, demandes-repetees.md:27, conservation-et-effacements.md:16, tables-de-la-base.md:48-55,91
- Lecture : hors établissement
- Droits : ajout seul
- Auteurs : depose_par
- Formulaire : nature, objet, exercice, forme, decidee_le, resultat, reserve_legale, reserves_statutaires, autres_reserves, report_a_nouveau, dividendes, preleve_reserves, preleve_report, couverture_acomptes
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(approbation_comptes, distribution, acompte_sur_dividende, autre) | non | — | approbation des comptes, distribution prise à part, acompte sur dividende ou autre décision |
| objet | texte(1,255) | oui | — | objet d'une autre décision |
| exercice | jour | oui | — | date de clôture de l'exercice approuvé, distribué ou, pour un acompte, dont le dividende est anticipé |
| forme | liste(assemblee, consultation_ecrite, acte_unanime, associe_unique, dirigeants) | non | — | assemblée, consultation écrite, acte signé de tous, décision de l'associé unique, ou décision du gérant, du conseil d'administration ou du directoire |
| decidee_le | jour | non | — | date de la décision |
| resultat | centimes(-99999999999999,99999999999999) | oui | — | bénéfice affecté, ou perte en négatif |
| reserve_legale | centimes(0,99999999999999) | oui | — | dotation à la réserve légale |
| reserves_statutaires | centimes(0,99999999999999) | oui | — | dotation aux réserves statutaires |
| autres_reserves | centimes(0,99999999999999) | oui | — | dotation aux autres réserves |
| report_a_nouveau | centimes(-99999999999999,99999999999999) | oui | — | somme portée au report à nouveau, une perte en négatif |
| dividendes | centimes(0,99999999999999) | oui | — | dividendes votés |
| preleve_reserves | centimes(0,99999999999999) | oui | — | somme prise sur les réserves |
| preleve_report | centimes(0,99999999999999) | oui | — | somme prise sur le report à nouveau |
| couverture_acomptes | texte(1,1000) | oui | — | façon dont la décision couvre les acomptes versés au-delà du dividende voté |
| remplace_id | → decisions_associes | oui | — | décision déposée que celle-ci corrige, qui reste lisible |
| chemin | texte(1,255) | non | — | clé du PDF signé dans le stockage |
| taille | grand(1,9223372036854775807) | non | — | octets |
| empreinte | texte(64,64) | non | — | SHA-256 du PDF |
| depose_par_nom | texte(1,255) | non | — | auteur du dépôt, son nom à cet instant |
| depose_par_qualite | liste(proprietaire, expert_comptable, juriste, signataire) | non | — | sa qualité |

- Unique : (societe_id, remplace_id)
- Contrôle : `decisions_associes_exercice_de_sa_nature` : `(nature = 'autre') = (objet IS NOT NULL) AND (nature = 'autre' OR exercice IS NOT NULL) AND (nature <> 'approbation_comptes' OR decidee_le > exercice)`
- Contrôle : `decisions_associes_forme_de_sa_nature` : `forme <> 'dirigeants' OR nature IN ('acompte_sur_dividende', 'autre')` — les dirigeants ne décident que d'un acompte ou d'une décision qui leur revient
- Contrôle : `decisions_associes_affectation_entiere` : `num_nonnulls(resultat, reserve_legale, reserves_statutaires, autres_reserves, report_a_nouveau, dividendes, preleve_reserves, preleve_report) = CASE WHEN nature IN ('approbation_comptes', 'distribution') THEN 8 ELSE 0 END`
- Contrôle : `decisions_associes_affectation_juste` : `resultat IS NULL OR resultat + preleve_reserves + preleve_report = reserve_legale + reserves_statutaires + autres_reserves + report_a_nouveau + dividendes`
- Contrôle : `decisions_associes_distribution_seule` : `nature <> 'distribution' OR (resultat = 0 AND dividendes > 0)`
- Contrôle : `decisions_associes_couverture_d_une_approbation` : `couverture_acomptes IS NULL OR (nature = 'approbation_comptes' AND couverture_acomptes ~ '\S')`
- Contrôle : `decisions_associes_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `decisions_associes_qualite_de_l_auteur` : `(depose_par_cabinet_id IS NOT NULL) = (depose_par_qualite IN ('juriste', 'signataire'))` — le propriétaire et l'expert-comptable déclaré écrivent par un compte de la société, les autres par le lien
- Index : (societe_id, exercice, id DESC) — rappel de l'approbation des comptes et écriture d'affectation
- Index : (societe_id, decidee_le DESC, id DESC) — page « Associés et dividendes », décisions déposées
- Déclencheur : `decisions_associes_20_auteur_permis` : refuse un dépôt d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage « juridique »
