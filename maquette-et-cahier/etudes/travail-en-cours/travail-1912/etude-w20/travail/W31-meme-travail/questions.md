# Questions à l'éditeur (W31)

Ce fichier ne garde que les règles écrites par l'éditeur, sans marque, qui vont contre sa consigne : « même travail pour le cabinet lié et l'expert-comptable déclaré », « la société voit pareil avec ou sans comptable ».

La CA3 n'est plus une question : la consigne la tranche. Le comptable, cabinet lié ou expert-comptable déclaré, la prépare, et la page « TVA » est la même avec ou sans comptable ; ces lignes portent « (consigne de l'éditeur) ».

La copie `w31/regles-copie/` garde le texte de l'éditeur tant qu'il n'a pas répondu.

## Q2. La double authentification de l'expert-comptable déclaré

**Le fait.**
- La règle de l'éditeur rend la double authentification obligatoire « pour tout compte d'un cabinet » et la propose seulement aux autres comptes d'une société (`connexion-et-securite.md` l. 33). Or l'expert-comptable déclaré est un compte de la société.
- Exemple : Mme Durand travaille sur la comptabilité de la SARL Fleurs du Port avec son seul mot de passe. Un collaborateur de Cabinet A, qui fait le même travail, doit donner un code.

**Ce que propose Claude (option a, recommandée).**
- La double authentification est obligatoire aussi pour l'expert-comptable déclaré, dès sa première connexion. Le même accès a la même protection.
- Lignes à changer si l'éditeur choisit l'option a :
  - `cabinets.md` l. 15 ;
  - `connexion-et-securite.md` l. 33, 34.

**Option b.** La laisser proposée au déclaré et l'exiger seulement pour clôturer un exercice et produire le FEC, comme le dit aujourd'hui `cabinets.md` l. 15.

**Loi, pour finir.** Aucun texte cité aux règles n'impose la double authentification à l'un ou à l'autre. C'est un choix de sécurité.

**Réponse de l'éditeur : option a.** Écrite dans les règles (commit suivant 7ead8a06).
