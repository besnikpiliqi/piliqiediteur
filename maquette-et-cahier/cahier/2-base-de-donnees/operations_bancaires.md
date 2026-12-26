# operations_bancaires

- Niveau : Société
- Partie : societe/banque
- Reprend : nouvelle
- Rôle : une opération d'un relevé importé, son affectation ou sa mise en attente, et son classement dans « Recettes et dépenses ».
- Règles : CCB35-42, CPT30,64, GUO69,82, ECH28, ISS51, ISC37, PRO27, TDB47, DRE20, VIT71, CSE18, TBS27
- Droits : ajouter, modifier (etat, motif_attente, ecriture_id, paiement_oss_id, recette, origine_recette, piece_deposee_id, transmission_id, poste, classee_le, classee_par_nom, lien_id, cabinet_id, classee_par_id, classee_par_cabinet_id)
- Formulaire : motif_attente, recette, origine_recette, poste
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : classee_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| releve_id | → releves_bancaires | non | — | relevé |
| compte_bancaire_id | → comptes_bancaires_societe | non | — | compte bancaire du relevé |
| usage | liste(banque, recettes_et_depenses) | non | — | usage du relevé |
| rang | entier(1,99999) | non | — | rang dans le relevé |
| date_operation | jour | non | — | date de l'opération |
| date_valeur | jour | oui | — | date de valeur, quand le fichier la donne |
| libelle | texte(1,500) | oui | — | libellé de la banque ; jamais enregistré pour un crédit d'un relevé de « Recettes et dépenses » |
| mode | liste(virement, prelevement, cheque, carte_bancaire, especes, frais, autre) | oui | — | mode, quand le fichier le donne |
| montant | centimes(-99999999999999,99999999999999) | non | — | positif pour une entrée, négatif pour une sortie |
| reference_banque | texte(1,100) | oui | — | identifiant unique donné par la banque, en CAMT.053 et en OFX ; il écarte l'opération déjà reçue par un autre relevé |
| etat | liste(a_affecter, en_attente, affectee) | non | a_affecter | en attente : au compte `4711` par « Mettre en attente » |
| motif_attente | texte(1,500) | oui | — | motif écrit de la mise en attente, gardé une fois l'opération affectée : elle y revient si l'affectation se défait |
| ecriture_id | → ecritures | oui | — | écriture qui l'affecte ou la met en attente, ou son brouillard ; revient à celle d'avant quand l'affectation se défait |
| paiement_oss_id | → paiements_oss | oui | — | paiement noté du guichet unique (OSS) que l'opération solde ; vidé quand l'affectation se défait |
| recette | booléen | non | false | recette sans document de PILIQI, montrée dans « Recettes » |
| origine_recette | liste(assurance_maladie, plateforme_reservation, autre) | oui | — | origine d'une recette sans document de PILIQI |
| piece_deposee_id | → pieces_deposees | oui | — | justificatif joint à l'opération |
| transmission_id | → transmissions_pdp | oui | — | facture électronique reçue jointe à l'opération |
| poste | texte(1,100) | oui | — | poste de la déclaration de résultats, validé dans « Recettes et dépenses » ; la proposition de PILIQI se calcule à la lecture |
| classee_le | instant | oui | — | validation de ce poste |
| classee_par_nom | texte(1,500) | oui | — | nom de qui l'a validé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, releve_id, compte_bancaire_id, usage, rang)
- Unique : (societe_id, compte_bancaire_id, usage, reference_banque)
- Unique : (societe_id, ecriture_id)
- Unique : (societe_id, paiement_oss_id)
- Clé : (societe_id, releve_id, compte_bancaire_id, usage) → releves_bancaires (societe_id, id, compte_bancaire_id, usage)
- Contrôle : `operations_bancaires_montant_non_nul` : `montant <> 0`
- Contrôle : `operations_bancaires_libelle_masque` : `(libelle IS NULL) = (usage = 'recettes_et_depenses' AND montant > 0)`
- Contrôle : `operations_bancaires_etat_entier` : `CASE etat WHEN 'en_attente' THEN motif_attente IS NOT NULL WHEN 'a_affecter' THEN motif_attente IS NULL ELSE true END AND (etat = 'a_affecter' OR ecriture_id IS NOT NULL) AND (etat = 'affectee' OR paiement_oss_id IS NULL)`
- Contrôle : `operations_bancaires_hors_de_la_banque` : `usage = 'banque' OR (etat = 'a_affecter' AND num_nonnulls(ecriture_id, paiement_oss_id, piece_deposee_id, transmission_id) = 0 AND NOT recette)` — une ligne importée pour « Recettes et dépenses » ne s'affecte jamais
- Contrôle : `operations_bancaires_une_piece_au_plus` : `num_nonnulls(piece_deposee_id, transmission_id) <= 1`
- Contrôle : `operations_bancaires_recette_entrante` : `NOT recette OR montant > 0`
- Contrôle : `operations_bancaires_origine_d_une_recette` : `recette = (origine_recette IS NOT NULL)` — une recette sans document dit son origine
- Contrôle : `operations_bancaires_classement_entier` : `num_nonnulls(poste, classee_le, classee_par_nom) IN (0, 3) AND num_nonnulls(classee_par_id, classee_par_cabinet_id) = CASE WHEN poste IS NULL THEN 0 ELSE 1 END`
- Index : (societe_id, usage, date_operation DESC, id DESC) — opérations de la page « Banque » et lignes de « Recettes et dépenses »
- Index : (societe_id, compte_bancaire_id, date_operation DESC, id DESC) — opérations d'un compte, et état de rapprochement
- Index : (societe_id, compte_bancaire_id, date_operation, id) où `usage = 'banque' AND etat = 'a_affecter'` — opérations à affecter, liste et nombre par compte bancaire, pour la société et son cabinet
- Index : (societe_id, date_operation, id) où `etat = 'en_attente'` — opérations à classer, « À faire » et clôture de l'exercice
- Index : (societe_id, montant, date_operation, id) où `usage = 'banque'` — opérations proposées pour un document, un remboursement ou une pièce du même montant
- Index : (societe_id, date_operation, id) où `recette` — page « Recettes »
- Figé : toujours : releve_id, compte_bancaire_id, usage, rang, date_operation, date_valeur, libelle, mode, montant, reference_banque — ce que dit la banque ne change pas
- Déclencheur : `operations_bancaires_20_ecriture_en_vigueur` : refuse une écriture dont l'opération n'est pas la pièce, déjà extournée, au brouillard pour une opération dite affectée ou en attente, ou d'une autre sorte que l'état ; refuse de quitter « affectée » sans l'extourne de l'écriture
- Déclencheur : `operations_bancaires_90_depot_utilise` : à la fin de la transaction, refuse de joindre un justificatif retiré ou qui n'est pas marqué utilisé
