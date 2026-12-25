# trajets

- Niveau : Société et établissement
- Partie : societe/charges
- Reprend : nouvelle
- Rôle : un trajet indemnisé d'un compte, avec son calcul fait une seule fois à la validation, ou ses kilomètres d'une année déjà indemnisés hors de PILIQI.
- Règles : charges-et-tva.md:14,22,50,52-54, outillage.md:60, isolation-et-lectures.md:55, demandes-repetees.md:29, conservation-et-effacements.md:46
- Droits : ajouter, modifier (vehicule_id, annee, jour, depart, arrivee, motif, aller_retour, kilometres, immatriculation_cle, valide_le, kilometres_avant, montant_avant, montant_apres, bareme, extourne_le), supprimer
- Formulaire : vehicule_id, annee, jour, depart, arrivee, motif, aller_retour, kilometres
- Conservation : dix ans, sans effacement ; celui d'une charge qui n'est pas validée se supprime avec elle

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(trajet, reprise) | non | trajet | trajet, ou kilomètres de l'année déjà indemnisés hors de PILIQI, saisis avant le premier trajet |
| user_id | → users | non | — | compte qui s'est déplacé |
| vehicule_id | → vehicules_personnels | non | — | véhicule de ce compte |
| charge_id | → charges | oui | — | charge du trajet, note de frais du même compte ; vide pour une reprise ; le trajet porte son établissement, vide pour « Toute la société », une reprise celui où le compte la saisit, vide dans l'espace de la société |
| portee | calculé grand : `coalesce(etablissement_id, 0)` | non | — | établissement de la ligne, ou 0 quand il est vide ; pour un trajet, toujours celle de sa charge |
| annee | petit(2020,2200) | non | — | année civile du cumul |
| jour | jour | oui | — | date du trajet |
| depart | texte(1,160) | oui | — | départ |
| arrivee | texte(1,160) | oui | — | arrivée |
| motif | texte(1,255) | oui | — | motif du déplacement |
| aller_retour | booléen | non | false | aller et retour |
| kilometres | entier(0,999999) | non | — | kilomètres entiers du trajet, retour compris ; 0 permis pour une reprise |
| immatriculation_cle | texte(1,20) | oui | — | immatriculation du véhicule, lettres et chiffres seuls, copiée à la validation, ou à la saisie d'une reprise |
| valide_le | instant | oui | — | instant de la validation, qui donne l'ordre du cumul |
| kilometres_avant | entier(0,9999999) | oui | — | cumul de l'année avant le trajet, pour ce compte et cette immatriculation |
| montant_avant | centimes(0,99999999999) | oui | — | barème appliqué au cumul avant le trajet |
| montant_apres | centimes(0,99999999999) | oui | — | barème appliqué au cumul après le trajet ; la différence est le montant de la charge |
| bareme | json | oui | — | barème appliqué, copié : publication, année de revenus, tranches, majoration, source |
| extourne_le | instant | oui | — | trajet extourné : ses kilomètres sortent du cumul |

- Unique : (societe_id, charge_id) où `charge_id IS NOT NULL`
- Unique : `trajets_une_reprise_par_an` : (societe_id, user_id, immatriculation_cle, annee) où `sorte = 'reprise'`
- Clé : (societe_id, user_id, vehicule_id) → vehicules_personnels (societe_id, user_id, id)
- Clé : (societe_id, user_id, vehicule_id, immatriculation_cle) → vehicules_personnels (societe_id, user_id, id, immatriculation_cle)
- Clé : (societe_id, charge_id, portee) → charges (societe_id, id, portee) — garde seule l'égalité des établissements : `portee` n'étant jamais vide, elle vaut pour un établissement comme pour « Toute la société »
- Clé : (societe_id, charge_id, user_id) → charges (societe_id, id, note_de_frais_de_id)
- Contrôle : `trajets_de_sa_sorte` : `CASE sorte WHEN 'trajet' THEN num_nonnulls(charge_id, jour, depart, arrivee, motif) = 5 AND kilometres > 0 AND annee = extract(year FROM jour) ELSE num_nonnulls(charge_id, jour, depart, arrivee, motif, valide_le) = 0 AND NOT aller_retour AND immatriculation_cle IS NOT NULL END`
- Contrôle : `trajets_calcul_entier` : `num_nonnulls(valide_le, kilometres_avant, montant_avant, montant_apres, bareme) IN (0, 5) AND (sorte = 'reprise' OR (valide_le IS NULL) = (immatriculation_cle IS NULL)) AND (montant_avant IS NULL OR montant_apres >= montant_avant)`
- Contrôle : `trajets_extourne_d_un_valide` : `extourne_le IS NULL OR (valide_le IS NOT NULL AND extourne_le >= valide_le)`
- Contrôle : `trajets_bareme_objet` : `bareme IS NULL OR jsonb_typeof(bareme) = 'object'`
- Index : (societe_id, user_id, immatriculation_cle, annee) où `extourne_le IS NULL AND (sorte = 'reprise' OR valide_le IS NOT NULL)` — cumul des kilomètres de l'année d'un compte et d'une immatriculation, dans toute la société, sous verrou, à la validation et pour l'état annuel, par la fonction de la base `cumul_kilometrique`, qui ne rend que ce nombre et dit si la reprise est saisie
- Index : (societe_id, user_id, annee, jour DESC, id DESC) où `sorte = 'trajet'` — trajets d'un compte dans l'année, des seuls établissements que voit la personne
- Figé : toujours : sorte, user_id, charge_id — l'établissement d'un trajet ne se change qu'avec celui de la charge, par `changer_l_etablissement_d_une_charge`
- Figé : quand `sorte = 'reprise'` : toute la ligne — les kilomètres d'avant PILIQI ne changent plus
- Figé : quand `valide_le IS NOT NULL` : vehicule_id, annee, jour, depart, arrivee, motif, aller_retour, kilometres, immatriculation_cle, valide_le, kilometres_avant, montant_avant, montant_apres, bareme — un trajet validé ne se recalcule jamais
- Figé : quand `extourne_le IS NOT NULL` : extourne_le
- Déclencheur : `trajets_20_reprise_d_abord` : refuse un trajet dont le compte n'a pas saisi les kilomètres de l'année déjà indemnisés pour ce véhicule, et une reprise après un trajet de la même année et de la même immatriculation, lus dans toute la société par `cumul_kilometrique`
- Déclencheur : `trajets_20_charge_de_son_etat` : refuse un trajet sur une charge d'un autre type qu'« Indemnités kilométriques », son calcul hors de la validation de cette charge, et sa marque d'extourne sans l'extourne de cette charge
