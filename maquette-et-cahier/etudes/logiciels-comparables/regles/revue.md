# Revue adversariale des lignes proposées (QL1 à QL10 et QL16)

Faite le 15/12/2026 sur `regles-proposees.md` et `a-soumettre.md`, contre les règles au commit 7fa07931 (HEAD vérifié). Rien n'est écrit dans les règles.

Numérotation : L1 à L31 suivent l'ordre des blocs de `regles-proposees.md` (L1 logo ; L2 à L7 factures répétées ; L8 bon de livraison ; L9 tableau de bord ; L10 déclinaisons ; L11 fidélité ; L12 paiement d'un achat ; L13 commande ; L14 à L16 comptabilité ; L17 à L21 indemnités kilométriques ; L22 à L24 téléchargement, outillage, isolation ; L25 espace de la société ; L26 et L27 écrans ; L28 devis ; L29 et L30 fichiers reçus ; L31 jetons).

Bilan : 8 « garder », 22 « corriger » (dont 9 de fond : L2, L3, L5, L12, L15, L16, L20, L25, L31), 1 « retirer » (L28). Une ligne corrigée garde le retrait de la ligne proposée (contrôlé par le script).

Décisions de l'éditeur du 15/12/2026 (`nouveau-piliqi.md` l. 40, lue en entier) : aucune des 31 lignes ne fait une fonction écartée. Cas voisins examinés : QL1 (factures répétées) ne prélève rien chez le client (le prélèvement SEPA des clients est écarté) et n'ouvre aucun espace en ligne du client ; QL4 envoie une commande à un fournisseur, un e-mail par document, pas une campagne d'e-mails ; QL2 regroupe des déclinaisons, sans nomenclature ni fabrication ; QL6 rembourse une note de frais, sans carte de paiement des salariés ; QL3 n'a aucun connecteur de banque (import de relevés, `comptabilite.md` l. 90) ; le paiement par Stripe (QP1 à QP3) n'est pas touché. Les fonctions de QL1 à QL10 et QL16 sont déjà rangées dans les formules par `abonnements.md` l. 33, que les lignes suivent.

## Lignes

### L1 · `documents-de-vente.md` · QL5, logo — « corriger »

La page du lien d'un devis est publique, protégée par son seul lien secret ; `isolation-et-lectures.md` l. 70 ne lui permet de lire que « tout ce que son PDF imprime ». Le logo y doit donc être servi sous ce lien, jamais par une adresse publique ou par son uuid seul, sans quoi un logo, et l'existence d'un document, se lisent hors du lien. Le reste est juste : le PDF archivé fige le logo, comme `documents-de-vente.md` l. 57 fige les mentions.

Ligne corrigée :

```text
      - Logo : l'établissement peut déposer un logo, imprimé en tête, à gauche de son nom, sur chaque PDF A4 de ce bloc et montré en tête de la page du lien d'un devis, qui le sert sous ce lien seulement, jamais par une adresse publique ; jamais sur le ticket imprimé en 80 mm ni dans un e-mail ; il se règle dans les paramètres de l'établissement (« Factures et devis »), par qui peut les modifier, et se garde comme fichier reçu (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») ; donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation` ; le PDF archivé à l'émission fige le logo du jour : un nouveau logo, ou son retrait, ne vaut que pour les documents émis ensuite, et la page du lien d'un devis montre celui du PDF envoyé, jamais le logo actuel (décision de Claude, option recommandée, 14/12/2026, QL5).
```

### L2 · `documents-de-vente.md` · QL1, factures répétées — « corriger »

« une période échue se facture au plus tard à sa fin (CGI, art. 289, I, 3) » confond deux règles. BOI-TVA-DECLA-30-20-10-40 (version en vigueur du 13/08/2021) : § 70, une opération à relevés ou encaissements successifs se facture « sans délai à compter de la réalisation du fait générateur de ces opérations », fait générateur qui se situe à la fin des périodes que couvrent les relevés ; § 80 et 100, le délai « au plus tard, à la fin du mois civil » ne vaut que pour une facture périodique qui réunit des opérations distinctes d'un même mois civil, et ne peut couvrir un trimestre, un semestre ni une année. « Au plus tard à sa fin » est en outre impossible pour une période échue, qui ne se facture qu'après sa fin. `abonnements.md` l. 52 dit déjà la bonne règle pour les factures de PILIQI (« réalisée à l'expiration de chaque mois et se facture dès lors, sans être une facture périodique »). Avec un jour au choix (du 1 au 28), la période échue doit finir la veille de la date prévue, sinon la facture suit sa fin de plusieurs semaines. La citation du CGI suit l'usage des règles pour un article qui passe au CIBS au 01/01/2027 (`outillage.md` l. 77, `charges-et-tva.md` l. 80), sans numéro du CIBS inventé (Légifrance refuse la lecture).

Ligne corrigée :

```text
  - Factures répétées : un modèle répété prépare, à chaque date prévue, le brouillon d'une facture qui revient (abonnement, entretien, forfait), que l'établissement relit puis émet ; aucune facture ne s'émet d'elle-même ; une période échue finit la veille de sa date prévue et se facture dès sa fin, sans être une facture périodique (CGI, art. 289, I, 3, relu avec le CIBS au lot qui le code ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70) (décision de Claude, option recommandée, 14/12/2026, QL1).
```

### L3 · `documents-de-vente.md` · QL1, le modèle — « corriger »

La période « à échoir ou échue » n'est pas bornée par la date prévue : il faut dire où elle commence et finit, pour suivre L2 corrigée (BOI-TVA-DECLA-30-20-10-40, § 70). Le reste est juste (client identifié, clés composées, uuid, `app:verifier-isolation`).

Ligne corrigée :

```text
    - Le modèle est une donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation` : un client identifié de l'établissement, jamais le client comptoir, visé par (etablissement_id, client_id) ; ses lignes, chaque produit, article fabriqué ou service visé par sa clé composée (etablissement_id, …) ; son rythme (mois, trimestre, semestre, année), son jour (du 1 au 28, ou le dernier du mois), sa première date et sa fin (aucune, une date ou un nombre de factures) ; la période de la prestation qu'il propose, à échoir, qui commence à la date prévue, ou échue, qui finit la veille, imprimée « du … au … » (décision de Claude, option recommandée, 14/12/2026, QL1).
```

### L4 · `documents-de-vente.md` · QL1, droits — « corriger »

L31 donne un jeton à « la suspension et l'arrêt d'un modèle répété », mais aucune ligne de QL1 ne dit qu'un modèle se suspend ou s'arrête ; L3 ne connaît que sa fin. Et rien ne dit qu'un modèle ne se supprime pas, alors que ses brouillons et ses factures le désignent (CLAUDE.md : « ni une société, ni un établissement, ni une fiche ne se suppriment » ; `catalogue.md` l. 80 suit le même principe pour les catégories). Le reste suit `prix-et-tva.md` l. 65 et 70 (autorisation des remises, décision de l'éditeur).

Ligne corrigée :

```text
    - Le crée et le modifie qui peut émettre une facture dans l'établissement ; un prix de ligne différent de sa fiche, ou une remise, ne s'y fixe qu'avec l'autorisation « accorder des remises et fixer le prix d'un service » et garde son auteur ; sans prix fixé, chaque ligne prend le prix de sa fiche le jour du brouillon ; il se suspend, reprend ou s'arrête, et ne se supprime jamais ; un vendeur ne voit que ses modèles, sauf avec « voir celles de toute l'équipe » (décision de Claude, option recommandée, 14/12/2026, QL1).
```

### L5 · `documents-de-vente.md` · QL1, tâche planifiée — « corriger »

Deux défauts. (1) « chaque jour hors de 2 h à 3 h » contredit `outillage.md` l. 63 : « les tâches du calendrier des établissements (…) passent toutes les heures et ne traitent que ce que le calendrier de chaque établissement rend dû » ; une tâche quotidienne à une heure de Paris tombe un autre jour aux Antilles ou à La Réunion. (2) Si l'unicité (etablissement_id, modele_id, date prévue) porte sur le brouillon, un brouillon supprimé (L7 le permet) libère l'unicité et la tâche le prépare de nouveau, « jours manqués compris » : la préparation doit se garder à part, en ajout seul. Enfin `modele_id` est aussi la clé du modèle de déclinaisons de L10 : deux sens pour un même nom ; ici `modele_repete_id`.

Ligne corrigée :

```text
    - Une tâche planifiée, toutes les heures comme les tâches du calendrier des établissements (voir « Outillage », « Planificateur »), depuis le contexte de chaque établissement et filtrée par lui, lit les modèles actifs sur un index partiel (etablissement_id, prochaine_date) et prépare le brouillon de chaque date prévue venue au calendrier de son territoire, jours manqués compris ; chaque préparation se garde, en ajout seul, unique par (etablissement_id, modele_repete_id, date prévue), et un brouillon supprimé ne se prépare plus ; elle relit le client et chaque fiche avant d'écrire, et ne prépare rien dans une société non validée ou en lecture seule, ni dans un établissement fermé (décision de Claude, option recommandée, 14/12/2026, QL1).
```

### L6 · `documents-de-vente.md` · QL1, modèle à revoir — « corriger »

L7 met le brouillon « au nom de l'auteur du modèle » : un auteur désactivé, ou qui a perdu le droit d'émettre une facture dans l'établissement, donnerait un brouillon au nom d'un compte qui ne peut plus agir. Ce cas manque dans les raisons de « Modèle répété à revoir », et il faut dire qui devient l'auteur.

Ligne corrigée :

```text
    - Un modèle dont le client est archivé, anonymisé ou en « Utilisation limitée », dont une fiche est archivée ou retirée de la vente, ou dont l'auteur ne peut plus émettre de facture dans l'établissement, ne prépare rien : l'« À faire » de l'établissement dit « Modèle répété à revoir », et qui le modifie en devient l'auteur (voir « Vendeurs et tableau de bord ») (décision de Claude, option recommandée, 14/12/2026, QL1).
```

### L7 · `documents-de-vente.md` · QL1, brouillon et « À émettre » — « garder »

Suit le « Contrat de location » (`hebergement-chantiers-location.md` l. 111 à 114 : brouillon préparé, « À émettre », un jeton par émission, aucune facture sans geste), `prix-et-tva.md` l. 72 (calcul une seule fois) et l. 65 (autorisation des remises). Avec L6 corrigée, l'auteur est toujours un compte qui peut émettre.

### L8 · `documents-de-vente.md` · QL7, bon de livraison — « corriger »

(1) `documents-de-vente.md` l. 19 : le document porte une adresse de livraison, imprimée quand elle diffère ; un bon de livraison doit imprimer celle-là, pas l'adresse du client. (2) L'aide cite un article : `documents-de-vente.md` l. 92 veut « l'article du CIBS suivi de l'ancien article du CGI entre parenthèses jusqu'au 30/06/2028 » ; la ligne doit y renvoyer. Le reste est juste : impression sans appel au serveur (protocole, point 8), rien de gardé, facture « dès la réalisation » (BOI-TVA-DECLA-30-20-10-40, § 1 et 10).

Ligne corrigée :

```text
  - Bon de livraison : depuis une facture émise ou un devis accepté qui porte des biens, « Imprimer un bon de livraison » imprime par le navigateur, sans appel au serveur, l'établissement, le client et son adresse de livraison, à défaut son adresse, le numéro et la date du document d'origine, ses lignes de produits et d'articles fabriqués avec leurs quantités, sans prix, chaque quantité modifiable à l'écran jusqu'à celle du document, jamais au-delà, et la place de la date de réception, du nom et de la signature du client ; il n'a ni numéro ni valeur de facture, rien ne s'en garde et l'exemplaire signé reste sur papier ; l'aide, qui cite ses articles comme toute aide (voir plus haut), rappelle que la facture d'une livraison s'émet dès qu'elle est faite (CGI, art. 289, I, 3) et que le stock sort à l'émission de la facture (décision de Claude, option recommandée, 14/12/2026, QL7).
```

### L9 · `tableau-de-bord.md` · QL1, « À faire » — « garder »

Retrait et « ; » final conformes à la liste de l. 17 à 23. `tableau-de-bord.md` l. 16 calcule l'« À faire » « à chaque affichage » : l'état « à revoir » se lit sur le modèle par un index, ce qui suit `developpement.md` l. 36. « pour qui peut le modifier » suit L4.

### L10 · `catalogue.md` · QL2, déclinaisons — « corriger »

(1) `catalogue.md` l. 51 dit encore « le regroupement par modèle attend la partie 19 » (Stock avancé, `PARTIES-ET-ECRANS.md`) ; sans réécrire cette ligne, la nouvelle doit dire qu'elle tranche ce regroupement et que ses écrans viennent avec la partie 19 (protocole, point 8). (2) Manquent les règles que `catalogue.md` l. 80 donne aux catégories et aux unités : nom unique dans l'établissement sans casse ni accents, gestion par qui crée et modifie les fiches, aucune suppression (archivage). (3) Rien n'empêche deux fiches de même taille et même couleur dans un modèle. (4) « du livre de police qui la porte, chaque case remplie de la grille y étant une ligne » suppose une grille dans le livre de police, que la ligne ne prévoit pas (la grille n'existe que dans la facture d'achat, l'inventaire d'ouverture et la fiche de comptage). Isolation juste : (etablissement_id, modele_id), uuid, `app:verifier-isolation`.

Ligne corrigée :

```text
  - Déclinaisons (le regroupement par modèle qu'attendait la partie 19, dont les écrans viennent avec elle) : un modèle de l'établissement regroupe les fiches de produit qui ne diffèrent que par leur taille et leur couleur, une seule fiche par taille et couleur dans un modèle ; chaque déclinaison reste une fiche à part entière (référence, code-barres, prix, stock, seuil, mouvements) et vise son modèle par (etablissement_id, modele_id) ; le modèle, donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation`, a un nom unique dans l'établissement sans tenir compte de la casse ni des accents, se gère par qui crée et modifie les fiches de produit et ne se supprime jamais : archivé, il reste sur ses fiches ; il n'a ni prix, ni stock, ni TVA : il sert seulement à grouper la liste des produits, à chercher, à saisir les quantités en grille (taille × couleur) dans une facture d'achat, un inventaire d'ouverture et une fiche de comptage, chaque case remplie y étant une ligne, à imprimer les étiquettes et à choisir la déclinaison à la caisse ; une déclinaison suivie en stock ne naît, comme tout produit suivi, que de la validation d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police ; une fiche existante se rattache à un modèle ou s'en détache sans rien changer de ses documents ni de son stock (décision de Claude, option recommandée, 14/12/2026, QL2).
```

### L11 · `catalogue.md` · QL8, remise de fidélité — « corriger »

Le fond est juste : BOI-TVA-BASE-10-10-30 (version du 11/05/2022), § 10 (les remises « constituent des réductions du prix des ventes qui peuvent être déduites de la base imposable ») et § 50 (les primes de fidélité consenties contractuellement s'analysent généralement comme des réductions de prix) ; `prix-et-tva.md` l. 36, 65, 72 et 74 sont suivies. Deux corrections. (1) PILIQI proposerait lui-même une remise qui peut dépasser 5 % sur un livre, alors que `activites-et-limites.md` l. 35 rappelle la fourchette de 95 % à 100 % du prix fixé (loi n° 81-766 du 10/08/1981) et que PILIQI ne la contrôle pas : la proposition doit au moins le dire. (2) Citation du CGI au CIBS, comme L2.

Ligne corrigée :

```text
  - Remise de fidélité : dans les formules qui l'ont (voir « Abonnements »), l'établissement fixe dans ses paramètres « Prix de vente » un seuil en euros HT et un pourcentage, réglage daté, en ajout seul, donnée de l'établissement ; quand le cumul HT des ventes d'un client identifié, net des avoirs, lu dans `totaux_clients_jour` par (etablissement_id, client_id) depuis le lendemain de sa dernière vente qui a porté une remise de fidélité, à défaut depuis la date d'effet du réglage, atteint le seuil, la caisse et la nouvelle facture proposent ce pourcentage en remise sur le total, marquée « Fidélité » sur le document (voir « Prix et TVA des ventes ») ; seul un compte qui a l'autorisation « accorder des remises et fixer le prix d'un service » l'applique, d'un geste, et le seuil de revente à perte avertit sans refuser ; sur une vente qui porte un produit « Prix imposé (livre) », la proposition rappelle que son prix ne baisse pas de plus de 5 % (loi n° 81-766 du 10/08/1981 ; voir « Activités et limites connues ») ; ni points, ni carte, ni bon d'achat, rien sur la fiche du client, et la remise faite ne se recalcule jamais (CGI, art. 267, II, 1°, relu avec le CIBS au lot qui le code ; BOI-TVA-BASE-10-10-30, § 10 et 50) (décision de Claude, option recommandée, 14/12/2026, QL8).
```

### L12 · `prix-et-tva-des-achats.md` · QL3, échéance et paiement — « corriger »

(1) « Noter le paiement » avec le mode « espèces » ne serait jamais confirmé par une opération de banque, et les espèces sorties d'une caisse ne sont pas dans le comptage (`caisse-et-clotures.md` l. 27 n'en connaît que pour les rachats, les déposants, les dépôts rendus, les remboursements et la détaxe) : il faut exclure les espèces. (2) Si « Noter le paiement » met le restant à zéro, la proposition de L15 (« contre une facture d'achat validée et son restant à payer ») ne la trouve plus, et le paiement noté n'est jamais confirmé : la facture notée doit rester proposée à la banque. (3) Les factures d'achat que crée le livre de police ou le dépôt-vente se paient par ce livre : le rachat porte son mode de règlement et son prix payé (`livre-de-police-et-occasion.md` l. 29 et 55), et « Régler le déposant » « c'est le paiement de la facture d'achat » (l. 86), la somme due aux déposants ayant sa table (`totaux_depots_jour`, `developpement.md` l. 54) : sans exclusion, elles paraîtraient à payer pour toujours, ou deux fois. (4) La table ne baisse qu'une fois par facture : une affectation qui confirme un paiement déjà noté ne la touche pas, sinon la vérification de chaque nuit (`developpement.md` l. 40) signalerait un écart à chaque confirmation. (5) L16 et L25 lisent les achats à payer « sur l'index partiel » des documents : `developpement.md` l. 37 (décision de l'éditeur du 09/12/2026) veut que « graphiques, chiffres clés et résumés lisent des tables de totaux, jamais tous les documents », et `totaux_a_encaisser` (l. 55) existe pour les ventes. `developpement.md` n'a plus de place (39 482 octets) ; l. 41 laisse au plan de chaque module « ses tables de totaux » : la table se définit ici, dans le thème des achats, qui a la place.

Ligne corrigée :

```text
  - Échéance et paiement d'un achat : une facture d'achat porte, facultative, la date d'échéance qu'écrit la facture du fournisseur ; son restant à payer part de ce que demande la facture du fournisseur (son TTC, ou son HT quand la TVA est autoliquidée), net de ses avoirs fournisseur, et baisse à chaque opération de banque qui lui est affectée (voir « Comptabilité de la société », « Banque ») ; à zéro, elle est « Payée le … » ; celle que crée le livre de police ou le dépôt-vente se paie par ce livre (prix payé au rachat, « Régler le déposant »), hors de « Noter le paiement » et des achats à payer (voir « Livre de police et objets d'occasion ») ; « Noter le paiement » (date ; virement, prélèvement, chèque ou carte, jamais espèces), par qui peut valider une facture d'achat dans l'établissement, la dit payée sans écriture ni lettrage, la sort des achats à payer, la laisse proposée à la banque et se retire tant qu'aucune opération de banque ne l'a confirmée ; ni l'un ni l'autre ne touche à la pièce ni à ses montants ; les achats à payer s'additionnent dans `totaux_a_payer` (établissement, jour d'échéance, vide sans échéance) : nombre et restant à payer, table d'établissement (`BelongsToEtablissement`, clés composées) écrite dans la transaction de la validation, de l'avoir fournisseur, de l'affectation bancaire, de « Noter le paiement », qui en sort la facture, et de son retrait, qui l'y remet avec son restant, l'affectation qui confirme un paiement noté ne la changeant pas, et comparée chaque nuit à ses documents (voir « Développement ») (décision de Claude, option recommandée, 14/12/2026, QL3).
```

### L13 · `achats-et-stock.md` · QL4, commande au fournisseur — « corriger »

(1) La ligne dit « donnée de l'établissement désignée par son uuid » sans `BelongsToEtablissement`, que le protocole (point 2) exige et que toutes les lignes voisines écrivent. (2) « pour chaque produit de l'établissement qui a ce fournisseur » proposerait un produit archivé, un produit non suivi en stock ou un objet d'occasion, unique et sans réassort. Le fournisseur « de son dernier achat validé » suit `achats-et-stock.md` l. 42. La ligne corrigée tient dans les 979 octets qui restaient (voir les comptes).

Ligne corrigée :

```text
  - Commande au fournisseur : dans un établissement « Revente d'articles », qui peut créer une facture d'achat prépare une commande, donnée de l'établissement (`BelongsToEtablissement`) désignée par son uuid : un fournisseur de la société, visé par (societe_id, fournisseur_id), des lignes de produits visés par (etablissement_id, produit_id) ou libres, leurs quantités et un PU HT indicatif ; dans les formules qui l'ont (voir « Abonnements »), « Proposer depuis le stock bas » propose, pour chaque produit suivi en stock, ni archivé ni d'occasion, qui a ce fournisseur (celui de son dernier achat validé), ses ventes des 28 jours qui finissent la veille, lues dans `totaux_produits_jour`, plus son seuil, moins son stock et ses quantités commandées non reçues, si c'est positif ; l'envoi, refusé pour un fournisseur archivé, lui donne un numéro de la série « BC » de l'établissement et de l'année, garde son PDF dix ans et part par e-mail ; elle est brouillon, envoyée, reçue en partie, reçue ou annulée, selon les quantités que reprennent les achats validés, et ne fait ni stock, ni TVA, ni écriture, ni total ; « Reprendre une commande » remplit une facture d'achat de ses lignes non reçues, chaque ligne d'achat visant la sienne par (etablissement_id, ligne_commande_id), et recopie son numéro dans le champ du bon de commande ; ses tables sont contrôlées par `app:verifier-isolation` (décision de Claude, option recommandée, 14/12/2026, QL4).
```

### L14 · `comptabilite.md` · QL6, écriture des indemnités — « corriger »

Fond juste : `6251` (voyages et déplacements) au débit, `4216` au crédit comme `comptabilite.md` l. 47 ; aucune TVA déductible sans facture (CGI, art. 271, II, 1, a : la taxe déductible est celle qui figure sur les factures ; BOI-TVA-DED-40-10-10). Seule la citation suit l'usage des règles pour un article qui passe au CIBS au 01/01/2027. Le compte du dirigeant non salarié reste le point 8.

Ligne corrigée :

```text
  - indemnités kilométriques validées : `6251` au débit, sans TVA déductible faute de facture (CGI, art. 271, II, 1, a, relu avec le CIBS au lot qui le code), `4216` au crédit, comme toute note de frais (voir « Charges et TVA », « Indemnités kilométriques ») (décision de Claude, option recommandée, 14/12/2026, QL6) ;
```

### L15 · `comptabilite.md` · QL3, banque contre un achat — « corriger »

Telle quelle, la proposition ne vise que « son restant à payer » : une facture notée payée (L12) n'y entre plus et sa mention ne serait jamais confirmée, contrairement à ce que dit L12. Le lettrage automatique suit `comptabilite.md` l. 98 (« le paiement d'une facture (…) que PILIQI relie déjà à leur facture, se lettrent d'eux-mêmes ») ; l'affectation est un geste de qui tient la comptabilité (l. 18).

Ligne corrigée :

```text
    - Une opération se propose aussi contre une facture d'achat validée et son restant à payer, ou dite payée par « Noter le paiement » sans opération de banque, d'un établissement de la portée de la personne où elle voit les achats ; son affectation écrit `401` du fournisseur au débit contre le compte de la banque, se lettre avec la facture, baisse ce restant et confirme le paiement noté (voir « Prix et TVA des achats », « Échéance et paiement d'un achat ») (décision de Claude, option recommandée, 14/12/2026, QL3).
```

### L16 · `comptabilite.md` · QL3, « Semaines à venir » — « corriger »

(1) Les achats à payer « lus sur l'index partiel (etablissement_id, echeance_le) des achats non payés », et ceux sans échéance additionnés « en une ligne à part », lisent tous les documents ouverts pour un résumé : contraire à `developpement.md` l. 37 (décision de l'éditeur du 09/12/2026). Ils se lisent dans `totaux_a_payer` (L12 corrigée). (2) « les remises de carte non créditées » n'ont de source dans aucune règle : aucune table de totaux ne les tient, et `5115` est un compte de la société ; `comptabilite.md` l. 103 veut une page qui « ne montre que ce que PILIQI tient ». Elles se retirent. (3) Les charges se lisent sur leur date de paiement (`charges-et-tva.md` l. 34), bornées aux treize semaines ; les charges de « Toute la société » ne peuvent entrer dans une table de totaux d'établissement (`developpement.md` l. 39) : à dire.

Ligne corrigée :

```text
  - Son onglet « Semaines à venir », dans les formules qui l'ont (voir « Abonnements »), montre treize semaines du lundi au dimanche, la semaine en cours d'abord, sans aucun montant saisi à la main : au départ, le solde du dernier relevé importé de chaque compte et les espèces des caisses, et, sans relevé, aucune courbe ; en entrée, les factures à encaisser à leur échéance, lues dans `totaux_a_encaisser` ; en sortie, les factures d'achat à payer à leur échéance, lues dans `totaux_a_payer`, celles sans échéance en une ligne à part, les charges validées dont la date de paiement tombe dans ces semaines, lues sur l'index de cette date, et les échéances connues de la page ; ce qui est en retard compte dans la semaine en cours ; chaque montant ne vient que des établissements de la portée de la personne où elle voit ces documents, et des charges de « Toute la société » qu'elle voit (décision de Claude, option recommandée, 14/12/2026, QL3).
```

### L17 · `charges-et-tva.md` · QL6, indemnités kilométriques — « garder »

Suit le circuit des charges (`charges-et-tva.md` l. 14 à 22 : données de la société, vendeur qui dépose ses notes de frais sans TVA ni validation). Base : CGI, annexe IV, art. 6 B, reproduit par BOI-BAREME-000001 (version en vigueur du 20/07/2023).

### L18 · `charges-et-tva.md` · QL6, véhicule — « corriger »

(1) « ni un compte du cabinet (…) n'en [a] » exclut aussi les membres d'un cabinet dans leur propre société, alors que les charges valent « dans toute société, cabinet d'expertise comptable compris (décision du 08/12/2026) » (`charges-et-tva.md` l. 12) et qu'« un compte appartient pour toujours à une seule société » (`comptes-et-equipe.md` l. 16). L'exclusion ne vaut que dans la société d'un client. (2) L'immatriculation doit être unique parmi les véhicules actifs du compte, puisque L20 corrigée y attache le cumul. Le reste est juste : `BelongsToSociete`, (societe_id, user_id), uuid ; carte grise exigée, que l'administration peut demander comme justificatif (BOI-RSA-BASE-30-50-30-20, § 230).

Ligne corrigée :

```text
    - Véhicule : « Mes véhicules », dans le profil, garde pour le compte le type (automobile, deux-roues de plus de 50 cm³, cyclomoteur), la puissance administrative, « 100 % électrique » ou non, l'immatriculation, unique parmi les véhicules actifs du compte, et la carte grise, exigée pour valider un trajet ; donnée de la société (`BelongsToSociete`), il vise son compte par (societe_id, user_id) et se désigne par son uuid ; un véhicule qui porte un trajet validé ne change plus, un nouveau le remplace ; un compte d'un cabinet n'en déclare que dans la société de son cabinet, jamais dans celle d'un client, l'expert-comptable déclaré n'en a pas dans la société qu'il suit, et le propriétaire d'une entreprise individuelle n'en déclare pas pour lui-même (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### L19 · `charges-et-tva.md` · QL6, trajet — « garder »

Clés composées (societe_id, vehicule_id) et (societe_id, charge_id), pièce obligatoire pour valider comme toute charge (`charges-et-tva.md` l. 29), kilomètres déjà indemnisés hors de PILIQI saisis puis figés : juste.

### L20 · `charges-et-tva.md` · QL6, montant — « corriger »

(1) Arrondi : « au centime le plus proche » sans la règle du demi-centime, que les règles écrivent partout (`prix-et-tva.md` l. 57 et 96, `hebergement-chantiers-location.md` l. 71) ; le cas arrive (5 005 km en 5 CV : 5 005 × 0,357 + 1 395 = 3 181,785). (2) Le cumul « pour ce véhicule » repart de zéro quand L18 remplace un véhicule par un nouveau : la tranche à 0,636 € se paierait deux fois dans l'année. Le barème s'applique véhicule par véhicule (BOI-RSA-BASE-30-50-30-20, § 440 : « le barème doit être appliqué de façon séparée pour chaque véhicule ») : le cumul suit l'immatriculation. L'exemple est juste au barème en vigueur (4 800 × 0,636 = 3 052,80 ; 5 120 × 0,357 + 1 395 = 3 222,84 ; écart 170,04). La majoration de 20 % sur B avant l'arrondi suit le texte : c'est « le montant des frais de déplacement calculés en application du barème » qui « est majoré de 20 % pour les véhicules électriques » (CGI, ann. IV, art. 6 B, II, cité par BOI-BAREME-000001).

Ligne corrigée :

```text
    - Montant, calculé une seule fois, à la validation : B(cumul après le trajet) − B(cumul avant), au dernier barème publié à la date du trajet, chaque B arrondi au centime le plus proche (un demi-centime exact au centime supérieur) ; le cumul compte les kilomètres de l'année civile du compte pour cette immatriculation, quel que soit le véhicule qui la porte, ceux saisis hors de PILIQI compris, dans l'ordre des validations, sous verrou, sans ceux d'un trajet extourné ; pour un véhicule 100 % électrique, B est majoré de 20 % avant l'arrondi ; exemple, 5 CV thermique, 4 800 km déjà indemnisés, trajet de 320 km : 3 222,84 € − 3 052,80 € = 170,04 € (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### L21 · `charges-et-tva.md` · QL6, correction et état annuel — « corriger »

« le barème appliqué aux kilomètres de l'année » ne dit pas quel barème : celui qui vise une année se publie au printemps de l'année suivante (BOI-BAREME-000001 : « barème applicable (…) pour l'imposition des revenus de l'année 2022 », publié le 20/07/2023 après l'arrêté du 27/03/2023 ; l'aide du simulateur de 2026 donne celui des revenus de 2025). L'état doit suivre l'immatriculation, comme L20.

Ligne corrigée :

```text
    - « Corriger » un trajet validé l'extourne et crée un trajet nouveau, comme pour toute charge, sans recalculer les trajets validés après lui ; l'état annuel des trajets d'un compte et d'une immatriculation montre, sans rien recalculer, l'écart entre leur total et le barème de cette année appliqué à ses kilomètres, dès que ce barème est publié, au printemps suivant, et d'ici là au dernier publié ; la société règle l'écart avec son comptable (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### L22 · `connexion-et-securite.md` · QL6, « Télécharger mes données » — « garder »

`connexion-et-securite.md` l. 60 (décision de l'éditeur du 10/12/2026) réserve ce téléchargement aux données du compte, celles de la société passant par les téléchargements par période. Le véhicule (immatriculation, carte grise) est une donnée de la personne, et ses trajets sont les siens, qu'elle voit déjà (L19) : leur ajout reste dans le périmètre (RGPD, art. 15 et 20). Retrait de 4 conforme.

### L23 · `outillage.md` · QL6, barème comme référentiel — « corriger »

L21 corrigée compare l'année au « barème de cette année » : le référentiel doit garder l'année des revenus que vise chaque barème, pas seulement sa date de publication.

Ligne corrigée :

```text
    - Ils tiennent aussi le barème kilométrique, par date de publication et par année de revenus qu'il vise : pour chaque type de véhicule et chaque puissance, les tranches de distance, leurs coefficients et leurs sommes fixes, et la majoration de 20 % des véhicules 100 % électriques, avec la source (CGI, annexe IV, art. 6 B ; BOI-BAREME-000001) ; un barème publié ne change plus, et un trajet prend le dernier publié à sa date, copié dans son calcul (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### L24 · `isolation-et-lectures.md` · QL6, référentiel du site — « garder »

Même forme que la ligne qui précède (l. 50, calendrier fiscal) : valeurs copiées, sans clé.

### L25 · `isolation-espace-de-la-societe.md` · QL3, banque et « Semaines à venir » — « corriger »

(1) Comme L15, la proposition doit aussi viser une facture notée payée. (2) Comme L16, « l'index des achats à payer » contredit `developpement.md` l. 37 : `totaux_a_payer`. Le reste suit `isolation-espace-de-la-societe.md` l. 51 (requête filtrée par les établissements de la portée, colonnes nommées, jamais dans un établissement) et la case « Factures d'achat : voir » du cabinet (`isolation-cabinets.md` l. 25).

Ligne corrigée :

```text
  - Dans l'espace de la société, pour qui y voit la banque (voir plus haut), une opération se propose aussi contre une facture d'achat validée et son restant à payer, ou dite payée sans opération de banque (numéro, date, établissement, fournisseur tel qu'il est écrit sur la pièce, TTC, échéance), seulement d'un établissement de sa portée où elle voit les achats, et pour le cabinet lié et l'expert-comptable déclaré d'un établissement où la case « Factures d'achat : voir » leur est accordée, lue par une requête filtrée par ces établissements et limitée aux colonnes nommées, chaque proposition menant à l'achat dans son établissement ; l'onglet « Semaines à venir » de la « Trésorerie » ne lit, pour qui voit les finances, que des montants par semaine, sans nom ni numéro, dans `totaux_a_encaisser` et `totaux_a_payer`, les charges qu'il voit dont la date de paiement tombe dans ces semaines et les échéances de la page, des seuls établissements de sa portée où il voit ces documents (voir « Comptabilité de la société ») (décision de Claude, option recommandée, 14/12/2026, QL3).
```

### L26 · `ecrans.md` · QL9, aide — « corriger »

« chaque page est une idée numérotée que l'éditeur accepte avant sa mise en ligne » déforme `nouveau-piliqi.md` l. 27 (décision du 09/12/2026) : pour chaque page, des idées en points numérotés auxquels l'éditeur répond, « puis lui montre l'image de la page avant de la créer ; rien n'y va sans son oui ». « ni droits ni rôles » suit bien la décision de l'éditeur du 14/12/2026 (`nouveau-piliqi.md` l. 36).

Ligne corrigée :

```text
    - « Aide et contact » mène à l'aide de PILIQI : une page publique par geste, rangée comme les menus, servie par PILIQI, sans traceur, avec une recherche faite dans le navigateur, sans appel au serveur ; elle ne montre ni droits ni rôles, seulement des textes, et chaque page se fait comme toute page du site public, ses idées en points numérotés puis son image acceptées par l'éditeur avant sa création (voir « Le nouveau PILIQI : la maquette et le cahier ») ; une bulle « i » d'un écran peut finir par « En savoir plus », qui ouvre sa page d'aide dans un nouvel onglet, sans rien transmettre de la page d'où l'on vient (décision de Claude, option recommandée, 14/12/2026, QL9).
```

### L27 · `ecrans.md` · QL10, « Écrire à l'éditeur » — « garder »

Suit `ecrans.md` l. 74 (le menu reçoit ce qui lui manque) et l. 77 (le menu de l'éditeur n'a ni « Aide et contact » ni « Informations légales ») ; lien `mailto:` sans appel au serveur, sujet limité au nom de la société de la personne, qui ne révèle aucun autre établissement. Le menu étant un écran accepté, l'entrée ne se code qu'avec son image acceptée (protocole, point 8).

### L28 · `devis.md` · QL16, « Lien ouvert le … » — « retirer »

(1) Contradiction : `emails-audit-fichiers.md` l. 24, « Aucun pixel, aucun lien de pistage, aucune mesure d'ouverture : l'état d'un envoi ne vient que des avis du fournisseur d'e-mails (décision de Claude du 10/12/2026) ». La ligne écrit une date d'ouverture « sur la ligne de son envoi » à partir du lien de l'e-mail : c'est une mesure d'ouverture, quel que soit l'endroit où elle s'écrit, et le préambule de `regles-proposees.md` interdit de réécrire l. 24. (2) Loi : la CNIL (questions-réponses de la recommandation sur les pixels, page du 22/07/2026) dit des liens traçants qu'ils « impliquent des opérations de lecture et/ou d'écriture sur le terminal de l'utilisateur » et doivent « respecter l'article 82 de la loi Informatique et Libertés en plus du RGPD », l'exemption ne valant que pour ce qui est « strictement nécessaires à la fourniture d'un service explicitement demandé par l'utilisateur ». Le lien est nécessaire pour lire le devis ; noter pour le vendeur que le client l'a ouvert ne l'est pas. La ligne cite l'art. 82 comme s'il permettait ce relevé ; il est l'obstacle. Si l'éditeur veut cette information, le choix (information et consentement du client sur la page, ou rien) lui revient : c'est une question à lui soumettre, pas une option à écrire. Conséquence hors des 31 lignes : `abonnements.md` l. 33 (décision de Claude, option recommandée, 15/12/2026) range déjà « Lien ouvert le … » dans chaque formule ; si L28 est retirée, ces mots s'ôtent de cette ligne, seule réécriture qu'impose la revue, à faire avec l'accord qui retire QL16.

### L29 · `emails-audit-fichiers.md` · QL5, logo fichier reçu — « corriger »

(1) « il se garde dix ans dès qu'un document émis le porte » laisse entendre qu'un logo jamais imprimé s'efface, ce que la liste fermée des effacements (`caisse-et-clotures.md` l. 116 et suivantes) ne prévoit pas, alors que `emails-audit-fichiers.md` l. 91 garde tout fichier reçu dix ans. (2) Comme L1, la copie montrée par la page du lien d'un devis doit être servie sous ce lien. Types et taille : PNG ou JPEG, sans SVG, plus étroit que l. 86, juste.

Ligne corrigée :

```text
  - Est aussi un fichier reçu, contrôlé de même, le logo d'un établissement : PNG ou JPEG seulement, jamais un SVG, 1 Mo au plus, réenregistré sans ses métadonnées dans une copie nettoyée qui seule s'imprime et s'affiche, servie par PILIQI comme celle d'une photo, et sur la page du lien d'un devis sous ce lien seulement ; il se garde dix ans comme tout fichier reçu, même retiré ou remplacé (voir « Documents de vente », « Logo ») (décision de Claude, option recommandée, 14/12/2026, QL5).
```

### L30 · `emails-audit-fichiers.md` · QL6, carte grise — « garder »

Pièce de la charge, gardée dix ans comme elle (`emails-audit-fichiers.md` l. 91 ; `caisse-et-clotures.md` l. 115, LPF, L. 102 B).

### L31 · `demandes-repetees.md` · jetons — « corriger »

(1) « « Lien ouvert le … » est protégé par son état » tombe avec L28. (2) « la suspension et l'arrêt » n'existaient dans aucune ligne : L4 corrigée les crée, avec la reprise. (3) Manquent deux gestes qui écrivent : la création, le renommage et l'archivage d'un modèle de déclinaisons (L10 corrigée), et la saisie des kilomètres déjà indemnisés hors de PILIQI (L19), qui fige un nombre entrant dans chaque montant. « Imprimer un bon de livraison » et « Écrire à l'éditeur » n'appellent pas le serveur : pas de jeton, juste.

Ligne corrigée :

```text
  - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : la création, la modification, la suspension, la reprise et l'arrêt d'un modèle répété, la préparation de son brouillon étant protégée par l'unicité de sa date prévue et chaque émission depuis « À émettre » portant celui de son émission ; la création, le renommage et l'archivage d'un modèle de déclinaisons, le rattachement d'une fiche à un modèle et son détachement, une grille portant celui du document qui la reçoit ; « Noter le paiement » d'une facture d'achat et son retrait ; la création, l'envoi, l'annulation et la reprise d'une commande au fournisseur ; le dépôt et le retrait du logo d'un établissement ; l'ajout et le remplacement d'un véhicule, la saisie des kilomètres déjà indemnisés hors de PILIQI et le dépôt d'un trajet ; le réglage de la remise de fidélité, la remise appliquée portant celui de la vente (décision de Claude, option recommandée, 14/12/2026, QL1, QL2, QL3, QL4, QL5, QL6 et QL8).
```

## Comptes avant et après, avec les lignes de cette revue

Comptés par `python3 -I` (octets UTF-8, ce que compte `wc -m` dans le shell de PILIQI, et caractères, ce que compte `LC_ALL=C.UTF-8 wc -m`) : chaque ligne gardée telle quelle, chaque ligne corrigée dans sa forme corrigée, L28 retirée. Les « avant » sont identiques à ceux de `regles-proposees.md` et à ceux de `wc -m` relus le 15/12/2026.

| Fichier | Octets avant | Octets après | Reste | Caractères avant | Caractères après | Lignes |
|---|---|---|---|---|---|---|
| `achats-et-stock.md` | 37576 | 39071 | 929 | 36374 | 37823 | 1 |
| `catalogue.md` | 29557 | 32369 | 7631 | 28516 | 31245 | 2 |
| `charges-et-tva.md` | 32062 | 35318 | 4682 | 30822 | 33951 | 5 |
| `comptabilite.md` | 34544 | 36402 | 3598 | 33316 | 35104 | 3 |
| `connexion-et-securite.md` | 26236 | 26467 | 13533 | 25415 | 25633 | 1 |
| `demandes-repetees.md` | 19725 | 20810 | 19190 | 19068 | 20106 | 1 |
| `devis.md` | 17118 | 17118 | 22882 | 16397 | 16397 | 0 |
| `documents-de-vente.md` | 27977 | 33527 | 6473 | 27017 | 32366 | 8 |
| `ecrans.md` | 30843 | 31965 | 8035 | 29736 | 30820 | 2 |
| `emails-audit-fichiers.md` | 31133 | 31884 | 8116 | 30080 | 30797 | 2 |
| `isolation-espace-de-la-societe.md` | 23757 | 24892 | 15108 | 22794 | 23879 | 1 |
| `isolation-et-lectures.md` | 23984 | 24246 | 15754 | 23217 | 23466 | 1 |
| `outillage.md` | 17021 | 17546 | 22454 | 16557 | 17069 | 1 |
| `prix-et-tva-des-achats.md` | 4513 | 6207 | 33793 | 4381 | 6000 | 1 |
| `tableau-de-bord.md` | 24980 | 25409 | 14591 | 23932 | 24331 | 1 |

Total : 30 lignes (31 proposées, L28 retirée). Le fichier le plus serré reste `achats-et-stock.md` : 39 071 octets, 929 de reste. Aucun fichier ne dépasse 40 000, en octets comme en caractères.

## Points soumis (option a)

1. **Montant d'un trajet et arrondi** — option a : garder. B(après) − B(avant) donne en fin d'année B(kilomètres de l'année), ce que le barème annuel demande ; b est faux au passage d'une tranche, c ne rembourse rien avant la fin de l'année. À compléter par la règle du demi-centime (L20).
2. **Ordre du cumul** — option a : garder. L'ordre des dates obligerait à recalculer des trajets validés, contre la règle « rien d'enregistré ne se recalcule » (CLAUDE.md, rappels).
3. **Majoration de 20 %** — option a : garder. Elle suit le texte : c'est « le montant des frais de déplacement calculés en application du barème » qui « est majoré de 20 % » (CGI, ann. IV, art. 6 B, II, cité par BOI-BAREME-000001 ; l'aide du simulateur de 2026 : « le barème applicable (…) majoré de 20 % »). Doute : un résultat de recherche attribue à l'Urssaf des coefficients électriques arrondis (5 CV : 0,763, 0,428 et 1 674, 0,512), qui donnent quelques centimes de moins (4 800 km : 3 662,40 € au lieu de 3 663,36 €) ; la page de l'Urssaf n'a pas pu être lue (erreur 503 deux fois). Comme `prix-et-tva.md` l. 147 refuse « les coefficients arrondis du BOFiP » pour la marge, a reste le bon choix.
4. **Barème publié en cours d'année** — option a : garder, mais l'énoncé est à corriger : ce n'est pas « le barème de l'année » qui se publie au printemps ; le barème qui vise les revenus d'une année N se publie au printemps de N + 1. Un trajet de 2026 prend donc le barème des revenus de 2025, en vigueur depuis le printemps 2026, identique à celui fixé par l'arrêté du 27/03/2023 (BOI-BAREME-000001, version du 20/07/2023 ; simulateur 2026). Celui des revenus de 2026 n'est pas publié au 15/12/2026. L'écart de l'état annuel ne se connaît qu'au printemps suivant (L21 corrigée).
5. **Écart après un trajet corrigé** — option a : garder.
6. **Deux comptes d'une même personne** — option a : garder, avec le cumul attaché à l'immatriculation dans le compte (L20 corrigée ; BOI-RSA-BASE-30-50-30-20, § 440, véhicule par véhicule). L'option b est à écarter pour une raison de plus : contrôler une immatriculation déjà déclarée par un autre compte révélerait ce compte, peut-être d'un autre établissement, à qui dépose (CLAUDE.md, « Produit »).
7. **Carte grise exigée** — option a : garder. Le barème ne dispense pas des justificatifs, et l'administration peut demander « le certificat d'immatriculation » (BOI-RSA-BASE-30-50-30-20, § 200 et 230) ; le véhicule peut appartenir à un membre du foyer (§ 390), ce que l'aide doit dire.
8. **Compte au crédit** — option a : garder pour l'instant, conforme à `comptabilite.md` l. 47, mais douteux pour un dirigeant non salarié : `421` est un compte du personnel, et un mandataire non salarié relève plutôt de `455` ou de `467`. Le point reste à soumettre à l'éditeur, comme le propose `a-soumettre.md`.
9. **Entrepreneur individuel pour lui-même** — option a : garder ; aucune loi n'oblige PILIQI à calculer ces frais.
10. **« Noter le paiement » sans écriture** — option a : à corriger. (1) Sans le mode « espèces », jamais confirmé par une opération de banque et absent du comptage de la caisse (`caisse-et-clotures.md` l. 27). (2) La facture notée reste proposée à la banque, qui confirme la mention (L15). (3) Elle sort des achats à payer, tenus dans `totaux_a_payer` (L12). L'option b doublerait l'écriture de la banque ; c ôterait l'outil aux sociétés qui n'importent pas leurs relevés.
11. **Qui applique la remise de fidélité** — option a : garder ; `prix-et-tva.md` l. 65 (décision de l'éditeur) n'en permet pas d'autre.
12. **Seuil HT** — option a : garder ; `totaux_clients_jour` est en HT net (`developpement.md` l. 48).
13. **Départ du cumul** — option a : garder ; les ventes du jour même de la remise de fidélité, après elle, ne comptent pour aucun cumul, perte légère à dire dans l'aide.
14. **Fenêtre de 28 jours** — option a : garder.
15. **Période à échoir ou échue** — option a : à corriger. Le choix du modèle est bon, mais « échue, à sa fin au plus tard (CGI, art. 289, I, 3) » est faux : la période échue se facture « sans délai » dès sa fin (BOI-TVA-DECLA-30-20-10-40, § 70) ; le délai « au plus tard à la fin du mois civil » (§ 100) ne vaut que pour une facture périodique d'opérations distinctes d'un même mois civil. La période échue finit la veille de la date prévue (L2 et L3 corrigées).

Point nouveau, à soumettre à l'éditeur plutôt qu'à écrire : QL16 (date d'ouverture du lien d'un devis), retiré (L28), contredit une règle et l'art. 82 tel que la CNIL le lit ; s'il le veut, l'éditeur choisit entre ne rien relever ou informer le client sur la page et lui demander son accord.

## Ce qui reste douteux

- Le texte exact de l'art. 82 de la loi n° 78-17, des art. 267, 271 et 289 du CGI et de l'art. 6 B de l'annexe IV n'a pas été lu sur Légifrance (403) : le fond vient du BOFiP, d'impots.gouv.fr et de la CNIL.
- La tolérance des anciennes références du CGI sur les factures : `outillage.md` l. 77 dit jusqu'au 30/06/2028 ; un résultat de recherche attribue à l'art. 46 de l'ordonnance n° 2025-1247 la date du 31/12/2027. Le texte n'a pas été lu : à relire sur Légifrance avant le lot des mentions (hors des 31 lignes).
- Les coefficients électriques arrondis de l'Urssaf (point 3), non lus.
- Les charges de « Semaines à venir » se lisent sur l'index de leur date de paiement, bornées à treize semaines, faute de table de totaux possible pour « Toute la société » (`developpement.md` l. 39) ; si l'éditeur lit sa décision du 09/12/2026 plus strictement, elles sortent de l'onglet.
- Le compte `4216` du dirigeant non salarié (point 8).
- `abonnements.md` l. 33 cite « Lien ouvert le … » : à ôter si L28 est retirée (voir L28).

## Sources lues le 15/12/2026

- BOFiP, BOI-BAREME-000001, version en vigueur du 20/07/2023 : barème des automobiles « pour l'imposition des revenus de l'année 2022 » (CGI, ann. IV, art. 6 B, modifié par l'arrêté du 27/03/2023) ; 5 CV : d × 0,636, (d × 0,357) + 1 395, d × 0,427 ; majoration de 20 % des véhicules électriques « à compter de l'imposition des revenus de l'année 2020 ».
- impots.gouv.fr, « Frais de transport », publiée le 23/03/2016, modifiée le 07/04/2026 : six barèmes (trois pour les véhicules 100 % électriques), sans chiffres.
- impots.gouv.fr, aide du simulateur de l'impôt 2026 (revenus 2025), `simulateur-ir-ifi.impots.gouv.fr/calcul_impot/2026/aides/frais.htm` : mêmes coefficients ; « le barème pour les véhicules 100 % électriques correspond au barème applicable (…) majoré de 20 % ». L'outil de lecture y a rendu un arrêté de revalorisation de 5,4 % daté du 27/03/2024 ; le BOFiP le date du 27/03/2023, qui fait foi.
- BOFiP, BOI-RSA-BASE-30-50-30-20, version en vigueur du 24/02/2017 : § 200 et 230 (justificatifs, certificat d'immatriculation), § 390 (véhicule du contribuable ou d'un membre de son foyer), § 440 (barème appliqué séparément pour chaque véhicule).
- BOFiP, BOI-TVA-DECLA-30-20-10-40, version en vigueur du 13/08/2021 : § 1 et 10 (facture dès la réalisation, différé de quelques jours), § 70 (relevés successifs facturés sans délai à l'expiration de chaque période), § 80 à 100 (facture périodique d'un mois civil, au plus tard à sa fin).
- BOFiP, BOI-TVA-BASE-10-10-30, version en vigueur du 11/05/2022 : § 10 (réductions de prix hors de la base) et § 50 (primes de fidélité).
- BOFiP, BOI-TVA-DED-40-10-10 (version du 08/01/2025, vue par la recherche seulement) : la taxe déductible est celle qui figure sur une facture (CGI, art. 271, II, 1).
- CNIL, « Pixels de suivi dans les courriers électroniques : la CNIL publie ses recommandations », 14/04/2026, et ses questions-réponses, page du 22/07/2026 : liens traçants soumis à l'art. 82 sauf stricte nécessité au service demandé.
- Légifrance : la section de l'art. 6 B de l'annexe IV au CGI a refusé la lecture (403) ; l'ordonnance n° 2025-1247 et l'ordonnance n° 2026-671 (entrée en vigueur au 01/01/2027) ne sont connues que par les résultats de recherche, ce qui concorde avec `outillage.md` l. 77.
- Urssaf, « Indemnités kilométriques » : erreur 503 à deux reprises, non lue.
