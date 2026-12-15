# Lignes de règles proposées (QL1 à QL10 et QL16, option a)

Préparé le 15/12/2026 pour Claude, développeur de PILIQI. Rien n'est écrit dans les règles : chaque ligne est prête à coller. Ce fichier est produit par `preparer.py` (même dossier, `python3 -I preparer.py`), qui contrôle chaque ancre, chaque retrait et chaque compte de caractères sur l'état des règles au commit 7fa07931.

## Comment coller

- L'endroit est le début exact de la ligne existante juste après laquelle la ligne se colle (son numéro au commit 7fa07931 est donné en plus ; le texte fait foi). Quand une ancre reçoit plusieurs lignes, elles se collent dans l'ordre donné.
- Le retrait de chaque ligne est celui de ses voisines : une ligne ne coupe jamais une ligne de ses enfants. Le script le vérifie.
- Chaque ligne finit par « (décision de Claude, option recommandée, 14/12/2026, QLn) », suivie du point de la phrase, ou de « ; » dans une liste dont les lignes finissent par « ; » (`tableau-de-bord.md` l. 21, `comptabilite.md` l. 47), comme les lignes voisines.
- Aucune ligne existante ne se réécrit. `societe-et-etablissements.md`, `activites-et-limites.md`, `cabinets.md` et `cabinet-hors-des-etablissements.md` ne reçoivent rien.
- Aucune ligne ne parle des fonctions que l'éditeur a refusées le 15/12/2026. Les questions de Stripe (QP1 à QP3) ne sont pas touchées.
- Les jetons vont dans `demandes-repetees.md`, où vivent depuis le 15/12/2026 toutes les lignes « Portent aussi chacun leur jeton unique ».

## Ce qui n'est pas écrit, et pourquoi

- `developpement.md` (39 482 caractères, reste 518) ne reçoit rien. Les points de chaque donnée nouvelle (ce qu'elle lit et écrit, sa portée, ses clés composées, son uuid, son contrôle par `app:verifier-isolation`, ses index) sont écrits dans la ligne de son thème, comme le font les lignes voisines (`isolation-et-lectures.md`, `achats-et-stock.md`, `hebergement-chantiers-location.md`).
- `prix-et-tva.md` (39 748 caractères, reste 252) ne reçoit rien. Pour QL8, ses règles sont vérifiées : l. 36 (une remise sous le seuil de revente à perte avertit sans refuser), l. 65 (une remise exige l'autorisation « accorder des remises et fixer le prix d'un service », décision de l'éditeur), l. 72 (une vente se calcule une seule fois), l. 74 (remise sur le total répartie ligne par ligne). La ligne de QL8, dans `catalogue.md`, suit ces quatre lignes. Le renvoi prévu dans `prix-et-tva.md` est abandonné, faute de place.
- QL1 : un prix fixé sur le modèle suit `prix-et-tva.md` l. 65 et l. 70 : il ne se fixe et ne s'émet qu'avec l'autorisation des remises.
- QL3 : `comptabilite.md` l. 91 et la ligne de la banque de `isolation-espace-de-la-societe.md` ne se réécrivent pas ; la proposition contre une facture d'achat y est une ligne nouvelle.
- QL6 : `comptabilite.md` l. 47 (`4216` au crédit d'une note de frais) ne se réécrit pas ; le compte du propriétaire non salarié et de l'entrepreneur individuel est soumis à l'éditeur (`a-soumettre.md`).
- QL10 : `ecrans.md` l. 73 (« il garde ses entrées et leur ordre ») et l. 77 (le menu de l'éditeur n'a ni « Aide et contact » ni « Informations légales ») sont suivies : l'entrée s'ajoute après « Aide et contact », hors de l'espace de l'éditeur.
- QL9 : `nouveau-piliqi.md` l. 27 (idées numérotées, rien sans le oui de l'éditeur) et la décision de l'éditeur du 14/12/2026 (« Site public : il n'a ni droits ni rôles à montrer, seulement des textes ») sont suivies.
- Les formules : `abonnements.md` l. 33 met déjà les semaines à venir de la « Trésorerie », les quantités proposées depuis le stock bas et la remise de fidélité dans l'Étendue et la Complète, le reste dans chaque formule ; les lignes renvoient à « Abonnements » sans répéter la liste.

## Lois lues

- QL6 : CGI, annexe IV, art. 6 B (barème, majoration de 20 % des véhicules 100 % électriques) ; BOFiP BOI-BAREME-000001 (version du 20/07/2023) et impots.gouv.fr, « Frais de transport » (barèmes de la voiture, des deux-roues de plus de 50 cm³ et des cyclomoteurs) ; CGI, art. 271, II, 1, a (pas de déduction de TVA sans facture). Légifrance refuse la lecture automatique (403) : les articles sont cités par leur référence.
- QL8 : CGI, art. 267, II, 1° (les remises acquises et chiffrées hors de la base de la TVA) ; BOFiP BOI-TVA-BASE-10-10-30.
- QL1 et QL7 : CGI, art. 289, I, 3 (facture émise dès la livraison ou la prestation ; facture périodique d'un mois civil, au plus tard à sa fin).
- QL16 : loi n° 78-17 du 06/01/1978, art. 82 (aucun traceur sans consentement : pas de pixel ; la date est écrite par le serveur à la visite).
- QL2, QL3, QL4, QL5, QL9, QL10 : aucune obligation de la loi ne les touche ; QL3 ne change aucun montant enregistré.

## Comptes avant et après les ajouts

Dans le shell de PILIQI, sans locale, `wc -m` compte les octets, plus nombreux que les caractères (un « é » vaut deux octets). Les deux comptes sont donnés ; le plus sévère, en octets, reste sous 40 000 pour chaque fichier.

| Fichier | Octets avant (`wc -m`) | Octets après | Reste | Caractères avant | Caractères après | Lignes ajoutées |
|---|---|---|---|---|---|---|
| `documents-de-vente.md` | 27977 | 32833 | 7167 | 27017 | 31691 | 8 |
| `tableau-de-bord.md` | 24980 | 25409 | 14591 | 23932 | 24331 | 1 |
| `catalogue.md` | 29557 | 31758 | 8242 | 28516 | 30649 | 2 |
| `prix-et-tva-des-achats.md` | 4513 | 5303 | 34697 | 4381 | 5135 | 1 |
| `achats-et-stock.md` | 37576 | 39021 | 979 | 36374 | 37773 | 1 |
| `comptabilite.md` | 34544 | 36224 | 3776 | 33316 | 34931 | 3 |
| `charges-et-tva.md` | 32062 | 34957 | 5043 | 30822 | 33603 | 5 |
| `connexion-et-securite.md` | 26236 | 26467 | 13533 | 25415 | 25633 | 1 |
| `outillage.md` | 17021 | 17510 | 22490 | 16557 | 17034 | 1 |
| `isolation-et-lectures.md` | 23984 | 24246 | 15754 | 23217 | 23466 | 1 |
| `isolation-espace-de-la-societe.md` | 23757 | 24810 | 15190 | 22794 | 23798 | 1 |
| `ecrans.md` | 30843 | 31903 | 8097 | 29736 | 30760 | 2 |
| `devis.md` | 17118 | 17727 | 22273 | 16397 | 16988 | 1 |
| `emails-audit-fichiers.md` | 31133 | 31808 | 8192 | 30080 | 30723 | 2 |
| `demandes-repetees.md` | 19725 | 20742 | 19258 | 19068 | 20037 | 1 |
| Total | | | | | | 31 |

Contrôles du script : aucune erreur.

## Lignes, fichier par fichier

### `documents-de-vente.md` (27977 → 32833 octets, 27017 → 31691 caractères)

**QL5** — après la ligne 61, qui commence par :

> En tête, l'établissement qui vend (nom, adresse, SIRET, coordonnées). Dans un pied fixé en bas de chaque page, avec « Page x sur y » : l'ide…

Texte exact à coller (1 ligne, retrait compris) :

```text
      - Logo : l'établissement peut déposer un logo, imprimé en tête, à gauche de son nom, sur chaque PDF A4 de ce bloc et montré en tête de la page du lien d'un devis, jamais sur le ticket imprimé en 80 mm ni dans un e-mail ; il se règle dans les paramètres de l'établissement (« Factures et devis »), par qui peut les modifier, et se garde comme fichier reçu (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») ; donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation` ; le PDF archivé à l'émission fige le logo du jour : un nouveau logo, ou son retrait, ne vaut que pour les documents émis ensuite, et la page du lien d'un devis montre celui du PDF envoyé, jamais le logo actuel (décision de Claude, option recommandée, 14/12/2026, QL5).
```

**QL1** — après la ligne 113, qui commence par :

> Devis : états, envoi, réponse du client, devis à un particulier, de dépannage, signé hors de l'établissement, et transformation d'un devis a…

Texte exact à coller (6 lignes, retrait compris) :

```text
  - Factures répétées : un modèle répété prépare, à chaque date prévue, le brouillon d'une facture qui revient (abonnement, entretien, forfait), que l'établissement relit puis émet ; aucune facture ne s'émet d'elle-même, et une période échue se facture au plus tard à sa fin (CGI, art. 289, I, 3) (décision de Claude, option recommandée, 14/12/2026, QL1).
    - Le modèle est une donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation` : un client identifié de l'établissement, jamais le client comptoir, visé par (etablissement_id, client_id) ; ses lignes, chaque produit, article fabriqué ou service visé par sa clé composée (etablissement_id, …) ; son rythme (mois, trimestre, semestre, année), son jour (du 1 au 28, ou le dernier du mois), sa première date et sa fin (aucune, une date ou un nombre de factures) ; la période de la prestation qu'il propose, à échoir ou échue, imprimée « du … au … » (décision de Claude, option recommandée, 14/12/2026, QL1).
    - Le crée et le modifie qui peut émettre une facture dans l'établissement ; un prix de ligne différent de sa fiche, ou une remise, ne s'y fixe qu'avec l'autorisation « accorder des remises et fixer le prix d'un service » et garde son auteur ; sans prix fixé, chaque ligne prend le prix de sa fiche le jour du brouillon ; un vendeur ne voit que ses modèles, sauf avec « voir celles de toute l'équipe » (décision de Claude, option recommandée, 14/12/2026, QL1).
    - Une tâche planifiée, chaque jour hors de 2 h à 3 h, depuis le contexte de chaque établissement et filtrée par lui, lit les modèles actifs sur un index partiel (etablissement_id, prochaine_date) et prépare le brouillon de chaque date prévue venue au calendrier de son territoire, jours manqués compris, la base n'en acceptant qu'un par (etablissement_id, modele_id, date prévue) ; elle relit le client et chaque fiche avant d'écrire, et ne prépare rien dans une société non validée ou en lecture seule, ni dans un établissement fermé (décision de Claude, option recommandée, 14/12/2026, QL1).
    - Un modèle dont le client est archivé, anonymisé ou en « Utilisation limitée », ou dont une fiche est archivée ou retirée de la vente, ne prépare rien : l'« À faire » de l'établissement dit « Modèle répété à revoir » (voir « Vendeurs et tableau de bord ») (décision de Claude, option recommandée, 14/12/2026, QL1).
    - Le brouillon, au nom de l'auteur du modèle, se relit, se modifie, se supprime et s'émet comme tout brouillon, calculé une seule fois à son émission ; la liste « À émettre » de l'établissement émet d'un geste un ou plusieurs brouillons choisis, chacun avec son jeton, comme les loyers d'un contrat (voir « Hébergement, chantiers et location », « Contrat de location ») ; un brouillon qui porte un prix fixé sur le modèle ne s'émet que par un compte qui a l'autorisation des remises, ce que la liste dit aux autres ; l'envoi au client se fait comme pour toute facture, jamais de lui-même (décision de Claude, option recommandée, 14/12/2026, QL1).
```

**QL7** — après la ligne 121, qui commence par :

> Documents d'un chantier (situations, retenue de garantie, mention de certification, assurance) : voir « Hébergement, chantiers et location »…

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Bon de livraison : depuis une facture émise ou un devis accepté qui porte des biens, « Imprimer un bon de livraison » imprime par le navigateur, sans appel au serveur, l'établissement, le client et son adresse, le numéro et la date du document d'origine, ses lignes de produits et d'articles fabriqués avec leurs quantités, sans prix, chaque quantité modifiable à l'écran jusqu'à celle du document, jamais au-delà, et la place de la date de réception, du nom et de la signature du client ; il n'a ni numéro ni valeur de facture, rien ne s'en garde et l'exemplaire signé reste sur papier ; l'aide rappelle que la facture d'une livraison s'émet dès qu'elle est faite (CGI, art. 289, I, 3) et que le stock sort à l'émission de la facture (décision de Claude, option recommandée, 14/12/2026, QL7).
```

### `tableau-de-bord.md` (24980 → 25409 octets, 23932 → 24331 caractères)

**QL1** — après la ligne 21, qui commence par :

> y entrent aussi, pour le propriétaire, les responsables de l'établissement et les comptes autorisés à ajuster le stock, une fiche de stock e…

Texte exact à coller (1 ligne, retrait compris) :

```text
    - y entre aussi, dès sa date prévue, chaque modèle répété qui n'a pas pu préparer son brouillon, « Modèle répété à revoir », avec sa raison, pour qui peut le modifier, dans l'« À faire » de l'établissement seulement ; un brouillon préparé par un modèle y entre comme tout brouillon (voir « Documents de vente », « Factures répétées ») (décision de Claude, option recommandée, 14/12/2026, QL1) ;
```

### `catalogue.md` (29557 → 31758 octets, 28516 → 30649 caractères)

**QL2** — après la ligne 51, qui commence par :

> Chaque taille et chaque couleur d'un même modèle est une fiche de produit à part, avec sa taille et sa couleur ; la liste des produits se fi…

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Déclinaisons : un modèle de l'établissement regroupe les fiches de produit qui ne diffèrent que par leur taille et leur couleur ; chaque déclinaison reste une fiche à part entière (référence, code-barres, prix, stock, seuil, mouvements) et vise son modèle par (etablissement_id, modele_id) ; le modèle, donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation`, n'a ni prix, ni stock, ni TVA : il sert seulement à grouper la liste des produits, à chercher, à saisir les quantités en grille (taille × couleur) dans une facture d'achat, un inventaire d'ouverture et une fiche de comptage, à imprimer les étiquettes et à choisir la déclinaison à la caisse ; une déclinaison suivie en stock ne naît que de la validation de la facture d'achat, de l'inventaire d'ouverture ou du livre de police qui la porte, chaque case remplie de la grille y étant une ligne ; une fiche existante se rattache à un modèle ou s'en détache sans rien changer de ses documents ni de son stock (décision de Claude, option recommandée, 14/12/2026, QL2).
```

**QL8** — après la ligne 81, qui commence par :

> Étiquettes de prix (décision de Claude, option recommandée, 13/12/2026) : pour les produits choisis, PILIQI imprime depuis le navigateur, sa…

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Remise de fidélité : dans les formules qui l'ont (voir « Abonnements »), l'établissement fixe dans ses paramètres « Prix de vente » un seuil en euros HT et un pourcentage, réglage daté, en ajout seul, donnée de l'établissement ; quand le cumul HT des ventes d'un client identifié, net des avoirs, lu dans `totaux_clients_jour` par (etablissement_id, client_id) depuis le lendemain de sa dernière vente qui a porté une remise de fidélité, à défaut depuis la date d'effet du réglage, atteint le seuil, la caisse et la nouvelle facture proposent ce pourcentage en remise sur le total, marquée « Fidélité » sur le document (voir « Prix et TVA des ventes ») ; seul un compte qui a l'autorisation « accorder des remises et fixer le prix d'un service » l'applique, d'un geste, et le seuil de revente à perte avertit sans refuser ; ni points, ni carte, ni bon d'achat, rien sur la fiche du client, et la remise faite ne se recalcule jamais (CGI, art. 267, II, 1° ; BOI-TVA-BASE-10-10-30) (décision de Claude, option recommandée, 14/12/2026, QL8).
```

### `prix-et-tva-des-achats.md` (4513 → 5303 octets, 4381 → 5135 caractères)

**QL3** — après la ligne 21, qui commence par :

> « Escompte déduit sur la facture » : un escompte que la facture du fournisseur a déjà déduit se saisit sur l'achat en un montant HT ; il se …

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Échéance et paiement d'un achat : une facture d'achat porte, facultative, la date d'échéance qu'écrit la facture du fournisseur ; son restant à payer part de ce que demande la facture du fournisseur (son TTC, ou son HT quand la TVA est autoliquidée), net de ses avoirs fournisseur, et baisse à chaque opération de banque qui lui est affectée (voir « Comptabilité de la société », « Banque ») ; à zéro, elle est « Payée le … » ; « Noter le paiement » (date, mode), par qui peut valider une facture d'achat dans l'établissement, la dit payée sans écriture ni lettrage et se retire tant qu'aucune opération de banque ne l'a confirmée ; ni l'un ni l'autre ne touche à la pièce ni à ses montants (décision de Claude, option recommandée, 14/12/2026, QL3).
```

### `achats-et-stock.md` (37576 → 39021 octets, 36374 → 37773 caractères)

**QL4** — après la ligne 116, qui commence par :

> Une facture d'achat reçue automatiquement ne se modifie jamais ; un produit qui en vient garde ce que son fournisseur en dit, son prix de ve…

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Commande au fournisseur : dans un établissement « Revente d'articles », qui peut créer une facture d'achat prépare une commande, donnée de l'établissement désignée par son uuid : un fournisseur de la société, visé par (societe_id, fournisseur_id), des lignes de produits visés par (etablissement_id, produit_id) ou libres, leurs quantités et un PU HT indicatif ; dans les formules qui l'ont (voir « Abonnements »), « Proposer depuis le stock bas » propose, pour chaque produit de l'établissement qui a ce fournisseur (celui de son dernier achat validé), ses ventes des 28 jours qui finissent la veille, lues dans `totaux_produits_jour`, plus son seuil, moins son stock et ses quantités commandées non reçues, si c'est positif ; l'envoi, refusé pour un fournisseur archivé, lui donne un numéro de la série « BC » de l'établissement et de l'année, garde son PDF dix ans et part par e-mail ; elle est brouillon, envoyée, reçue en partie, reçue ou annulée, selon les quantités que reprennent les achats validés, et ne fait ni stock, ni TVA, ni écriture, ni total ; « Reprendre une commande » remplit une facture d'achat de ses lignes non reçues, chaque ligne d'achat visant la sienne par (etablissement_id, ligne_commande_id), et recopie son numéro dans le champ du bon de commande ; ses tables sont contrôlées par `app:verifier-isolation` (décision de Claude, option recommandée, 14/12/2026, QL4).
```

### `comptabilite.md` (34544 → 36224 octets, 33316 → 34931 caractères)

**QL6** — après la ligne 47, qui commence par :

> charge validée : le compte de son type (table datée des types de charge), la TVA déductible en `44566`, la part non déductible dans la charg…

Texte exact à coller (1 ligne, retrait compris) :

```text
  - indemnités kilométriques validées : `6251` au débit, sans TVA déductible faute de facture (CGI, art. 271, II, 1, a), `4216` au crédit, comme toute note de frais (voir « Charges et TVA », « Indemnités kilométriques ») (décision de Claude, option recommandée, 14/12/2026, QL6) ;
```

**QL3** — après la ligne 92, qui commence par :

> Si le paiement en ligne est accepté (voir « Intégrations et paiement en ligne »), une opération se propose aussi contre un versement du pres…

Texte exact à coller (1 ligne, retrait compris) :

```text
    - Une opération se propose aussi contre une facture d'achat validée et son restant à payer, d'un établissement de la portée de la personne où elle voit les achats ; son affectation écrit `401` du fournisseur au débit contre le compte de la banque, se lettre avec la facture et baisse ce restant (voir « Prix et TVA des achats », « Échéance et paiement d'un achat ») (décision de Claude, option recommandée, 14/12/2026, QL3).
```

**QL3** — après la ligne 103, qui commence par :

> La page « Trésorerie », pour qui voit les finances de la société (voir « Comptes et équipe »), ne montre que ce que PILIQI tient : le solde …

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Son onglet « Semaines à venir », dans les formules qui l'ont (voir « Abonnements »), montre treize semaines du lundi au dimanche, la semaine en cours d'abord, sans aucun montant saisi à la main : au départ, le solde du dernier relevé importé, les espèces des caisses et les remises de carte non créditées, et, sans relevé, aucune courbe ; en entrée, les factures à encaisser à leur échéance, lues dans `totaux_a_encaisser` ; en sortie, les factures d'achat à payer à leur échéance, lues sur l'index partiel (etablissement_id, echeance_le) des achats non payés, celles sans échéance en une ligne à part, les charges à leur date de paiement à venir et les échéances connues de la page ; ce qui est en retard compte dans la semaine en cours ; chaque montant ne vient que des établissements de la portée de la personne où elle voit ces documents (décision de Claude, option recommandée, 14/12/2026, QL3).
```

### `charges-et-tva.md` (32062 → 34957 octets, 30822 → 33603 caractères)

**QL6** — après la ligne 49, qui commence par :

> Une société suspendue, résiliée, révoquée ou close ne fait plus que consulter ses charges : plus aucune ne se dépose, ne se valide ni ne se …

Texte exact à coller (5 lignes, retrait compris) :

```text
  - Indemnités kilométriques : un compte de la société qui se déplace pour elle avec un véhicule personnel, ni acheté ni loué par la société, dépose un trajet comme une note de frais, sous « Charges : déposer mes notes de frais » ou « Charges : ajouter » ; sa charge prend le type « Indemnités kilométriques » de la liste de PILIQI, sans TVA, et suit le circuit de toute charge (CGI, annexe IV, art. 6 B ; BOI-BAREME-000001) (décision de Claude, option recommandée, 14/12/2026, QL6).
    - Véhicule : « Mes véhicules », dans le profil, garde pour le compte le type (automobile, deux-roues de plus de 50 cm³, cyclomoteur), la puissance administrative, « 100 % électrique » ou non, l'immatriculation et la carte grise, exigée pour valider un trajet ; donnée de la société (`BelongsToSociete`), il vise son compte par (societe_id, user_id) et se désigne par son uuid ; un véhicule qui porte un trajet validé ne change plus, un nouveau le remplace ; ni un compte du cabinet ni l'expert-comptable déclaré n'en ont, et le propriétaire d'une entreprise individuelle n'en déclare pas pour lui-même (décision de Claude, option recommandée, 14/12/2026, QL6).
    - Trajet : date, départ, arrivée, motif, aller et retour ou non, kilomètres entiers et véhicule, visé par (societe_id, vehicule_id), sa charge par (societe_id, charge_id) ; sa pièce est l'état du trajet établi par PILIQI (trajet, kilomètres, barème, calcul) avec la carte grise du véhicule ; avant son premier trajet de l'année, le compte saisit les kilomètres de ce véhicule déjà indemnisés cette année hors de PILIQI, figés ensuite ; un vendeur ne voit que ses véhicules et ses trajets ; les tables sont contrôlées par `app:verifier-isolation` (décision de Claude, option recommandée, 14/12/2026, QL6).
    - Montant, calculé une seule fois, à la validation : B(cumul après le trajet) − B(cumul avant), au dernier barème publié à la date du trajet, chaque B arrondi au centime le plus proche ; le cumul compte les kilomètres de l'année civile du compte pour ce véhicule, ceux saisis hors de PILIQI compris, dans l'ordre des validations, sous verrou, sans ceux d'un trajet extourné ; pour un véhicule 100 % électrique, B est majoré de 20 % avant l'arrondi ; exemple, 5 CV thermique, 4 800 km déjà indemnisés, trajet de 320 km : 3 222,84 € − 3 052,80 € = 170,04 € (décision de Claude, option recommandée, 14/12/2026, QL6).
    - « Corriger » un trajet validé l'extourne et crée un trajet nouveau, comme pour toute charge, sans recalculer les trajets validés après lui ; l'état annuel des trajets d'un compte et d'un véhicule montre, sans rien recalculer, l'écart entre leur total et le barème appliqué aux kilomètres de l'année, que la société règle avec son comptable (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### `connexion-et-securite.md` (26236 → 26467 octets, 25415 → 25633 caractères)

**QL6** — après la ligne 60, qui commence par :

> « Télécharger mes données », dans le profil : chacun télécharge les données de son compte (identité, adresses, connexions, appareils de conf…

Texte exact à coller (1 ligne, retrait compris) :

```text
    - « Mes véhicules », dans le profil, et les trajets du compte entrent aussi dans ce téléchargement (voir « Charges et TVA », « Indemnités kilométriques ») (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### `outillage.md` (17021 → 17510 octets, 16557 → 17034 caractères)

**QL6** — après la ligne 60, qui commence par :

> Ils tiennent aussi le calendrier fiscal, par millésime : pour chaque déclaration d'un dossier ou de la société (liasse et déclaration de rés…

Texte exact à coller (1 ligne, retrait compris) :

```text
    - Ils tiennent aussi le barème kilométrique, par date de publication : pour chaque type de véhicule et chaque puissance, les tranches de distance, leurs coefficients et leurs sommes fixes, et la majoration de 20 % des véhicules 100 % électriques, avec la source (CGI, annexe IV, art. 6 B ; BOI-BAREME-000001) ; un barème publié ne change plus, et un trajet prend le dernier publié à sa date, copié dans son calcul (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### `isolation-et-lectures.md` (23984 → 24246 octets, 23217 → 23466 caractères)

**QL6** — après la ligne 50, qui commence par :

> Le calendrier fiscal des déclarations est aussi un référentiel du site : la date qu'il donne se copie dans l'échéance du dossier ou de la so…

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Le barème kilométrique est aussi un référentiel du site : celui qu'applique un trajet se copie dans son calcul, sans clé vers lui (voir « Charges et TVA », « Indemnités kilométriques ») (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### `isolation-espace-de-la-societe.md` (23757 → 24810 octets, 22794 → 23798 caractères)

**QL3** — après la ligne 72, qui commence par :

> Dans l'espace de la société, l'écran « Achats et dépenses » ne réunit que ce que la personne voit déjà : les factures d'achat et les avoirs …

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Dans l'espace de la société, pour qui y voit la banque (voir plus haut), une opération se propose aussi contre une facture d'achat validée et son restant à payer (numéro, date, établissement, fournisseur tel qu'il est écrit sur la pièce, TTC, échéance), seulement d'un établissement de sa portée où elle voit les achats, et pour le cabinet lié et l'expert-comptable déclaré d'un établissement où la case « Factures d'achat : voir » leur est accordée, lue par une requête filtrée par ces établissements et limitée aux colonnes nommées, chaque proposition menant à l'achat dans son établissement ; l'onglet « Semaines à venir » de la « Trésorerie » ne lit, pour qui voit les finances, que des montants par semaine, sans nom ni numéro, dans `totaux_a_encaisser`, l'index des achats à payer, les charges qu'il voit et les échéances de la page, des seuls établissements de sa portée où il voit ces documents (voir « Comptabilité de la société ») (décision de Claude, option recommandée, 14/12/2026, QL3).
```

### `ecrans.md` (30843 → 31903 octets, 29736 → 30760 caractères)

**QL9** — après la ligne 42, qui commence par :

> Le lien « Aide » du pied ouvre la page publique « Aide et contact » (décision de Claude du 13/12/2026).

Texte exact à coller (1 ligne, retrait compris) :

```text
    - « Aide et contact » mène à l'aide de PILIQI : une page publique par geste, rangée comme les menus, servie par PILIQI, sans traceur, avec une recherche faite dans le navigateur, sans appel au serveur ; elle ne montre ni droits ni rôles, seulement des textes (voir « Le nouveau PILIQI : la maquette et le cahier »), et chaque page est une idée numérotée que l'éditeur accepte avant sa mise en ligne ; une bulle « i » d'un écran peut finir par « En savoir plus », qui ouvre sa page d'aide dans un nouvel onglet, sans rien transmettre de la page d'où l'on vient (décision de Claude, option recommandée, 14/12/2026, QL9).
```

**QL10** — après la ligne 74, qui commence par :

> il reçoit ce qui lui manque : « Votre profil », qui ouvre le profil du compte (voir « Connexion et sécurité des comptes », « Profil ») ; « A…

Texte exact à coller (1 ligne, retrait compris) :

```text
    - Dans les trois espaces, « Écrire à l'éditeur » suit « Aide et contact » : elle ouvre la messagerie de l'appareil vers l'adresse e-mail de la page « Aide et contact », le sujet ne portant que le nom de la société, sans appel au serveur ni aucune donnée d'un établissement, d'un document ou d'un compte ; le menu de l'éditeur ne l'a pas (décision de Claude, option recommandée, 14/12/2026, QL10).
```

### `devis.md` (17118 → 17727 octets, 16397 → 16988 caractères)

**QL16** — après la ligne 39, qui commence par :

> Il y lit le devis en entier, avec tout ce que son PDF imprime (sauf le « PU HT exact », que seul le PDF écrit), et « Télécharger le devis (P…

Texte exact à coller (1 ligne, retrait compris) :

```text
    - La première visite d'un lien encore valide écrit, côté serveur, « Lien ouvert le JJ/MM/AAAA à HH:MM » sur la ligne de son envoi, une seule fois, la base n'écrivant que si la date est vide, dans l'établissement que désigne le lien, sans adresse IP, ni navigateur, ni traceur, ni pixel dans l'e-mail (loi n° 78-17 du 06/01/1978, art. 82) ; la fiche du devis le montre à qui la voit, avec une bulle « i » qui dit que la messagerie du client peut ouvrir le lien avant lui, et un lien jamais ouvert dit « Lien pas encore ouvert » (décision de Claude, option recommandée, 14/12/2026, QL16).
```

### `emails-audit-fichiers.md` (31133 → 31808 octets, 30080 → 30723 caractères)

**QL5** — après la ligne 85, qui commence par :

> Sont aussi des fichiers reçus, contrôlés de même, les pièces d'une fiche de stock : constat, déclaration de sinistre, photographies, récépis…

Texte exact à coller (2 lignes, retrait compris) :

```text
  - Est aussi un fichier reçu, contrôlé de même, le logo d'un établissement : PNG ou JPEG seulement, jamais un SVG, 1 Mo au plus, réenregistré sans ses métadonnées dans une copie nettoyée qui seule s'imprime et s'affiche, servie par PILIQI comme celle d'une photo ; il se garde dix ans dès qu'un document émis le porte (voir « Documents de vente », « Logo ») (décision de Claude, option recommandée, 14/12/2026, QL5).
  - Est aussi un fichier reçu, contrôlé de même, la carte grise d'un véhicule, pièce de chacun de ses trajets (voir « Charges et TVA », « Indemnités kilométriques ») (décision de Claude, option recommandée, 14/12/2026, QL6).
```

### `demandes-repetees.md` (19725 → 20742 octets, 19068 → 20037 caractères)

**QL1** — après la ligne 33, qui commence par :

> Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : ajouter, changer ou…

Texte exact à coller (1 ligne, retrait compris) :

```text
  - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : la création, la modification, la suspension et l'arrêt d'un modèle répété, la préparation de son brouillon étant protégée par l'unicité de sa date prévue et chaque émission depuis « À émettre » portant celui de son émission ; le rattachement d'une fiche à un modèle de déclinaisons et son détachement, une grille portant celui du document qui la reçoit ; « Noter le paiement » d'une facture d'achat et son retrait ; la création, l'envoi, l'annulation et la reprise d'une commande au fournisseur ; le dépôt et le retrait du logo d'un établissement ; l'ajout et le remplacement d'un véhicule et le dépôt d'un trajet ; le réglage de la remise de fidélité, la remise appliquée portant celui de la vente ; « Lien ouvert le … » est protégé par son état (décision de Claude, option recommandée, 14/12/2026, QL1, QL2, QL3, QL4, QL5, QL6, QL8 et QL16).
```

