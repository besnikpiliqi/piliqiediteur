# ouvertures_editeur

- Niveau : Société et établissement
- Partie : editeur/ouvertures
- Reprend : nouvelle
- Rôle : un accès de l'éditeur, en lecture seule et pour 24 heures au plus, à l'espace d'une société (établissement vide) ou à un de ses établissements ; la fonction de la base qui le crée vérifie le propriétaire qui le demande, ou le geste à deux qui le décide ; la prise, la fermeture par l'opérateur, l'interdiction et les exports s'écrivent dans le contexte d'un geste de l'éditeur sur la société, jamais dans celui de l'ouverture, où rien ne s'écrit ; la fermeture à son terme, l'échéance d'une demande et la fin de l'interdiction, sans opérateur, passent par leur fonction de la base.
- Règles : administration-de-l-editeur.md:30,35,40-46,60,90,94, isolation-et-lectures.md:81, tableau-de-bord.md:60, emails-audit-fichiers.md:50, tables-de-la-base.md:125,147,173,174, vitesse-et-tables-de-totaux.md:96, conservation-et-effacements.md:51
- Lecture : société où `origine <> 'requisition' OR proprietaire_prevenu_le IS NOT NULL` — une réquisition reste cachée jusqu'à ce que le propriétaire soit prévenu ; la société la lit par sa fonction de la base, pour le propriétaire seul, sans l'opérateur, le geste ni la pièce ; la liste de l'éditeur, toutes sociétés réunies, se lit par la sienne
- Droits : modifier (statut, operateur_id, ouverte_le, fin_au_plus_tard_le, finie_le, fermee_par, cachee_jusqu_au, interdiction_chemin, interdiction_empreinte, proprietaire_prevenu_le, exports)
- Formulaire : motif
- Conservation : dix ans après sa fin, puis vidée par la fonction des effacements, son origine et ses dates restant ; ses pages lues, trois ans

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| origine | liste(demande, incident, requisition) | non | — | demande du propriétaire, incident couvert par le contrat de sous-traitance, ou réquisition d'une autorité |
| motif | texte(1,500) | oui | — | motif, montré au propriétaire ; pour une réquisition, l'autorité, le texte et la date |
| demandee_par_id | → users | oui | — | propriétaire qui l'a demandée |
| geste_id | → gestes_a_deux | oui | — | geste à deux qui l'a décidée, avec la pièce de la réquisition |
| statut | liste(demandee, ouverte, fermee, echue, annulee) | non | demandee | demandée ; ouverte ; fermée ; demande échue, non prise dans les sept jours ; demande annulée par le propriétaire |
| operateur_id | → operateurs_editeur | oui | — | opérateur qui l'a prise, seul à lire ; pour un incident ou une réquisition, celui qui l'a préparée |
| ouverte_le | instant | oui | — | instant de la prise |
| fin_au_plus_tard_le | instant | oui | — | fin annoncée au propriétaire, sans prolongation |
| finie_le | instant | oui | — | instant de la fermeture, de l'échéance ou de l'annulation |
| fermee_par | liste(proprietaire, operateur, terme) | oui | — | qui a fermé, ou la fin annoncée |
| cachee_jusqu_au | jour | oui | — | dernier jour de l'interdiction écrite de l'autorité d'en informer le propriétaire, un an à défaut de date |
| interdiction_chemin | texte(1,255) | oui | — | clé tirée au hasard de la pièce chiffrée de cette interdiction |
| interdiction_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de cette pièce |
| proprietaire_prevenu_le | instant | oui | — | instant où le propriétaire a été prévenu : au début, ou à la fin de l'interdiction |
| exports | json | oui | — | fichiers remis à l'autorité, chacun avec son nom, ses champs, sa période, sa clé dans le stockage et son empreinte SHA-256, sans aucune donnée lue |
| videe_le | instant | oui | — | instant où la fonction des effacements a vidé l'ouverture |

- Unique : (societe_id, geste_id)
- Clé : (societe_id, geste_id) → gestes_a_deux (societe_id, id)
- Contrôle : `ouvertures_editeur_de_son_origine` : `(origine = 'demande') = (demandee_par_id IS NOT NULL) AND (origine = 'demande') = (geste_id IS NULL)` — le propriétaire, ou deux opérateurs
- Contrôle : `ouvertures_editeur_prise_entiere` : `num_nonnulls(operateur_id, ouverte_le, fin_au_plus_tard_le) = CASE WHEN statut IN ('ouverte', 'fermee') THEN 3 ELSE 0 END AND (statut IN ('ouverte', 'fermee') OR origine = 'demande')` — seule une demande attend d'être prise
- Contrôle : `ouvertures_editeur_fin_entiere` : `(statut IN ('demandee', 'ouverte')) = (finie_le IS NULL) AND (statut = 'fermee') = (fermee_par IS NOT NULL)`
- Contrôle : `ouvertures_editeur_vingt_quatre_heures` : `fin_au_plus_tard_le IS NULL OR (fin_au_plus_tard_le > ouverte_le AND fin_au_plus_tard_le <= ouverte_le + interval '24 hours' AND (finie_le IS NULL OR (finie_le >= ouverte_le AND finie_le <= fin_au_plus_tard_le)))` — jamais plus de 24 heures
- Contrôle : `ouvertures_editeur_prise_dans_les_sept_jours` : `(ouverte_le IS NULL OR ouverte_le <= created_at + interval '168 hours') AND (statut <> 'echue' OR finie_le >= created_at + interval '168 hours')` — une demande vaut sept jours
- Contrôle : `ouvertures_editeur_interdiction_entiere` : `(videe_le IS NOT NULL OR num_nonnulls(cachee_jusqu_au, interdiction_chemin, interdiction_empreinte) IN (0, 3)) AND (origine = 'requisition' OR num_nonnulls(cachee_jusqu_au, interdiction_chemin, exports) = 0)` — seule une réquisition se cache, sur une pièce
- Contrôle : `ouvertures_editeur_requisition_dite_ou_cachee` : `origine <> 'requisition' OR num_nonnulls(cachee_jusqu_au, proprietaire_prevenu_le) > 0` — sans interdiction écrite, le propriétaire est prévenu dès le début
- Contrôle : `ouvertures_editeur_exports_en_liste` : `exports IS NULL OR jsonb_typeof(exports) = 'array'`
- Contrôle : `ouvertures_editeur_entiere_ou_videe` : `(videe_le IS NULL AND motif IS NOT NULL AND motif ~ '\S') OR (videe_le IS NOT NULL AND finie_le IS NOT NULL AND num_nonnulls(motif, interdiction_chemin, interdiction_empreinte, exports) = 0)`
- Index : (societe_id, created_at DESC, id DESC) — « Assistance de PILIQI » du propriétaire et fiche de la société
- Index : (created_at DESC, id DESC) — page « Ouvertures » de l'éditeur, la dernière d'abord, lue par sa fonction
- Index : (created_at, id) où `statut = 'demandee'` — « À traiter » : ouvertures demandées, et tâche qui les fait échoir
- Index : (fin_au_plus_tard_le) où `statut = 'ouverte'` — tâche qui ferme une ouverture à sa fin
- Index : (cachee_jusqu_au) où `cachee_jusqu_au IS NOT NULL AND proprietaire_prevenu_le IS NULL` — tâche qui prévient l'administrateur de l'éditeur un mois avant, puis le propriétaire à la fin de l'interdiction
- Index : (finie_le) où `finie_le IS NOT NULL AND videe_le IS NULL` — fonction des effacements, dix ans après la fin
- Figé : toujours : origine, motif, demandee_par_id, geste_id — le cadre d'une ouverture ne change pas
- Figé : quand `ouverte_le IS NOT NULL` : operateur_id, ouverte_le, fin_au_plus_tard_le — ni autre opérateur, ni prolongation
- Figé : quand `finie_le IS NOT NULL` : statut, finie_le, fermee_par — une ouverture finie ne se rouvre pas
- Figé : quand `proprietaire_prevenu_le IS NOT NULL` : cachee_jusqu_au, interdiction_chemin, interdiction_empreinte, proprietaire_prevenu_le — ce que le propriétaire a lu ne se cache plus
- Déclencheur : `ouvertures_editeur_20_gestes_permis` : refuse un opérateur qui n'est pas, pour une demande, celui de la session qui la prend, ou, pour un incident ou une réquisition, celui qui a préparé le geste approuvé, un compte limité à l'approbation, une interdiction ou un export hors d'une session d'opérateur, une fermeture ou une annulation « propriétaire » par un autre compte que lui, et une interdiction raccourcie
