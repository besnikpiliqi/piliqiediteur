# Le cabinet et l'expert-comptable déclaré : même travail, mêmes données

Règles commitées : 7ead8a06 (40 fichiers de règles, 232 lignes changées en place, rien inséré au milieu, chaque fichier sous 40 000 caractères).

## Ce qui est maintenant écrit dans les règles

- **Une seule comptabilité, celle de la société.** Le cabinet lié et l'expert-comptable déclaré travaillent dans les mêmes tables, sur les mêmes écrans. Seul le compte qui écrit change.
- **La société voit pareil, avec ou sans comptable.** Ce qu'elle voit dépend seulement de ses fonctions et des autorisations de ses comptes. Un comptable change seulement qui saisit et qui clôture.
- **Quand un comptable part,** tout reste dans la société, identique. Le suivant, qu'il soit cabinet ou expert-comptable déclaré, voit et reprend tout, y compris le travail de celui d'avant.
- **Quand un expert-comptable déclaré arrive ensuite comme cabinet dans PILIQI,** il rattache simplement son client. Rien ne se copie et rien ne se ferme : chaque ligne garde son auteur.
- **« Mon cabinet » devient « Mon expert-comptable » :** la même page pour les deux. « Tenue par mon cabinet » devient « Tenue par mon expert-comptable », ouverte aux deux.
- **Les deux seules différences :**
  - le cabinet lié peut télétransmettre la CA3, au titre du mandat d'un signataire vérifié ;
  - le cabinet garde ses outils internes, que la société ne voit pas : équipe, rôles, temps passé, honoraires, vigilance, méthodes, révision et visas, échéancier, accueil.

## Les tables : de 291 à 280

| Table | Devient | Pourquoi |
|---|---|---|
| fils_declaration | fondue dans fils_messages | même échange, une seule table pour les deux comptables |
| messages_declaration | fondue dans messages | même raison |
| demandes_declaration | fondue dans demandes_documents | même raison |
| questions_dossier_declaration | fondue dans questions_dossier | même raison |
| comptes_bancaires_dossier | retirée | une seule banque, celle de la société |
| operations_bancaires_dossier | retirée | même raison |
| soldes_comptes_dossier_jour | retirée | un seul solde, celui de la société |
| propositions_ecriture | retirée | les écritures générées sont déjà le livre-journal ; une vente ne compte pas deux fois |
| parametres_fiscaux_dossier | retirée | les réglages fiscaux sont ceux de la société |
| ca3_societe | fondue dans declarations_fiscales | une seule CA3 par période, sans copie |
| estimations_is_societe | fondue dans estimations_is | une seule estimation, sans copie |

Autres changements :
- 22 tables de comptabilité, plus les formalités, passent du dossier du cabinet à la société.
- 6 tables d'échanges passent dans la société, chaque ligne portant le lien de son comptable.
- 32 tables restent au cabinet, comme outils internes.

Ce compte ne contient pas les tables encore à créer pour la société : comptes annuels, liasses, bilans d'ouverture, pièces internes, documentation. Elles se comptent au tri de toutes les tables, qui vient ensuite.

## Une seule question pour vous

**Q2. Le code en plus du mot de passe (double vérification) pour l'expert-comptable déclaré.**

Aujourd'hui, ce code est obligatoire pour chaque compte d'un cabinet. Pour l'expert-comptable déclaré, il est seulement proposé.

Exemple : Mme Durand, expert-comptable déclaré, travaille sur la comptabilité de sa cliente avec son seul mot de passe. Un collaborateur d'un cabinet, qui fait exactement le même travail, doit en plus donner un code.

- **Option a, que je recommande :** le code devient obligatoire aussi pour l'expert-comptable déclaré. Même accès, même protection.
- **Option b :** il reste seulement proposé, et n'est exigé que pour clôturer un exercice et produire le FEC.

Tant que vous n'avez pas répondu, la règle reste telle que vous l'avez écrite (option b).
