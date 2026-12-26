# Écrans à dessiner · étude W22, méthodes du cabinet

Ce fichier liste les écrans que les règles de `regles-proposees.md` demandent, et seulement ceux-là. Ils ne se codent qu'une fois leur image acceptée par l'éditeur (protocole, point 8).

Les numéros sont une proposition, à la suite de la maquette :

- `N16.7-…` pour les onglets et fenêtres de la page des méthodes, qui est N16.7 ;
- `N16.11` et `N16.12` pour la comptabilité d'un dossier (N16.10 est le dernier pris, N16.8 et N16.9 n'existent pas) ;
- `N17.13` à `N17.16` pour la révision et la lettre de mission (N17.12 est le dernier pris) ;
- `E17.3` pour l'espace de la société (E17.2 est le dernier pris).

Règles d'aspect, communes à tous les écrans :

- l'aspect des écrans N16.7 déjà acceptés : en-tête « Espace du cabinet », titre de la page et sous-titre « Cabinet Exemple · SIREN 009 900 119 », barre d'onglets, texte d'explication court, puis le bouton principal et un tableau dont la dernière colonne est « Gestes » ;
- les fenêtres centrées, 960 px au plus, avec « Annuler » à gauche du bouton du geste, comme N16.7-fenetre-designer-compte-plan-standard ;
- chaque état a sa couleur et son mot, chaque bouton suit la garde de son geste, et un geste qui ne change que l'affichage n'appelle pas le serveur (`ecrans.md`) ;
- quand un état change la page, il a son image à part, au suffixe `-apres` ou au nom de l'état, comme dans la maquette.

Données fixes, celles de la maquette :

- Cabinet Exemple : Claire D., propriétaire et signataire ; Paul R., chef de mission ; Inès B., collaboratrice comptable ; Sarah V., assistante ;
- le dossier 0427 SAS Atelier Morel, « Tenue par mon cabinet », exercice 2027 ;
- J. Morel, gérant et propriétaire de la société ;
- le jour du 03/12/2027.

Les écrans suivent l'option a de chaque question de `questions.md`. Une autre réponse change les écrans que la question nomme. Chaque écran qui dépend d'une question le dit dans sa ligne « Selon » ; les écrans 1 à 9 dépendent tous de QW22-1, qui fait des méthodes une page à onglets.

## Écrans existants à reprendre (6)

| Écran | Ce qui change |
|---|---|
| N16.7-plan-standard-du-cabinet | Le titre devient « Méthodes du cabinet », et l'entrée du menu « Plan standard » devient « Méthodes du cabinet » (QW22-1). La barre d'onglets compte six onglets : « Plan standard », « Modèle de la plaquette », « Modèles d'écritures », « Règles d'affectation », « Cycles de révision », « Lettres de mission ». L'annotation QW13-2 se retire. |
| N16.7-modele-de-la-plaquette | Mêmes titre, entrée de menu et onglets. |
| R16.4-banque-tenue-par-mon-cabinet (Inès B.) | « Frais bancaires (règle habituelle) → 627000 » devient « Règle « Frais bancaires » → 627000 Services bancaires ». La ligne du loyer devient « Règle du dossier « Loyer SCI Les Charpentiers » → 613200 Loyers immobiliers ». Un lien « Règles de ce dossier » mène à N16.12. Sur une opération sans proposition, « Proposer une règle », offert au chef de mission et au signataire seulement, ouvre N16.12-fenetre-proposer-une-regle (selon QW22-2). |
| R17.2-revision-cycles-et-visas (Paul R.) | Chaque carte de cycle a son état (« En cours », « Visée niveau 1 », « Visée niveau 2 », « À revoir », « Sans objet ») et le lien « Ouvrir la feuille », qui mène à N17.13. Le « Niveau 3 » quitte les cartes et devient une ligne « Révision de l'exercice : niveau 3 », au-dessus des cartes. La revue analytique dit « au-delà de 15 % (réglage du cabinet) et du seuil de signification de 4 500,00 € », et chaque ligne mène à sa feuille. Le seuil se montre, avec « Fixer le seuil », qui mène à N17.14. |
| N17.1-cloture-etape-4-revision-visee (Claire D.) | « Viser au niveau 3 » ouvre N17.15. Une feuille « À revoir » se liste avec son nom. L'étape suit l'arrêté des comptes. Selon QW22-8 : pour un dossier sans mission de présentation, l'étape dit « Sans objet : la lettre de mission ne prévoit pas la présentation des comptes. » et la clôture ne l'attend pas. |
| N17.6-lettre-de-mission-modele-et-rubriques (Claire D.) | Le titre dit le modèle suivi : « D'après le modèle « Présentation et paie » du 01/12/2027 ». S'ajoutent les rubriques de NP 2300, A4 qui manquent : responsabilités de chacun, limites des diligences, responsabilité de l'entité sur les informations, conclusion par une attestation, et les conditions générales. S'ajoute le geste « Repartir du modèle ». « Niveau de risque Standard » devient « Niveau de risque Faible · Vigilance standard » (`equipe-du-cabinet.md` l. 30). |

## Écrans nouveaux (20)

### 1. N16.7-modeles-d-ecritures

- **Qui le voit** : Claire D., propriétaire. Pour tout autre compte, le serveur répond « Page introuvable. ».
- **Contenu** : l'onglet « Modèles d'écritures », un texte court (« Un modèle prépare un brouillard dans un dossier ; il ne valide rien et ne change aucune écriture déjà créée. ») et le bouton « Nouveau modèle ». Le tableau a les colonnes Nom · Journal · Lignes · Version du · État · Gestes (« Changer », « Désactiver » ou « Réactiver »).
- **États** :
  - vide : « Aucun modèle d'écriture : créez le premier. » ;
  - rempli : trois modèles, par exemple « Loyer mensuel », « Échéance d'emprunt » et « Salaires du mois », dont un « Désactivé le 15/11/2027 » ;
  - après « Désactiver » : la ligne passe « Désactivé le 03/12/2027 », avec « Réactiver ».
- **Gestes** :
  - « Nouveau modèle » et « Changer » ouvrent la fenêtre 2 ;
  - « Désactiver » et « Réactiver » agissent sans fenêtre, avec leur jeton, et laissent un message « Modèle désactivé. » ou « Modèle réactivé. ».

### 2. N16.7-fenetre-modele-d-ecriture

- **Qui la voit** : Claire D.
- **Contenu** :
  - les champs Nom, Libellé de l'écriture et Journal proposé (OD, IN) ;
  - les lignes, chacune avec Compte (recherche dans le plan standard), Sens, Libellé et Montant (« Fixe » avec son montant, « À saisir » ou « Équilibre »), « Ajouter une ligne » et « Retirer » ;
  - en pied, les totaux des montants fixes, calculés dans la page sans appel au serveur ;
  - « Annuler » et « Enregistrer le modèle ».
- **États** :
  - vide : un nouveau modèle, deux lignes vides ;
  - rempli : « Loyer mensuel », avec 613200 « À saisir », 445660 « À saisir » et 401000 « Équilibre » ;
  - refus des montants fixes : « Les montants fixes ne s'équilibrent pas : il manque 120,00 € au crédit. » ;
  - refus de version : « Cette méthode a changé depuis l'ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. » ;
  - après : retour à l'écran 1, la ligne disant « Version du 03/12/2027 ».
- **Gestes** :
  - « Enregistrer le modèle » écrit, avec son jeton, puis revient à l'écran 1 ;
  - « Annuler » ferme la fenêtre sans appeler le serveur.

- **Selon** : QW22-3 (en b, la fenêtre reçoit une périodicité, une date de début et une de fin).

### 3. N16.7-regles-d-affectation

- **Qui le voit** : Claire D.
- **Contenu** : l'onglet « Règles d'affectation », avec le texte « Une règle propose un compte pour une opération bancaire sans document de PILIQI ; elle ne crée rien et ne propose jamais de TVA. Les règles d'un dossier passent avant celles du cabinet. », puis « Nouvelle règle ». La page a trois blocs :
  - « Proposées par les dossiers », en tête et seulement s'il y en a : Dossier · Proposée par · Le · Nom · Le libellé contient · Compte proposé · Gestes (« Examiner ») ;
  - « Règles du cabinet » : le tableau Rang · Nom · Sens · Le libellé contient · Montant · Compte proposé · État · Gestes (« Monter », « Descendre », « Changer », « Désactiver » ou « Réactiver ») ;
  - « Règles des dossiers » : le même tableau, rangé par dossier, avec « Nouvelle règle pour ce dossier ».
- **États** :
  - vide : « Aucune règle d'affectation : créez la première. » ;
  - rempli : « Frais bancaires » (débit, « FRAIS », 627000), « URSSAF » (débit, « URSSAF », 431000), « DGFIP TVA » (débit, « DGFIP » et « TVA », 445510) ;
  - avec une proposition : « Loyer SCI Les Charpentiers », dossier 0427 SAS Atelier Morel, proposée par Paul R. le 03/12/2027 (débit, « SCI LES CHARPENTIERS », 613200) ;
  - après « Monter » : le nouvel ordre, avec le message « Ordre des règles enregistré. » ;
  - après l'acceptation : la règle passe dans « Règles des dossiers », sous le dossier 0427, avec le message « Règle acceptée : elle propose désormais son compte dans le dossier 0427. ».
- **Gestes** :
  - « Nouvelle règle », « Nouvelle règle pour ce dossier », « Changer » et « Examiner » ouvrent la fenêtre 4 ;
  - « Monter », « Descendre », « Désactiver » et « Réactiver » agissent sans fenêtre, avec leur jeton.
- **Selon** : QW22-2 (en b, les blocs « Proposées par les dossiers » et « Règles des dossiers » disparaissent ; en c et d, le premier disparaît et le second se lit sans gestes).

### 4. N16.7-fenetre-regle-d-affectation

- **Qui la voit** : Claire D.
- **Contenu** :
  - les champs Nom, Sens (Débit, Crédit), « Le libellé contient » (un à trois textes) et Montant (aucun, égal à, entre… et…) ;
  - le compte proposé, recherché dans le plan standard, sans compte de tiers ;
  - le libellé de l'écriture, facultatif ;
  - « Annuler » et « Enregistrer la règle ».
- **États** :
  - vide ;
  - rempli ;
  - refus : « Une règle du cabinet ne propose pas un compte de tiers : choisissez un compte de charge, de produit ou de trésorerie. » ;
  - règle d'un dossier : la fenêtre dit le dossier en tête, et le compte proposé peut être un compte de tiers, avec son compte auxiliaire ;
  - proposition ouverte par « Examiner » : préremplie de la proposition, avec en tête « Proposée par Paul R., chef de mission du dossier 0427, le 03/12/2027 », un champ « Motif du refus » et les boutons « Annuler », « Refuser » et « Accepter la règle » ; « Refuser » sans motif : « Écrivez le motif du refus : Paul R. le lira. » ;
  - refus de version, comme la fenêtre 2 ;
  - après : retour à l'écran 3.
- **Gestes** :
  - comme la fenêtre 2 ;
  - « Accepter la règle » et « Refuser » écrivent, chacun avec son jeton.
- **Selon** : QW22-2 (en b, ni règle d'un dossier ni proposition).

### 5. N16.7-cycles-de-revision

- **Qui le voit** : Claire D.
- **Contenu** :
  - l'onglet « Cycles de révision » ;
  - le bloc « Seuils », avec « Revue analytique : 15 % » et « Seuil de signification proposé : 1 % du chiffre d'affaires net, 2 % du total du bilan », et le geste « Changer les seuils » ;
  - le bouton « Nouveau cycle » ;
  - le tableau, aux colonnes Rang · Cycle · Racines · Diligences · État · Gestes (« Changer », « Désactiver » ou « Réactiver »). « Autres comptes » n'a pas « Désactiver ».
- **États** :
  - de départ : le réglage de PILIQI, onze cycles, avec « Réglage de PILIQI du 20/12/2026, que vous pouvez changer. » ;
  - rempli : un cycle « Caisse » séparé de la trésorerie (racine 53) ;
  - après « Désactiver » : la ligne passe « Désactivé le 03/12/2027 », et ses racines vont à « Autres comptes » pour les exercices dont la révision n'est pas encore fixée.
- **Gestes** :
  - « Nouveau cycle » et « Changer » ouvrent la fenêtre 6 ;
  - « Changer les seuils » ouvre la fenêtre 7.

### 6. N16.7-fenetre-cycle-de-revision

- **Qui la voit** : Claire D.
- **Contenu** :
  - les champs Nom et Racines (de 1 à 12 chiffres, plusieurs) ;
  - le programme de travail : diligences ordonnées, avec « Ajouter », « Monter » et « Retirer » ;
  - la liste, en lecture, des contrôles de PILIQI rangés dans ce cycle ;
  - « Annuler » et « Enregistrer le cycle ».
- **États** :
  - vide ;
  - rempli : Trésorerie, avec « Rapprocher chaque compte bancaire de son relevé au dernier jour », « Vérifier le solde de caisse avec le comptage » et le contrôle « Compte 512 non rapproché » ;
  - refus : « Cette racine est déjà au cycle « Achats et fournisseurs ». » ;
  - refus de version ;
  - après : retour à l'écran 5.
- **Gestes** : comme la fenêtre 2.

### 7. N16.7-fenetre-seuils-de-revision

- **Qui la voit** : Claire D.
- **Contenu** :
  - le pourcentage de la revue analytique, entier de 1 à 100 ;
  - les bases du seuil de signification (chiffre d'affaires net, total du bilan, résultat de l'exercice), chacune avec sa case et son pourcentage au dixième ;
  - le texte « Ces seuils valent pour les révisions qui ne sont pas encore fixées ; un seuil déjà fixé dans un dossier ne change pas. » ;
  - « Annuler » et « Enregistrer les seuils ».
- **États** :
  - vide : rien de coché, pourcentage vide ;
  - rempli ;
  - refus : « Le pourcentage de la revue analytique est un nombre entier de 1 à 100. » ;
  - après : retour à l'écran 5, « Seuils du 03/12/2027 ».
- **Gestes** : comme la fenêtre 2.

### 8. N16.7-modeles-de-lettres-de-mission

- **Qui le voit** : Claire D.
- **Contenu** : l'onglet « Lettres de mission », avec le texte « Un modèle donne les textes d'une lettre de mission ; PILIQI remplit ce que le dossier sait et n'écrit aucune clause. Une lettre déjà préparée ou signée ne change pas. », puis « Nouveau modèle ». Le tableau a les colonnes Nom · Missions · Rubriques vides · Version du · État · Gestes (« Ouvrir », « Désactiver » ou « Réactiver »).
- **États** :
  - vide : « Aucun modèle de lettre de mission : créez le premier. » ;
  - rempli : « Présentation et paie » (0 rubrique vide) et « Tenue BNC » (2 rubriques vides) ;
  - après « Désactiver » : comme l'écran 1.
- **Gestes** : « Nouveau modèle » et « Ouvrir » mènent à l'écran 9.

### 9. N16.7-modele-de-lettre-de-mission

- **Qui le voit** : Claire D.
- **Contenu** : une page, pas une fenêtre, parce que les textes sont longs. Le fil d'Ariane est « Méthodes du cabinet › Lettres de mission › [nom] ». La page montre :
  - le champ Nom ;
  - les textes communs, une rubrique par bloc, chacune avec son titre, sa zone de texte et son compteur : droits et obligations, renvoi au code de déontologie et aux normes, étendue du mandat, durée et renouvellement, conditions des honoraires, conditions générales ;
  - un bloc par type de mission, avec sa case : ce qu'elle comprend, pièces et délais, et la répartition des tâches en tableau Tâche · Cabinet · Client, avec « Ajouter une tâche » ; la présentation y ajoute ses huit rubriques de NP 2300, A4, la paie ses clauses de l'article 28 ;
  - en encadré, en lecture, ce que PILIQI remplit : identité et inscription du cabinet, mention du tableau, client, signataire, partenaire EDI, case de l'article 163 ;
  - « Enregistrer le modèle ».
- **États** :
  - vide : chaque rubrique vide, avec son titre et « Vide » ;
  - rempli ;
  - refus de version ;
  - après : la page dit « Version du 03/12/2027 enregistrée. Les lettres déjà préparées ou signées ne changent pas. ».
- **Gestes** :
  - « Enregistrer le modèle » écrit, avec son jeton ;
  - cocher un type de mission ne fait que montrer ou cacher son bloc, sans appel au serveur.
- **Selon** : QW22-7 (en b, chaque rubrique part d'un texte de l'éditeur ; en c, seules les rubriques de NP 2300, A4, partent des mots de la norme).

### 10. N16.11-fenetre-ecriture-depuis-un-modele

- **Qui la voit** : Sarah V., assistante, dans « Écritures » du dossier 0427 (R16.5), par le bouton « Depuis un modèle », à côté de « Nouvelle écriture ». Le bouton est offert aux rôles qui saisissent, et jamais à la consultation.
- **Contenu** :
  - le choix du modèle, parmi les modèles actifs ;
  - la date, le journal, et le libellé repris du modèle, modifiable ;
  - les lignes du modèle, avec une zone pour chaque montant « À saisir », le compte auxiliaire de chaque ligne de tiers, et la ligne « Équilibre » calculée dans la page ;
  - « Annuler » et « Créer le brouillard ».
- **États** :
  - vide : « Aucun modèle actif : le propriétaire du cabinet les règle dans Méthodes du cabinet. », sans « Créer le brouillard » ;
  - rempli : « Loyer mensuel », 2 600,00 € et 520,00 €, 401000 « SCI Les Charpentiers » ;
  - mois figé : la date tombe dans un mois figé, montré comme N16.2-saisie-ecriture-mois-fige (règle existante de `comptabilite.md`, « Une opération dont le mois est figé ») ;
  - après : la liste R16.5 montre le brouillard « D'après le modèle « Loyer mensuel » du 01/12/2027 · Sarah V., Cabinet Exemple · Pièce à indiquer ».
- **Gestes** :
  - « Créer le brouillard » écrit, avec son jeton, puis mène à la fiche du brouillard N16.6 ;
  - changer de modèle ou un montant ne fait que recalculer la page, sans appel au serveur.
- **Selon** : QW22-3 (en c, la fenêtre reçoit les périodes à répéter) et QW22-4 (en b, le même bouton s'ajoute à la saisie de la comptabilité de la société).

### 11. N16.12-regles-du-dossier

- **Qui le voit** : Paul R., chef de mission, depuis « Règles de ce dossier » dans « Banque » (R16.4). Toute l'équipe du dossier le lit ; seuls le chef de mission et le signataire y proposent une règle.
- **Contenu** : en tête, « Ces règles passent avant celles du cabinet. Le propriétaire du cabinet les règle : proposez-lui celles de ce dossier. », puis « Proposer une règle ». Dessous :
  - les règles actives du dossier, en lecture : Rang · Nom · Sens · Le libellé contient · Montant · Compte proposé ;
  - les propositions du dossier : Nom · Proposée par · Le · État (« En attente du propriétaire », « Acceptée le JJ/MM/AAAA », « Refusée : [motif] ») ;
  - en lecture, la liste des règles actives du cabinet.
- **États** :
  - vide : « Aucune règle pour ce dossier. » ;
  - rempli : « Loyer SCI Les Charpentiers » (débit, « SCI LES CHARPENTIERS », 613200) ;
  - avec une proposition refusée : « Refusée : le libellé « SCI » prend aussi d'autres bailleurs, précisez le nom. » ;
  - pour un rôle qui ne propose pas, « Proposer une règle » ne se montre pas ; une demande forcée est refusée : « Votre rôle dans ce dossier ne permet pas de proposer une règle d'affectation. » ;
  - après : la proposition s'ajoute « En attente du propriétaire », avec le message « Règle proposée au propriétaire du cabinet : elle ne propose rien avant son accord. ».
- **Gestes** : « Proposer une règle » ouvre la fenêtre 12.
- **Selon** : QW22-2 (en b, l'écran disparaît ; en c et d, les rôles qui règlent écrivent, changent, désactivent et ordonnent eux-mêmes les règles du dossier, sans bloc des propositions).

### 12. N16.12-fenetre-proposer-une-regle

- **Qui la voit** : Paul R., depuis l'écran 11 ou depuis « Proposer une règle » sur une opération de R16.4. Dans ce second cas, elle est préremplie du sens et du libellé de l'opération.
- **Contenu** : les champs de la fenêtre 4, avec le compte de tiers permis et son compte auxiliaire, un champ « Note au propriétaire » facultatif (500 caractères au plus), puis « Annuler » et « Proposer au propriétaire ».
- **États** :
  - vide ;
  - préremplie depuis l'opération « PRLV SEPA SCI LES CHARPENTIERS LOYER DEC » ;
  - refus de version, si l'opération a été affectée entre-temps : « Cette opération a été affectée entre-temps : la page est rechargée. » ;
  - après : retour à R16.4, où l'opération dit « Règle proposée au propriétaire » et reste à affecter.
- **Gestes** : « Proposer au propriétaire », avec son jeton, puis retour à R16.4.
- **Selon** : QW22-2 (en b, la fenêtre disparaît ; en c et d, elle devient « Nouvelle règle du dossier », avec « Enregistrer la règle »).

### 13. N17.13-feuille-maitresse-d-un-cycle

- **Qui la voit** : Paul R. ; aussi Inès B., Claire D. et la consultation, en lecture.
- **Contenu** : la page de la feuille, ouverte depuis R17.2. Le fil d'Ariane est « Contrôles › Révision 2027 › Trésorerie ». L'en-tête dit le cycle, l'exercice, le seuil de signification, le réglage suivi et l'état. La page montre ensuite :
  - le tableau des lignes : Compte · Intitulé · Solde 2027 · Solde 2026 · Variation · % · État · Justification · Gestes (« Justifier », « Poser une question ») ;
  - les contrôles du cycle, avec leur date de calcul et « Expliquer » pour un contrôle en anomalie ;
  - les diligences, chacune « À faire », « Faite » ou « Sans objet » ;
  - les points en suspens ;
  - la conclusion ;
  - les visas : niveau, nom, date, et l'historique des versions avec « Voir cette version » ;
  - les boutons « Viser au niveau 1 », « Viser au niveau 2 » et « Rouvrir », selon le rôle et l'état.
- **États** :
  - en cours : deux lignes « À justifier », une « Point en suspens », le bouton du visa grisé, avec la bulle « Cette feuille ne se vise pas encore : 2 lignes à justifier, 1 point en suspens. » ;
  - prête : tout justifié, la conclusion écrite, « Viser au niveau 1 » offert à Inès B. ;
  - visée au niveau 2 : la feuille montre la version figée, avec « Version du 03/12/2027, visée par Inès B. (niveau 1) et Paul R. (niveau 2) » ;
  - à revoir : « À revoir : les soldes ont changé depuis le visa du 03/12/2027 (512000 : 142 318,40 € → 141 118,40 €). », les visas grisés « ne comptent plus » ;
  - sans objet : « Aucun compte de ce cycle n'a de solde : cette feuille ne se vise pas. » ;
  - exercice clos : lecture seule, sans aucun geste ;
  - refus pour un rôle qui ne l'ouvre pas : « Votre rôle dans ce dossier ne permet pas de viser. ».
- **Gestes** :
  - « Justifier » ouvre la fenêtre 14 ;
  - « Poser une question » ouvre la fenêtre existante des questions du dossier ;
  - « Expliquer » et la conclusion s'écrivent dans la page, puis « Enregistrer », avec son jeton ;
  - « Faite » et « Sans objet » s'écrivent sur la diligence, avec son jeton, « Sans objet » demandant un motif ;
  - « Viser au niveau 1 » et « Viser au niveau 2 » ouvrent la fenêtre 15 ;
  - « Rouvrir » ouvre la fenêtre 16 ;
  - « Voir cette version » ne fait que changer l'affichage, sans appel au serveur si la version est déjà chargée, sinon par une lecture.

- **Selon** : QW22-5 (qui vise deux niveaux).

### 14. N17.13-fenetre-justifier-une-ligne

- **Qui la voit** : Inès B. (collaboratrice comptable), Paul R., Claire D.
- **Contenu** :
  - le compte, ses deux soldes et sa variation ;
  - la justification, 2 000 caractères au plus, avec son compteur ;
  - les pièces jointes, avec un dépôt contrôlé comme tout fichier reçu ;
  - les renvois : un état de rapprochement arrêté, la balance âgée ou un contrôle ;
  - « Annuler » et « Enregistrer la justification ».
- **États** :
  - vide ;
  - remplie : 512000, avec le renvoi « État au 30/11/2027, écart 0,00 € » ;
  - refus : « Écrivez la justification : un renvoi seul ne suffit pas. » ;
  - après : la ligne passe « Justifiée ».
- **Gestes** : « Enregistrer la justification », avec son jeton, puis retour à l'écran 13.

### 15. N17.13-fenetre-viser-la-feuille

- **Qui la voit** : Inès B. pour le niveau 1, Paul R. pour le niveau 2.
- **Contenu** :
  - le résumé de la feuille : lignes et leurs états, diligences, conclusion ;
  - le texte « Le visa fige la feuille telle qu'elle est ; une écriture qui change un solde la remettra à revoir. » ;
  - « Annuler » et « Viser au niveau [n] ».
- **États** :
  - prête ;
  - sans titulaire du niveau 1 : « Visée aux niveaux 1 et 2 par Paul R. : le dossier n'a pas de collaborateur comptable. » (QW22-5) ;
  - refus quand la feuille a changé entre-temps : « Cette feuille a changé depuis l'ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. » ;
  - après : l'écran 13 dans l'état « visée ».
- **Gestes** : « Viser », avec son jeton, puis retour à l'écran 13.

- **Selon** : QW22-5 (en b, la mention « sans titulaire » disparaît ; en c, cet état devient un refus et la feuille attend).

### 16. N17.13-fenetre-rouvrir-la-feuille

- **Qui la voit** : Paul R., Claire D.
- **Contenu** :
  - le motif, exigé ;
  - le texte « Les visas restent à l'historique sans plus compter ; la révision perd son visa de niveau 3. » ;
  - « Annuler » et « Rouvrir la feuille ».
- **États** :
  - vide ;
  - rempli ;
  - refus après l'attestation : « L'attestation est signée : la révision de 2027 ne se rouvre plus. » ;
  - après : l'écran 13 « En cours ».
- **Gestes** : « Rouvrir la feuille », avec son jeton.

### 17. N17.14-fenetre-seuil-de-signification

- **Qui la voit** : Paul R., Claire D., depuis « Fixer le seuil » dans R17.2.
- **Contenu** :
  - chaque base cochée par le cabinet, avec sa valeur lue dans les comptes de 2027, son pourcentage et son produit ;
  - la proposition, le plus petit des produits ;
  - le montant retenu, en euros et centimes ;
  - le motif, exigé s'il diffère de la proposition ;
  - « Annuler » et « Fixer le seuil ».
- **États** :
  - sans réglage du cabinet : « Votre cabinet ne propose aucune base : saisissez le seuil et son motif. » ;
  - rempli ;
  - refus : « Le seuil ne change plus : une feuille est visée au niveau 2. Rouvrez-la d'abord. » ;
  - après : R17.2 montre « Seuil de signification : 4 500,00 €, fixé le 03/12/2027 par Paul R. ».
- **Gestes** : « Fixer le seuil », avec son jeton.

### 18. N17.15-fenetre-viser-la-revision-niveau-3

- **Qui la voit** : Claire D., signataire, depuis R17.2 ou depuis l'étape 4 de N17.1.
- **Contenu** :
  - la liste des feuilles, chacune avec son état et ses visas de niveau 2 ;
  - la note de synthèse, exigée, 8 000 caractères au plus ;
  - « Annuler » et « Viser la révision au niveau 3 ».
- **États** :
  - prête ;
  - refus : « 2 feuilles ne sont pas visées au niveau 2 : Fournisseurs, Personnel. » ;
  - refus sans signataire valable : la règle existante de `equipe-du-cabinet.md` l. 33 ;
  - après : N17.1, étape 4 « Faite », et R17.2 « Révision de l'exercice : niveau 3 · Claire D. · 03/12/2027 ».
- **Gestes** : « Viser la révision au niveau 3 », avec son jeton.

- **Selon** : QW22-8 (pour quel dossier la clôture attend ce visa).

### 19. N17.16-fenetre-preparer-la-lettre-de-mission

- **Qui la voit** : Paul R. ou Claire D., dans « Mission » du dossier, par « Préparer la lettre », ou « Nouvelle version » sur une lettre signée (N17.6-envoyer-au-client-et-versions).
- **Contenu** :
  - le choix du modèle actif ;
  - les cases des missions ;
  - pour une nouvelle version, le choix « Partir de la version du [date] » ou « Repartir du modèle » ;
  - « Annuler » et « Préparer la lettre ».
- **États** :
  - vide : « Aucun modèle de lettre de mission : le propriétaire du cabinet les règle dans Méthodes du cabinet. » ;
  - rempli ;
  - refus : « Cochez au moins une mission. » ;
  - après : N17.6, avec les rubriques remplies et vides.
- **Gestes** : « Préparer la lettre », avec son jeton, puis N17.6.

### 20. E17.3-revision-vue-par-la-societe

- **Qui la voit** : J. Morel, propriétaire de SAS Atelier Morel, dans « Mon cabinet » ; aussi l'administrateur de tous les établissements, en lecture.
- **Contenu** :
  - la révision 2027 en vue miroir : chaque feuille avec ses comptes, ses soldes, ses variations et ses états ;
  - ses visas ;
  - les questions qui lui sont posées, avec « Répondre » pour le propriétaire seul ;
  - jamais les justifications, les diligences, les conclusions, la note de synthèse ni le seuil (QW22-6).
- **États** :
  - aucune révision commencée : « Votre cabinet n'a pas encore commencé la révision de 2027. » ;
  - en cours ;
  - visée au niveau 3 ;
  - lien terminé : la page ne s'ouvre plus.
- **Gestes** : « Répondre » ouvre la réponse à une question du dossier, geste existant de `echanges-cabinet-client.md`. Le reste est en lecture seule.

- **Selon** : QW22-6 (ce que lit le client lié).

## Total

- 20 écrans nouveaux.
- 6 écrans existants à reprendre.
- Les états qui changent la page se dessinent en images à part, au suffixe de leur état.
