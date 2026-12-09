# Consigne : correction 4d du plan comptable (points 10.12 et écarts 10.9)

Ta partie 10 est commitée dans la copie (`dba405ca`). Voici mes décisions. Les règles sont écrites dans le dépôt
principal (commits `a4377fa4` et `96c40b0a` ; `git -C /home/user/piliqiediteur show a4377fa4 96c40b0a`). Tu les
reportes dans la copie, avec leurs tests. Compte rendu : une partie 11 dans `rapport-3.md`, au même format. Après
cette correction, un contrôle indépendant relira tout : n'ouvre pas de nouveau chantier hors de ces points.

## Décisions

1. **Une copie n'est jamais refusée.** C'est la CA3 acceptée par la DGFiP. Règle écrite : quand la ligne 26 d'une
   période change (une copie qui remplace une note, ou une note corrigée), la demande de cette période s'annule avec sa
   décision, gardées en historique (état `annulee`), et une nouvelle demande naît du nouveau montant, sans décision.
   Retire le refus en base ; la tâche `declaration.accuse_recu` passe toujours. Tests : une copie qui change la ligne
   26 d'une demande décidée passe, l'ancienne demande et sa décision restent lisibles et annulées, la nouvelle n'a pas
   de décision ; une copie qui garde le même montant garde la demande et sa décision.
2. et 4. **La décision dit la période de son report.** Règle écrite : la décision notée dit la période dont la CA3
   reprend la part refusée en la forme :
   - une période déjà notée, dont la ligne 27 la comprend ;
   - ou une période pas encore déclarée, dont la CA3 que PILIQI prépare la reprend sur sa ligne 22 ; si cette CA3 est
     préparée et pas encore télétransmise, la préparation revient à reprendre (l'accord donné tombe).
   - Jamais une période dont la CA3 est déposée ou copiée.
   - Par défaut, l'écran propose la première période pas encore déclarée ; la colonne de la période est obligatoire
     dès qu'une part refusée en la forme est positive.
   - La chaîne de la société et la ligne 22 du cabinet lisent cette seule période ; il n'y a plus de « première CA3
     préparée après la note » ni de lecture de l'instant de préparation.
   - Tests : ton exemple de 10.12-2 (mars noté le 18/04 avec 1 300 €, décision notée le 20/04 avec la période mars :
     aucun écart une fois la décision notée, avril sans la part) ; ton exemple de 10.12-4 (le cabinet a préparé mars le
     19/04, décision notée le 20/04 avec la période mars : la préparation de mars revient à reprendre et la reprend) ;
     une période déposée ou copiée choisie : refusée ; une autre société : refusée.
3. **Une liquidation attend ce dont elle dépend.** L'écriture de liquidation d'une période se génère une seule fois,
   quand chaque période d'avant est déclarée ou notée et que sa ligne 22 s'accorde à la chaîne (décisions de
   remboursement comprises) ; d'ici là, aucune écriture et aucune alerte d'écart, seulement l'« À faire » qui dit ce
   qui manque (la CA3 de tel mois à noter, une décision de remboursement à noter). Une fois générée, elle ne se
   recalcule jamais. Écris-le dans `rp6.md` et le plan, avec les tests de 10.12-3 (avril noté avant mars : avril en
   attente ; mars noté : l'écriture d'avril se génère, une seule fois).
5. **Les demandes portées par une note avec un cabinet lié.** Règle écrite : LP-68 rend au cabinet chaque demande de
   la société, télétransmise par lui ou notée, avec sa décision (période et montant de la demande, date de la
   décision, instant de sa note, parts et période de son report). Mets la ligne 1.7 et le texte à jour, avec les
   tests de lecture.
6. **Rythme de la CA3 d'un dossier.** Ajoute à `parametres_fiscaux_dossier` le rythme de la CA3 (mensuel ou
   trimestriel), daté et en ajout seul comme celui d'une société (`tva-exigible-et-regimes.md`, « Régime de TVA
   daté »), avec ses contrôles et ses tests, et réécris R21 avec lui.
7. **`dossiers_cabinet.date_creation`.** Elle est lue au répertoire Sirene à la création du dossier par le geste qui
   le crée, et relue à chaque relecture du répertoire pour ce dossier ; jamais copiée de la société cliente. Nomme le
   geste dans le plan, avec un test.
8. **La clé simple `saisi_par` : retire-la.** Le code ne garde rien qui n'existe que pour un compte de test. Mets
   l'inventaire attendu de `isolation.test.js` à jour avec le schéma, et dis-le dans ton compte rendu (c'est
   l'inventaire du schéma qui change, pas un test affaibli).

## Écarts 10.9

Les quatre sont confirmés : les déclarations annuelles portent une demande (cadence `annuelle`) ; l'état `annulee` ;
la lecture « sans cabinet lié » est remplacée par la période de report choisie (décision 2) ; LP-68 rend la date, l'instant
de la note et la période.

## Façon de travailler

Comme pour 4c : seulement dans la copie et dans `modules-etapes/` ; ni commit ni push ; ne touche ni `CLAUDE.md` ni
`.claude/` ; laisse `stash@{0}` ; mêmes contrôles à la fin.
