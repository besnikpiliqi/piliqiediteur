# Passe finale : compte rendu

J'ai fait les éditions avec un script, `relecture/finale/scripts/editions.py` et `appliquer.py`.
- Il part des copies d'avant, `relecture/finale/avant/` (nouveau/ et journal/).
- Il refuse d'écrire si un fichier a changé depuis.
- Il ne crée aucune ligne nouvelle, hors `lois-a-relire.md` : aucun numéro `nouvelle` n'a donc bougé.
- Copies d'après : `relecture/finale/apres/`.

Mentions :
- chaque ligne changée porte la sienne, sauf les renvois (`"citation"` au journal) ;
- quand une ligne avait déjà une mention du 19/12/2026, la nouvelle s'y ajoute après « ; » (par exemple « S042 ; S054, question posée à l'éditeur »), pour qu'un élément ancien ne paraisse pas mis en question.

## Points

- **1. Fait.** `lois-a-relire.md`, sous « L28 · Téléchargement des documents par période » (le lot du livre des recettes au plan), juste après S286.
  - Ajout de l'entrée **S161**, marquée « (source non officielle) », puisque la source est service-public F23266.
  - Elle a trois ancres dans `emails-audit-fichiers.md` : « Pour un micro-entrepreneur, PILIQI produit », « Le livre des recettes distingue » et « Le livre des recettes porte ». Chacune est unique.
  - Je n'ai pas lancé `outils/lois.py`, qui n'a aucun mode de vérification : son `__main__` appelle `ecrire()` et effacerait l'entrée.
  - J'ai contrôlé les ancres en important le module, avec `lois.verifier()` puis `lois.comparer_nouveau()` : « verifier ok », aucune ancre perdue. Le fichier est resté identique (même md5).
  - **À savoir** : relancer `lois.py` efface S161. Mettre S161 dans sa liste `E` ferait dire « en trop » à `verifier()`, car S161 est de classe option-a.
- **3, 16, 17. Déjà faits**, vérifiés :
  - S260 et S152 sont écrits ;
  - CLAUDE.md cite `tva-sur-la-marge.md` ;
  - le livre de police dit « aucun comptage ne le vise ».
- **7. Non écrit**, comme prévu.
- **6. Fait** (`prix-et-tva.md`, S016 et S018, question posée).
  - « La liste ne s'ouvre qu'aux motifs » : une phrase est ajoutée, « Motifs d'office des départements d'outre-mer ». Le pain et le riz, et les produits de première nécessité, s'appliquent d'office dans un établissement de Guadeloupe, de Martinique ou de La Réunion, sur une livraison de biens, jamais « Sur place » (BOI-TVA-GEO-20-20, § 70), sans déclaration de la société. N'étant pas déclarés, ils n'ouvrent ni l'« activité exonérée » ni la qualité de société mixte.
  - « Premiers motifs » : les deux motifs sont ajoutés, avec la case « Pain ou riz » (que l'établissement coche), § 65 et § 67, l'article du CIBS « relu avant le code » et « ouvrant droit à déduction » (§ 3).
  - La ligne DOM de « Restauration » et la ligne de S018 disent « d'office » et renvoient à cette phrase.
  - BOI-TVA-GEO-20-20 a été relu le 19/12/2026 (version du 02/09/2026). Le § 3 admet la déduction.
- **8. Fait** (`documents-de-vente.md`, « Le brouillon, au nom de l'auteur du modèle », H2, question posée).
  - Avant : « À émettre » « émet d'un geste ».
  - Après : « réunit tout brouillon de facture de l'établissement que le compte lit, préparé par un modèle, par un contrat de location ou saisi à la main, et en émet d'un geste… ». La lecture reste bornée à ce que le compte lit déjà.
- **9. Fait** (`comptabilite.md`, « déclaration de TVA notée ou copiée », S054, question posée).
  - PILIQI calcule lui-même la CA3 avec les règles d'« Arrondi ». L'écart avec les montants enregistrés va toujours en `658` ou en `758`.
  - Seul le reste, entre ce calcul et les lignes 26, 27 et 28 déclarées, au-delà de 1 € par ligne de taux, fait naître l'écriture au brouillard. En deçà de ce seuil, le reste va en `658` ou en `758`, comme avant.
- **10. Fait** (`caisse-et-clotures.md`, « Après la clôture manuelle du jour »).
  - Ajouts : « aucune caisse ne s'ouvre », « les paiements en espèces » dans les refus, et « hors de la caisse en un autre mode ».
  - Le point ne nomme aucun S. J'ai mis « espèces et caisses : S045, S057, question posée à l'éditeur », d'après E-Q2.
  - Taille : 39 824 caractères.
- **11. Fait** (`comptabilite.md`, « Tenue hors de PILIQI par mon expert-comptable », S065, question posée).
  - Une phrase est ajoutée : dans tout exercice « Tenue hors de PILIQI », personne ne tient la comptabilité dans PILIQI. Les gestes et les « À faire » de « qui tient la comptabilité » n'existent pas, dont ceux des mois à figer et de `4711`, hors ceux de la banque, qui vont à qui voit la banque.
  - Une règle, une place : dans « Dans les autres formules », la même phrase devient un renvoi vers ce sous-point. Rien ne se perd.
- **12 et 24. Faits** (`charges-et-tva.md`, « Le propriétaire ne valide que quand », S064 et S205, question posée).
  - Avant : « cabinet vérifié ». Après : « cabinet vérifié et actif (ni suspendu, ni résilié, ni révoqué, ni fermé) dont le dossier a un signataire valable ».
  - Ajout : « Un cabinet lié qui n'est pas actif, ou sans signataire valable, ne compte pas comme comptable qui valide ».
  - L'« À faire » garde son message pour le signataire manquant. Pour un cabinet non actif, il prend le message générique de G4-11, sans dire la raison.
  - « Les charges, leur tableau » est aligné : « qui n'est pas actif ou sans signataire valable ».
  - La lecture que cela demande est ajoutée dans `isolation-cabinets.md`, au bout de « du cabinet lié, son identité » (« Mon cabinet ») : « le seul fait que le cabinet lié est actif, lu par le lien actif, jamais le motif ».
- **13. Fait** (S068 et S093, question posée).
  - `comptabilite-cloture-banque-et-tresorerie.md`, « Immobilisations et inventaire » : la fiche ne naît que « dans un exercice « Tenue dans PILIQI » seulement ». Ailleurs, aucune fiche ne naît, et la case garde ses autres effets : la ligne 19 de la CA3 et la carte du prorata (« Chaque immobilisation d'une société mixte »).
  - J'ai écarté la lettre du point (« ne sert qu'à la ligne 19 ») : elle aurait contredit la liste du prorata, qui vaut aussi dans l'Étendue.
  - `charges-et-tva.md`, « La case « Immobilisation » » : même borne, avec un renvoi.
- **14. Fait** (citations). Quatre renvois vers `comptabilite-cloture-banque-et-tresorerie.md`, dans `achats-et-stock.md`, `emails-audit-fichiers.md`, `prix-et-tva-des-achats.md` et `tableau-de-bord.md`.
- **15. Fait** (`societe-et-etablissements.md`, « Tant que le régime de TVA de la société n'est pas choisi », S050). Ajout : « et, pour une société au « Régime simplifié jusqu'à la clôture de l'exercice ouvert en 2026 », tant que le régime qui le suit n'est pas choisi », avec un renvoi vers « Exercice ouvert en 2026 et clos ».
- **18. Fait** (`charges-et-tva.md`, S016 et S018, question posée).
  - Le numérateur du prorata ajoute les ventes exonérées d'office des DOM, qui ouvrent droit à déduction (§ 3).
  - « Est mixte » : « au moins un motif d'exonération sans droit à déduction ».
- **19. Fait** (S136, S096 et S103, question posée).
  - Formules, « Établissements du forfait » : « sans faute » est ajouté aux deux « suspendu ». Ajout : un établissement suspendu pour faute garde sa place ; suspendu sans faute, il n'est ce jour-là ni compris ni en plus.
  - `abonnements.md`, « Jour compté » : « au moins un de ses établissements, non suspendu par l'éditeur sans faute ». À l'année, la part de la formule se rembourse un jour où les seuls établissements ouverts sont suspendus sans faute (renvoi vers « les jours entiers payés et non servis », pour que l'ancre « suspension par l'éditeur, de la société » reste unique).
  - Aucune autre ligne de `nouveau/` ne dit « non suspendu » sans « sans faute ».
  - Dans « suspension par l'éditeur, de la société », la parenthèse du remboursement change. Avant : « ou part de la formule s'il était l'établissement compris ». Après : « ligne d'un établissement en plus, ou part de la formule un jour où il ne reste aucun établissement ouvert non suspendu sans faute ».
- **20. Fait** (`abonnements.md`, « La tâche de facturation du mois lit les abonnements en cours », S135 et S136, question posée).
  - Ajout : « leur date de création dans PILIQI et lequel est le siège, le territoire du siège gardé daté sur la société ». La lecture reste faite une société à la fois, par son identifiant.
  - `isolation-et-lectures.md`, « Abonnements (tâche de facturation du mois » nomme déjà cette lecture par renvoi. La ligne est inchangée.
- **21. Fait** (`administration-de-l-editeur.md`).
  - « Seul l'éditeur la lève » : la règle de S103 est remplacée par un renvoi vers « Abonnements », « suspension par l'éditeur, de la société », et vers « Abonnements · formules », « Établissements du forfait ». Les mentions sont gardées, et le journal note ce qui part (`disparait`).
  - Le passage de « s'il est » à « s'il était » tombe avec ce renvoi.
  - « La suspension pour impayé se distingue » : « du reste dû des factures échues » (S182).
- **22. Fait**, en renvoi (citation, sans mention : un renvoi seul n'en prend pas).
  - Fichier : `tableau-de-bord.md`, « Abonnement, dans l'« À faire » ».
  - Texte ajouté : « y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · formules » […] et de « Cabinets d'expertise comptable » […] ».
  - Chaque entrée renvoie à son ancre. La borne évite d'ouvrir à l'administrateur les entrées réservées au propriétaire.
- **23. Fait** (citations). Huit « (voir « Abonnements ») » deviennent « Abonnements · formules » :
  - `charges-et-tva.md`, deux fois ;
  - `achats-et-stock.md` ;
  - `catalogue.md` ;
  - `comptabilite.md` ;
  - `comptabilite-cloture-banque-et-tresorerie.md` ;
  - `devis.md` ;
  - `facture-electronique.md`, « « Importer en charge » est dans l'Étendue ».
  - Je n'ai pas touché les renvois qui visent les factures de PILIQI : `charges-et-tva.md`, « La pièce d'une charge née d'une facture de PILIQI », et `facture-electronique.md`, ligne de la facture de PILIQI importée.
- **25. Fait** (`comptes-et-equipe.md`, « Une société invitée par un cabinet », S211). « 7 jours » devient « 7 × 24 heures ».
- **26. Fait** (`emails-audit-fichiers.md`, « Droits relus au clic » et « L'export d'un journal de « Ventes et achats » », S236). « établissements ouverts » devient « établissements que le lien ou la déclaration ouvre ».
- **27. Fait** (S192 et S198, question posée).
  - `isolation-et-lectures.md`, « Une ligne qui cite deux sociétés » : le dépôt vise sa demande par (cabinet_id, lien_id, demande_id), vers l'unicité (societe_id, lien_id, id) des demandes du dossier, avec un renvoi vers la lecture.
  - `isolation-cabinets.md`, « selon les partages que le client accorde » : « justificatifs déposés hors d'une demande ». La lecture du dépôt qui répond à une demande y est ajoutée :
    - champs : fichier, nom, date, auteur, demande visée ;
    - lecteurs : qui lit la demande, et pour « Paie », le gestionnaire de paie et le signataire seuls ;
    - filtre : le lien actif, la demande et, s'il vise un établissement, les établissements que le lien ouvre ;
    - un dépôt retiré quitte les listes.
- **28. Fait** (`isolation-cabinets.md`, au bout de « du cabinet qui demande le lien », S202 et S095, question posée).
  - Ce qui est lu : les cases et les partages proposés, et, pour l'invitation « En attente », les établissements qu'elle ouvre.
  - Le filtre : la requête filtrée par `client_societe_id`.
  - « Les invitations et demandes de lien » (S202), limitée aux colonnes de cette partie, la couvre donc.
- **29. Fait** (S205, question posée).
  - `cabinets.md`, définition du cabinet actif : « ni fermé (jamais le seul fait qu'aucun de ses établissements n'est ouvert : voir « Abonnements · formules », « Un cabinet d'expertise comptable choisit ») ».
  - Pourquoi la parenthèse : aucune règle ne définit la fermeture d'une société. Or un cabinet sans établissement ouvert, avec un lien actif, paie sa formule et travaille ses clients. Sans la parenthèse, « fermé » lu comme « sans établissement ouvert » l'aurait bloqué tout en le facturant.
  - `isolation-cabinets.md` : « n'est plus vérifié ou n'est plus actif ».

## Vérificateur

`python3 -I verifier.py` : **0 erreur**, 60 alertes, contre 35 avant (`relecture/finale/verif-avant.txt` et `verif-apres.txt`).

18 alertes nouvelles viennent de mes lignes. Toutes sont du type « Sxxx ne vise pas ce fichier », et toutes sont voulues par un point de la liste :
- S135 (abonnements) ;
- S182 (administration) ;
- S205, S016 et S018 (charges-et-tva) ;
- S211 (comptes-et-equipe) ;
- S236 ×2 (emails) ;
- S192, S198, S205, S095, S064 et S205 (isolation-cabinets) ;
- S050 (société).

Les 7 autres ne sont pas à moi. Elles viennent de changements faits en même temps dans le groupe B : developpement.md (S236, S198), feuille-de-route.md (S096) et organisation-du-travail.md (S256).

Aucune alerte d'ancre. Toutes les ancres de mes renvois « thème », « ancre » ont été vérifiées par un script, et chacune se retrouve.

## Tailles (`LC_ALL=C.UTF-8 wc -m`, avant → après)

| Fichier | Avant | Après |
|---|---|---|
| abonnements-formules | 23 718 | 24 021 |
| abonnements | 32 226 | 32 788 |
| achats-et-stock | 36 344 | 36 371 |
| administration-de-l-editeur | 27 842 | 27 621 |
| cabinets | 33 824 | 34 031 |
| caisse-et-clotures | 39 691 | **39 824** |
| catalogue | 31 955 | 31 966 |
| charges-et-tva | 36 136 | 37 163 |
| comptabilite-cloture-banque-et-tresorerie | 16 963 | 17 314 |
| comptabilite | 26 991 | 27 791 |
| comptes-et-equipe | 29 995 | 30 060 |
| devis | 16 936 | 16 947 |
| documents-de-vente | 32 784 | 33 005 |
| emails-audit-fichiers | 32 928 | 33 118 |
| facture-electronique | 34 704 | 34 715 |
| isolation-cabinets | 27 379 | 29 009 |
| isolation-et-lectures | 26 786 | 27 190 |
| lois-a-relire | 30 202 | 30 876 |
| prix-et-tva-des-achats | 6 000 | 6 016 |
| prix-et-tva | 35 554 | 37 184 |
| societe-et-etablissements | 31 946 | 32 227 |
| tableau-de-bord | 25 219 | 25 740 |

Tous les fichiers restent sous 40 000 caractères. Les 20 journaux touchés se chargent.

## Pour le groupe B et CLAUDE.md

- **developpement.md, « dépôts nouveaux, sur (societe_id, lien_id, created_at) »** (point 27). Texte proposé :
  « dépôts nouveaux, sur (societe_id, lien_id, created_at), pour les seuls dépôts ni utilisés ni retirés, chaque compte du cabinet ne comptant que ceux qu'il lit : ceux qui répondent à une demande qu'il lit (une demande « Paie » pour le gestionnaire de paie et le signataire seuls), et, sous le partage « justificatifs déposés », ceux faits hors d'une demande (voir `isolation-cabinets.md`, « selon les partages que le client accorde ») ; un dépôt vise sa demande par (cabinet_id, lien_id, demande_id) ».
- CLAUDE.md : rien.

## Ce qui m'a paru risqué

1. **Point 12/24 : une lecture de plus.** La règle oblige la société à savoir si son cabinet est actif. J'ai donc nommé cette lecture (le seul fait, sans motif) et ajouté le message générique de G4-11 pour ce cas. Ces deux ajouts dépassent la lettre du point : à confirmer par l'éditeur avec la question.
2. **Point 19 : un calcul.** La parenthèse du remboursement à l'année change dans `abonnements.md`, « suspension par l'éditeur, de la société ». C'est une conséquence de l'option a. Comme c'est un calcul, la question à l'éditeur la couvre (protocole, point 4).
3. **Point 6 : la franchise en base.** Pour un établissement des DOM en franchise en base, ni « d'office » ni la mention de la franchise ne disent lequel prime. Ce point n'est pas tranché.
4. **Point 28 : la clé des établissements d'une invitation.** Ces établissements ne doivent jamais être une clé d'une table du cabinet vers les établissements du client (`isolation-et-lectures.md`, « Aucune table du cabinet ne tient de clé »). À garder en tête au lot.
5. **Points 9 et 11 : une écriture que personne ne complète.** Au-delà de 1 € par ligne de taux, l'écriture de liquidation d'une CA3 notée naît au brouillard et va à l'« À faire » de qui tient la comptabilité, quelle que soit la tenue. Dans un exercice « Tenue hors de PILIQI » (l'Étendue, ou la Complète tenue hors de PILIQI), personne ne la tient, et ces « À faire » n'existent pas. Ce trou existait déjà hors de la Complète, et le point 11 l'étend. Je n'ai rien inventé : à soumettre à l'éditeur.
6. **Point 29 : « fermé » pour une société n'est défini nulle part** (« Suspendu ou fermé, il suit aussi les règles de la suspension et de la fermeture d'une société »). La parenthèse ne fait qu'écarter la lecture « sans établissement ouvert ». À trancher avec la question.
7. **Point 27 : la clé d'une table du client vers une table du cabinet.** La clé du dépôt (cabinet_id, lien_id, demande_id) suppose que la table des demandes, qui est au cabinet, porte `lien_id` et l'unicité (societe_id, lien_id, id).
