# W27 · La caisse en option : étude des règles

Étude seule : aucun fichier de règles n'est changé. Chaque changement proposé est dans `etude-regles.json` (fichier, ligne, texte actuel entier, texte nouveau entier, raison). Aucune ligne existante ne bouge : les changements se font dans la ligne, et les règles nouvelles s'ajoutent en fin de fichier.

Relevé : 414 lignes des règles parlent de caisse, de ticket, d'espèces, de comptoir, de « Sur place », de dépôt de garantie, de détaxe ou de tables. 375 sont relues et gardées telles quelles (section 5, chacune avec sa raison) ; 57 lignes sont changées dans la ligne (section 4, quelques-unes hors du relevé) ; 20 lignes s'ajoutent en fin de fichier (section 3). Contrôle : 0 erreur, chaque morceau changé trouvé une seule fois dans sa ligne, aucune autre ligne déplacée.

## 1. L'idée en bref

- « Caisse » veut dire deux choses dans les règles d'aujourd'hui :
  - la **caisse au comptoir** : écran « Caisse », tickets, caisses personnelles, fond de caisse, comptage, ventes en attente, tables et addition, ticket de 80 mm, « Ma caisse » et « Les caisses » ;
  - la **caisse sécurisée** : registre signé et ses six suites, journal des événements, clôture du jour et son ticket Z, clôtures du mois et de l'exercice, grands totaux, archives, attestation, base de l'e-reporting.
- L'option payante est **la caisse au comptoir seule**. Elle est désactivée à la création de chaque établissement, proposée à la validation, et coûte 20 € HT par mois et par établissement où elle est active.
- La **caisse sécurisée reste dans tout établissement**, gratuite, avec ou sans caisse au comptoir, cabinet compris. Sans elle, PILIQI perdrait l'e-reporting, qui part de la clôture du jour, et l'attestation.
- Un **cabinet d'expertise comptable n'a jamais de caisse au comptoir** : rien ne la lui propose, et la base la refuse. Son établissement de facturation garde la caisse sécurisée de ses factures d'honoraires. Le choix de ses écrans revient à W28.
- Pour éviter toute confusion, le mot « activer / désactiver » désigne l'option ; « ouvrir / fermer ma caisse » reste la caisse personnelle.

## 2. Ce que dit la loi

Source relue : BOFiP, BOI-TVA-DECLA-30-10-30 (fichier `sources/bofip-10691.txt` de W27).

- § 1 : l'obligation vise l'assujetti qui vend à des particuliers et enregistre leurs paiements au moyen d'un logiciel ou d'un système de caisse ; elle « ne crée pas d'obligation de s'équiper d'un logiciel ou système de caisse ».
- § 30 : un logiciel ou système de caisse est un système qui mémorise et enregistre, en dehors de la comptabilité, les paiements reçus pour une vente.
- § 40 : un logiciel de gestion ou de facturation qui suit les paiements des particuliers est dans le champ ; dans un logiciel à plusieurs fonctions, seule la fonction d'encaissement doit être sécurisée.
- La loi n'oblige donc personne à avoir une caisse au comptoir ; elle oblige à sécuriser les paiements de particuliers qu'on enregistre, factures comprises.
- § 170 : clôtures du jour, du mois et de l'année obligatoires ; une remarque admet qu'un logiciel de facturation qui a une fonction de caisse s'en passe s'il donne, en cas de contrôle, le chiffre d'affaires d'une période. PILIQI garde quand même la clôture du jour, qui porte l'e-reporting (question Q1).
- Les espèces ont cours légal et ne se refusent pas (code pénal, R. 642-3). Un établissement sans caisse au comptoir doit donc pouvoir noter un paiement en espèces (question Q3).
- Ces textes sont ajoutés à `lois-a-relire.md` (W27-1), à relire avant le lot qui code l'option.

## 3. Règles nouvelles (ajoutées en fin de fichier)

### caisse-et-clotures.md

```
- Caisse en option (voir aussi « Abonnements · formules », « Caisse en option ») :
  - La caisse au comptoir est une option de chaque établissement d'une société « Entreprise », désactivée à sa création et proposée à la validation (décision de l'éditeur, précisée par Claude, option recommandée) : écran « Caisse », tickets, caisses personnelles, fond de caisse et comptage, ventes en attente, tables et addition, « Mettre sur la chambre », remise du ticket et ticket de 80 mm, « Retrouver un ticket », « Ma caisse » et « Les caisses », bouton de la clôture du jour, bons d'avoir et détaxe, qui ne portent que sur des tickets.
  - Sans caisse active, l'établissement garde, sans rien payer de plus, la caisse sécurisée : registre signé et ses six suites, journal des événements, clôture du jour faite d'elle-même à son minuit et son ticket Z, clôtures du mois et de l'exercice, grands totaux, archives, attestation et e-reporting, toute facture payée par un particulier y passant (BOI-TVA-DECLA-30-10-30, § 1, 30 et 40) ; ses menus les nomment « Registre sécurisé » et « Clôtures » (décision de Claude, option recommandée).
  - Un cabinet d'expertise comptable n'a jamais de caisse au comptoir : rien ne la lui propose, ni à sa validation, ni dans ses établissements, ni dans ses options, et la base refuse toute période de caisse d'un établissement d'un cabinet ; son établissement de facturation tient la caisse sécurisée sans elle (décision de l'éditeur).
  - La caisse s'active par périodes datées, table d'un établissement en ajout seul (début, fin, qui active, qui désactive), une seule ouverte à la fois, ce que la base garantit, comme elle refuse une période avant la validation de la société ou dans un établissement cédé (décision de Claude, option recommandée).
  - Proposition, qui ne bloque jamais rien (décision de l'éditeur, précisée par Claude, option recommandée) : à la validation, l'écran « Votre abonnement commence », ou la page de l'invitation d'un cabinet pour une société invitée, montre une case « Caisse au comptoir » non cochée par établissement ouvert, avec son prix ; à la création ou à la réouverture d'un établissement d'une société validée, le contrôle au répertoire Sirene concluant, l'étape « Votre vente » montre la même case.
  - Tant qu'elle n'est pas cochée, l'« À faire » de l'espace de la société dit une fois « [Établissement] n'a pas de caisse : activez-la si vous vendez au comptoir. », que « Pas de caisse ici » retire, et, pour un établissement « Restauration », que les tables et l'addition demandent la caisse ; la cloche n'en dit rien (décision de Claude, option recommandée).
  - Le propriétaire seul l'active et la désactive, sur ces écrans, sur la fiche de l'établissement dans l'espace de la société ou dans « Changer votre formule et vos options », avec les gardes d'une option (voir « Abonnements · formules », « Changer la formule ») : double authentification redemandée, jamais depuis un poste reconnu, jeton, journal d'audit de la société, journal des événements de l'établissement et e-mail au propriétaire ; un administrateur lit la proposition sans case, « Seul le propriétaire active la caisse. » ; dans une société ou un établissement en lecture seule, l'activer est refusé, la désactiver reste permis (décision de Claude, option recommandée).
  - L'activation prend effet aussitôt ; la désactivation à la fin du jour, au calendrier de l'établissement, après sa clôture du jour, qui ferme les caisses personnelles et abandonne paniers et tables, et elle s'annule jusque-là ; le jour compte dans les deux cas (décision de Claude, option recommandée).
  - Désactivée, la caisse n'efface rien : relevés, tickets, clôtures, comptages et journaux se lisent et se téléchargent dix ans, « Les caisses » restant en lecture ; un ticket se transforme en facture, reçoit son avoir, se paie ou se contre-passe s'il reste dû et se réimprime depuis sa fiche ; le visa d'un bordereau de détaxe et son remboursement se notent encore ; un bon d'avoir garde son crédit, imputé sur une facture de l'établissement ou remboursé ; chacun de ces mouvements en espèces va dans « Hors des caisses » ; réactivée, la caisse reprend le même registre, les mêmes séries et les mêmes grands totaux (décision de Claude, option recommandée).
  - Pendant la fermeture d'un établissement, sa caisse garde son état sans qu'aucun jour ne compte ; elle se désactive pour toujours à sa cession (décision de Claude, option recommandée).
  - Sans caisse active : aucun ticket, les ventes sont des factures, « Sur place » et « À emporter » compris ; la journée se clôt d'elle-même à minuit, sans bouton ; « Je vends moi-même ici » et les autorisations de vente valent pour les factures et leurs paiements, sans caisse personnelle ; tout mouvement en espèces (paiement, acompte, remboursement, dépôt de garantie reçu ou rendu, paiement d'un rachat, règlement d'un déposant) se note depuis sa fiche, sous ses plafonds, au nom de qui le note, et va dans « Hors des caisses » de la clôture du jour ; une route de la caisse rend « La caisse au comptoir n'est pas activée dans cet établissement. », le propriétaire y lisant aussi « Activer la caisse », qui mène à l'espace de la société, et, dans un établissement d'un cabinet, « Page introuvable. » (décision de Claude, option recommandée).
```

### abonnements-formules.md

```
- Caisse en option (décision de l'éditeur, précisée par Claude, option recommandée) : la caisse au comptoir d'un établissement (voir « Caisse et clôtures », « Caisse en option ») coûte 20 € HT par mois, au même prix dans chaque formule, aucune n'étant comprise, l'établissement compris payant la sienne comme les autres ; elle se compte par jour comme un établissement en plus (voir « Abonnements », « Jour compté ») ; à l'année, le plus grand nombre de caisses actives atteint se paie douze mois, moins 15 %, une activation au-delà faisant le jour même la facture d'une hausse, et aucune désactivation ne se rembourse ; ses prix se gardent comme ceux des autres options ; sans caisse active, chaque vente est une facture, comptée comme toute facture (ci-dessus, « Factures comptées ») ; un cabinet d'expertise comptable ne la voit jamais.
  - Écrans (décision de l'éditeur, précisée par Claude, option recommandée) : « Changer votre formule et vos options » liste les établissements ouverts, chacun avec son interrupteur « Caisse au comptoir » et son prix, puis le total ; les premières étapes et la page « Vérification » en disent le prix, sans choix : « Vous choisirez à la validation les établissements qui ont une caisse. » ; la page publique des formules, qui ne fait que montrer, ajoute à « Vos options » « Des caisses au comptoir », un nombre de 0 au nombre d'établissements choisi, 0 par défaut, compté dans le total de chaque formule sans rien envoyer, et à son tableau la ligne « Caisse au comptoir, par établissement : 20,00 € HT par mois » ; « Dans chaque formule » y dit « Caisse sécurisée et clôture du jour, avec ou sans caisse au comptoir » au lieu de « Autant de caisses que vous voulez », et sa partie « Cabinets » qu'un cabinet n'a pas de caisse.
```

### demonstration.md

```
- La démonstration montre un établissement avec caisse au comptoir et un établissement sans caisse, chacun avec son menu, et la page publique des formules son option « Caisse au comptoir » (voir « Abonnements · formules », « Caisse en option ») (décision de Claude, option recommandée).
```

### isolation-espace-de-la-societe.md

```
  - Dans l'espace de la société, pour le propriétaire et l'administrateur qui a accès à tous les établissements : l'état de la caisse au comptoir de chaque établissement de sa portée (active ou non, depuis quand, désactivation à venir), lu dans les périodes de caisse par une requête filtrée par la société et ces établissements, pour la liste et la fiche des établissements, « Changer votre formule et vos options », la proposition de la validation et l'« À faire » ; seul le propriétaire écrit une période, dans le contexte de l'établissement visé, relu dans la société active avant l'écriture (voir « Caisse et clôtures », « Caisse en option ») (décision de Claude, option recommandée).
```

### lois-a-relire.md

```

### Caisse en option (lot qui la code)

- **W27-1** · BOI-TVA-DECLA-30-10-30, § 1, 30, 40 et 170 (BOFiP), avec le CIBS, art. L. 216-40, et le CGI, art. 286, I, 3° bis : un logiciel de facturation qui enregistre les paiements de particuliers est un système de caisse, avec ou sans caisse au comptoir, et la tolérance sur les clôtures. Règle : `caisse-et-clotures.md`, « Caisse en option ».
```

Marques : chaque règle porte la sienne. « Décision de l'éditeur » : le cabinet sans caisse. « Décision de l'éditeur, précisée par Claude, option recommandée » : la caisse désactivée à la création et proposée à la validation, son prix de 20 € HT et l'option des formules, sur la page publique comme dans l'espace de la société. « Décision de Claude, option recommandée » : tout le reste (couche légale gardée, table des périodes, « À faire », qui active, dates d'effet, ce que garde la désactivation, fermeture et cession, ventes sans caisse, démonstration, lecture hors portée).

## 4. Lignes changées dans la ligne

Chaque ligne garde son numéro. « Avant » et « Après » ne montrent que le morceau qui change ; le texte entier est dans le JSON.

### abonnements-formules.md

- **Ligne 20** · début : « - Dans chaque formule : tout ce que la page des formules range « dans chaque formule » (vendre, relances compr… »
  - Avant : « encaisser, acheter et stocker »
  - Après : « encaisser (la caisse au comptoir en option, ci-dessous, « Caisse en option »), acheter et stocker »
  - Raison : La caisse au comptoir n'est plus « dans chaque formule » : c'est une option payante.

- **Ligne 27** · début : « - Un cabinet d'expertise comptable choisit l'une des quatre formules ; l'espace du cabinet est dans chaque for… »
  - Avant : « Un cabinet d'expertise comptable choisit l'une des quatre formules ; »
  - Après : « Un cabinet d'expertise comptable choisit l'une des quatre formules, sans jamais l'option « Caisse au comptoir » ; »
  - Raison : Un cabinet n'a jamais de caisse (demande de l'éditeur).

- **Ligne 33** · début : « - Options, au même prix dans chaque formule : chaque établissement ouvert en plus de celui compris, 20 € HT pa… »
  - Avant : « chaque compte en plus des comptes compris, 5 € HT par mois ; »
  - Après : « chaque compte en plus des comptes compris, 5 € HT par mois ; la caisse au comptoir de chaque établissement où elle est active, 20 € HT par mois, aucune n'étant comprise (ci-dessous, « Caisse en option ») ; »
  - Raison : Nouvelle option demandée par l'éditeur, au même prix dans chaque formule.

- **Ligne 35** · début : « - Forfait : la formule, les établissements, les comptes et le nombre de factures choisis se paient chaque mois… »
  - Avant : « Forfait : la formule, les établissements, les comptes et le nombre de factures choisis »
  - Après : « Forfait : la formule, les établissements, les caisses actives, les comptes et le nombre de factures choisis »
  - Raison : Les caisses entrent dans le forfait et dans sa remise de 15 % à l'année.

- **Ligne 42** · début : « - Le propriétaire choisit aux premières étapes la formule, le paiement et le nombre de factures, la Simple, « … »
  - Avant : « baisser prend effet, chaque mois, le 1er du mois suivant »
  - Après : « baisser prend effet, chaque mois, le 1er du mois suivant, hors la désactivation d'une caisse au comptoir, à la fin de son jour (ci-dessous, « Caisse en option ») »
  - Raison : La caisse se compte par jour, comme un établissement en plus : sa désactivation ne suit pas la règle du 1er du mois.

- **Ligne 51** · début : « - À l'année, l'abonnement paie pour l'année le plus grand nombre de comptes en plus et d'établissements en plu… »
  - Avant : « le plus grand nombre de comptes en plus et d'établissements en plus atteint : un compte créé ou un établissement ouvert qui ne dépasse pas ce nombre »
  - Après : « le plus grand nombre de comptes en plus, d'établissements en plus et de caisses actives atteint : un compte créé, un établissement ouvert ou une caisse activée qui ne dépasse pas ce nombre »
  - Raison : À l'année, les caisses se paient comme les établissements en plus : le plus grand nombre atteint.

- **Ligne 52** · début : « - À l'année, rien n'est remboursé quand la société baisse, résilie, ferme un établissement, retire un compte o… »
  - Avant : « ferme un établissement, retire un compte »
  - Après : « ferme un établissement, désactive une caisse, retire un compte »
  - Raison : Désactiver une caisse payée à l'année ne rembourse rien.

### abonnements.md

- **Ligne 20** · début : « - Étape 12 de la feuille de route : une société non validée n'est jamais facturée ; chaque mois, un établissem… »
  - Avant : « s'arrêtant à sa fermeture et reprenant à sa réouverture ; »
  - Après : « s'arrêtant à sa fermeture et reprenant à sa réouverture ; chaque caisse active se paie de même d'après ses périodes (voir « Abonnements · formules », « Caisse en option ») ; »
  - Raison : L'étape 12 compte aussi les caisses.

- **Ligne 27** · début : « - pour un établissement en plus, un jour compte quand il a été dans une période d'activité à un moment quelcon… »
  - Avant : « et que ni la société ni lui ne sont suspendus ce jour-là, quel que soit le motif ; »
  - Après : « et que ni la société ni lui ne sont suspendus ce jour-là, quel que soit le motif ; pour la caisse d'un établissement, un jour compte de même quand elle a été active à un moment de ce jour, l'établissement dans une période d'activité (décision de l'éditeur, précisée par Claude, option recommandée) ; »
  - Raison : Compte par jour, comme un établissement en plus (consigne de l'éditeur).

- **Ligne 30** · début : « - chaque mois, chaque ligne du forfait d'un mois incomplet (validation, établissement ou compte ajouté ou arrê… »
  - Avant : « (validation, établissement ou compte ajouté ou arrêté, »
  - Après : « (validation, établissement, caisse au comptoir ou compte ajouté ou arrêté, »
  - Raison : Une caisse activée ou désactivée en cours de mois se paie au prorata de ses jours.

- **Ligne 31** · début : « - suspension par l'éditeur, de la société ou d'un seul établissement (voir « Administration de l'éditeur ») : … »
  - Avant : « (ligne d'un établissement en plus, ou part de la formule »
  - Après : « (ligne d'un établissement en plus, ligne de sa caisse au comptoir, ou part de la formule »
  - Raison : Les jours d'une caisse d'un établissement suspendu sans faute se remboursent comme ceux de l'établissement.

- **Ligne 33** · début : « - L'abonnement commence à la validation, après l'écran « Votre abonnement commence », qui en montre la formule… »
  - Avant : « les établissements et les comptes comptés dès ce jour »
  - Après : « les établissements, les caisses et les comptes comptés dès ce jour »
  - Raison : L'écran « Votre abonnement commence » est l'endroit où la caisse se propose à la validation.

- **Ligne 34** · début : « - Avant la validation, la page « Vérification » dit : « Rien n'est facturé avant la validation de votre sociét… »
  - Avant : « « À l'année, l'abonnement paie ») »
  - Après : « « À l'année, l'abonnement paie ») ; elle dit aussi le prix de sa caisse au comptoir, si le propriétaire l'active (« Caisse au comptoir : 20 € HT par mois, si vous l'activez ») »
  - Raison : La création d'un établissement dit déjà ce qu'il coûtera ; elle dit aussi le prix de la caisse.

- **Ligne 45** · début : « - Une ligne par prix : la formule, avec chaque établissement compris du mois nommé, avec ses jours ; chaque ét… »
  - Avant : « chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; »
  - Après : « chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; chaque caisse active (son établissement nommé, nom et code figés, du … au …, « n jours sur N ») ; »
  - Raison : La facture de PILIQI porte une ligne par caisse.

- **Ligne 51** · début : « - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement, lu sur sa fiche à l… »
  - Avant : « TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement »
  - Après : « TVA : la ligne de chaque établissement en plus et celle de chaque caisse prennent le territoire de leur établissement »
  - Raison : Le service de la caisse est fourni à l'établissement : sa TVA suit son territoire (CGI, art. 259, 1°).

- **Ligne 81** · début : « - Réactivation : une société résiliée et non effacée, ou suspendue pour impayé une fois le reste dû des factur… »
  - Avant : « avec les comptes et le nombre de factures qu'elle avait »
  - Après : « avec les comptes, les caisses au comptoir actives et le nombre de factures qu'elle avait »
  - Raison : La réactivation dit ce que deviennent les caisses : elles reprennent comme elles étaient.

- **Ligne 91** · début : « - La tâche de facturation du mois lit les abonnements en cours (société, formule, état) ; puis, une société à … »
  - Avant : « les périodes d'activité de ses seuls établissements, »
  - Après : « les périodes d'activité de ses seuls établissements et les périodes actives de leur caisse, »
  - Raison : La tâche de facturation doit lire les périodes de caisse : lecture hors portée à nommer.

### achats-et-stock.md

- **Ligne 20** · début : « - Rachat à un particulier payé en espèces (livre de police) : l'argent sort de la caisse ouverte de la personn… »
  - Avant : « sans caisse ouverte, le rachat ne se paie pas en espèces. »
  - Après : « sans caisse ouverte, le rachat ne se paie pas en espèces, sauf dans un établissement sans caisse active, où la sortie se note « Hors des caisses » (voir « Caisse et clôtures », « Caisse en option »). »
  - Raison : Un établissement « Objets d'occasion » sans caisse paie encore un rachat en espèces sous le plafond.

### activites-et-limites.md

- **Ligne 37** · début : « - caisse sécurisée, caisses personnelles, clôtures et ticket Z ; débours ; »
  - Avant : « - caisse sécurisée, caisses personnelles, clôtures et ticket Z ; débours ; »
  - Après : « - caisse sécurisée, clôtures et ticket Z ; caisse au comptoir et caisses personnelles en option, jamais dans un cabinet (voir « Caisse et clôtures », « Caisse en option ») ; débours ; »
  - Raison : Les caisses personnelles ne sont plus dans « ce qu'a tout établissement ».

### administration-de-l-editeur.md

- **Ligne 46** · début : « - Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI (ci-… »
  - Avant : « ses établissements (nom, code, SIRET, territoire, activités, état) »
  - Après : « ses établissements (nom, code, SIRET, territoire, activités, caisse active ou non, état) »
  - Raison : L'éditeur voit quels établissements ont une caisse (fiche de la société).

- **Ligne 97** · début : « - De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au … »
  - Avant : « ses établissements, ses comptes et son nombre de factures choisis »
  - Après : « ses établissements, ses caisses actives, ses comptes et son nombre de factures choisis »
  - Raison : La fiche de l'abonnement montre les caisses payées.

### cabinets.md

- **Ligne 24** · début : « - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège… »
  - Avant : « facture électronique par sa plateforme agréée). »
  - Après : « facture électronique par sa plateforme agréée), sans jamais de caisse au comptoir (voir « Caisse et clôtures », « Caisse en option »). »
  - Raison : Un cabinet n'a jamais de caisse (demande de l'éditeur) ; il garde la caisse sécurisée de ses factures d'honoraires.

- **Ligne 25** · début : « - Y vendent son propriétaire, là où il coche « Je vends moi-même ici », et les membres du cabinet à qui il y c… »
  - Avant : « à qui il y coche les autorisations de vente ; »
  - Après : « à qui il y coche les autorisations de vente, sans caisse personnelle ; »
  - Raison : Même raison.

### caisse-et-clotures.md

- **Ligne 16** · début : « - Caisse et clôtures : une seule caisse par établissement. »
  - Avant : « - Caisse et clôtures : une seule caisse par établissement. »
  - Après : « - Caisse et clôtures : une seule caisse par établissement, en option et désactivée à la création de l'établissement (ci-dessous, « Caisse en option »). »
  - Raison : La caisse n'est plus donnée d'office : elle se propose, puis s'active ou non.

- **Ligne 17** · début : « - Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket… »
  - Avant : « - Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, »
  - Après : « - Tout établissement, cabinet d'expertise comptable compris, avec ou sans caisse au comptoir active, a la caisse sécurisée, »
  - Raison : Le registre signé, les clôtures et le ticket Z restent partout : un logiciel de facturation qui enregistre les paiements de particuliers est un système de caisse (BOI-TVA-DECLA-30-10-30, § 1, 30 et 40), et la clôture du jour porte l'e-reporting.

- **Ligne 18** · début : « - Le propriétaire qui a coché « Je vends moi-même ici » dans un établissement y a une caisse personnelle à son… »
  - Avant : « dans un établissement y a une caisse personnelle »
  - Après : « dans un établissement dont la caisse est active y a une caisse personnelle »
  - Raison : La caisse personnelle n'existe que là où la caisse au comptoir est active.

- **Ligne 24** · début : « - Ils disent les moyens de paiement que la caisse de l'établissement accepte : les espèces toujours, sans case… »
  - Avant : « n'acceptez pas. » (décision de Claude). »
  - Après : « n'acceptez pas. » (décision de Claude) ; sans caisse active, la page se réduit à ces moyens et s'appelle « Moyens de paiement » (décision de Claude, option recommandée). »
  - Raison : Les moyens de paiement acceptés servent aussi aux factures : ils restent réglables sans caisse.

- **Ligne 38** · début : « - L'établissement clôture sa journée par un bouton, selon les autorisations, sans jamais être bloqué par une c… »
  - Avant : « - L'établissement clôture sa journée par un bouton, »
  - Après : « - L'établissement dont la caisse est active clôture sa journée par un bouton, »
  - Raison : Sans caisse, la journée se clôt d'elle-même à minuit, sans bouton (règle nouvelle « Caisse en option »).

- **Ligne 84** · début : « - Le menu des relevés de caisse s'appelle « Ma caisse » pour qui tient une caisse sans voir les relevés de tou… »
  - Avant : « - Le menu des relevés de caisse s'appelle »
  - Après : « - Dans un établissement dont la caisse est active, ou qui en a eu une, le menu des relevés de caisse s'appelle »
  - Raison : « Ma caisse » et « Les caisses » n'existent que là où il y a, ou il y a eu, une caisse.

- **Ligne 85** · début : « - Dans l'espace d'administration, la page « Les caisses » réunit, pour le propriétaire et chaque administrateu… »
  - Avant : « de chaque établissement de sa portée où il voit »
  - Après : « de chaque établissement de sa portée qui a ou a eu une caisse, où il voit »
  - Raison : Même raison, pour la page « Les caisses » de l'espace de la société.

- **Ligne 108** · début : « - À la fermeture d'un établissement, ses journées en attente sont clôturées et plus aucun ticket Z n'est produ… »
  - Avant : « à sa réouverture, sa caisse reprend au premier jour non clôturé, avec le même registre, les mêmes séries et les mêmes grands totaux. »
  - Après : « à sa réouverture, ses clôtures reprennent au premier jour non clôturé, avec le même registre, les mêmes séries et les mêmes grands totaux, et sa caisse au comptoir dans l'état où il l'a laissée (ci-dessous, « Caisse en option »). »
  - Raison : Ici « caisse » voulait dire le registre et les clôtures ; la caisse au comptoir suit sa propre règle.

- **Ligne 115** · début : « - C'est une attestation individuelle, conforme au modèle de l'administration ; PILIQI dit partout « caisse séc… »
  - Avant : « PILIQI dit partout « caisse sécurisée », jamais « certifiée » »
  - Après : « PILIQI dit partout « caisse sécurisée » (« Registre sécurisé » au menu d'un établissement sans caisse active, ci-dessous, « Caisse en option »), jamais « certifiée » »
  - Raison : Le nouveau nom du menu sans caisse ne contredit plus cette règle.

- **Ligne 119** · début : « - Paiement noté hors de la caisse (décision de Claude, option recommandée) : un paiement de facture noté depui… »
  - Avant : « Un paiement en espèces, d'où qu'il se note »
  - Après : « Dans un établissement dont la caisse est active, un paiement en espèces, d'où qu'il se note »
  - Raison : Sans caisse, les espèces ne peuvent pas exiger une caisse personnelle ouverte : elles se notent hors des caisses.
  - Avant : « vont dans « Hors des caisses » (décision de Claude, option recommandée). »
  - Après : « vont dans « Hors des caisses », comme tout paiement d'un établissement sans caisse active (ci-dessous, « Caisse en option ») (décision de Claude, option recommandée). »
  - Raison : Même raison.

### comptes-et-equipe.md

- **Ligne 33** · début : « - « Je vends moi-même ici » : il la coche seul, en redonnant son mot de passe, pour chaque établissement qu'il… »
  - Avant : « et une caisse personnelle ; ses ventes sont à son nom »
  - Après : « et, là où la caisse de l'établissement est active, une caisse personnelle ; ses ventes sont à son nom »
  - Raison : « Je vends moi-même ici » sert aussi aux factures : seule la caisse personnelle dépend de l'option.

- **Ligne 93** · début : « - Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou u… »
  - Avant : « - Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; »
  - Après : « - Caisse, là où elle est active : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; »
  - Raison : La règle d'une caisse ouverte à la fois ne vise que les établissements qui ont une caisse.

### demandes-repetees.md

- **Ligne 14** · début : « - Demandes répétées : chaque émission, vente à la caisse, émission de devis, transformation d'un ticket en fac… »
  - Avant : « fermeture de caisse, clôture du jour, »
  - Après : « fermeture de caisse, activation ou désactivation d'une caisse, clôture du jour, »
  - Raison : Le geste porte un jeton, comme tout changement d'option.

### documents-de-vente.md

- **Ligne 30** · début : « - « TK » : tickets, à la caisse ou faits hors de la caisse ; »
  - Avant : « - « TK » : tickets, à la caisse ou faits hors de la caisse ; »
  - Après : « - « TK » : tickets, à la caisse ou faits hors de la caisse, seulement dans un établissement dont la caisse est active (voir « Caisse et clôtures », « Caisse en option ») ; »
  - Raison : Le ticket est le document du comptoir : sans caisse, les ventes sont des factures (question Q2, option a).

- **Ligne 45** · début : « - Elle exige l'identité légale complète de la société : raison sociale, forme juridique, SIREN, immatriculatio… »
  - Avant : « Les tickets restent possibles. »
  - Après : « Les tickets restent possibles là où la caisse est active. »
  - Raison : Sans caisse active, il n'y a pas de ticket.

- **Ligne 103** · début : « - Une facture ou un ticket fait hors de la caisse s'émet et s'encaisse d'un seul geste (« Émettre et encaisser… »
  - Avant : « Une facture ou un ticket fait hors de la caisse s'émet »
  - Après : « Une facture, ou un ticket là où la caisse est active, fait hors de la caisse s'émet »
  - Raison : Un ticket n'existe que là où la caisse est active.

### ecrans.md

- **Ligne 101** · début : « - Le menu et la palette d'un établissement qui n'a pas coché « Revente d'articles », celui d'un cabinet d'expe… »
  - Avant : « ils gardent les écrans de tout établissement, caisse sécurisée, clôtures, « Les caisses » et e-reporting compris (voir « Caisse et clôtures ») »
  - Après : « ils gardent les écrans de tout établissement, caisse sécurisée, clôtures et e-reporting compris, et ceux de la caisse au comptoir là où elle est active, jamais dans un cabinet (voir « Caisse et clôtures », « Caisse en option ») »
  - Raison : Le menu d'un cabinet n'a plus « Les caisses » ; celui d'un établissement sans caisse non plus.

### emails-audit-fichiers.md

- **Ligne 38** · début : « - Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, pro… »
  - Avant : « leurs activités et la case « Je vends moi-même ici » du propriétaire compris »
  - Après : « leurs activités, l'activation de leur caisse et la case « Je vends moi-même ici » du propriétaire compris »
  - Raison : Activer et désactiver une caisse s'inscrit au journal d'audit.

### hebergement-chantiers-location.md

- **Ligne 55** · début : « - La caisse de l'établissement y ajoute une consommation par « Mettre sur la chambre », au lieu de l'encaisser… »
  - Avant : « au lieu de l'encaisser ; »
  - Après : « au lieu de l'encaisser, ou, sans caisse active, la page du séjour par « Ajouter une consommation » (décision de Claude, option recommandée) ; »
  - Raison : Un hébergement sans caisse note encore les consommations de ses clients.

- **Ligne 57** · début : « - Au départ, « Facturer le séjour » émet un seul ticket ou une seule facture, aux prix notés sur le séjour : l… »
  - Avant : « émet un seul ticket ou une seule facture, »
  - Après : « émet un seul ticket ou une seule facture (une facture sans caisse active), »
  - Raison : Sans caisse, pas de ticket (question Q2, option a).

### inscription-et-verification.md

- **Ligne 51** · début : « - Avant la validation, aucune opération commerciale réelle (ticket, facture, avoir, paiement, devis numéroté, … »
  - Avant : « ses établissements et les membres du cabinet. »
  - Après : « ses établissements et les membres du cabinet ; aucune caisse au comptoir ne s'active avant la validation (voir « Caisse et clôtures », « Caisse en option »). »
  - Raison : Pas de caisse avant la validation.

- **Ligne 71** · début : « - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, av… »
  - Avant : « relances, caisse sécurisée et clôtures, facture électronique) ; »
  - Après : « relances, caisse sécurisée et clôtures, sans caisse au comptoir, facture électronique) ; »
  - Raison : Un cabinet n'a jamais de caisse.

- **Ligne 72** · début : « - Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tout établissement, c… »
  - Avant : « valent pour tout établissement, cabinet compris. »
  - Après : « valent pour tout établissement, cabinet compris, avec ou sans caisse au comptoir (voir « Caisse et clôtures », « Caisse en option »). »
  - Raison : La couche légale ne dépend pas de l'option.

### livre-de-police-et-occasion.md

- **Ligne 86** · début : « - « Régler le déposant », sur la ligne du dépôt : montant (la somme due par défaut, jamais plus), mode, date e… »
  - Avant : « en espèces, il sort de la caisse ouverte de qui le note et suit le plafond ci-dessus ; »
  - Après : « en espèces, il sort de la caisse ouverte de qui le note, ou « Hors des caisses » sans caisse active, et suit le plafond ci-dessus ; »
  - Raison : Même raison, pour le règlement d'un déposant.

### paiements-et-avoirs.md

- **Ligne 17** · début : « - Les titres-restaurant et les chèques-vacances sont des modes de tout établissement, sans règle de TVA propre… »
  - Avant : « les retire dans les réglages de sa caisse (voir »
  - Après : « les retire dans les réglages de sa caisse, ou dans ses « Moyens de paiement » sans caisse active (voir »
  - Raison : Sans caisse, les moyens se règlent dans « Moyens de paiement ».

- **Ligne 29** · début : « - Les espèces restent toujours un moyen accepté : elles ont cours légal, et les refuser est une contravention … »
  - Avant : « Les autres moyens se retirent dans les réglages de la caisse (voir « Caisse et clôtures ») »
  - Après : « Les autres moyens se retirent dans les réglages de la caisse, ou dans les « Moyens de paiement » sans caisse active (voir « Caisse et clôtures ») »
  - Raison : Même raison.

- **Ligne 63** · début : « - C'est une opération de la caisse sécurisée, signée et chaînée, liée à son avoir (pour un trop-perçu, au paie… »
  - Avant : « en espèces, elle sort de la caisse ouverte de qui la note, dont le relevé la compte à part, »
  - Après : « en espèces, elle sort de la caisse ouverte de qui la note, dont le relevé la compte à part, ou, sans caisse active, se note « Hors des caisses », »
  - Raison : Un remboursement en espèces reste possible sans caisse.

- **Ligne 66** · début : « - Le remboursement de la TVA au voyageur après le visa d'un bordereau de détaxe n'est pas un retour : c'est un… »
  - Avant : « comptée à part dans la clôture du jour (étape 3) »
  - Après : « comptée à part dans la clôture du jour (étape 3), et « Hors des caisses » quand la caisse a été désactivée depuis le ticket (voir « Caisse et clôtures », « Caisse en option ») »
  - Raison : Le visa d'une détaxe peut arriver des mois après la vente, quand la caisse n'est plus active : le remboursement reste possible.

- **Ligne 69** · début : « - Un avoir fait au client comptoir sert de bon d'avoir : son numéro et son code de contrôle (ci-dessous) perme… »
  - Avant : « sur une prochaine vente à la caisse, quel qu'en soit le client, »
  - Après : « sur une prochaine vente à la caisse, ou, la caisse désactivée, sur une facture de l'établissement, quel qu'en soit le client, »
  - Raison : Un bon d'avoir garde sa valeur pour le client après la désactivation de la caisse.

- **Ligne 83** · début : « - Il désigne son contrat de location et son client ; il se reçoit et se rend, en un mode de règlement, par un … »
  - Avant : « dans sa caisse ouverte, qui le compte à part (voir « Caisse et clôtures ») ; »
  - Après : « dans sa caisse ouverte, qui le compte à part, ou « Hors des caisses » sans caisse active (voir « Caisse et clôtures ») ; »
  - Raison : Un établissement « Location » sans caisse reçoit et rend ses dépôts de garantie.

### societe-et-etablissements.md

- **Ligne 21** · début : « - Dans une société suspendue, résiliée ou révoquée, fermer un établissement reste permis (son statut survit, c… »
  - Avant : « fermer un établissement reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités, « Je vends moi-même ici ») est refusé. »
  - Après : « fermer un établissement ou désactiver sa caisse reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités, activation de sa caisse, « Je vends moi-même ici ») est refusé. »
  - Raison : En lecture seule, la caisse ne s'active pas ; la désactiver allège la facture et reste permis.

- **Ligne 96** · début : « - Chacun garde sa caisse, ses stocks, ses ventes, ses factures, ses clients, ses produits, son équipe, ses act… »
  - Avant : « - Chacun garde sa caisse, ses stocks, »
  - Après : « - Chacun garde sa caisse quand elle est active, ses stocks, »
  - Raison : Tout établissement n'a plus de caisse.

### tableau-de-bord.md

- **Ligne 26** · début : « - les raccourcis que permettent les droits de la personne (« Caisse », « Nouvelle facture », « Nouveau devis »… »
  - Avant : « (« Caisse », « Nouvelle facture » »
  - Après : « (« Caisse » là où elle est active, « Nouvelle facture » »
  - Raison : Pas de raccourci vers une caisse qui n'est pas active.

- **Ligne 27** · début : « - « Aujourd'hui » : les ventes du jour nettes des avoirs, TTC puis HT, avec le nombre de tickets et de facture… »
  - Avant : « l'état des caisses ; »
  - Après : « l'état des caisses, là où la caisse est active ; »
  - Raison : Sans caisse active, il n'y a pas de caisse personnelle à montrer.

## 5. Lignes relues, laissées telles quelles

Chaque ligne du relevé qui n'est pas changée est rangée ici avec sa raison ; le contrôle `couverture.py` vérifie qu'aucune ne manque (0 manquante, 0 en double).

### abonnements-formules.md

- l. 39, 40 : factures comptées : les tickets ne comptent pas, une facture compte ; sans caisse, chaque vente est une facture comptée, ce que dit la règle nouvelle (question Q10).

### abonnements.md

- l. 74 : la clôture du jour et le ticket Z ne se bloquent jamais : vrai avec ou sans caisse au comptoir.

### achats-et-stock.md

- l. 65 : parle des tickets ou du client comptoir, qui n'existent que là où la caisse est ou a été active ; un ancien ticket reste lisible et se transforme.
- l. 68 : « Je vends moi-même ici » et les autorisations de vente valent pour les factures comme pour les tickets.

### activites-et-limites.md

- l. 23, 26, 30, 33, 54 : activités « Restauration » et « Location » (« Sur place », dépôts) et limites : elles se vendent aussi en facture ; les discothèques et la billetterie restent hors de PILIQI.

### administration-de-l-editeur.md

- l. 18, 21, 30, 43, 88 : espace de l'éditeur, sans règle sur la caisse au comptoir.
- l. 64, 67 : couche légale (registre, clôtures, ticket Z, grands totaux, attestation, e-reporting), gardée dans tout établissement avec ou sans caisse.
- l. 69 : statistiques de l'éditeur : les tickets s'y comptent là où il y en a.
- l. 78, 79, 80 : annonce d'une maintenance : le message de la caisse ne se montre que là où elle est active.

### cabinet-hors-des-etablissements.md

- l. 16, 17, 20, 23, 26, 27 : « Journées de caisse » et « Clôtures de caisse » que lit le cabinet lié : les clôtures du jour, qui existent partout.

### cabinets.md

- l. 60, 61, 64 : cases du partage avec le cabinet : la case des clôtures lit les clôtures du jour, qui existent partout ; la vente n'est jamais ouverte au cabinet.

### caisse-et-clotures.md

- l. 7, 8, 10 : chemins ou titre du fichier, sans règle.
- l. 19, 23, 25, 26, 27, 28, 29, 30, 32, 33, 34, 40, 41, 42, 43, 44, 45, 46, 99, 100, 101, 102, 103, 104, 105 : règle du comptoir (caisse personnelle, panier, tables, ticket) : elle ne vaut que là où la caisse est active, ce que dit la règle nouvelle, sans la réécrire.
- l. 36, 48, 56, 58, 59, 62, 65, 67, 72, 74, 75, 76, 78, 79, 81, 82, 87, 95, 117, 120 : couche légale (registre, clôtures, ticket Z, grands totaux, attestation, e-reporting), gardée dans tout établissement avec ou sans caisse.
- l. 112 : pas de mode d'entraînement : inchangé.

### catalogue.md

- l. 35 : « Proposé à la caisse » retire aussi le service des factures : le nom de la case reste.
- l. 40, 43 : « Sur place » et « À emporter » se choisissent aussi sur une facture.
- l. 50, 52, 83 : vaut aussi pour une facture : rien ne dépend de la caisse au comptoir.
- l. 61, 64, 65 : parle des tickets ou du client comptoir, qui n'existent que là où la caisse est ou a été active ; un ancien ticket reste lisible et se transforme.

### charges-et-tva.md

- l. 80 : dépôt de garantie ou taxe de séjour, hors chiffre d'affaires : leur règle ne dépend pas de la caisse ; sans caisse, leurs espèces vont « Hors des caisses ».

### comptabilite-cloture-banque-et-tresorerie.md

- l. 21, 28, 40, 43, 59 : comptabilité, TVA ou trésorerie : journaux, comptes et déclarations lisent les paiements et les clôtures, qui existent partout.
- l. 49, 50 : « les espèces des caisses » de la trésorerie se lit comme le solde du compte 530 de l'établissement, espèces « Hors des caisses » comprises (à vérifier au lot de la trésorerie).

### comptabilite.md

- l. 17, 20, 39, 40, 43, 44, 45, 53, 56, 59, 60, 62, 64, 67 : comptabilité, TVA ou trésorerie : journaux, comptes et déclarations lisent les paiements et les clôtures, qui existent partout.

### comptes-et-equipe.md

- l. 32, 54, 92 : « Je vends moi-même ici » et les autorisations de vente valent pour les factures comme pour les tickets.
- l. 34, 35, 38, 39, 50 : autorisations de vente et caisse personnelle : la caisse personnelle n'existe que là où la caisse est active (règle nouvelle et l. 33 changée).
- l. 103, 106 : transmission de la propriété : attendre la fermeture de caisses personnelles qui n'existent pas ne bloque rien.

### conservation-et-effacements.md

- l. 5, 6, 10, 14, 50 : conservation de dix ans et retrait d'un ticket Z : inchangés.

### declaration-de-tva.md

- l. 55, 58, 63, 70 : comptabilité, TVA ou trésorerie : journaux, comptes et déclarations lisent les paiements et les clôtures, qui existent partout.

### demandes-repetees.md

- l. 15, 16, 22 : jetons de la détaxe, de la mise en attente et du comptage : gestes de la caisse active ; le jeton de l'activation est ajouté l. 14.

### demonstration.md

- l. 18, 26 : démonstration : la ligne ajoutée en fin de fichier dit l'établissement sans caisse.

### developpement.md

- l. 19, 22, 30 : parle des tables de la base, pas des tables d'un restaurant.

### documents-de-vente.md

- l. 5, 6, 7, 8 : chemins ou titre du fichier, sans règle.
- l. 31, 43, 67, 68, 75, 99, 122, 123, 124, 125, 127, 135, 136 : parle des tickets ou du client comptoir, qui n'existent que là où la caisse est ou a été active ; un ancien ticket reste lisible et se transforme.
- l. 33, 101, 109 : couche légale (registre, clôtures, ticket Z, grands totaux, attestation, e-reporting), gardée dans tout établissement avec ou sans caisse.
- l. 40, 53, 60, 63, 95, 96, 133, 134, 137, 139 : vaut aussi pour une facture : rien ne dépend de la caisse au comptoir.
- l. 117 : parle des tables de la base, pas des tables d'un restaurant.

### donnees-personnelles.md

- l. 33 : parle des tickets ou du client comptoir, qui n'existent que là où la caisse est ou a été active ; un ancien ticket reste lisible et se transforme.

### ecrans.md

- l. 30, 31 : perte de la connexion hors de la caisse et retour après un formulaire : inchangés.

### emails-audit-fichiers.md

- l. 24 : parle des tickets ou du client comptoir, qui n'existent que là où la caisse est ou a été active ; un ancien ticket reste lisible et se transforme.
- l. 52, 56 : couche légale (registre, clôtures, ticket Z, grands totaux, attestation, e-reporting), gardée dans tout établissement avec ou sans caisse.
- l. 64, 65 : livres du micro-entrepreneur : les espèces s'y distinguent, caisse ou non.

### equipe-du-cabinet.md

- l. 44, 63 : le dossier ne donne jamais la caisse de l'établissement de facturation, qui n'en a pas (W28 peut alléger le texte).

### facture-electronique.md

- l. 56, 87, 89, 92, 95, 96 : e-reporting : « Sur place » et dépôts de garantie y suivent leur règle, et la journée existe partout.

### guichet-unique-oss.md

- l. 46 : vaut aussi pour une facture : rien ne dépend de la caisse au comptoir.

### hebergement-chantiers-location.md

- l. 8, 9, 12, 13 : chemins ou titre du fichier, sans règle.
- l. 31, 40, 46, 54, 56, 58, 61 : séjour et taxe de séjour : le séjour se facture aussi en facture, sa consommation se note depuis sa page (l. 55 changée).
- l. 102, 104, 107 : dépôt de garantie ou taxe de séjour, hors chiffre d'affaires : leur règle ne dépend pas de la caisse ; sans caisse, leurs espèces vont « Hors des caisses ».

### inscription-et-verification.md

- l. 77 : code d'activité : inchangé.

### integrations-et-paiement-en-ligne.md

- l. 12, 16, 34, 39, 46 : paiement en ligne d'une facture : ne dépend pas de la caisse au comptoir.

### isolation-cabinets.md

- l. 23, 25 : clôtures du jour lues par le cabinet lié : elles existent partout.
- l. 29, 40, 49 : parle des tables de la base, pas des tables d'un restaurant.

### isolation-espace-de-la-societe.md

- l. 26, 51 : « espèces des caisses » : solde du compte 530, voir la trésorerie.
- l. 40, 53 : comptabilité, TVA ou trésorerie : journaux, comptes et déclarations lisent les paiements et les clôtures, qui existent partout.

### isolation-et-lectures.md

- l. 21, 44, 56 : parle des tables de la base, pas des tables d'un restaurant.
- l. 27 : parle des tickets ou du client comptoir, qui n'existent que là où la caisse est ou a été active ; un ancien ticket reste lisible et se transforme.
- l. 63 : détaxe : elle ne porte que sur des tickets, donc demande la caisse ; après la désactivation, le visa et le remboursement restent possibles (règle nouvelle).
- l. 64, 67 : « Les caisses » et caisses ouvertes : seulement là où la caisse est ou a été active.

### livre-de-police-et-occasion.md

- l. 31, 37, 38, 42 : livre de police : l'inscription ne dépend pas de la caisse.
- l. 50, 51, 53, 54 : plafonds et règles des espèces, qui valent pour tout paiement, à la caisse ou « Hors des caisses ».

### lois-a-relire.md

- l. 46, 48, 64, 74, 76, 78, 80 : lois déjà listées (Corse, détaxe, caisse sécurisée) : W27-1 s'ajoute en fin de fichier.

### nouveau-piliqi.md

- l. 25, 31, 40 : organisation du travail ou outillage, sans règle métier sur la caisse.

### organisation-du-travail.md

- l. 20, 53, 54 : organisation du travail ou outillage, sans règle métier sur la caisse.

### outillage.md

- l. 35, 40, 43, 46, 49, 54, 63, 68, 76 : outillage, journée et horloge du registre : la couche légale existe partout.

### paiements-et-avoirs.md

- l. 16, 18, 21, 22, 23, 31, 33, 34, 43, 59, 60, 61, 67, 71 : modes, dates et imputation des paiements et des avoirs : ils valent à la caisse comme sur une facture ; bons d'avoir et tickets seulement là où il y en a.
- l. 25, 26, 27, 28 : plafonds et règles des espèces, qui valent pour tout paiement, à la caisse ou « Hors des caisses ».
- l. 45 : parle des tickets ou du client comptoir, qui n'existent que là où la caisse est ou a été active ; un ancien ticket reste lisible et se transforme.
- l. 81, 86, 87 : dépôt de garantie ou taxe de séjour, hors chiffre d'affaires : leur règle ne dépend pas de la caisse ; sans caisse, leurs espèces vont « Hors des caisses ».

### prix-et-tva-des-achats.md

- l. 22 : paiement d'un achat, jamais en espèces : inchangé.

### prix-et-tva.md

- l. 41, 42, 66, 75, 99, 132, 136, 142, 146 : vaut aussi pour une facture : rien ne dépend de la caisse au comptoir.
- l. 50, 51, 53, 54, 55, 58, 59, 62, 125 : « Sur place » et « À emporter » se choisissent aussi sur une facture.
- l. 69, 70 : « Je vends moi-même ici » et les autorisations de vente valent pour les factures comme pour les tickets.

### production-comptable-du-cabinet.md

- l. 19 : parle des tables de la base, pas des tables d'un restaurant.

### prorata-et-credit-de-tva.md

- l. 15 : dépôt de garantie ou taxe de séjour, hors chiffre d'affaires : leur règle ne dépend pas de la caisse ; sans caisse, leurs espèces vont « Hors des caisses ».

### regime-micro-et-reel.md

- l. 14, 15, 31 : comptabilité, TVA ou trésorerie : journaux, comptes et déclarations lisent les paiements et les clôtures, qui existent partout.

### societe-et-etablissements.md

- l. 19 : clôtures et détaxe survivent à la suspension : vrai avec ou sans caisse.
- l. 56, 78, 80 : comptabilité, TVA ou trésorerie : journaux, comptes et déclarations lisent les paiements et les clôtures, qui existent partout.
- l. 103 : « Je vends moi-même ici » et les autorisations de vente valent pour les factures comme pour les tickets.

### tableau-de-bord.md

- l. 13, 33 : « Je vends moi-même ici » et les autorisations de vente valent pour les factures comme pour les tickets.
- l. 14, 41, 65, 76 : chiffres du tableau de bord : ils lisent ventes, dépôts et avoirs, avec ou sans caisse.
- l. 15, 47 : relevé de caisse et remboursements : seulement là où la caisse est active, ou valables pour toute vente.

### tables-de-la-base.md

- l. 15, 16, 40, 45, 46, 47, 53, 62, 65, 99, 101, 108, 147, 161, 163, 165, 169, 172, 173, 182, 188, 191, 192, 203, 206, 207, 208 : parle des tables de la base, pas des tables d'un restaurant ; la fiche de la table des périodes de caisse s'écrit dans le fichier de sa partie (l. 14 : « Chaque table est décrite en entier dans le fichier de sa partie »).

### territoires-et-ventes-hors-de-france.md

- l. 46, 76 : vaut aussi pour une facture : rien ne dépend de la caisse au comptoir.
- l. 89, 96, 99, 100, 101, 102, 103, 104, 105, 106, 108, 109, 110, 113 : détaxe : elle ne porte que sur des tickets, donc demande la caisse ; après la désactivation, le visa et le remboursement restent possibles (règle nouvelle).

### tva-exigible-et-regimes.md

- l. 19, 20, 79 : comptabilité, TVA ou trésorerie : journaux, comptes et déclarations lisent les paiements et les clôtures, qui existent partout.

### vitesse-et-tables-de-totaux.md

- l. 15, 17, 18, 22, 25, 37, 38, 43, 52, 61, 74, 77, 84, 85, 89, 94, 96 : parle des tables de la base, pas des tables d'un restaurant ; les totaux comptent tickets et factures là où il y en a.

## 6. Tailles après le changement (`len(texte)` en Python)

| Fichier | Avant | Après | Lignes avant | Lignes après |
|---|---:|---:|---:|---:|
| abonnements-formules.md | 23390 | 25603 | 53 | 55 |
| abonnements.md | 30095 | 30835 | 97 | 97 |
| achats-et-stock.md | 35651 | 35793 | 115 | 115 |
| activites-et-limites.md | 11749 | 11858 | 63 | 63 |
| administration-de-l-editeur.md | 31091 | 31134 | 98 | 98 |
| cabinets.md | 35963 | 36075 | 98 | 98 |
| caisse-et-clotures.md | 29170 | 35230 | 120 | 132 |
| comptes-et-equipe.md | 29349 | 29420 | 108 | 108 |
| demandes-repetees.md | 20566 | 20608 | 37 | 37 |
| demonstration.md | 5308 | 5595 | 39 | 40 |
| documents-de-vente.md | 32354 | 32521 | 144 | 144 |
| ecrans.md | 35190 | 35275 | 106 | 106 |
| emails-audit-fichiers.md | 33171 | 33200 | 123 | 123 |
| hebergement-chantiers-location.md | 26816 | 26966 | 115 | 115 |
| inscription-et-verification.md | 15766 | 15988 | 78 | 78 |
| isolation-espace-de-la-societe.md | 25398 | 26088 | 73 | 74 |
| livre-de-police-et-occasion.md | 27689 | 27734 | 88 | 88 |
| lois-a-relire.md | 37230 | 37620 | 202 | 206 |
| paiements-et-avoirs.md | 22773 | 23170 | 91 | 91 |
| societe-et-etablissements.md | 34143 | 34214 | 110 | 110 |
| tableau-de-bord.md | 26053 | 26103 | 91 | 91 |

Tous restent sous 40 000 caractères. Le plus chargé est `lois-a-relire.md` (37 620).

## 7. Écrans touchés (à dessiner dans W27)

Ces écrans suivent les options recommandées ; les codes sont ceux de la maquette.

### Espace de la société

- **E24.1** « Vérification validée : votre abonnement commence » (propriétaire) : un bloc « Caisse au comptoir » avec une case non cochée par établissement ouvert, « 20 € HT par mois », et le total qui change avec les cases ; la double authentification à la confirmation si une case est cochée. Version de l'administrateur : le même bloc sans case, « Seul le propriétaire active la caisse. »
- **N13.5** invitation d'un cabinet, « votre abonnement commence » : le même bloc.
- **A** « Créer un établissement », étape 3 « Votre vente » : la case « Caisse au comptoir · 20 € HT par mois » sous « Je vends moi-même ici » (société validée), avec pour « Restauration » la phrase sur les tables et l'addition ; l'étape 4 « Récapitulatif » redit le prix ; version de l'administrateur sans case.
- **E24.5** « Rouvrir un établissement » : la même case quand la caisse n'est pas active.
- **N24.5 / N1.1** liste des établissements : une pastille « Caisse » ou « Sans caisse » ; fiche de l'établissement : « Caisse au comptoir » avec « Activer » ou « Désactiver ».
- Nouvelles fenêtres : « Activer la caisse de [établissement] » (prix, date d'effet aujourd'hui, code de la double authentification) et « Désactiver la caisse » (« à la fin de ce jour, après la clôture de minuit », ce qui reste lisible, « Annuler » jusqu'à minuit).
- **N24.10 / N24.14** « Changer votre formule et vos options » : section « Caisses au comptoir », un interrupteur par établissement ouvert, et le total.
- **N24.11**, **E24.8** premières étapes et page « Vérification » : la ligne du prix, sans choix.
- Tableau de bord, « À faire » : « [Établissement] n'a pas de caisse : activez-la si vous vendez au comptoir. » avec « Activer » et « Pas de caisse ici ».
- « Les caisses » de l'espace de la société : seulement les établissements qui ont ou ont eu une caisse.
- **N24.6** facture de PILIQI : une ligne « Caisse au comptoir · [établissement] », jours comptés, TVA du territoire de l'établissement ; la facture de l'année et celle d'une hausse en cours d'année.

### Panneau d'un établissement sans caisse

- Menu : ni « Caisse », ni « Ma caisse » ni « Les caisses » ; « Clôtures » et « Registre sécurisé » à la place de « Clôtures de caisse » et « Caisse sécurisée » (Q8) ; « Moyens de paiement » à la place de « Réglages de la caisse ».
- **E6.2** « Factures » : ni filtre « Tickets » ni « Retrouver un ticket », tant que l'établissement n'a jamais eu de caisse.
- Fiche d'une facture, « Encaisser » : les espèces acceptées sans « Ouvrez votre caisse » ; le paiement porte « Hors des caisses ».
- « Clôtures » : sans bouton « Clôturer la journée », la clôture se faisant à minuit.
- Page d'une route de la caisse : « La caisse au comptoir n'est pas activée dans cet établissement. », avec « Activer la caisse » pour le propriétaire ; dans un établissement d'un cabinet, « Page introuvable. ».
- Séjour (Hébergement) : « Ajouter une consommation » ; dépôt de garantie (Location) et rachat (livre de police) en espèces : « Hors des caisses ».
- Tableau de bord du vendeur : sans « Ma caisse ».

### Cabinet, éditeur, site public, démonstration

- Cabinet : aucune caisse, ni case, ni option, ni écran de comptoir ; le choix des écrans de son établissement de facturation est dans W28.
- Éditeur : fiche d'une société (établissements : « caisse active » ou non), fiche de l'abonnement (caisses actives), **N25.16** facture de PILIQI.
- Site public **SP8** : dans « Vos options », « Des caisses au comptoir » (0 par défaut) ; ligne du tableau « Caisse au comptoir, par établissement : 20,00 € HT par mois » ; « Autant de caisses que vous voulez » remplacé ; la carte de la Simple dit « vente, devis, factures » au lieu de « vente, devis, caisse » ; « Chaque établissement chez lui : sa caisse » devient « sa caisse s'il en a une » ; la partie « Cabinets » dit qu'un cabinet n'a pas de caisse. **SP4** (caisse sécurisée) : « avec ou sans caisse au comptoir ».
- Démonstration : un établissement avec caisse et un établissement sans caisse.

## 8. Questions à l'éditeur

### Q1 · Ce que paie l'option, et le cabinet

- a (recommandée) : la caisse au comptoir seule ; le registre signé, les clôtures faites d'elles-mêmes à minuit, le ticket Z, l'attestation et l'e-reporting restent gratuits dans tout établissement, l'établissement de facturation d'un cabinet compris, qui n'a jamais ni caisse au comptoir, ni caisse personnelle, ni écran de comptoir.
- b : sans caisse au comptoir, ni registre ni clôtures, en s'appuyant sur la remarque du BOFiP (§ 170), le cabinet compris.
- c : la caisse sécurisée seulement dans les établissements, ou le cabinet, qui déclarent encaisser des particuliers.
- Pourquoi a : le BOFiP (§ 30 et 40) range dans les systèmes de caisse tout logiciel, même de facturation, qui enregistre les paiements de particuliers ; un cabinet facture parfois un particulier (le foyer d'un dirigeant) ; la clôture du jour porte l'e-reporting ; b ferait perdre l'attestation et l'e-reporting, c dépend d'une déclaration que PILIQI ne peut pas vérifier ; les écrans du cabinet se choisissent dans W28.

### Q2 · Tickets sans caisse

- a (recommandée) : aucun ticket sans caisse active : les ventes y sont des factures.
- b : les tickets faits hors de la caisse restent possibles partout ; seule la caisse au comptoir se paie.
- c : des tickets hors de la caisse seulement pour l'hébergement et la restauration.
- Pourquoi a : le ticket, le client comptoir, le bon d'avoir et la détaxe sont des outils du comptoir ; a est le plus simple et donne sa valeur à l'option. Conséquence à lire avant de choisir : les tickets ne comptent jamais dans le forfait des factures, une facture compte (20 comprises, puis les factures en plus) ; avec a, chaque vente d'un établissement sans caisse est une facture comptée (voir Q10).

### Q3 · Espèces sans caisse

- a (recommandée) : elles se notent depuis la fiche, « Hors des caisses », au nom de qui les note, sous les mêmes plafonds.
- b : elles sont refusées sans caisse.
- c : elles demandent d'activer la caisse.
- Pourquoi a : les espèces ont cours légal et ne se refusent pas (code pénal, R. 642-3) ; le registre signe chaque paiement, caisse ou non ; c ferait payer 20 € HT pour un seul paiement en espèces.

### Q4 · Prix

- a (recommandée) : 20 € HT par mois et par caisse active, aucune comprise, au même prix dans chaque formule.
- b : une caisse comprise dans l'Étendue et la Complète, 20 € HT les suivantes.
- c : un autre prix, par exemple 10 € HT dans la Simple.
- Pourquoi a : c'est la proposition de l'éditeur, simple à lire. Conséquence : une boutique seule dans la Simple paie 33 € HT par mois au lieu de 13 € avec sa caisse ; sans caisse, elle paie 13 € mais chaque vente devient une facture comptée, au-delà des 20 comprises (voir Q10).

### Q5 · Quand la désactivation prend effet

- a (recommandée) : à la fin du jour, après la clôture de minuit, le jour étant compté.
- b : aussitôt, refusée tant qu'une caisse personnelle est ouverte, qu'un panier ou une table attend, ou que la journée n'est pas clôturée.
- c : le 1er du mois suivant, comme une baisse de formule.
- Pourquoi a : a n'a besoin d'aucune garde (la clôture de minuit ferme tout) et se compte par jour comme un établissement en plus ; b bloque le propriétaire ; c fait payer des jours sans caisse.

### Q6 · Fermeture et réouverture d'un établissement

- a (recommandée) : la caisse garde son état, aucun jour ne compte pendant la fermeture, et elle reprend à la réouverture ; la cession la désactive pour toujours.
- b : la fermeture la désactive et la réouverture la propose de nouveau.
- c : la fermeture temporaire la garde, la fermeture pour cessation la désactive.
- Pourquoi a : a suit l'établissement en plus, qui reprend à sa réouverture ; b oblige le propriétaire à refaire la double authentification après chaque fermeture.

### Q7 · Qui active la caisse

- a (recommandée) : le propriétaire seul, la double authentification redemandée, comme toute option.
- b : aussi l'administrateur autorisé à créer les établissements.
- c : aussi le responsable de l'établissement.
- Pourquoi a : la caisse change le prix de l'abonnement, que seul le propriétaire change ; c montrerait un prix dans un établissement, ce que les règles refusent.

### Q8 · Noms des pages dans un établissement sans caisse

- a (recommandée) : « Registre sécurisé » et « Clôtures » sans caisse, les noms d'aujourd'hui gardés là où elle est active.
- b : les noms d'aujourd'hui partout (« Caisse sécurisée », « Clôtures de caisse »).
- c : les nouveaux noms partout.
- Pourquoi a : « Clôtures de caisse » ne veut rien dire pour qui n'a pas de caisse ; la page montre les clôtures du jour, du mois et de l'exercice, d'où « Clôtures » ; a ne change que ses pages, c changerait le menu de milliers de pages de la maquette.

### Q9 · Où proposer la caisse

- a (recommandée) : une case non cochée à la validation et à l'étape « Votre vente » de la création et de la réouverture, puis une ligne de l'« À faire » retirée par « Pas de caisse ici », sans cloche.
- b : la même chose, plus une cloche.
- c : seulement sur la fiche de l'établissement dans l'espace de la société.
- Pourquoi a : la proposition arrive au bon moment, ne bloque rien et ne revient pas sans fin.

### Q10 · Factures comptées sans caisse

- a (recommandée) : rien ne change : toute facture émise compte dans le forfait, celle d'un établissement sans caisse comme les autres.
- b : une facture payée sur-le-champ par un particulier dans un établissement sans caisse ne compte pas, comme un ticket.
- c : plus de factures comprises dans la Simple (par exemple 50) pour qui n'a aucune caisse.
- Pourquoi a : a garde une règle simple et sûre (une facture est une facture) ; b demande de juger chaque facture et ferait de la facture un ticket gratuit ; c change le prix des formules, que seul l'éditeur fixe.

