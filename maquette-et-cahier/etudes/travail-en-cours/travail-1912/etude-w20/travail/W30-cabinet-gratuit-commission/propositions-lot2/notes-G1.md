# Notes du groupe G1 (lot 2 de W30)

## Contrôle

- `controle.py proposition-G1.json proposition-G2.json` (les deux groupes, sans --partiel) : AUCUNE ERREUR.
- `controle.py --partiel proposition-G1.json` seul : deux erreurs de renvoi, attendues, que G2 résout : ls-fin-10 cite `production-comptable-du-cabinet.md`, « Fin du lien et honoraires » (créé par G2, production-comptable « fin ») ; ls-fin-12 cite `donnees-personnelles.md`, « Clients d'un cabinet » (créé par G2, donnees-personnelles « fin »). Les restes signalés « autre groupe » sont tous des lignes de G2.
- Tailles après les deux groupes : cabinets.md 39 836 ; abonnements.md 38 412 ; abonnements-formules.md 37 519 ; isolation-cabinets.md 32 580 ; cabinets-suite.md 12 510 (nouveau) ; tables-de-la-base-suite.md 7 035 (nouveau) ; lois-a-relire-suite.md 7 801.

## Écarts au plan, voulus

- cabinets-suite.md : la définition du client lié porte la marque de Claude (option recommandée), la première puce (seulement ses clients liés) celle de l'éditeur ; la puce des causes marque à part les causes nouvelles (résiliation, résolution, fin par l'éditeur, clôture de l'inscription, refus de la mission, départ), les autres renvoyant à leur règle ; la révocation de la société n'est que rappelée (cabinets.md, l. 95, la dit déjà) ; la puce des effets dit aussi la garde de la vigilance (plan, point 8).
- cabinets-suite.md, garde : la liste des gestes permis après la fin du lien ajoute l'imputation et le remboursement noté d'un crédit, comme production-comptable « Fin du lien et honoraires » (G2) ; la garde de tables-de-la-base-suite.md cite aussi le lien de paiement (equipe-du-cabinet.md, l. 72, G2).
- cabinets-suite.md, page de l'invitation : les deux prix s'écrivent « [prix] », comme le plan.
- tables-de-la-base-suite.md : le déclencheur du dossier au lien terminé laisse le propriétaire rattacher son foyer fiscal à un autre dossier lié (missions-du-cabinet.md, l. 46, G2).
- tables-de-la-base-suite.md : l'index des factures encore dues par établissement (etablissement_id, client_id) est déclaré ici, l'index (echeance_le) de « Vitesse et tables de totaux » n'étant pas mené par l'établissement ; idem pour l'index des acomptes au reste non imputé ; le déclencheur du dossier au lien terminé laisse passer la clôture des honoraires à facturer, la tenue du montant à régler, la reliaison à un nouveau lien et le figement des mois, que d'autres règles demandent.
- hc33 : la suspension garde le lien ; seule la déclaration continue dans une société résiliée ; la partie nouvelle porte sa marque.
- af46 : la réactivation d'une société résiliée ne fait revivre aucun lien ; la déclaration n'y est pas visée, puisqu'elle continue en lecture dans une société résiliée.
- ic54 : la fin « que la société ne lit jamais » du plan est déjà dite par « jamais » au début de la ligne ; la question QW30-9 est citée dans le renvoi.
- ic81 : la fermeture des demandes ouvertes vaut aussi au départ ; la ligne n'avait pas de marque, seule la partie nouvelle en porte une.
- ab78 : une seule marque partagée (« Quitter PILIQI » : Claude ; le reste : l'éditeur, précisée par Claude).

## Points laissés, à voir

- isolation-cabinets.md, l. 21 (« l'état de suspension ou de résiliation » d'une société pour une CA3) reste : une résiliation à venir existe tant que le lien dure.
- Recopie du SIREN corrigé dans les dossiers liés (tables-de-la-base-suite.md) : sa lecture hors portée (dossiers liés de chaque cabinet, identifiant et SIREN seulement, depuis le contexte de chaque cabinet) s'inscrit dans isolation-cabinets.md, l. 77 (point ic77), sans ligne de plus.
- Sources de droit des entrées W30-9 à W30-12 : décret n° 2012-432, art. 156 (interruption de la mission sans préjudice pour le client) et art. 163, dernier alinéa (transmission du dossier), relus dans l'archive LEGI de la DILA de l'étude.
