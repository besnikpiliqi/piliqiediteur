### remboursements_credit_tva

- Niveau : Société
- Partie : societe/credit-de-tva-et-prorata
- Reprend : nouvelle
- Rôle : la demande de remboursement d'un crédit de TVA que porte la ligne 26 d'une déclaration, et la décision du service des impôts.
- Règles : PRR32-34, CPT26,52, DRE19, TBS27
- Droits : ajouter, modifier (etat, decidee_le, accorde, impute, refuse_forme, refuse_fond, reprise_du, reprise_au, piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le, annulee_le, decide_par_nom, lien_id, cabinet_id, decide_par_id, decide_par_cabinet_id)
- Formulaire : decidee_le, accorde, impute, refuse_forme, refuse_fond, reprise_du, reprise_au, piece_nom
- Conservation : dix ans, sans effacement
- Lecture : comptable
- Auteurs : decide_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| declaration_id | → declarations_fiscales | non | — | déclaration dont la ligne 26 porte la demande |
| periode_du | jour | non | — | premier jour de sa période |
| periode_au | jour | non | — | dernier jour de sa période |
| montant | centimes(1,999999999999) | non | — | remboursement demandé, sorti de la chaîne du report |
| demandee_le | jour | non | — | date de dépôt de la déclaration |
| etat | liste(demandee, accordee, refusee, annulee) | non | demandee | accordée en tout ou en partie, refusée en entier, ou annulée quand la ligne 26 de la période change |
| decidee_le | jour | oui | — | date de la décision du service des impôts |
| accorde | centimes(0,999999999999) | oui | — | part accordée : versée, ou imputée sur une dette fiscale |
| impute | centimes(0,999999999999) | oui | — | dont imputée sur une dette fiscale de la société ; la part versée est l'accordée moins elle |
| refuse_forme | centimes(0,999999999999) | oui | — | part refusée pour irrecevabilité en la forme, qui revient au crédit à reporter |
| refuse_fond | centimes(0,999999999999) | oui | — | part refusée au fond, qui ne revient pas |
| reprise_du | jour | oui | — | premier jour de la période dont la CA3 reprend la part refusée en la forme |
| reprise_au | jour | oui | — | dernier jour de cette période |
| piece_nom | texte(1,255) | oui | — | nom de la réponse de l'administration jointe |
| piece_type | liste(pdf, jpeg, png) | oui | — | type lu dans son contenu |
| piece_taille | entier(1,10485760) | oui | — | taille en octets |
| piece_empreinte | texte(64,64) | oui | — | empreinte SHA-256 |
| piece_chemin | texte(1,255) | oui | — | clé tirée au hasard dans l'espace de la société |
| piece_analysee_le | instant | oui | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| annulee_le | instant | oui | — | annulation de la demande, sa décision gardée |
| decide_par_nom | texte(1,500) | oui | — | nom de qui a noté la décision, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, declaration_id)
- Unique : `remboursements_credit_tva_une_par_periode` : (societe_id, periode_du, periode_au) où `etat <> 'annulee'`
- Clé : (societe_id, declaration_id, periode_du, periode_au) → declarations_fiscales (societe_id, id, periode_du, periode_au)
- Contrôle : `remboursements_credit_tva_decision_entiere` : `num_nonnulls(decidee_le, accorde, impute, refuse_forme, refuse_fond, decide_par_nom) IN (0, 6) AND (decidee_le IS NULL) = (num_nonnulls(decide_par_id, decide_par_cabinet_id) = 0) AND (decidee_le IS NULL OR (accorde + refuse_forme + refuse_fond = montant AND impute <= accorde AND decidee_le >= demandee_le))` — les parts font la demande
- Contrôle : `remboursements_credit_tva_etat_de_la_decision` : `CASE etat WHEN 'demandee' THEN decidee_le IS NULL WHEN 'accordee' THEN COALESCE(accorde, 0) > 0 WHEN 'refusee' THEN decidee_le IS NOT NULL AND accorde = 0 ELSE true END`
- Contrôle : `remboursements_credit_tva_annulation_datee` : `(etat = 'annulee') = (annulee_le IS NOT NULL)`
- Contrôle : `remboursements_credit_tva_periode_de_reprise` : `(reprise_du IS NULL) = (reprise_au IS NULL) AND (reprise_du IS NOT NULL) = (COALESCE(refuse_forme, 0) > 0) AND (reprise_du IS NULL OR (reprise_du > periode_au AND reprise_au > reprise_du))` — une part refusée en la forme dit la période qui la reprend
- Contrôle : `remboursements_credit_tva_piece_entiere` : `num_nonnulls(piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le) IN (0, 6) AND (piece_nom IS NULL OR decidee_le IS NOT NULL) AND (piece_empreinte IS NULL OR piece_empreinte ~ '^[0-9a-f]{64}$')` — une pièce est entière ou absente, et vient avec la décision
- Figé : toujours : declaration_id, periode_du, periode_au, montant, demandee_le
- Figé : quand `decidee_le IS NOT NULL` : decidee_le, accorde, impute, refuse_forme, refuse_fond, reprise_du, reprise_au, piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le, decide_par_nom, lien_id, cabinet_id, decide_par_id, decide_par_cabinet_id — une décision notée ne change plus
- Figé : quand `etat = 'annulee'` : toute la ligne
- Déclencheur : `remboursements_credit_tva_20_nee_de_la_ligne_26` : refuse une demande dont la déclaration n'est ni acceptée ni notée, ou dont le montant n'est pas la ligne 26 ; annule la demande quand la déclaration en vigueur de sa période porte une autre ligne 26
- Déclencheur : `remboursements_credit_tva_20_reprise_permise` : refuse une période de reprise dont la déclaration est déposée sans comprendre la part refusée, et une décision d'un compte qui ne voit pas la TVA de la société
