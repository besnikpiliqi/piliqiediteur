---

## Lot W13g

Quatre points trouvés en passant (classement 23 à 26). Chacun ferait coder un état, un geste ou un texte faux. Le lot corrige sept pages à leur place et la galerie de la partie 24. **W13g n'est pas indépendant de W13c :** W13g-4 et W13g-5 attendent la fin de W13c (voir l'ordre de travail ci-dessous). Les autres points se font tout de suite.

Façons de ce lot (les sections communes ne les ont pas toutes) :
- **claude** (sources R13.3 et R24.1, N24.11) : comme dans « Façons ».
- **part** (E23.1 et E23.9 de `images-module-1d/`) : ces pages sont déjà les pages à part de deux écrans de la maquette unique. Elles se corrigent à leur place, comme claude :
  - chaque `<li>` de leur bande reste identique, octet pour octet, à sa place ;
  - les lignes données s'ajoutent à la fin ;
  - leur page d'origine, `images-module-23/E23.1-fiche-facture-paiement-en-attente.html` ou `images-module-23/E23.9-a-faire-etablissement-proprietaire.html`, ne change pas.
- **copie** (les deux pages R de `images-module-1d/`) : chacune est aujourd'hui identique, octet pour octet, à sa source (`cmp`, 20/12/2026). Elle ne se corrige jamais à la main.
  1. Avant de toucher la source, vérifie avec `cmp` que la copie lui est encore identique. Sinon, ne touche ni à la source ni à la copie, et dis-le.
  2. Une fois la source finie, recopie-la sur la copie (`cp`).
  3. Vérifie de nouveau avec `cmp`.
  4. Capture les quatre images de la copie.

Ordre de travail du lot (à la place de celui des sections communes) :
1. W13g-1 : la source R13.3, puis sa copie ; la source R24.1, puis sa copie.
2. W13g-2 et W13g-3 : E23.1 et E23.9.
3. W13g-4 : N24.11, seulement une fois W13c fini, car W13c-1 recopie le bloc « Votre formule » de cette page.
   - Avant de la toucher, vérifie que `images-module-13/N13.5-invitation-du-cabinet.html` existe avec ses quatre images, et que `images-module-1d/LISEZMOI-ECH-W13c.md` existe.
   - Sinon, laisse N24.11 et la galerie 24 telles quelles, finis le reste du lot et dis-le.
4. W13g-5 : la galerie 24, après N24.11.
5. Captures, un appel par dossier, depuis EC :
   - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W13g images-module-13 R13.3-inviter-sur-piliqi`
   - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W13g images-module-24 R24.1-inviter-sur-piliqi-qui-paie N24.11-societe-invitee-par-son-cabinet`
   - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W13g images-module-1d images-module-13-R13.3-inviter-sur-piliqi images-module-24-R24.1-inviter-sur-piliqi-qui-paie images-module-23-E23.1-fiche-facture-paiement-en-attente images-module-23-E23.9-a-faire-etablissement-proprietaire`
   - Une alerte « contraste » sur une source ou sur sa copie se corrige sur la source. Recopie ensuite la source sur la copie, puis recapture les deux.
6. LISEZMOI : `images-module-1d/LISEZMOI-ECH-W13g.md`, huit lignes. Dans la colonne « Façon » : claude, copie, part ou galerie.
7. Vérifications de la section « Porte », avec, en plus :
   - chaque copie identique à sa source (`cmp`) ;
   - les deux pages d'origine de `images-module-23/` inchangées (`git diff --quiet` sur chacune) ;
   - pour une page « part », les lignes d'avant toutes là, dans leur ordre.

### W13g-1 · Fenêtre « Inviter sur PILIQI » : mot de passe et activités

- Page corrigée : `images-module-13/R13.3-inviter-sur-piliqi.html`
- Page corrigée : `images-module-1d/images-module-13-R13.3-inviter-sur-piliqi.html`
- Page corrigée : `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html`
- Page corrigée : `images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html`
- Façon :
  - claude pour les deux sources, `images-module-13/R13.3-inviter-sur-piliqi.html` et `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html` ;
  - copie pour les deux pages de `images-module-1d/`, chacune recopiée de sa source finie.
- Compte : Claire D., propriétaire du cabinet (sa qualité « Signataire » s'affiche sous son nom), comme les pages.
- Écran : les mêmes changements sur les deux sources, chacun écrit dans la syntaxe de sa page (R24.1 ferme ses balises vides par `/>`).
  - « Activités à cocher pour chaque établissement » :
    - `<span>Vente de produits de boulangerie</span>` → `<span>Revente d’articles</span>` (case cochée, comme avant) ;
    - `<span>Restauration sur place</span>` → `<span>Restauration</span>` (case non cochée, comme avant).
  - Nouveau champ, juste après celui de l'adresse e-mail (après son aide « L’invitation lui est envoyée ; la création du compte du client lui revient. ») et avant le pied de la fenêtre :
    `<div class="champ"><label class="champ__libelle" for="inv-mdp">Votre mot de passe</label><div class="champ__rangee"><input class="champ__saisie" id="inv-mdp" type="password" value="••••••••••"><button type="button" class="champ__oeil" aria-label="Afficher le mot de passe">…</button></div><p class="champ__aide">Le vôtre, redemandé pour envoyer l’invitation : le client choisit le sien en l’acceptant.</p></div>`
    - Le `…` est l'icône de l'œil du bouton `champ__oeil` de `images-module-1d/images-module-2-T8-transmission-proposer.html`, à recopier telle quelle.
    - Les règles `.champ__rangee` et `.champ__oeil` sont déjà dans la CSS des deux pages.
  - Rien d'autre ne change : SIREN, établissements, adresse e-mail, « Annuler », « Envoyer l’invitation », et sur R24.1 la phrase sur l'abonnement du client.
- Bande de `images-module-13/R13.3-inviter-sur-piliqi.html`, à la fin :
  1. `<li><b>Ajout</b> · champ « Votre mot de passe » avant « Envoyer l’invitation » : le propriétaire du cabinet invite en redonnant son mot de passe ; le client choisit le sien en acceptant l’invitation. La ligne d’avant qui retirait le mot de passe de la fenêtre ne vaut plus (cabinets.md l. 44 ; cabinets.md l. 48).</li>`
  2. `<li><b>Changé</b> · « Vente de produits de boulangerie » → « Revente d’articles » ; « Restauration sur place » → « Restauration » : les activités se cochent parmi les six cases de PILIQI (activites-et-limites.md l. 27 ; activites-et-limites.md l. 28 ; activites-et-limites.md l. 30 ; cabinets.md l. 48).</li>`
- Bande de `images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html`, à la fin :
  1. `<li><b>Ajout</b> · champ « Votre mot de passe » avant « Envoyer l’invitation » : le propriétaire du cabinet invite en redonnant son mot de passe ; le client choisit le sien en acceptant l’invitation (cabinets.md l. 44 ; cabinets.md l. 48).</li>`
  2. La ligne 2 de R13.3, telle quelle.
- Ces deux pages ne changent pas :
  - `images-module-13/R13.3-inviter-limite-du-jour.html` : un état refusé, qui ne montre que le message et l'adresse ;
  - `images-module-13/index.html` : la galerie appartient au lot W13c.

### W13g-2 · Paiement en ligne en attente : la carte, jamais la banque

- Page corrigée : `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-attente.html`
- Façon : part.
- Compte : H. Perrin, responsable de l'établissement Montreuil · Croix-de-Chavaux (SAS Mobile Express), comme la page.
- Écran : dans « Passages à la page de Stripe », la rangée du 02/12/2027 à 14:05 change : `<td>Depuis sa banque</td>` → `<td>Carte</td>`. L'état « En attente de confirmation » et le reste de la page ne changent pas.
- Bande, à la fin :
  1. `<li><b>Changé</b> · passage du 02/12/2027 à 14:05 : « Depuis sa banque » → « Carte » ; il reste en attente de confirmation, et la facture reste due (integrations-et-paiement-en-ligne.md l. 40 ; integrations-et-paiement-en-ligne.md l. 41).</li>`

### W13g-3 · « À faire » du propriétaire dans un établissement : pas de « Reconnecter »

- Page corrigée : `images-module-1d/images-module-23-E23.9-a-faire-etablissement-proprietaire.html`
- Façon : part.
- Compte : S. Haddad, propriétaire de SAS Mobile Express, dans l'établissement Montreuil · Croix-de-Chavaux, comme la page.
- Écran :
  - Partie « À faire », bloc des entrées du paiement en ligne (`<div class="ajout ajout--sans-marge" data-etiquette="Ajout">`) : retire la dernière entrée, `<li class="orange">…</li>`, en entier. C'est celle du groupe « Paiement en ligne », avec la phrase « Compte de paiement en ligne de Mobile Express · Montreuil · Croix-de-Chavaux : à reconnecter. » et le bouton « Reconnecter ». Les trois autres entrées du bloc restent.
  - Filtres : `Tout<span class="n">13</span>` → `Tout<span class="n">12</span>` ; `En attente<span class="n">8</span>` → `En attente<span class="n">7</span>`. « Urgent » (2) et « Pour information » (3) ne changent pas.
  - Rien ne remplace cette entrée dans l'établissement. Elle est déjà dessinée dans l'« À faire » de l'espace de la société, avec la phrase de la règle et « Ouvrir » (`images-module-1d/images-module-23-E23.9-a-faire-societe.html`). Cette page ne change pas.
- Bande, à la fin :
  1. `<li><b>Retiré</b> · l’entrée « Compte de paiement en ligne de Mobile Express · Montreuil · Croix-de-Chavaux : à reconnecter. » et son bouton « Reconnecter ». Le propriétaire reconnecte le compte Stripe dans Intégrations, dans l’espace de la société seulement, et une entrée de cette liste porte le bouton de son geste. L’entrée du compte à reconnecter, avec sa phrase, est dans la liste de l’espace de la société (images-module-23-E23.9-a-faire-societe) ; rien ne la remplace dans l’établissement. La ligne d’avant qui l’ajoutait ne vaut plus (integrations-et-paiement-en-ligne.md l. 23 ; integrations-et-paiement-en-ligne.md l. 27 ; tableau-de-bord.md l. 17 ; tableau-de-bord.md l. 58).</li>`
  2. `<li><b>Données fixes</b> · compteurs du filtre : « Tout » 12, « Urgent » 2, « En attente » 7, « Pour information » 3.</li>`

### W13g-4 · Premières étapes d'une société invitée : validée, sans courrier

- Page corrigée : `images-module-24/N24.11-societe-invitee-par-son-cabinet.html`
- Façon : claude. Seulement après la fin de W13c (voir l'ordre de travail du lot).
- Compte : le propriétaire de SAS Boulangerie des Quais (SIREN 004 981 270), invitée par Cabinet Exemple, comme la page.
- Données : invitation envoyée le 03/12/2027 à 09:41 et acceptée le 06/12/2027, comme sur les écrans N13.5 de W13c.
- Écran :
  - Bandeau `<div class="bandeau bandeau--gris">`, qui reste gris :
    - icône : le chemin `M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z` (une horloge) → `M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z` (une coche dans un cercle) ;
    - titre : « Votre société attend le code de son courrier recommandé » → « Votre société est validée » ;
    - texte : « Vous la configurez dès maintenant : identité, établissements, équipe, catalogue. Aucune vente, facture, avoir, paiement, devis numéroté, PDF de document ni e-mail à un client n’est possible avant la validation. » → « Vous avez accepté l’invitation de Cabinet Exemple le 06/12/2027 : votre société est validée, sans courrier recommandé. »
  - Étapes :
    - 1re étape (faite) :
      - « Inscription confirmée » → « Invitation acceptée » ;
      - son détail « Boulangerie des Quais · 2 établissements, invitée par Cabinet Exemple, le 03/12/2027 à 09:41 » → « Boulangerie des Quais · 2 établissements, invitée par Cabinet Exemple le 03/12/2027 à 09:41, acceptée le 06/12/2027 ».
    - 2e étape (faite) :
      - « Courrier recommandé envoyé » → « Société validée » ;
      - son détail « Au représentant légal, à l’adresse officielle du siège, le 03/12/2027 » → « Sans courrier : l’invitation de Cabinet Exemple en est la preuve, le 06/12/2027 ».
    - 3e étape : retire en entier l'étape `<li class="etape-demarrage etape-demarrage--en-cours">`, c'est-à-dire « Saisir le code du courrier », son détail « Il valide la société : valable jusqu’au 02/01/2028 » et son bouton « Saisir le code ».
    - « Vérifier vos établissements », « Créer votre équipe » et « Choisir le régime de TVA de la société » ne changent pas.
  - Bloc « Votre formule » : retire-le en entier, avec le `<div class="ajout ajout--sans-marge" data-etiquette="Nouvel écran">` qui l'entoure. Il contient :
    - formules, cases, paiement, factures et établissements ;
    - « Comptes 1 sur 3 compris » ;
    - prix, conditions et notes ;
    - « Enregistrer ».
  - `<title>` : inchangé.
- Bande, à la fin :
  1. `<li><b>Changé</b> · « Votre société attend le code de son courrier recommandé » → « Votre société est validée » : une société invitée par son cabinet naît validée, sans courrier ni QR code, quand la personne accepte l’invitation ; le courrier recommandé ne sert qu’aux sociétés qui s’inscrivent elles-mêmes (cabinets.md l. 50 ; comptes-et-equipe.md l. 30 ; inscription-et-verification.md l. 38).</li>`
  2. `<li><b>Changé</b> · « Inscription confirmée » → « Invitation acceptée » ; « Courrier recommandé envoyé » → « Société validée » (cabinets.md l. 50).</li>`
  3. `<li><b>Retiré</b> · l’étape « Saisir le code du courrier » et son bouton « Saisir le code » : une société invitée n’a aucun code à saisir (cabinets.md l. 50 ; inscription-et-verification.md l. 38).</li>`
  4. `<li><b>Retiré</b> · le bloc « Votre formule ». La personne choisit sa formule sur la page de l’invitation, avant d’accepter (N13.5), et l’acceptation valide la société et commence l’abonnement ; ensuite, la formule ne change que par « Changer votre formule et vos options ». « Votre choix se change jusqu’à la validation », « Rien n’est facturé avant la validation » et « Enregistrer » n’ont plus d’objet. « Comptes 1 sur 3 compris » non plus : il comptait le propriétaire, alors que les comptes compris s’ajoutent au sien. abonnements-formules.md l. 42 place encore ce choix aux premières étapes : QW13-6, option a (cabinets.md l. 50 ; cabinets.md l. 52 ; abonnements-formules.md l. 28 ; abonnements-formules.md l. 42 ; abonnements-formules.md l. 19).</li>`
  5. `<li><b>Données fixes</b> · invitation envoyée le 03/12/2027 à 09:41, acceptée le 06/12/2027, comme sur les écrans N13.5.</li>`

### W13g-5 · Galerie de la partie 24

- Galerie : `images-module-24/index.html`
- Après W13g-4. Le chapeau, le sommaire et les nombres ne changent pas : le lot n'a aucune page nouvelle.
- Titre `<h3 id="sec-N-N24.11">` : « rempli et pour une société invitée par son cabinet. » → « rempli, et les premières étapes d’une société invitée par son cabinet, validée sans courrier. »
- Carte `N24.11-societe-invitee-par-son-cabinet`, phrase : « Les premières étapes d’une société invitée par son cabinet : la Complète choisie d’office. » → « Les premières étapes d’une société invitée par son cabinet, validée dès son acceptation, sans courrier ; sa formule se choisit sur la page de l’invitation. »
- Les images de la carte gardent leurs noms : elles se recapturent avec la page.

