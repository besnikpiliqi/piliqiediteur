---
paths:
  - "app/**"
  - "bootstrap/**"
  - "config/**"
  - "database/**"
  - "lang/**"
  - "resources/**"
  - "routes/**"
  - "tests/**"
---
# Développement

Décisions de l'éditeur sur l'écriture du code : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Développement : toujours repartir de zéro

- Le logiciel est encore en développement et aucune donnée réelle n'existe : on ne garde aucune trace d'un état antérieur, mais on code tout comme pour la production.
- Chaque table est définie par UNE seule migration de création qui contient directement son schéma final. Pour changer une table, on modifie sa migration de création (jamais de migration `add_x_to_y`, de renommage de colonne ni de reprise de données), puis on recrée la base avec `php artisan migrate:fresh`.
- Il n'y a qu'une version du logiciel ; avant la mise en production, elle ne tourne que sur le poste de l'éditeur. Sa démonstration est la maquette, une page à part, sans base, qui ne touche à aucun serveur (`demonstration.md`).
- Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement.
- À chaque modification ou ajout, si le code touché peut être réduit ou rendu plus lisible, on le réécrit proprement, même si cela supprime ou change ce qui existait déjà. On ne crée jamais une fonction, une classe, une table, une colonne ou quoi que ce soit d'autre uniquement pour éviter de supprimer ou de modifier l'existant : si réécrire donne un code plus simple, on réécrit. Les fonctions, colonnes, tests et commentaires devenus inutiles sont supprimés.
- Seulement une fois le logiciel en production, on écrira le code de façon à ne rien casser ni entrer en conflit avec ce qui existe déjà.

## Détail des points 6 et 7 du protocole de rigueur

Ces règles ont la priorité du protocole de rigueur.

- Semis : le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. Les fabriques des modèles (`database/factories/`) restent, pour les tests.
- La vérification de l'isolation de toute la base (`php artisan app:verifier-isolation`), par Laravel et par SQL, reste : chaque lot qui crée ou change une table la tient à jour ; elle tourne chaque nuit, en production comme en développement, et prévient l'éditeur au moindre problème.
- Types : un type se donne par le PHPDoc de la méthode, de la propriété ou de la constante (`@param`, `@return`, formes de tableau, `@phpstan-type` sur la classe), ou se vérifie dans le code (`instanceof`, `is_string`, une exception) ; une variable locale initialisée à `[]` n'a pas besoin de commentaire, PHPStan déduit son type de ce qu'on y met. Avant l'envoi, Larastan se lance (point 3) ; `php tests/Qualite/qualite.php seuils` est laissé à la CI.

## Vitesse (décision de l'éditeur du 09/12/2026)

- Chaque geste de PILIQI est très rapide : aucun écran ne lit plus que ce qu'il montre.
  - Aucune lecture ne charge toutes les lignes d'une table ni toute l'histoire d'une société : une liste se lit par pages, triée et filtrée par la base avec ses index ; une recherche, par un index ; un historique, pour la seule période demandée (l'année, le mois, le jour).
  - Graphiques, chiffres clés et résumés lisent des tables de totaux, jamais tous les documents : des totaux en centimes entiers, par établissement et par jour, et par ce que chaque graphique sépare (taux, mode de paiement, produit, client, fournisseur…), écrits par la base dans la même transaction que l'opération qui les change, depuis les montants enregistrés, sans jamais recalculer une TVA ; un graphique d'une année additionne les totaux de ses jours, mois par mois, et une période déclarée reprend sa CA3.
  - Les clôtures (ticket Z, clôtures du mois et de l'exercice) gardent leurs propres totaux ; une table de totaux ne les remplace jamais et ne sert qu'à l'affichage.
  - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées) ; la vue de la société n'additionne que les établissements où la personne voit tous les documents.
  - La vérification d'intégrité de chaque nuit compare chaque total à ses documents ; un écart prévient l'éditeur.
  - Le plan de chaque module dit les index de ses listes et de ses recherches, et ses tables de totaux (décision de Claude pour leur forme).
  - Tables de totaux des ventes, des achats et du stock (décision de Claude du 12/12/2026), écrites dans la transaction du geste qui les change, le jour étant celui du calendrier de l'établissement ; la semaine, le mois, l'année et l'exercice additionnent les jours :
    - `totaux_ventes_jour` (établissement, jour, vendeur) : HT et TTC nets des avoirs, nombres de tickets, de factures et d'avoirs, HT et TTC des avoirs, HT des particuliers et des professionnels, des articles et des services, HT et coût de sortie des articles suivis, sans débours, taxe de séjour ni dépôts ; écrite à l'émission de chaque ticket, facture et avoir ;
      - pour une ligne sur la marge, son HT est son chiffre d'affaires (TTC moins la TVA de sa marge) et son coût de sortie le prix d'achat de l'objet (voir « Prix et TVA des ventes », « TVA sur la marge ») (décision de Claude du 12/12/2026) ;
    - `totaux_ventes_taux_jour` (établissement, jour, territoire, taux, nature) : base et TVA nettes, encaissements de services ; à l'émission et à chaque événement de la répartition des encaissements ;
      - la nature `marge` y compte, par taux du bien neuf, le TTC des lignes sur la marge, leur base, leur TVA, le HT de leur marge, leur part hors marge et le nombre d'objets vendus, avoirs déduits ; à l'émission de chaque ticket, facture et avoir (décision de Claude du 12/12/2026) ;
    - `totaux_encaissements_jour` (établissement, jour, vendeur, mode) : encaissé, contre-passé, crédit d'avoir utilisé, remboursé, dépôts reçus, rendus et gardés, chacun à part ; à chaque paiement, contre-passation, utilisation d'un crédit, remboursement noté et geste d'un dépôt ;
    - `totaux_produits_jour` (établissement, jour, produit) : quantité, HT, coût de sortie ; `totaux_clients_jour` (établissement, jour, client) : HT net ; à l'émission ;
    - `totaux_achats_jour` (établissement, jour, fournisseur, visé par (societe_id, fournisseur_id)) : HT des achats validés et des avoirs fournisseur, TVA déductible par taux ; à la validation ;
      - elle compte aussi, par taux du bien neuf, le prix d'achat des objets entrés sur la marge, base de la globalisation, le fournisseur vide pour une personne qui vend ou un déposant ; à l'inscription au livre de police, à la vente d'un dépôt et à chaque pièce de correction (décision de Claude du 12/12/2026) ;
    - `totaux_stock_jour` (établissement, jour) : valeur du stock à la fin du jour, une ligne par jour qui a un mouvement ; à chaque mouvement, au coût qu'il a enregistré ;
      - elle compte aussi le nombre d'objets d'occasion en stock et leur valeur au prix d'achat, objets en dépôt exclus ; à chaque mouvement (décision de Claude du 12/12/2026) ;
    - `totaux_depots_jour` (établissement, jour) : objets reçus en dépôt, vendus, rendus et en dépôt à la fin du jour, estimation des objets en dépôt, somme due aux déposants et somme réglée ; à la réception d'un dépôt, à la vente, à l'avoir, au règlement et à la restitution (décision de Claude du 12/12/2026) ;
    - `totaux_a_encaisser` (établissement, vendeur, jour d'échéance, facture ou retenue de garantie) : nombre, restant dû, dont contre-passé ; à l'émission, à chaque paiement, contre-passation et imputation d'un avoir ; le retard se calcule à la lecture ;
    - `totaux_avoirs_ouverts` (établissement, bon d'avoir ou crédit d'un client) : nombre et montant restant ; à l'émission d'un avoir, à chaque utilisation de son crédit et à chaque remboursement noté, qui le retire.
  - Tables de totaux et comptes de l'espace du cabinet (décision de Claude du 13/12/2026) :
    - `totaux_pieces_jour` (établissement du client, jour de la pièce, nature : facture ou ticket, paiement, avoir, clôture de caisse, facture d'achat, avoir fournisseur) : nombre de pièces ; écrite à la naissance de chaque pièce, dans la transaction du geste du client qui la fait (émission, paiement, clôture, validation) ; le mois additionne ses jours ; lue depuis le cabinet par le lien actif, pour les seules natures que ses cases ouvrent et les établissements ouverts ;
    - « Question » et « Traitée » se comptent sur l'index de `suivis_pieces_cabinet` (lien, établissement, jour de la pièce, état), bornés au mois et aux dossiers montrés ; « À traiter » est la différence, calculée à la lecture ; aucun geste d'un compte du cabinet n'écrit dans une table de totaux d'un établissement du client ;
    - `totaux_temps_jour` (établissement de facturation du dossier, jour, dossier visé par (societe_id, dossier_id), membre visé par (societe_id, user_id)) : minutes saisies ; à chaque saisie, correction ou retrait d'un temps passé ; le changement de l'établissement de facturation d'un dossier y déplace ses lignes dans sa transaction ; elle se lit dans l'espace du cabinet par le dossier, pour les seuls rôles qui lisent le temps passé, jamais dans le panneau de l'établissement ; le budget se lit dans la lettre de mission ;
    - les nombres d'une file de travail (dossiers, invitations et demandes par état, charges à valider d'un client lié, opérations bancaires non affectées de chacun de ses comptes) se comptent sur un index partiel des seules lignes en attente, filtrés par le cabinet ou par le lien et les établissements ouverts, jamais en lisant les autres lignes ;
    - listes : dossiers par pages de 50, sur l'index (societe_id, etat, denomination), filtrées par établissement de facturation ; membres sur (societe_id, statut, nom) ; invitations sur (societe_id, etat, expire_le) ; journal d'audit du cabinet pour une période bornée, sur (societe_id, cree_le) ; échéances des dossiers d'un membre sur (societe_id, dossier_id, date), bornées à vingt jours.
  - Un graphique ou un chiffre clé ne lit que ses sources, pour la seule période affichée (décision de Claude du 12/12/2026) : `totaux_ventes_jour` pour les ventes, le chiffre d'affaires par an, par exercice et par établissement, la marge brute (au coût de sortie que chaque mouvement du grand livre du stock a gardé), les particuliers et les professionnels, les articles et les services, le nombre de ventes et le panier moyen, les avoirs, les jours de la semaine et les ventes de la semaine, du mois et de l'année ; `totaux_ventes_taux_jour` par taux ; `totaux_encaissements_jour` les encaissements par mode, les remboursements à part ; `totaux_produits_jour`, `totaux_clients_jour` et `totaux_achats_jour` les meilleurs produits, clients et fournisseurs, `totaux_achats_jour` aussi les achats ; `totaux_stock_jour` la valeur du stock ; `totaux_a_encaisser` les factures à encaisser et le restant dû ; `totaux_avoirs_ouverts` les avoirs non utilisés ; la TVA, `TvaDeLaPeriode` (voir « TVA exigible et régimes de TVA ») ; « Aujourd'hui », les totaux du jour des ventes, des encaissements et des dépôts, et les caisses ouvertes ; seul l'écart des prix d'achat lit des lignes, celles des achats validés de la période, par un index.
  - Le registre des objets, la TVA sur la marge et le dépôt-vente lisent `totaux_stock_jour`, `totaux_ventes_taux_jour` (nature `marge`) et `totaux_depots_jour`, le relevé de la marge globale ses propres montants ; « En stock depuis plus de 90 jours » est une liste lue par pages sur un index, jamais un total ; le livre de police se lit par pages, sa recherche (nom, IMEI, numéro de série, numéro d'ordre) servie par la base (décision de Claude du 12/12/2026).

## Sécurité

- Principes de sécurité (décision du 02/10/2026), que suivent chaque lot et chaque relecture de sécurité :
  - aucune clé, aucun secret, aucun mot de passe ni aucun jeton dans le code ou dans le dépôt ;
  - aucun mot de passe, jeton, secret, donnée bancaire sensible ni information personnelle inutile dans les journaux ;
  - le cache respecte toujours la société et l'établissement de ses données, et une tâche de fond d'une société ou d'un établissement ne touche jamais les données d'un autre ;
  - aucun fichier ne s'ouvre au seul fait de connaître son chemin ;
  - l'absence de doublon ne repose jamais sur le seul PHP, ni l'intégrité des données sur le seul Laravel ;
  - l'éditeur n'accède aux données métier d'une société que par un moyen explicite et audité ;
  - les documents soumis à une obligation légale de conservation se traitent à part des données qui peuvent s'effacer aussitôt (`caisse-et-clotures.md`).
- Versions des règles fiscales (décision de Claude du 09/12/2026) : une version (numéro, date de mise en ligne, date d'effet, textes publiés avec leur date au Journal officiel, résumé) réunit des changements datés (taux, taux de la TGCA, seuils, motifs, mentions), chacun avec sa date de début, son ancienne et sa nouvelle valeur et son article ; elle entre dans PILIQI à la publication du texte, après validation par l'éditeur, et chaque changement s'applique de lui-même à sa date.
  - Une valeur se lit au jour de l'opération, dans la liste telle qu'elle est connue à l'émission ; une version programmée se montre « À venir » et s'annule ou se remplace avant sa date ; en vigueur, elle ne change que par une nouvelle version.
  - Une version entre par une livraison du code : ses lignes, gardées dans le dépôt avec leurs textes, s'écrivent par une migration (avant la mise en production, celle de création de sa table), avec ses tests, relue et passée par la CI, puis validée par l'éditeur avant sa mise en ligne, `validee_par_editeur_le` en gardant la date ; aucun écran ne saisit une version (décision de Claude, option recommandée, 13/12/2026).
  - Trente jours avant sa date d'effet, ou dès sa mise en ligne si elle est plus proche, un changement qui touche la société (territoire d'un de ses établissements, régime, motifs) fait une entrée « Pour information » de l'« À faire » de l'espace de la société, pour le propriétaire et qui modifie les réglages fiscaux, chacun ne lisant que les territoires des établissements de sa portée : « Le 01/01/2028, les règles fiscales 2028.1 changent le taux de … Voir ce qui change. » (décision de Claude, option recommandée, 13/12/2026).
  - Un changement qui rétroagit ne recalcule rien : les documents émis avant sa mise en ligne gardent l'ancienne valeur, et ceux émis entre sa date d'effet et sa mise en ligne qui portent la valeur changée se listent dans l'« À faire » de l'espace de chaque société concernée, pour vérification.
- Seuils datés (décision de Claude du 09/12/2026) : les seuils et montants fixés par les textes (plafonds de la franchise, seuils du rythme de la CA3, cadeaux dont la TVA se déduit, regroupement du livre des recettes, ventes à distance dans l'Union, seuils agricoles, état trimestriel de la TGCA) sont dans une liste datée, comme les taux, chacun avec son texte, jamais écrits dans le code ; un seuil annuel se lit pour l'année qu'il juge, et une version qui le change ajoute une ligne datée.
- Violation de données (décision de Claude du 09/12/2026 ; RGPD, art. 33 et 34) : une procédure de l'éditeur, écrite et testée avant la mise en production, tient le registre de chaque violation, prévient la CNIL en 72 heures pour les données dont l'éditeur est responsable, chaque société touchée par un e-mail à son propriétaire et dans son « À faire » pour les données qu'il traite pour elle, et les personnes en cas de risque élevé ; elle impose un nouveau mot de passe aux comptes qu'elle désigne (`connexion-et-securite.md`), et chacun de ses gestes s'inscrit au journal d'audit.
