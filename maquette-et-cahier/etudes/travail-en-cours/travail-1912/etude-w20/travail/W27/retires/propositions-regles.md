# Lot W27 · Propositions de règles : la caisse de l'établissement, sur HEAD fd76b5d0

Règles sous `/home/user/piliqiediteur/.claude/rules/`, lues seulement. Chaque changement donne la ligne, son texte actuel entier et son texte nouveau entier ; aucune ligne n'est gagnée ni perdue, sauf les lignes nouvelles en fin de fichier. Le même contenu, pour un script, est dans `propositions-regles.json` ({fichier, ligne, actuel, nouveau} pour une ligne changée, {fichier, fin: true, nouveau} pour une ligne ajoutée, dans l'ordre où elles s'ajoutent). Les tailles sont comptées en caractères, comme `wc -m`, sur une copie appliquée (`archi/regles-apres/`).

Ces propositions partent des règles au commit fd76b5d0 (« Caisse de l'établissement », décision de l'éditeur du 22/12) : l'option, sa proposition, son prix, ce que garde un établissement sans elle et le cabinet sans caisse y sont déjà écrits (`abonnements-formules.md` l. 54 à 57, `caisse-et-clotures.md` l. 121 à 129). Ce lot n'ajoute que ce qui leur manque, avec leur vocabulaire : « caisse de l'établissement », l'ajouter, la retirer, « un établissement qui a sa caisse ». « Ce qui ne sert pas à une société » attend le lot de la carte (`en-attente-carte.md`).

## Bilan par fichier

| Fichier | Lignes avant | Lignes après | Caractères avant | Caractères après |
|---|---|---|---|---|
| `abonnements-formules.md` | 57 | 57 | 26725 | 26928 |
| `abonnements.md` | 97 | 97 | 30095 | 30898 |
| `achats-et-stock.md` | 115 | 115 | 35651 | 35795 |
| `activites-et-limites.md` | 63 | 63 | 11749 | 11874 |
| `administration-de-l-editeur.md` | 98 | 98 | 31091 | 31147 |
| `cabinet-hors-des-etablissements.md` | 44 | 44 | 17114 | 17104 |
| `cabinets.md` | 98 | 98 | 35963 | 36081 |
| `caisse-et-clotures.md` | 129 | 129 | 34903 | 35443 |
| `comptabilite.md` | 79 | 79 | 27939 | 27929 |
| `comptes-et-equipe.md` | 108 | 108 | 29349 | 29478 |
| `demandes-repetees.md` | 37 | 37 | 20566 | 20645 |
| `demonstration.md` | 39 | 40 | 5308 | 5606 |
| `documents-de-vente.md` | 144 | 144 | 32354 | 32534 |
| `ecrans.md` | 106 | 106 | 35190 | 35295 |
| `emails-audit-fichiers.md` | 123 | 123 | 33171 | 33209 |
| `facture-electronique.md` | 124 | 124 | 35365 | 35556 |
| `hebergement-chantiers-location.md` | 115 | 115 | 26816 | 26952 |
| `inscription-et-verification.md` | 78 | 78 | 15766 | 16027 |
| `isolation-espace-de-la-societe.md` | 73 | 74 | 25398 | 26056 |
| `livre-de-police-et-occasion.md` | 88 | 88 | 27689 | 27727 |
| `lois-a-relire.md` | 202 | 206 | 37230 | 37890 |
| `paiements-et-avoirs.md` | 91 | 91 | 22773 | 23145 |
| `societe-et-etablissements.md` | 110 | 110 | 34143 | 34197 |
| `tableau-de-bord.md` | 91 | 91 | 26053 | 26149 |

## `abonnements-formules.md`

### Ligne 42

Actuel :

```text
- Le propriétaire choisit aux premières étapes la formule, le paiement et le nombre de factures, la Simple, « Chaque mois » et aucune facture en plus choisis d'office (20 factures par mois), rien coché, et en change jusqu'à la validation ; une société invitée par son cabinet les choisit sur la page de son invitation, la Complète proposée d'office, et en change jusqu'à l'acceptation, qui la valide : ses premières étapes n'ont plus de choix de formule (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») ; ensuite, le propriétaire les change seul par « Changer votre formule et vos options », avec les gardes dites ci-dessous (« Changer la formule, les options, le nombre de factures ») : monter ou prendre plus de factures prend effet le jour même ; baisser prend effet, chaque mois, le 1er du mois suivant, à l'année, à la fin de l'année payée, annulable jusque-là ; le jour d'une hausse compte à la plus haute des deux formules et le compte du mois continue (décision de l'éditeur, précisée par Claude, option recommandée).
```

Nouveau :

```text
- Le propriétaire choisit aux premières étapes la formule, le paiement et le nombre de factures, la Simple, « Chaque mois » et aucune facture en plus choisis d'office (20 factures par mois), rien coché, et en change jusqu'à la validation ; une société invitée par son cabinet les choisit sur la page de son invitation, la Complète proposée d'office, et en change jusqu'à l'acceptation, qui la valide : ses premières étapes n'ont plus de choix de formule (voir « Cabinets d'expertise comptable », « Sur la page de son invitation ») ; ensuite, le propriétaire les change seul par « Changer votre formule et vos options », avec les gardes dites ci-dessous (« Changer la formule, les options, le nombre de factures ») : monter ou prendre plus de factures prend effet le jour même ; baisser prend effet, chaque mois, le 1er du mois suivant, hors le retrait de la caisse d'un établissement, à la fin de son jour (ci-dessous, « Caisse de l'établissement »), à l'année, à la fin de l'année payée, annulable jusque-là ; le jour d'une hausse compte à la plus haute des deux formules et le compte du mois continue (décision de l'éditeur, précisée par Claude, option recommandée).
```

Raison : La caisse se compte par jour, comme un établissement en plus : sa désactivation ne suit pas la règle du 1er du mois.

### Ligne 51

Actuel :

```text
- À l'année, l'abonnement paie pour l'année le plus grand nombre de comptes en plus et d'établissements en plus atteint : un compte créé ou un établissement ouvert qui ne dépasse pas ce nombre ne fait aucune facture, seul un dépassement faisant la facture d'une hausse ; choisi avant la validation, le paiement à l'année commence le jour de la validation (sa facture : voir « Abonnements », « L'éditeur émet les factures de PILIQI ») ; toute autre année commence un 1er du mois ; l'année payée finit la veille du même quantième douze mois plus tard, et ses jours (365 ou 366) sont ceux du calcul d'une hausse (décision de Claude, option recommandée).
```

Nouveau :

```text
- À l'année, l'abonnement paie pour l'année le plus grand nombre de comptes en plus, d'établissements en plus et de caisses des établissements atteint : un compte créé, un établissement ouvert ou une caisse ajoutée qui ne dépasse pas ce nombre ne fait aucune facture, seul un dépassement faisant la facture d'une hausse ; choisi avant la validation, le paiement à l'année commence le jour de la validation (sa facture : voir « Abonnements », « L'éditeur émet les factures de PILIQI ») ; toute autre année commence un 1er du mois ; l'année payée finit la veille du même quantième douze mois plus tard, et ses jours (365 ou 366) sont ceux du calcul d'une hausse (décision de Claude, option recommandée).
```

Raison : À l'année, les caisses se paient comme les établissements en plus : le plus grand nombre atteint.

### Ligne 52

Actuel :

```text
- À l'année, rien n'est remboursé quand la société baisse, résilie, ferme un établissement, retire un compte ou est suspendue pour impayé ou pour faute ; quand l'arrêt vient de l'éditeur sans faute de la société, il rembourse par un avoir les jours entiers payés et non servis, et une suspension par l'éditeur se rembourse comme le dit « Abonnements » (« suspension par l'éditeur, de la société ») ; l'année n'est jamais prolongée (C. civ., art. 1171 et 1229 ; C. com., L. 442-1, I, 2°) (décision de l'éditeur, précisée par Claude, option recommandée).
```

Nouveau :

```text
- À l'année, rien n'est remboursé quand la société baisse, résilie, ferme un établissement, retire la caisse d'un établissement, retire un compte ou est suspendue pour impayé ou pour faute ; quand l'arrêt vient de l'éditeur sans faute de la société, il rembourse par un avoir les jours entiers payés et non servis, et une suspension par l'éditeur se rembourse comme le dit « Abonnements » (« suspension par l'éditeur, de la société ») ; l'année n'est jamais prolongée (C. civ., art. 1171 et 1229 ; C. com., L. 442-1, I, 2°) (décision de l'éditeur, précisée par Claude, option recommandée).
```

Raison : Désactiver une caisse payée à l'année ne rembourse rien.

## `abonnements.md`

### Ligne 20

Actuel :

```text
- Étape 12 de la feuille de route : une société non validée n'est jamais facturée ; chaque mois, un établissement en plus se paie d'après ses périodes d'activité, s'arrêtant à sa fermeture et reprenant à sa réouverture ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre avant ; une société, hors un cabinet d'expertise comptable qui a au moins un lien actif avec un client, ne paie rien un jour où aucun de ses établissements n'est ouvert ; suspension, résiliation et réactivation se font au niveau de la société (à l'année : décision de l'éditeur ; décision de Claude, option recommandée).
```

Nouveau :

```text
- Étape 12 de la feuille de route : une société non validée n'est jamais facturée ; chaque mois, un établissement en plus se paie d'après ses périodes d'activité, s'arrêtant à sa fermeture et reprenant à sa réouverture ; la caisse de chaque établissement se paie de même d'après ses périodes (voir « Abonnements · formules », « Caisse de l'établissement ») ; à l'année, un établissement fermé reste payé jusqu'à la fin de l'année payée, sans remboursement, et reprend sans nouveau prix s'il rouvre avant ; une société, hors un cabinet d'expertise comptable qui a au moins un lien actif avec un client, ne paie rien un jour où aucun de ses établissements n'est ouvert ; suspension, résiliation et réactivation se font au niveau de la société (à l'année : décision de l'éditeur ; décision de Claude, option recommandée).
```

Raison : L'étape 12 compte aussi les caisses.

### Ligne 27

Actuel :

```text
    - pour un établissement en plus, un jour compte quand il a été dans une période d'activité à un moment quelconque de ce jour, au calendrier de son territoire, et que ni la société ni lui ne sont suspendus ce jour-là, quel que soit le motif ;
```

Nouveau :

```text
    - pour un établissement en plus, un jour compte quand il a été dans une période d'activité à un moment quelconque de ce jour, au calendrier de son territoire, et que ni la société ni lui ne sont suspendus ce jour-là, quel que soit le motif ; pour la caisse d'un établissement, un jour compte de même quand elle a servi à un moment de ce jour, l'établissement dans une période d'activité (décision de l'éditeur, précisée par Claude, option recommandée) ;
```

Raison : Compte par jour, comme un établissement en plus (consigne de l'éditeur).

### Ligne 30

Actuel :

```text
    - chaque mois, chaque ligne du forfait d'un mois incomplet (validation, établissement ou compte ajouté ou arrêté, formule montée, suspension, résiliation) se paie prix × jours comptés ÷ jours du mois, arrondi une fois ; les factures en plus se paient pour le mois entier dès qu'un jour du mois compte, au plus haut nombre choisi du mois (décision de Claude, option recommandée) ;
```

Nouveau :

```text
    - chaque mois, chaque ligne du forfait d'un mois incomplet (validation, établissement, caisse d'un établissement ou compte ajouté ou arrêté, formule montée, suspension, résiliation) se paie prix × jours comptés ÷ jours du mois, arrondi une fois ; les factures en plus se paient pour le mois entier dès qu'un jour du mois compte, au plus haut nombre choisi du mois (décision de Claude, option recommandée) ;
```

Raison : Une caisse activée ou désactivée en cours de mois se paie au prorata de ses jours.

### Ligne 31

Actuel :

```text
    - suspension par l'éditeur, de la société ou d'un seul établissement (voir « Administration de l'éditeur ») : aucun jour de suspension par l'éditeur ne compte, quel que soit le motif, pour la société ou pour le seul établissement suspendu, les autres établissements de la société restant comptés ; le motif ne sert plus qu'à l'année : le motif « Fraude ou usage contraire aux conditions » est une faute de la société, les autres motifs de la liste (sécurité, décision d'une autorité ou de justice, demande du représentant légal) ne le sont pas ; l'éditeur rembourse par un avoir, à la levée, les jours entiers payés et non servis d'une suspension sans faute, pour la société ou pour le seul établissement suspendu (ligne d'un établissement en plus, ou part de la formule un jour où ses seuls établissements ouverts sont suspendus par l'éditeur sans faute) ; une suspension pour faute, comme une suspension pour impayé, ne se rembourse pas (décision de Claude, option recommandée ; remboursement à l'année d'une suspension sans faute : décision de l'éditeur ; suspension pour faute non remboursée : décision de l'éditeur).
```

Nouveau :

```text
    - suspension par l'éditeur, de la société ou d'un seul établissement (voir « Administration de l'éditeur ») : aucun jour de suspension par l'éditeur ne compte, quel que soit le motif, pour la société ou pour le seul établissement suspendu, les autres établissements de la société restant comptés ; le motif ne sert plus qu'à l'année : le motif « Fraude ou usage contraire aux conditions » est une faute de la société, les autres motifs de la liste (sécurité, décision d'une autorité ou de justice, demande du représentant légal) ne le sont pas ; l'éditeur rembourse par un avoir, à la levée, les jours entiers payés et non servis d'une suspension sans faute, pour la société ou pour le seul établissement suspendu (ligne d'un établissement en plus, ligne de sa caisse, ou part de la formule un jour où ses seuls établissements ouverts sont suspendus par l'éditeur sans faute) ; une suspension pour faute, comme une suspension pour impayé, ne se rembourse pas (décision de Claude, option recommandée ; remboursement à l'année d'une suspension sans faute : décision de l'éditeur ; suspension pour faute non remboursée : décision de l'éditeur).
```

Raison : Les jours d'une caisse d'un établissement suspendu sans faute se remboursent comme ceux de l'établissement.

### Ligne 33

Actuel :

```text
  - L'abonnement commence à la validation, après l'écran « Votre abonnement commence », qui en montre la formule, le paiement, chaque ligne de prix HT et TTC par mois, ou pour l'année, les établissements et les comptes comptés dès ce jour et la date de la première facture ; l'e-mail de la validation en accuse réception, avec ce prix et la version des conditions acceptées, dont la partie « Abonnement » dit, avant tout paiement, le paiement à l'année d'avance et non remboursé ; il dure sans terme fixé (C. civ., art. 1119, 1127-1 à 1127-3) (décision de Claude, option recommandée).
```

Nouveau :

```text
  - L'abonnement commence à la validation, après l'écran « Votre abonnement commence », qui en montre la formule, le paiement, chaque ligne de prix HT et TTC par mois, ou pour l'année, les établissements, les caisses et les comptes comptés dès ce jour et la date de la première facture ; l'e-mail de la validation en accuse réception, avec ce prix et la version des conditions acceptées, dont la partie « Abonnement » dit, avant tout paiement, le paiement à l'année d'avance et non remboursé ; il dure sans terme fixé (C. civ., art. 1119, 1127-1 à 1127-3) (décision de Claude, option recommandée).
```

Raison : L'écran « Votre abonnement commence » est l'endroit où la caisse se propose à la validation.

### Ligne 34

Actuel :

```text
  - Avant la validation, la page « Vérification » dit : « Rien n'est facturé avant la validation de votre société. » ; la création d'un établissement dit ce qu'il coûtera dès son ouverture : « Compris dans votre formule » s'il devient l'établissement compris ; sinon le prix d'un établissement en plus dans la formule en vigueur (« 20 € HT par mois » dans les quatre formules d'aujourd'hui), ou, à l'année, le prix des jours qui restent, moins 15 %, ou rien à payer s'il ne dépasse pas le nombre d'établissements en plus déjà payé pour l'année (voir « Abonnements · formules », « À l'année, l'abonnement paie ») (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Avant la validation, la page « Vérification » dit : « Rien n'est facturé avant la validation de votre société. » ; la création d'un établissement dit ce qu'il coûtera dès son ouverture : « Compris dans votre formule » s'il devient l'établissement compris ; sinon le prix d'un établissement en plus dans la formule en vigueur (« 20 € HT par mois » dans les quatre formules d'aujourd'hui), ou, à l'année, le prix des jours qui restent, moins 15 %, ou rien à payer s'il ne dépasse pas le nombre d'établissements en plus déjà payé pour l'année (voir « Abonnements · formules », « À l'année, l'abonnement paie ») ; hors d'un cabinet d'expertise comptable, elle dit aussi le prix de sa caisse, si le propriétaire l'ajoute (« Caisse de l'établissement : 20 € HT par mois, si vous l'ajoutez ») (décision de Claude, option recommandée).
```

Raison : La création d'un établissement dit déjà ce qu'il coûtera ; elle dit aussi le prix de la caisse.

### Ligne 45

Actuel :

```text
  - Une ligne par prix : la formule, avec chaque établissement compris du mois nommé, avec ses jours ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Une ligne par prix : la formule, avec chaque établissement compris du mois nommé, avec ses jours ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; la caisse de chaque établissement qui l'a (son établissement nommé, nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) (décision de Claude, option recommandée).
```

Raison : La facture de PILIQI porte une ligne par caisse.

### Ligne 51

Actuel :

```text
  - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement, lu sur sa fiche à la fin de la période facturée, l'établissement étant celui auquel le service est fourni ; la formule, les comptes en plus, les factures en plus et au-delà et la ligne « Espace du cabinet » prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec la mention de la « prestation à un professionnel établi dans un territoire tiers » de « Documents de vente » (CGI, art. 259, 1°, 294, 1, et 296, 1°, b) (décision de Claude, option recommandée).
```

Nouveau :

```text
  - TVA : la ligne de chaque établissement en plus et celle de chaque caisse prennent le territoire de leur établissement, lu sur sa fiche à la fin de la période facturée, l'établissement étant celui auquel le service est fourni ; la formule, les comptes en plus, les factures en plus et au-delà et la ligne « Espace du cabinet » prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec la mention de la « prestation à un professionnel établi dans un territoire tiers » de « Documents de vente » (CGI, art. 259, 1°, 294, 1, et 296, 1°, b) (décision de Claude, option recommandée).
```

Raison : Le service de la caisse est fourni à l'établissement : sa TVA suit son territoire (CGI, art. 259, 1°).

### Ligne 81

Actuel :

```text
  - Réactivation : une société résiliée et non effacée, ou suspendue pour impayé une fois le reste dû des factures échues payé, reprend son abonnement le jour même, dans la formule, avec les comptes et le nombre de factures qu'elle avait le dernier jour compté, payés chaque mois, au prix de la formule datée en vigueur ce jour-là, ses établissements ouverts comptés dès ce jour ; une société suspendue pour impayé à l'année reprend son année payée, sans la prolonger ; une société révoquée ou effacée, jamais (« Une société révoquée ne se réactive pas. », « Une société effacée ne se réactive pas : inscrivez-la de nouveau. ») : une nouvelle inscription du même SIREN crée une autre société (voir « Inscription et vérification de la société », « Vérification de la société ») (décision de l'éditeur, précisée par Claude, option recommandée).
```

Nouveau :

```text
  - Réactivation : une société résiliée et non effacée, ou suspendue pour impayé une fois le reste dû des factures échues payé, reprend son abonnement le jour même, dans la formule, avec les comptes, les caisses de ses établissements et le nombre de factures qu'elle avait le dernier jour compté, payés chaque mois, au prix de la formule datée en vigueur ce jour-là, ses établissements ouverts comptés dès ce jour ; une société suspendue pour impayé à l'année reprend son année payée, sans la prolonger ; une société révoquée ou effacée, jamais (« Une société révoquée ne se réactive pas. », « Une société effacée ne se réactive pas : inscrivez-la de nouveau. ») : une nouvelle inscription du même SIREN crée une autre société (voir « Inscription et vérification de la société », « Vérification de la société ») (décision de l'éditeur, précisée par Claude, option recommandée).
```

Raison : La réactivation dit ce que deviennent les caisses : elles reprennent comme elles étaient.

### Ligne 91

Actuel :

```text
- La tâche de facturation du mois lit les abonnements en cours (société, formule, état) ; puis, une société à la fois, par l'identifiant de la société, les périodes d'activité de ses seuls établissements, leur nom, leur code, leur territoire, leur date de création dans PILIQI et lequel est le siège, le territoire du siège gardé daté sur la société, et ses suspensions, jamais un document ; elle écrit la facture dans le contexte de cette société (décision de Claude, option recommandée).
```

Nouveau :

```text
- La tâche de facturation du mois lit les abonnements en cours (société, formule, état) ; puis, une société à la fois, par l'identifiant de la société, les périodes d'activité de ses seuls établissements et les périodes de leur caisse, leur nom, leur code, leur territoire, leur date de création dans PILIQI et lequel est le siège, le territoire du siège gardé daté sur la société, et ses suspensions, jamais un document ; elle écrit la facture dans le contexte de cette société (décision de Claude, option recommandée).
```

Raison : La tâche de facturation doit lire les périodes de caisse : lecture hors portée à nommer.

## `achats-et-stock.md`

### Ligne 20

Actuel :

```text
- Rachat à un particulier payé en espèces (livre de police) : l'argent sort de la caisse ouverte de la personne qui inscrit le rachat, par une sortie justifiée par ce rachat et comptée à la fermeture ; sans caisse ouverte, le rachat ne se paie pas en espèces.
```

Nouveau :

```text
- Rachat à un particulier payé en espèces (livre de police) : l'argent sort de la caisse ouverte de la personne qui inscrit le rachat, par une sortie justifiée par ce rachat et comptée à la fermeture ; sans caisse ouverte, le rachat ne se paie pas en espèces, sauf dans un établissement sans caisse, où la sortie se note « Hors des caisses » (voir « Caisse et clôtures », « Caisse de l'établissement »).
```

Raison : Un établissement « Objets d'occasion » sans caisse paie encore un rachat en espèces sous le plafond.

## `activites-et-limites.md`

### Ligne 37

Actuel :

```text
    - caisse sécurisée, caisses personnelles, clôtures et ticket Z ; débours ;
```

Nouveau :

```text
    - caisse sécurisée, clôtures et ticket Z ; caisse de l'établissement et caisses personnelles en option, jamais dans un cabinet (voir « Caisse et clôtures », « Caisse de l'établissement ») ; débours ;
```

Raison : Les caisses personnelles ne sont plus dans « ce qu'a tout établissement ».

## `administration-de-l-editeur.md`

### Ligne 32

Actuel :

```text
  - Une formule propre à une société (voir « Abonnements · formules ») porte l'identifiant de cette société ; la page publique, l'écran « Changer votre formule et vos options » d'une autre société et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé ; elle ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée). Elle part de la formule de la société, dont elle garde les fonctions, et fixe, datés, son prix mensuel HT, ses factures comprises par mois, le prix de la facture au-delà et ceux des options ; elle prend effet à la date que dit le devis accepté, sans l'annonce de trois mois d'un changement de prix ; une hausse de ses prix sans nouveau devis accepté, et son retrait par l'éditeur, suivent « Changement de prix » (voir « Abonnements ») ; retirée, la société suit la formule dont elle part, aux prix du jour, avec ses options et au plus 480 factures en plus ; quand le propriétaire choisit une des quatre formules dans « Changer votre formule et vos options », elle prend fin le jour où ce changement prend effet ; la fiche de l'éditeur la montre sans ses prix, qui se lisent dans le geste à deux qui l'a écrite et dans « Factures de PILIQI » ; la page « Abonnement » de sa société la montre avec ses prix, et « Changer votre formule et vos options » la montre en tête, son nombre de factures et son paiement, chaque mois ou à l'année, que dit le devis, ne changeant que par un nouveau devis, demandé par « Demander un devis » avec le même sujet ; la quitter pour une des quatre formules est une baisse, qui prend effet le 1er du mois suivant, ou à la fin de l'année payée, la société y choisissant son nombre de factures, au plus 490 en plus (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Une formule propre à une société (voir « Abonnements · formules ») porte l'identifiant de cette société ; la page publique, l'écran « Changer votre formule et vos options » d'une autre société et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé ; elle ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée). Elle part de la formule de la société, dont elle garde les fonctions, et fixe, datés, son prix mensuel HT, ses factures comprises par mois, le prix de la facture au-delà et ceux des options ; elle prend effet à la date que dit le devis accepté, sans l'annonce de trois mois d'un changement de prix ; une hausse de ses prix sans nouveau devis accepté, et son retrait par l'éditeur, suivent « Changement de prix » (voir « Abonnements ») ; retirée, la société suit la formule dont elle part, aux prix du jour, avec ses options et au plus 480 factures en plus ; quand le propriétaire choisit une des quatre formules dans « Changer votre formule et vos options », elle prend fin le jour où ce changement prend effet ; la fiche de l'éditeur la montre sans ses prix, qui se lisent dans le geste à deux qui l'a écrite et dans « Factures de PILIQI » ; la page « Abonnement » de sa société la montre avec ses prix, et « Changer votre formule et vos options » la montre en tête, son nombre de factures et son paiement, chaque mois ou à l'année, que dit le devis, ne changeant que par un nouveau devis, demandé par « Demander un devis » avec le même sujet ; la quitter pour une des quatre formules est une baisse, qui prend effet le 1er du mois suivant, ou à la fin de l'année payée, la société y choisissant son nombre de factures, au plus 480 en plus (décision de Claude, option recommandée).
```

Raison : HEAD (commit 78026949) met les factures en plus à 480 au plus (500 par mois) ; cette ligne disait encore 490 (critique, constat 1).

### Ligne 46

Actuel :

```text
  - Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI (ci-dessous, « De l'abonnement d'une société ») : la fiche d'une société ne montre que son identité, ses établissements (nom, code, SIRET, territoire, activités, état), ses comptes (nom, rôle, adresse de connexion du propriétaire, double authentification en service ou non, dernière connexion), sa vérification, son abonnement, ses procédures et ses ouvertures, jamais un montant, un nombre de documents, un client ni un produit (décision de Claude, option recommandée) ; seules les statistiques comptent des documents, sans société (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI (ci-dessous, « De l'abonnement d'une société ») : la fiche d'une société ne montre que son identité, ses établissements (nom, code, SIRET, territoire, activités, avec ou sans caisse, état), ses comptes (nom, rôle, adresse de connexion du propriétaire, double authentification en service ou non, dernière connexion), sa vérification, son abonnement, ses procédures et ses ouvertures, jamais un montant, un nombre de documents, un client ni un produit (décision de Claude, option recommandée) ; seules les statistiques comptent des documents, sans société (décision de Claude, option recommandée).
```

Raison : L'éditeur voit quels établissements ont une caisse (fiche de la société).

### Ligne 97

Actuel :

```text
- De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).
```

Nouveau :

```text
- De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, les caisses de ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).
```

Raison : La fiche de l'abonnement montre les caisses payées.

## `cabinet-hors-des-etablissements.md`

### Ligne 16

Actuel :

```text
  - Les huit cases, clés d'un référentiel fermé : « Factures : voir toutes celles de l'établissement » (tickets compris), « Paiements : voir », « Avoirs : voir », « Clôtures de caisse : voir toutes celles de l'établissement », « Factures d'achat : voir », « Avoirs fournisseur : voir », « Charges : voir, ajouter, saisir et valider » (voir « Charges et TVA ») et « Documents : télécharger les documents par période (ZIP ou CSV) ». Toutes sont cochées par défaut, sauf le téléchargement.
```

Nouveau :

```text
  - Les huit cases, clés d'un référentiel fermé : « Factures : voir toutes celles de l'établissement » (tickets compris), « Paiements : voir », « Avoirs : voir », « Clôtures : voir toutes celles de l'établissement », « Factures d'achat : voir », « Avoirs fournisseur : voir », « Charges : voir, ajouter, saisir et valider » (voir « Charges et TVA ») et « Documents : télécharger les documents par période (ZIP ou CSV) ». Toutes sont cochées par défaut, sauf le téléchargement.
```

Raison : Un établissement sans caisse a ses clôtures, faites d'elles-mêmes à minuit ; la case garde sa clé et dit ce qu'elle ouvre (critique, constat 14).

## `cabinets.md`

### Ligne 24

Actuel :

```text
  - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), avec les activités qu'il y coche (aucune en général), et y facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée).
```

Nouveau :

```text
  - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), avec les activités qu'il y coche (aucune en général), et y facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans jamais de caisse de l'établissement (voir « Caisse et clôtures », « Caisse de l'établissement »).
```

Raison : Un cabinet n'a jamais de caisse (demande de l'éditeur) ; il garde la caisse sécurisée de ses factures d'honoraires.

### Ligne 25

Actuel :

```text
    - Y vendent son propriétaire, là où il coche « Je vends moi-même ici », et les membres du cabinet à qui il y coche les autorisations de vente ; aucun compte d'un cabinet ne vend jamais chez un client.
```

Nouveau :

```text
    - Y vendent son propriétaire, là où il coche « Je vends moi-même ici », et les membres du cabinet à qui il y coche les autorisations de vente, sans caisse personnelle ; aucun compte d'un cabinet ne vend jamais chez un client.
```

Raison : Même raison.

### Ligne 64

Actuel :

```text
  - Pour un cabinet comme pour l'expert-comptable déclaré, « Factures : voir toutes celles de l'établissement » et « Clôtures de caisse : voir toutes celles de l'établissement » sont deux cases, chacune pour toutes les pièces de sa nature de l'établissement, jamais celles d'un seul vendeur ou d'une seule caisse (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Pour un cabinet comme pour l'expert-comptable déclaré, « Factures : voir toutes celles de l'établissement » et « Clôtures : voir toutes celles de l'établissement » sont deux cases, chacune pour toutes les pièces de sa nature de l'établissement, jamais celles d'un seul vendeur ou d'une seule caisse (décision de Claude, option recommandée).
```

Raison : Même nom que cabinet-hors-des-etablissements.md l. 16 (critique, constat 14).

## `caisse-et-clotures.md`

### Ligne 24

Actuel :

```text
    - Ils disent les moyens de paiement que la caisse de l'établissement accepte : les espèces toujours, sans case pour les retirer ; la carte bancaire, le chèque, le virement, les titres-restaurant et les chèques-vacances se retirent, avec l'aide « Affichez dans votre établissement les moyens de paiement que vous n'acceptez pas. » (décision de Claude).
```

Nouveau :

```text
    - Ils disent les moyens de paiement que la caisse de l'établissement accepte : les espèces toujours, sans case pour les retirer ; la carte bancaire, le chèque, le virement, les titres-restaurant et les chèques-vacances se retirent, avec l'aide « Affichez dans votre établissement les moyens de paiement que vous n'acceptez pas. » (décision de Claude) ; sans caisse, la page se réduit à ces moyens et s'appelle « Moyens de paiement » (décision de Claude, option recommandée).
```

Raison : Les moyens de paiement acceptés servent aussi aux factures : ils restent réglables sans caisse.

### Ligne 52

Actuel :

```text
      - ses ventes aux particuliers et leurs avoirs, chacun avec son nombre et ses montants par taux (à Saint-Martin, par taux de TGCA), puis leur net, qui est la base de l'e-reporting, moins les lignes qu'il ne reçoit pas (lignes exonérées par un motif hors de la facture électronique et de l'e-reporting, ventes d'un établissement hors des territoires de la TVA), qui restent dans la clôture ;
```

Nouveau :

```text
      - ses ventes aux particuliers et leurs avoirs, chacun avec son nombre et ses montants par taux (à Saint-Martin, par taux de TGCA), puis leur net, que l'e-reporting de la journée recoupe, moins les lignes qu'il ne reçoit pas (lignes exonérées par un motif hors de la facture électronique et de l'e-reporting, ventes d'un établissement hors des territoires de la TVA), qui restent dans la clôture ;
```

Raison : L'e-reporting se fait par journée, à la date de chaque vente, jamais d'après le contenu d'une clôture (facture-electronique.md l. 100, proposition de ce lot) : le net de la clôture le recoupe, il n'en est pas la base (critique, constat 3).

### Ligne 115

Actuel :

```text
    - C'est une attestation individuelle, conforme au modèle de l'administration ; PILIQI dit partout « caisse sécurisée », jamais « certifiée », faute de certificat d'un organisme accrédité.
```

Nouveau :

```text
    - C'est une attestation individuelle, conforme au modèle de l'administration ; PILIQI dit partout « caisse sécurisée » (« Registre sécurisé » au menu d'un établissement sans caisse, ci-dessous, « Caisse de l'établissement »), jamais « certifiée », faute de certificat d'un organisme accrédité.
```

Raison : Le nouveau nom du menu sans caisse ne contredit plus cette règle.

### Ligne 124

Actuel :

```text
  - Sans elle, l'établissement garde, sans rien payer de plus, la caisse sécurisée : registre signé, journal des événements, clôture du jour faite d'elle-même à son minuit, sans bouton, et son ticket Z, clôtures du mois et de l'exercice, grands totaux, archives, attestation et e-reporting, toute facture payée par un particulier y passant (CGI, art. 286, I, 3° bis ; BOI-TVA-DECLA-30-10-30) ; il vend par factures, sans ticket, « Sur place » et « À emporter » compris ; « Je vends moi-même ici » et les autorisations de vente valent pour les factures et leurs paiements, sans caisse personnelle ; un paiement en espèces se note depuis la fiche de son document, au nom de qui le note, et va dans « Hors des caisses » de la clôture du jour ; une route de la caisse rend « Cet établissement n'a pas de caisse. », le propriétaire y voyant aussi « Ajouter la caisse », qui mène à l'espace de la société (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Sans elle, l'établissement garde, sans rien payer de plus, la caisse sécurisée : registre signé, journal des événements, clôture du jour faite d'elle-même à son minuit, sans bouton, et son ticket Z, clôtures du mois et de l'exercice, grands totaux, archives, attestation et e-reporting, toute facture payée par un particulier y passant (CGI, art. 286, I, 3° bis ; BOI-TVA-DECLA-30-10-30) ; il vend par factures, sans ticket, « Sur place » et « À emporter » compris ; ses menus nomment la caisse sécurisée « Registre sécurisé », ses clôtures « Clôtures » et ses moyens de paiement « Moyens de paiement », sans « Caisse », « Ma caisse », « Les caisses » ni « Ventes en attente » ; « Je vends moi-même ici » et les autorisations de vente valent pour les factures et leurs paiements, sans caisse personnelle ; un paiement en espèces se note depuis la fiche de son document, au nom de qui le note, et va dans « Hors des caisses » de la clôture du jour ; une route de la caisse rend « Cet établissement n'a pas de caisse. », le propriétaire y voyant aussi « Ajouter la caisse », qui mène à l'espace de la société (décision de Claude, option recommandée).
```

Raison : HEAD dit ce que garde un établissement sans caisse, pas le nom de ses menus ; les écrans du panneau sans caisse (W27h) en ont besoin (QW27-5).

### Ligne 127

Actuel :

```text
  - Retirée, la caisse n'efface rien : tickets, relevés, clôtures, comptages et journaux se lisent et se téléchargent dix ans, « Les caisses » restant en lecture ; un ticket se transforme encore en facture, reçoit son avoir, se paie s'il reste dû et se réimprime depuis sa fiche ; un bon d'avoir garde son crédit ; chacun de ces mouvements en espèces va dans « Hors des caisses » ; reprise, la caisse continue le même registre, les mêmes séries et les mêmes grands totaux ; pendant la fermeture d'un établissement, sa caisse garde son état sans qu'aucun jour ne compte, et elle s'arrête pour toujours à sa cession (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Retirée, la caisse n'efface rien : tickets, relevés, clôtures, comptages et journaux se lisent et se téléchargent dix ans, « Les caisses » restant en lecture ; un ticket se transforme encore en facture, reçoit son avoir, se paie ou se contre-passe s'il reste dû et se réimprime depuis sa fiche ; le visa d'un bordereau de détaxe et son remboursement se notent encore ; un bon d'avoir garde son crédit ; chacun de ces mouvements en espèces va dans « Hors des caisses » ; reprise, la caisse continue le même registre, les mêmes séries et les mêmes grands totaux ; pendant la fermeture d'un établissement, sa caisse garde son état sans qu'aucun jour ne compte, et elle s'arrête pour toujours à sa cession (décision de Claude, option recommandée).
```

Raison : Un bordereau de détaxe émis avant le retrait se vise et se rembourse encore après ; un paiement saisi par erreur se contre-passe comme partout (proposition de l'étude W27 que HEAD ne reprend pas).

## `comptabilite.md`

### Ligne 17

Actuel :

```text
  - « Tenue par mon cabinet », seulement quand le lien ouvre au cabinet tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures de caisse, des factures d'achat, des avoirs fournisseur et des charges, et le partage de la banque en lecture seule : le dossier du cabinet bâtit ses écritures à partir des seules pièces que le lien lui ouvre ; la société ne saisit ni ne clôture rien de cet exercice, et son FEC est celui que le cabinet lui remet, copié dans la société à la remise ; si le lien prend fin avant la clôture, ou si le propriétaire retire l'un de ces accès après une confirmation qui le dit, la société reprend tout l'exercice dans PILIQI ;
```

Nouveau :

```text
  - « Tenue par mon cabinet », seulement quand le lien ouvre au cabinet tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures, des factures d'achat, des avoirs fournisseur et des charges, et le partage de la banque en lecture seule : le dossier du cabinet bâtit ses écritures à partir des seules pièces que le lien lui ouvre ; la société ne saisit ni ne clôture rien de cet exercice, et son FEC est celui que le cabinet lui remet, copié dans la société à la remise ; si le lien prend fin avant la clôture, ou si le propriétaire retire l'un de ces accès après une confirmation qui le dit, la société reprend tout l'exercice dans PILIQI ;
```

Raison : Même nom que cabinet-hors-des-etablissements.md l. 16 (critique, constat 14).

## `comptes-et-equipe.md`

### Ligne 33

Actuel :

```text
    - « Je vends moi-même ici » : il la coche seul, en redonnant son mot de passe, pour chaque établissement qu'il gère sur la page du lien d'inscription, à la création d'un établissement ou dans « Équipe de l'établissement », et la décoche quand sa caisse y est fermée ; chaque geste s'inscrit au journal d'audit et au journal des événements de l'établissement. Cochée, elle lui donne dans cet établissement les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle ; ses ventes sont à son nom, comme celles de tout vendeur, et comptent au tableau de bord « Vendeurs ».
```

Nouveau :

```text
    - « Je vends moi-même ici » : il la coche seul, en redonnant son mot de passe, pour chaque établissement qu'il gère sur la page du lien d'inscription, à la création d'un établissement ou dans « Équipe de l'établissement », et la décoche quand sa caisse personnelle, s'il en a une, y est fermée ; chaque geste s'inscrit au journal d'audit et au journal des événements de l'établissement. Cochée, elle lui donne dans cet établissement les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et, là où l'établissement a sa caisse, une caisse personnelle ; ses ventes sont à son nom, comme celles de tout vendeur, et comptent au tableau de bord « Vendeurs ».
```

Raison : « Je vends moi-même ici » sert aussi aux factures : seule la caisse personnelle dépend de l'option.

### Ligne 39

Actuel :

```text
    - S'il y est autorisé, il contre-passe un paiement saisi par erreur, envoie ou relance une facture ou un avoir déjà émis, fixe le prix de référence d'un service au catalogue, clôture la journée et ferme la caisse d'un vendeur.
```

Nouveau :

```text
    - S'il y est autorisé, il contre-passe un paiement saisi par erreur, envoie ou relance une facture ou un avoir déjà émis, fixe le prix de référence d'un service au catalogue et, là où l'établissement a sa caisse, clôture la journée et ferme la caisse d'un vendeur.
```

Raison : Sans caisse, la journée se clôt d'elle-même à minuit, sans bouton, et il n'y a pas de caisse de vendeur (caisse-et-clotures.md l. 124) (critique, constat 11).

### Ligne 93

Actuel :

```text
  - Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétaire qui vend lui-même dans plusieurs, ferme sa caisse d'un établissement avant d'encaisser dans un autre ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun.
```

Nouveau :

```text
  - Caisse, là où l'établissement l'a : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ; un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétaire qui vend lui-même dans plusieurs, ferme sa caisse d'un établissement avant d'encaisser dans un autre ; une personne qui a un compte dans deux établissements peut avoir une caisse ouverte avec chacun.
```

Raison : La règle d'une caisse ouverte à la fois ne vise que les établissements qui ont une caisse.

## `demandes-repetees.md`

### Ligne 14

Actuel :

```text
- Demandes répétées : chaque émission, vente à la caisse, émission de devis, transformation d'un ticket en facture, paiement, contre-passation, avoir, remboursement, dépôt de garantie reçu, rendu ou gardé (reçu d'indemnité compris), visa d'un bordereau de détaxe, remboursement de la détaxe, envoi, fermeture de caisse, clôture du jour, validation d'achat, prorata prévisionnel et CA3 notée porte un jeton unique, lié au contenu de la demande (celui de la caisse est celui de son panier ; celui d'un paiement en ligne, l'identifiant de l'événement du prestataire de paiement).
```

Nouveau :

```text
- Demandes répétées : chaque émission, vente à la caisse, émission de devis, transformation d'un ticket en facture, paiement, contre-passation, avoir, remboursement, dépôt de garantie reçu, rendu ou gardé (reçu d'indemnité compris), visa d'un bordereau de détaxe, remboursement de la détaxe, envoi, fermeture de caisse, ajout ou retrait de la caisse d'un établissement ou annulation de son retrait, clôture du jour, validation d'achat, prorata prévisionnel et CA3 notée porte un jeton unique, lié au contenu de la demande (celui de la caisse est celui de son panier ; celui d'un paiement en ligne, l'identifiant de l'événement du prestataire de paiement).
```

Raison : Le geste porte un jeton, comme tout changement d'option.

## `demonstration.md`

### Ligne nouvelle 40 (fin du fichier)

Nouveau :

```text
- La démonstration montre un établissement qui a sa caisse et un établissement sans caisse, chacun avec son menu, et la page publique des abonnements son option « Caisse de l'établissement » (voir « Abonnements · formules », « Caisse de l'établissement ») (décision de Claude, option recommandée).
```

Raison : Règle nouvelle ajoutée en fin de fichier.

## `documents-de-vente.md`

### Ligne 30

Actuel :

```text
      - « TK » : tickets, à la caisse ou faits hors de la caisse ;
```

Nouveau :

```text
      - « TK » : tickets, à la caisse ou faits hors de la caisse, seulement dans un établissement qui a sa caisse (voir « Caisse et clôtures », « Caisse de l'établissement ») ;
```

Raison : Le ticket est le document du comptoir : sans caisse, les ventes sont des factures (question Q2, option a).

### Ligne 45

Actuel :

```text
    - Elle exige l'identité légale complète de la société : raison sociale, forme juridique, SIREN, immatriculation (RCS, RM ou mention de dispense), adresse du siège ou, pour un entrepreneur individuel, de l'entreprise, n° de TVA hors franchise et hors de Saint-Martin, de Saint-Barthélemy et de Saint-Pierre-et-Miquelon, et capital social pour toute société commerciale (SARL, EURL, SAS, SASU, SA, SCA, SE, SNC, SCS et leurs variantes), ainsi que le SIRET et l'adresse de l'établissement. Les tickets restent possibles.
```

Nouveau :

```text
    - Elle exige l'identité légale complète de la société : raison sociale, forme juridique, SIREN, immatriculation (RCS, RM ou mention de dispense), adresse du siège ou, pour un entrepreneur individuel, de l'entreprise, n° de TVA hors franchise et hors de Saint-Martin, de Saint-Barthélemy et de Saint-Pierre-et-Miquelon, et capital social pour toute société commerciale (SARL, EURL, SAS, SASU, SA, SCA, SE, SNC, SCS et leurs variantes), ainsi que le SIRET et l'adresse de l'établissement. Les tickets restent possibles là où l'établissement a sa caisse.
```

Raison : Sans caisse active, il n'y a pas de ticket.

### Ligne 103

Actuel :

```text
    - Une facture ou un ticket fait hors de la caisse s'émet et s'encaisse d'un seul geste (« Émettre et encaisser »), en un ou plusieurs modes, en tout ou en partie.
```

Nouveau :

```text
    - Une facture, ou un ticket là où l'établissement a sa caisse, fait hors de la caisse s'émet et s'encaisse d'un seul geste (« Émettre et encaisser »), en un ou plusieurs modes, en tout ou en partie.
```

Raison : Un ticket n'existe que là où la caisse est active.

## `ecrans.md`

### Ligne 101

Actuel :

```text
  - Le menu et la palette d'un établissement qui n'a pas coché « Revente d'articles », celui d'un cabinet d'expertise comptable compris, n'ont ni « Fournisseurs », ni « Avoirs fournisseur », ni « Inventaire d'ouverture », ni « Prix de vente » (voir « Société et établissements », « Prix et TVA des ventes ») ; du groupe « Achats », ils ne gardent que « Factures d'achat », réduite à son onglet « Reçues », sans onglet ni bouton de facture d'achat : ses factures électroniques reçues s'y lisent, s'y refusent, s'y contestent et, celles de frais, s'y importent en charge (voir « Facture électronique et e-reporting », « Écran des factures reçues ») ; ils gardent les écrans de tout établissement, caisse sécurisée, clôtures, « Les caisses » et e-reporting compris (voir « Caisse et clôtures ») (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Le menu et la palette d'un établissement qui n'a pas coché « Revente d'articles », celui d'un cabinet d'expertise comptable compris, n'ont ni « Fournisseurs », ni « Avoirs fournisseur », ni « Inventaire d'ouverture », ni « Prix de vente » (voir « Société et établissements », « Prix et TVA des ventes ») ; du groupe « Achats », ils ne gardent que « Factures d'achat », réduite à son onglet « Reçues », sans onglet ni bouton de facture d'achat : ses factures électroniques reçues s'y lisent, s'y refusent, s'y contestent et, celles de frais, s'y importent en charge (voir « Facture électronique et e-reporting », « Écran des factures reçues ») ; ils gardent les écrans de tout établissement, caisse sécurisée, clôtures et e-reporting compris, et ceux de la caisse de l'établissement là où l'établissement l'a, jamais dans un cabinet (voir « Caisse et clôtures », « Caisse de l'établissement ») (décision de Claude, option recommandée).
```

Raison : Le menu d'un cabinet n'a plus « Les caisses » ; celui d'un établissement sans caisse non plus.

## `emails-audit-fichiers.md`

### Ligne 38

Actuel :

```text
- Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des établissements, leurs activités et la case « Je vends moi-même ici » du propriétaire compris) s'inscrivent au journal d'audit de la société.
```

Nouveau :

```text
- Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des établissements, leurs activités, l'ajout et le retrait de leur caisse et la case « Je vends moi-même ici » du propriétaire compris) s'inscrivent au journal d'audit de la société.
```

Raison : Activer et désactiver une caisse s'inscrit au journal d'audit.

## `facture-electronique.md`

### Ligne 100

Actuel :

```text
  - Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations, suivies jusqu'à l'accusé de réception, journées manquées rattrapées. Les factures émises avant la connexion se transmettent par un bouton ; une société connectée après la date de son obligation rattrape aussi les périodes d'e-reporting dues depuis cette date, et rien avant : l'onglet « À rattraper » les montre « En retard », et « Tout rattraper » les transmet (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Les ventes aux particuliers sont déclarées par journée ayant des opérations, à la date de chaque vente, et les paiements par jour d'encaissement, jamais d'après le contenu d'une clôture, avec ou sans caisse de l'établissement (décision de Claude, option recommandée) ; elles sont suivies jusqu'à l'accusé de réception, journées manquées rattrapées. Les factures émises avant la connexion se transmettent par un bouton ; une société connectée après la date de son obligation rattrape aussi les périodes d'e-reporting dues depuis cette date, et rien avant : l'onglet « À rattraper » les montre « En retard », et « Tout rattraper » les transmet (décision de Claude, option recommandée).
```

Raison : Les fiches de la DGFiP demandent des données par jour, pas par clôture de caisse ; sans caisse au comptoir, la règle reste juste (étude de droit, R7).

## `hebergement-chantiers-location.md`

### Ligne 55

Actuel :

```text
    - La caisse de l'établissement y ajoute une consommation par « Mettre sur la chambre », au lieu de l'encaisser ; une ligne ajoutée ne s'efface jamais : elle s'annule par une ligne tracée, inscrite au journal des événements (voir « Caisse et clôtures »).
```

Nouveau :

```text
    - La caisse de l'établissement y ajoute une consommation par « Mettre sur la chambre », au lieu de l'encaisser, ou, sans caisse, la page du séjour par « Ajouter une consommation » (décision de Claude, option recommandée) ; une ligne ajoutée ne s'efface jamais : elle s'annule par une ligne tracée, inscrite au journal des événements (voir « Caisse et clôtures »).
```

Raison : Un hébergement sans caisse note encore les consommations de ses clients.

### Ligne 57

Actuel :

```text
    - Au départ, « Facturer le séjour » émet un seul ticket ou une seule facture, aux prix notés sur le séjour : les nuitées, les consommations et la taxe de séjour, chaque ligne calculée une seule fois à l'émission, comme toute vente ; le séjour se ferme alors.
```

Nouveau :

```text
    - Au départ, « Facturer le séjour » émet un seul ticket ou une seule facture (une facture sans caisse), aux prix notés sur le séjour : les nuitées, les consommations et la taxe de séjour, chaque ligne calculée une seule fois à l'émission, comme toute vente ; le séjour se ferme alors.
```

Raison : Sans caisse, pas de ticket (question Q2, option a).

## `inscription-et-verification.md`

### Ligne 51

Actuel :

```text
  - Avant la validation, aucune opération commerciale réelle (ticket, facture, avoir, paiement, devis numéroté, PDF d'un document, e-mail à un client, transmission). La société se configure (identité, établissements et leurs activités, équipe, catalogue et, dans un établissement qui a coché « Revente d'articles », achats) ; un cabinet d'expertise comptable configure de même son identité, ses établissements et les membres du cabinet.
```

Nouveau :

```text
  - Avant la validation, aucune opération commerciale réelle (ticket, facture, avoir, paiement, devis numéroté, PDF d'un document, e-mail à un client, transmission). La société se configure (identité, établissements et leurs activités, équipe, catalogue et, dans un établissement qui a coché « Revente d'articles », achats) ; un cabinet d'expertise comptable configure de même son identité, ses établissements et les membres du cabinet ; aucune caisse d'un établissement ne s'ajoute avant la validation (voir « Caisse et clôtures », « Caisse de l'établissement »).
```

Raison : Pas de caisse avant la validation.

### Ligne 71

Actuel :

```text
  - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, avec les activités qu'il choisit, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; qui y vend suit « Cabinets d'expertise comptable » et « Comptes et équipe ».
```

Nouveau :

```text
  - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, avec les activités qu'il choisit, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, sans caisse de l'établissement, facture électronique) ; qui y vend suit « Cabinets d'expertise comptable » et « Comptes et équipe ».
```

Raison : Un cabinet n'a jamais de caisse.

### Ligne 72

Actuel :

```text
  - Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris.
```

Nouveau :

```text
  - Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris, avec ou sans caisse de l'établissement (voir « Caisse et clôtures », « Caisse de l'établissement »).
```

Raison : La couche légale ne dépend pas de l'option.

## `isolation-espace-de-la-societe.md`

### Ligne nouvelle 74 (fin du fichier)

Nouveau :

```text
  - Dans l'espace de la société, pour le propriétaire et l'administrateur qui a accès à tous les établissements : si chaque établissement de sa portée a sa caisse (depuis quand, retrait à venir), lu dans les périodes de caisse par une requête filtrée par la société et ces établissements, pour la liste et la fiche des établissements, « Changer votre formule et vos options », la proposition de la validation et l'« À faire » ; seul le propriétaire écrit une période, dans le contexte de l'établissement visé, relu dans la société active avant l'écriture (voir « Caisse et clôtures », « Caisse de l'établissement ») (décision de Claude, option recommandée).
```

Raison : Règle nouvelle ajoutée en fin de fichier.

## `livre-de-police-et-occasion.md`

### Ligne 86

Actuel :

```text
    - « Régler le déposant », sur la ligne du dépôt : montant (la somme due par défaut, jamais plus), mode, date et référence ; c'est le paiement de la facture d'achat du dépôt ; en espèces, il sort de la caisse ouverte de qui le note et suit le plafond ci-dessus ; une erreur se corrige par une contre-passation liée (décision de Claude).
```

Nouveau :

```text
    - « Régler le déposant », sur la ligne du dépôt : montant (la somme due par défaut, jamais plus), mode, date et référence ; c'est le paiement de la facture d'achat du dépôt ; en espèces, il sort de la caisse ouverte de qui le note, ou « Hors des caisses » sans caisse, et suit le plafond ci-dessus ; une erreur se corrige par une contre-passation liée (décision de Claude).
```

Raison : Même raison, pour le règlement d'un déposant.

## `lois-a-relire.md`

### Ligne 64

Actuel :

```text
- **S073** (source non officielle) · CIBS, L. 216-40, et CGI, art. 1770 duodecies, dans leur version au 01/01/2027, loi n° 2026-534 du 25/06/2026 et son décret d'application (JO), BOI-TVA-DECLA-30-10-30 et BOI-LETTRE-000242 : l'attestation individuelle de l'éditeur vaut-elle encore après le 31/12/2026, ou seul le certificat d'un organisme accrédité ? Jusqu'au 31/12/2026, elle est confirmée (loi n° 2026-103, art. 125 ; ACTU-2026-00073). Règles : `caisse-et-clotures.md`, « Une attestation de l'éditeur par établissement » et « Les données archivées de la caisse ». Aussi L26. Sans attestation dans le texte lu, l'éditeur choisit entre un certificat (NF 525 ou équivalent) et dire aux sociétés que PILIQI ne couvre plus cette preuve.
```

Nouveau :

```text
- **S073** (source non officielle) · CIBS, L. 216-40, et CGI, art. 1770 duodecies, dans leur version au 01/01/2027, loi n° 2026-534 du 25/06/2026 et son décret d'application (JO), BOI-TVA-DECLA-30-10-30 et BOI-LETTRE-000242 : l'attestation individuelle de l'éditeur vaut-elle encore après le 31/12/2026, ou seul le certificat d'un organisme accrédité ? Jusqu'au 31/12/2026, elle est confirmée (loi n° 2026-103, art. 125 ; ACTU-2026-00073). L. 216-40 est le numéro de l'ordonnance n° 2026-671 ; l'art. 286 du CGI reste en vigueur (ordonnance n° 2025-1247, art. 15 ; BOI-RES-TVA-000253, § 2.1 et 2.3) ; l'art. 1770 duodecies réécrit et le LPF, L. 80 O, ne nomment que le « certificat ». Règles : `caisse-et-clotures.md`, « Une attestation de l'éditeur par établissement » et « Les données archivées de la caisse ». Aussi L26. Sans attestation dans le texte lu, l'éditeur choisit entre un certificat (NF 525 ou équivalent) et dire aux sociétés que PILIQI ne couvre plus cette preuve.
```

Raison : Ce que l'étude de droit du lot a lu le 22/12/2026 ; la question reste ouverte.

### Ligne nouvelle 203 (fin du fichier)

Nouveau :

```text

```

Raison : Ligne vide de mise en page, ajoutée en fin de fichier.

### Ligne nouvelle 204 (fin du fichier)

Nouveau :

```text
### Caisse de l'établissement (lot qui la code)
```

Raison : Règle nouvelle ajoutée en fin de fichier.

### Ligne nouvelle 205 (fin du fichier)

Nouveau :

```text

```

Raison : Ligne vide de mise en page, ajoutée en fin de fichier.

### Ligne nouvelle 206 (fin du fichier)

Nouveau :

```text
- **W27-1** · BOI-TVA-DECLA-30-10-30, § 1, 30, 40 et 170 (BOFiP), avec le CIBS, art. L. 216-40, et le CGI, art. 286, I, 3° bis : un logiciel de facturation qui enregistre les paiements de particuliers est un système de caisse, avec ou sans caisse de l'établissement, et la tolérance sur les clôtures. Règle : `caisse-et-clotures.md`, « Caisse de l'établissement ».
```

Raison : Règle nouvelle ajoutée en fin de fichier.

## `paiements-et-avoirs.md`

### Ligne 17

Actuel :

```text
    - Les titres-restaurant et les chèques-vacances sont des modes de tout établissement, sans règle de TVA propre. Ils se proposent partout, et un établissement qui ne les accepte pas les retire dans les réglages de sa caisse (voir « Caisse et clôtures », « Réglages de la caisse » ; décision de Claude).
```

Nouveau :

```text
    - Les titres-restaurant et les chèques-vacances sont des modes de tout établissement, sans règle de TVA propre. Ils se proposent partout, et un établissement qui ne les accepte pas les retire dans les réglages de sa caisse, ou dans ses « Moyens de paiement » sans caisse (voir « Caisse et clôtures », « Réglages de la caisse » ; décision de Claude).
```

Raison : Sans caisse, les moyens se règlent dans « Moyens de paiement ».

### Ligne 29

Actuel :

```text
    - Les espèces restent toujours un moyen accepté : elles ont cours légal, et les refuser est une contravention (code pénal, R. 642-3) ; les motifs de refus (billets abîmés, plus de cinquante pièces, faux suspecté) restent ceux du vendeur, et PILIQI ne compte ni les billets ni les pièces. Les autres moyens se retirent dans les réglages de la caisse (voir « Caisse et clôtures ») (décision de Claude).
```

Nouveau :

```text
    - Les espèces restent toujours un moyen accepté : elles ont cours légal, et les refuser est une contravention (code pénal, R. 642-3) ; les motifs de refus (billets abîmés, plus de cinquante pièces, faux suspecté) restent ceux du vendeur, et PILIQI ne compte ni les billets ni les pièces. Les autres moyens se retirent dans les réglages de la caisse, ou dans les « Moyens de paiement » sans caisse (voir « Caisse et clôtures ») (décision de Claude).
```

Raison : Même raison.

### Ligne 63

Actuel :

```text
    - C'est une opération de la caisse sécurisée, signée et chaînée, liée à son avoir (pour un trop-perçu, au paiement qui l'a fait : décision de Claude, option recommandée), avec son jeton, inscrite au journal d'audit et comptée dans la clôture du jour par mode, à part des encaissements (voir « Caisse et clôtures ») ; en espèces, elle sort de la caisse ouverte de qui la note, dont le relevé la compte à part, et elle est refusée au-delà de 1 000,00 € (code monétaire et financier, L. 112-6, plafond des espèces ci-dessus) (décision de Claude).
```

Nouveau :

```text
    - C'est une opération de la caisse sécurisée, signée et chaînée, liée à son avoir (pour un trop-perçu, au paiement qui l'a fait : décision de Claude, option recommandée), avec son jeton, inscrite au journal d'audit et comptée dans la clôture du jour par mode, à part des encaissements (voir « Caisse et clôtures ») ; en espèces, elle sort de la caisse ouverte de qui la note, dont le relevé la compte à part, ou, sans caisse, se note « Hors des caisses », et elle est refusée au-delà de 1 000,00 € (code monétaire et financier, L. 112-6, plafond des espèces ci-dessus) (décision de Claude).
```

Raison : Un remboursement en espèces reste possible sans caisse.

### Ligne 66

Actuel :

```text
    - Le remboursement de la TVA au voyageur après le visa d'un bordereau de détaxe n'est pas un retour : c'est une opération de caisse à part, signée et chaînée, liée au ticket et au bordereau, comptée à part dans la clôture du jour (étape 3) ; elle porte son jeton de demande répétée et s'inscrit au journal d'audit, comme le visa (voir « Territoires et ventes hors de France », « Détaxe »).
```

Nouveau :

```text
    - Le remboursement de la TVA au voyageur après le visa d'un bordereau de détaxe n'est pas un retour : c'est une opération de caisse à part, signée et chaînée, liée au ticket et au bordereau, comptée à part dans la clôture du jour (étape 3), et « Hors des caisses » quand la caisse a été retirée depuis le ticket (voir « Caisse et clôtures », « Caisse de l'établissement ») ; elle porte son jeton de demande répétée et s'inscrit au journal d'audit, comme le visa (voir « Territoires et ventes hors de France », « Détaxe »).
```

Raison : Le visa d'une détaxe peut arriver des mois après la vente, quand la caisse n'est plus active : le remboursement reste possible.

### Ligne 69

Actuel :

```text
    - Un avoir fait au client comptoir sert de bon d'avoir : son numéro et son code de contrôle (ci-dessous) permettent d'imputer son crédit sur une prochaine vente à la caisse, quel qu'en soit le client, ou sur un ticket du client comptoir resté dû, avec au moins une part payée, qui signe l'imputation et dont la contre-passation la rend au bon (les bons n'y règlent donc jamais seuls tout ce qui reste dû) (décision de Claude, option recommandée).
```

Nouveau :

```text
    - Un avoir fait au client comptoir sert de bon d'avoir : son numéro et son code de contrôle (ci-dessous) permettent d'imputer son crédit sur une prochaine vente à la caisse, ou, la caisse retirée, sur une facture de l'établissement, quel qu'en soit le client, ou sur un ticket du client comptoir resté dû, avec au moins une part payée, qui signe l'imputation et dont la contre-passation la rend au bon (les bons n'y règlent donc jamais seuls tout ce qui reste dû) (décision de Claude, option recommandée).
```

Raison : Un bon d'avoir garde sa valeur pour le client après la désactivation de la caisse.

### Ligne 83

Actuel :

```text
    - Il désigne son contrat de location et son client ; il se reçoit et se rend, en un mode de règlement, par un compte autorisé à encaisser dans l'établissement, dans sa caisse ouverte, qui le compte à part (voir « Caisse et clôtures ») ; un dépôt rendu en espèces sort de cette caisse, et jamais plus n'est rendu que ce qui a été reçu.
```

Nouveau :

```text
    - Il désigne son contrat de location et son client ; il se reçoit et se rend, en un mode de règlement, par un compte autorisé à encaisser dans l'établissement, dans sa caisse ouverte, qui le compte à part, ou « Hors des caisses » sans caisse (voir « Caisse et clôtures ») ; un dépôt rendu en espèces sort de cette caisse, et jamais plus n'est rendu que ce qui a été reçu.
```

Raison : Un établissement « Location » sans caisse reçoit et rend ses dépôts de garantie.

## `societe-et-etablissements.md`

### Ligne 21

Actuel :

```text
  - Dans une société suspendue, résiliée ou révoquée, fermer un établissement reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités, « Je vends moi-même ici ») est refusé.
```

Nouveau :

```text
  - Dans une société suspendue, résiliée ou révoquée, fermer un établissement ou retirer sa caisse reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités, ajout de sa caisse, « Je vends moi-même ici ») est refusé.
```

Raison : En lecture seule, la caisse ne s'active pas ; la désactiver allège la facture et reste permis.

### Ligne 96

Actuel :

```text
    - Chacun garde sa caisse, ses stocks, ses ventes, ses factures, ses clients, ses produits, son équipe, ses activités et ses paramètres locaux (coordonnées, références d'acheteur, barème, relances, échéance et mentions des factures) ; les fournisseurs sont ceux de la société (voir « Clients, produits, fournisseurs ») ; aucun n'a de privilège sur les autres, un établissement principal peut seulement être indiqué. L'établissement principal est une indication, un seul à la fois par société, ce que la base garantit, que le propriétaire ou l'administrateur autorisé change après une confirmation, l'écran disant « établissement principal », jamais « siège » : il ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l'établissement compris du forfait, et ne sert que là où une règle le nomme (livre de police, R. 321-2) ; un établissement cédé ne le devient pas ; chaque changement s'inscrit au journal d'audit de la société, avec l'ancien et le nouveau (décision de Claude, option recommandée).
```

Nouveau :

```text
    - Chacun garde sa caisse quand il l'a, ses stocks, ses ventes, ses factures, ses clients, ses produits, son équipe, ses activités et ses paramètres locaux (coordonnées, références d'acheteur, barème, relances, échéance et mentions des factures) ; les fournisseurs sont ceux de la société (voir « Clients, produits, fournisseurs ») ; aucun n'a de privilège sur les autres, un établissement principal peut seulement être indiqué. L'établissement principal est une indication, un seul à la fois par société, ce que la base garantit, que le propriétaire ou l'administrateur autorisé change après une confirmation, l'écran disant « établissement principal », jamais « siège » : il ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l'établissement compris du forfait, et ne sert que là où une règle le nomme (livre de police, R. 321-2) ; un établissement cédé ne le devient pas ; chaque changement s'inscrit au journal d'audit de la société, avec l'ancien et le nouveau (décision de Claude, option recommandée).
```

Raison : Tout établissement n'a plus de caisse.

## `tableau-de-bord.md`

### Ligne 15

Actuel :

```text
  - Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse ») sépare le TTC vendu, les encaissements par mode, le crédit d'avoir utilisé et le reste dû.
```

Nouveau :

```text
  - Là où l'établissement a sa caisse, le relevé de caisse de chaque compte qui vend (« Fermer ma caisse ») sépare le TTC vendu, les encaissements par mode, le crédit d'avoir utilisé et le reste dû.
```

Raison : Sans caisse, il n'y a ni caisse personnelle ni relevé de caisse (caisse-et-clotures.md l. 124) (critique, constat 10).

### Ligne 26

Actuel :

```text
    - les raccourcis que permettent les droits de la personne (« Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat ») ;
```

Nouveau :

```text
    - les raccourcis que permettent les droits de la personne (« Caisse » là où l'établissement l'a, « Nouvelle facture », « Nouveau devis », « Facture d'achat ») ;
```

Raison : Pas de raccourci vers une caisse qui n'est pas active.

### Ligne 27

Actuel :

```text
    - « Aujourd'hui » : les ventes du jour nettes des avoirs, TTC puis HT, avec le nombre de tickets et de factures ; l'encaissé du jour par mode, les dépôts de garantie reçus et rendus à part ; le panier moyen TTC ; l'état des caisses ; pour qui ne voit que ses factures, ses seules ventes, ses encaissements et « Ma caisse » ;
```

Nouveau :

```text
    - « Aujourd'hui » : les ventes du jour nettes des avoirs, TTC puis HT, avec le nombre de tickets et de factures ; l'encaissé du jour par mode, les dépôts de garantie reçus et rendus à part ; le panier moyen TTC ; l'état des caisses, là où l'établissement a sa caisse ; pour qui ne voit que ses factures, ses seules ventes, ses encaissements et « Ma caisse » ;
```

Raison : Sans caisse active, il n'y a pas de caisse personnelle à montrer.
