# Relecture du groupe A : abonnements.md et abonnements-formules.md

## Vérificateur

Commande : `python3 -I verifier.py abonnements.md abonnements-formules.md`, après mes corrections.

- Résultat : 0 erreur. Toutes les alertes sauf une sont « aucun journal ne le réclame » ; elles concernent les fichiers des autres groupes.
- La seule alerte sur mes fichiers : « abonnements-formules.md l. 64 : S133 ne vise pas ce fichier dans la synthèse ». C'est voulu. L'option a de S133 écrit « à la fin de formules et dans administration l. 30 », mais le champ `ou` de la synthèse ne vise que l'administration : la cible de la synthèse est incomplète.
- Au premier passage, il y avait une ERREUR : « api-et-webhooks.md : front matter changé » (groupe B). Elle avait disparu au passage suivant.
- Tailles (`LC_ALL=C.UTF-8 wc -m`) : abonnements.md 32 226 caractères sur 97 lignes ; abonnements-formules.md 23 718 caractères sur 53 lignes.
- Le front matter est inchangé, aucun numéro de ligne n'est cité et les deux journaux se chargent.

## Comparaison des deux anciens fichiers avec les deux nouveaux

J'ai découpé chaque ancienne ligne des deux fichiers en morceaux de phrase, puis cherché chaque morceau dans l'union des deux nouveaux fichiers (script : `relecture/A/scripts/clauses.py`). J'ai repris un à un les morceaux absents.

Chaque morceau absent est dans l'un de ces cas :
- retiré par le `disparait` d'un élément : S104 à S128, S094, S096, S100, S103, S129, S173 ;
- réécrit ailleurs avec le même sens ;
- dit par cabinets.md ou activites-et-limites.md : S129 et S130, groupes C et D, que j'ai vérifiés.

Aucune règle ne s'est perdue dans le partage, et aucune mention de décision d'une règle gardée ne manque.

Les montants, dates et délais sont les mêmes partout. Aucun autre fichier de `nouveau/` ne cite un prix de l'abonnement.
- Prix des formules : 13, 25, 45 et 79 € HT par mois.
- Options : 20 € HT par établissement en plus, 5 € HT par compte en plus.
- Factures : 0,20 € HT par facture en plus, 0,30 € HT par facture au-delà ; on en choisit de 30 à 490, et à partir de 500 c'est sur devis ; alertes à 80 %.
- Paiement à l'année : 15 % de moins.
- Prix gardés et aucune hausse : 12 mois après la validation. Changement de prix annoncé 3 mois avant, renouvellement de l'année annoncé 1 mois avant.
- Factures de PILIQI : émises le 1er à 7 h, heure de Paris ; échéance le 15, ou 14 jours après l'envoi s'il tombe plus tard, et jamais plus de 60 jours.
- Impayé : relance le lendemain, puis 7 jours après ; mise en demeure le 15e jour ; suspension le 30e jour et au moins 8 jours après la mise en demeure ; résolution possible après 3 mois. Préavis de 6 mois quand l'éditeur met fin sans faute de la société.
- Baisse : le 1er du mois suivant, ou à la fin de l'année payée.
- Résiliation : chaque mois, à la fin du jour choisi ; à l'année, à la fin de l'année payée ou plus tôt.

## Fautes corrigées

1. **abonnements.md, « Ajouter, changer ou retirer le moyen de paiement »** (partie « Paiement »)
   - Avant : la liste des gestes réservés au propriétaire (double authentification, poste reconnu, jeton, journal d'audit) ne nommait pas les gestes de la formule.
   - Après : la liste ajoute « changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir », puis « pour la formule, les options et le paiement, voir aussi « Abonnements · formules », « Changer la formule, les options » ». Mention S131 ajoutée.
   - Pourquoi : G3-45, le point de S131, demande de compléter « dans leur propre ligne » quatre listes, dont abonnements.md l. 73. Les listes de comptes-et-equipe.md et connexion-et-securite.md le sont déjà. C'est le risque 2 du rédacteur.
   - Journal : ancienne l. 73 → « réécrite », S131.
2. **abonnements.md, « La mise en demeure et le bandeau de la lecture seule »**
   - Avant : « tout reprend le jour même du paiement du reste dû ».
   - Après : « … du reste dû des factures échues ». Mention S182 ajoutée.
   - Pourquoi : la ligne « se lève d'elle-même » et la réactivation disent déjà « reste dû des factures échues » (S182). Le message doit dire la même condition.
   - Journal : ancienne l. 80 → « réécrite », S182.
3. **abonnements.md, « Avant la validation, la page « Vérification » »**
   - Avant : mention « S119 ».
   - Après : mention « S119, S139 ».
   - Pourquoi : « ou rien à payer s'il ne dépasse pas le nombre d'établissements en plus déjà payé pour l'année » vient de S139.
   - Journal : S mis à jour.
4. **abonnements-formules.md, « La suspension et la résiliation ne sont pas une baisse »**
   - Avant : une société hors de la Complète « qui reçoit une demande de rattachement ou veut désigner un cabinet » voit « Passer à la Complète ».
   - Après : pour désigner un cabinet, « Passer à la Complète » ; pour une demande reçue, « une demande de rattachement qu'elle reçoit propose « Passer à la Complète et accepter », un seul geste (voir « Cabinets d'expertise comptable », « Une demande de rattachement reçue ») ». Mention S184, S095.
   - Pourquoi : la ligne contredisait cabinets.md, qui écrit S095 et S184 ensemble. C'est le risque 1 du rédacteur.
   - Journal : ajout S184, S095.
5. **abonnements-formules.md, « Devis de 500 factures ou plus »**
   - Avant : la formule propre à une société n'était dite qu'« écrite par deux opérateurs », sans son isolation.
   - Après, à la fin de la ligne : « la formule propre porte l'identifiant de cette société, et la page publique, l'écran « Changer votre formule et vos options » et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé (voir « Administration de l'éditeur », « Une formule propre à une société ») ». Mention S133.
   - Pourquoi : l'option a de S133 met cette isolation aussi dans formules (protocole, point 2). Le groupe D a écrit la règle entière dans administration-de-l-editeur.md. Ici, je n'ai mis qu'une phrase et le renvoi, comme le coordinateur le propose : la règle reste à une seule place.
   - Journal : ancienne l. 64 → S097, S133.

Copies des fichiers d'avant mes corrections : `relecture/A/sauvegarde/`. Scripts : `relecture/A/scripts/corriger.py` et `corriger2.py`.

## Fautes signalées dans les autres groupes

- **Groupe D, administration-de-l-editeur.md, « Seul l'éditeur la lève »**
  - Elle écrit « part de la formule s'il **est** l'établissement compris ». Or, selon S136, un établissement suspendu n'est jamais l'établissement compris ce jour-là : écrire « s'il **était** », comme abonnements.md.
  - Doublon sans contradiction : la règle de S103 y est écrite en entier, comme dans abonnements.md. Proposition : n'y garder que le renvoi « ce que coûte un jour de suspension par l'éditeur, pour faute ou non : voir « Abonnements », « suspension par l'éditeur, de la société » ».
- **Groupe D, administration-de-l-editeur.md, « La suspension pour impayé se distingue »** : « levée d'elle-même au paiement du reste dû » devient « … du reste dû des factures échues » (S182).
- **Groupe D, tableau-de-bord.md, « Abonnement, dans l'« À faire » de l'espace de la société »**
  - La liste ne nomme pas les entrées que crée formules :
    - les seuils de 80 %, du nombre de factures choisi et de la première facture au-delà (« À 80 % du nombre de factures choisi ») ;
    - l'annonce du renouvellement de l'année (« Passer à l'année prend effet ») ;
    - « Un compte de plus : … » (« Les comptes de membre d'un établissement cédé ») ;
    - « [Cabinet] attend votre lien » et la demande de rattachement hors de la Complète (cabinets.md).
  - Proposition : les ajouter, ou finir la liste par « et les entrées que nomme « Abonnements · formules » ».
- **Groupe B, feuille-de-route.md, étape 12**
  - Le début garde l'ancien texte : « l'abonnement d'un établissement s'arrête à sa fermeture… », « une société sans établissement, hors un cabinet d'expertise comptable, ne sont jamais facturées », « facturation des clients qu'il invite ».
  - Cela contredit abonnements.md, « Étape 12 de la feuille de route » (S096) : à l'année, un établissement fermé reste payé ; un cabinet ne paie sans établissement ouvert qu'avec un lien actif ; chaque client paie le sien.
  - Proposition : reprendre ce texte ou renvoyer à `abonnements.md`.
- **Groupe B, outillage.md, « chaque service extérieur du cahier »** : abonnements.md dit « voir « Outillage » » pour Q24.4 et Q24.5, mais la liste des services « ouverts » ne nomme ni le prestataire d'encaissement de l'éditeur (Q24.4), ni la plateforme agréée de ses propres factures (Q24.5). Proposition : les ajouter aux « ouverts ».
- **Groupes E et F, renvois** : ces lignes renvoient à « Abonnements » pour une fonction de formule ; mieux vaut « Abonnements · formules ». Point mineur, car la dernière ligne d'abonnements.md renvoie à formules.
  - charges-et-tva.md, « Charges et TVA : dans toute société » et « Les charges, leur tableau » ;
  - achats-et-stock.md, « Proposer depuis le stock bas » ;
  - catalogue.md, « Remise de fidélité » ;
  - comptabilite.md, « Dans la Complète » ;
  - comptabilite-cloture-banque-et-tresorerie.md, « Son onglet « Semaines à venir » » ;
  - devis.md, « Envoyer par e-mail » ;
  - facture-electronique.md, « « Importer en charge » est dans l'Étendue ».
- **Orchestrateur** : la cible de S133 dans la synthèse est incomplète (formules manquait au champ `ou`). C'est corrigé ici, avec D.

## Questions à l'éditeur

**Q1 — Établissement compris et suspension par l'éditeur (calcul)**

Trois règles se croisent :
- formules, « Établissements du forfait » (S136) : l'établissement compris n'est jamais un établissement « suspendu par l'éditeur », quel que soit le motif ;
- abonnements.md, « suspension par l'éditeur, de la société » (S103) : un jour de suspension pour faute compte ;
- abonnements.md, « pour la formule, les comptes et les factures en plus » (S096) : la formule compte dès qu'un établissement est dans une période d'activité.

Résultats :
- Une société dont le seul établissement (le siège) est suspendu pour faute paie la formule et un « établissement en plus » : 13 € + 20 € pour un établissement.
- Sans faute, chaque mois, la formule reste facturée, alors qu'à l'année sa part se rembourse.

Les options :
- **a (recommandée)** : une suspension pour faute ne change rien au jour. L'établissement garde sa place, compris ou en plus, et compte. Une suspension sans faute le retire du jour : il n'est ni compris ni en plus, et ne compte pas comme « établissement dans une période d'activité ». S'il n'en reste aucun, la formule ne compte pas ce jour-là, chaque mois, et sa part se rembourse à l'année.
  - Dans formules, « Établissements du forfait » : « non suspendu par l'éditeur » devient « non suspendu par l'éditeur sans faute ».
  - Dans « pour la formule, les comptes et les factures en plus » : écrire « qu'au moins un de ses établissements, non suspendu par l'éditeur sans faute, a été dans une période d'activité ».
- **b** : garder le texte, avec la double facture et l'écart entre le mois et l'année.

**Q2 — Champs que lit la tâche de facturation (isolation)**

Une lecture hors portée est « limitée aux champs nommés ». Or S136 et S135 font lire à la tâche des champs que « La tâche de facturation du mois lit les abonnements en cours » ne nomme pas : quel établissement est le siège, la date de création de chaque établissement dans PILIQI, et le territoire du siège, daté sur la société.
- **a (recommandée)** : ajouter à cette ligne « s'il est le siège, sa date de création dans PILIQI » et « le territoire du siège, daté », toujours une société à la fois et par son identifiant.
- **b** : laisser le lot le demander.

Je ne l'ai pas ajouté moi-même, car ce serait élargir une lecture sans élément.

**Pour information (note de S108)** : le plafond mensuel des factures au-delà disparaît (« sans que ce mois coûte jamais plus que… une seule formule plus haute », décision de Claude du 14/12/2026). Il est remplacé par 0,30 € HT par facture au-delà, sans plafond.

## Choix du rédacteur

1. **Factures en plus payées « dès qu'un jour du mois compte » : tient.** C'est ce qu'impliquent déjà « aucune facture sans jour compté » et « pour le mois entier » (QM161).
2. **S103 et le jour compté : tient.** L'option a dit « un jour de suspension pour faute compte ». « S'il était l'établissement compris » est juste, puisque S136 retire l'établissement suspendu de cette place. Il reste le cas limite de Q1, et D doit écrire « était » lui aussi.
3. **Prix de la formule en vigueur : tient.** S139 évite de faire payer deux fois une place déjà payée à l'année. La mention S139 manquait sur la ligne de la création d'un établissement : corrigée (faute 3). « Formule en vigueur » s'y lit comme dans « Formule » : avec les prix gardés.
4. **Motif de la suspension et dates des liens lus par la tâche de facturation : tient.**
   - Le motif est un champ des suspensions, que la tâche lisait déjà.
   - Les dates des liens sont celles du cabinet facturé, lues par son identifiant, sans rien lire d'un client. Elles sont nécessaires depuis la règle du cabinet sans établissement (13/12/2026).
   - On pourrait resserrer à « le nombre de ses liens actifs, par jour ».
   - Q2 ajoute les champs qui manquent encore.
5. **Résiliation à l'année « pouvant prendre effet plus tôt » : tient.** S100 est de classe `editeur`, donc l'option a s'applique, et la mention « question posée à l'éditeur » y est.
6. **« Formule active » gardée sur l'écran de choix : tient.** Elle y est définie comme la formule proposée. Les menus disent désormais « formule de l'abonnement en vigueur ce jour-là », et plus aucune règle n'emploie « formule active » ailleurs.

## Risques signalés par le rédacteur

1. **S184 et S095 : contradiction réelle**, corrigée dans formules (faute 4).
2. **Gardes de S131 absentes de la liste d'abonnements.md : réel**, corrigé (faute 1).
3. **« Un cabinet paie ses établissements » : pas de contradiction.** La phrase dit que chaque société paie le sien, et formules ainsi que cabinets.md donnent le détail. Je laisse.
4. **Ancres de lois-a-relire.md : elles existent toutes.**
   - abonnements.md : « Mentions : celles de l'article », « TVA : la ligne de chaque », « elle est la facture d'un acompte », « à la date où les fonds », « il dure sans terme fixé », « Sans faute de la société, l'éditeur » ;
   - formules : « Les conditions générales, acceptées avant ».

## Points de forme, non corrigés

- Les lignes « Lien ouvert le … » et « L'API n'est dans aucune formule » sont seulement désindentées en passant dans formules. Elles sont notées « réécrite », S173, sans mention. C'est acceptable, puisque leur texte ne change pas.
- Les sous-puces de « Jour compté » et de « L'éditeur émet les factures de PILIQI » portent la mention de leur puce parente.
- Recoupements gardés exprès, sans contradiction :
  - les gardes des gestes de la formule sont dans abonnements.md, « Ajouter, changer ou retirer », et dans formules, « Changer la formule, les options » : G3-45 (S131) veut que chaque liste de gestes se complète dans sa propre ligne ;
  - la page publique qui ne lit jamais une formule propre est dite dans abonnements.md, « La page publique des abonnements » (S128), dans formules, « Devis de 500 factures ou plus », et dans administration-de-l-editeur.md, « Une formule propre à une société » (S133) ; les trois disent la même chose, et la règle entière est dans l'administration ;
  - « Qui voit quoi » (le propriétaire seul…) reste inchangée : ce n'est pas l'une des quatre listes de G3-45, et elle ne se lit pas comme fermée.
- Petit doublon sans contradiction dans abonnements.md, entre « Formule » (S105) et « Un nouveau prix de formule ou d'option » (S115). Ce sont deux options a, et je les garde.
- abonnements.md, « Étape 12 » : « ne paie rien un jour où aucun de ses établissements n'est ouvert » ne redit pas le cas de l'année payée, que « Jour compté » détaille. C'est le texte de G3-14, que je garde.
- « une fois la résiliation prise effet » est une tournure lourde, mais c'est le texte de l'option a de S100.

## Ce que je n'ai pas pu vérifier

- Légifrance a refusé la lecture (403) : je n'ai pas lu le texte de l'article L. 215-1 du code de la consommation.
  - service-public.gouv.fr (F33991) confirme l'information « au plus tôt 3 mois, au plus tard 1 mois » avant la date limite.
  - « Un mois au moins avant, au même quantième » (S160) la respecte, alors même que PILIQI ne vend qu'à des professionnels.
- Je n'ai pas relu les éléments `loi-a-relire` (S014, S156, S158, S159), comme le veut la consigne.
- Je n'ai pas lu build.py du rédacteur.
- Je n'ai lu des fichiers des autres groupes que les lignes citées plus haut, et ils peuvent encore changer après ma lecture.
