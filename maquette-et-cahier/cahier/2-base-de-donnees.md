# Base de données · relations et isolation

Dec 6, 2026

Chaque ligne de la base appartient à un seul niveau : le site, une société, un magasin, ou le lien entre un cabinet et son client. Chaque relation le prouve par une clé étrangère composée, comme dans le code actuel de PILIQI. Cette partie applique ces règles à tout ce que la maquette ajoute, et marque chaque table : existe, à changer ou nouvelle.

Notation : « (magasin\_id, facture\_id) → factures » est une clé étrangère composée vers l'unicité (magasin\_id, id) de la table factures.

## Les niveaux

&#91;embedded content: Niveaux d'isolation · 7 clés étrangères\]

Chaque flèche est une clé étrangère, portée par la table d'où elle part ; aucune ne va du cabinet vers un magasin sans passer par le lien.

## Règles d'isolation

Chaque nouvelle table suit ces huit règles ; une table qui en manque une n'entre pas dans la base.

1. RG-BD-01 · Quatre niveaux. Une table est du site (référentiels, sans société), d'une société, d'un magasin, ou d'un lien entre un cabinet et son client. Jamais de deux niveaux à la fois.
2. RG-BD-02 · Table d'une société. Elle porte `societe_id` non nul vers societes et une unicité (societe\_id, id). Toute référence vers une autre table de la même société est une clé composée (societe\_id, x\_id). Modèle : BelongsToSociete, filtré par SocieteScope.
3. RG-BD-03 · Table d'un magasin. Elle porte `magasin_id` non nul vers magasins et une unicité (magasin\_id, id). Toute référence vers une autre table d'un magasin est une clé composée (magasin\_id, x\_id) : une facture ne peut pas viser le client d'un autre magasin. Modèle : BelongsToMagasin, filtré par MagasinScope.
4. RG-BD-04 · Table d'un lien. Elle porte `societe_id` (le client), `cabinet_id` et `lien_id`, avec deux clés composées vers liens\_cabinet : (societe\_id, lien\_id) et (cabinet\_id, lien\_id). Une ligne d'un magasin s'y vise par (societe\_id, magasin\_id) → magasins, puis (magasin\_id, x\_id) → sa table.
5. RG-BD-05 · Le cabinet ne tient aucune clé vers une table d'un magasin hors des tables de lien. Il lit une pièce seulement si le lien est actif, l'autorisation accordée et le magasin ouvert (portée « tous » ou ligne de magasins\_cabinet) ; la requête et la politique le vérifient toutes les deux.
6. RG-BD-06 · Unicités. Une règle unique ou exists est limitée à la société ou au magasin, sauf la liste fermée du logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse de connexion d'un propriétaire).
7. RG-BD-07 · Rien ne disparaît. Toutes les clés sont en restrictOnDelete. Une pièce, un rachat ou un livre ne se supprime pas : il se corrige par un avoir, une contre-passation ou une mention datée.
8. RG-BD-08 · Contrôle. Chaque nouvelle table entre dans `app:verifier-isolation` (Laravel et SQL) et dans le semis, qui doit trouver zéro problème.

## Partie 1 · Socle : sociétés, magasins, comptes

Le socle existe déjà dans PILIQI et ne change pas : la société est la racine, ses établissements sont ses magasins, et chaque compte appartient à une seule société.

| Table | Niveau | Clés et relations | État |
| --- | --- | --- | --- |
| societes | Racine | id ; uuid unique ; SIREN unique tant que la société n'est ni close ni révoquée | Existe |
| magasins | Société | societe\_id → societes ; unique (societe\_id, id) et (societe\_id, code) ; un seul établissement principal par société ; SIRET unique dans la société | Existe |
| users | Société | societe\_id → societes ; unique (societe\_id, id) ; un seul propriétaire par société | Existe |
| affectations | Société | (societe\_id, user\_id) → users ; (societe\_id, magasin\_id) → magasins ; un rôle dans un seul magasin par membre | Existe |
| autorisations\_affectations | Magasin, par l'affectation | affectation\_id → affectations ; autorisation → referentiel\_autorisations\_magasin | Existe |
| autorisations\_societe | Société | (societe\_id, user\_id) → users ; autorisation → referentiel\_autorisations\_societe | Existe |
| referentiel\_autorisations\_magasin, referentiel\_autorisations\_societe | Site | cle en clé primaire | Existe |
| journal\_audit | Société ou magasin | (societe\_id, magasin\_id) → magasins ; séquence unique par magasin, ou par société quand magasin\_id est vide | Existe |

Les tables des données d'un magasin (clients, fournisseurs, produits, services, devis, factures, avoirs, paiements, clôtures de caisse, factures d'achat, avoirs fournisseur, inventaire) suivent déjà RG-BD-03 : chacune porte magasin\_id et ses lignes visent leur document par (magasin\_id, x\_id).

## Partie 2 · Cabinet et lien avec le client

Un cabinet est une société comme les autres ; il ne rejoint un client que par une ligne de liens\_cabinet. Une seule table change : les autorisations que le client peut accorder se limitent aux huit cases gardées le 6 décembre 2026.

| Table | Niveau | Clés et relations | État |
| --- | --- | --- | --- |
| cabinets | Société du cabinet | societe\_id → societes, unique | Existe |
| liens\_cabinet | Lien | societe\_id (client) → societes ; cabinet\_id → societes ; unique (societe\_id, id) et (cabinet\_id, id) ; un seul lien actif ou déclaré par client | Existe |
| autorisations\_cabinet | Lien | (societe\_id, lien\_id) → liens\_cabinet ; autorisation → referentiel\_autorisations\_cabinet | À changer : la clé vise aujourd'hui referentiel\_autorisations\_magasin |
| referentiel\_autorisations\_cabinet | Site | cle en clé primaire ; huit lignes : factures (toutes celles du magasin), paiements, avoirs, clôtures de caisse (toutes), factures d'achat, avoirs fournisseur, charges, téléchargement par période | Nouvelle |
| magasins\_cabinet | Lien | (societe\_id, lien\_id) → liens\_cabinet ; (societe\_id, magasin\_id) → magasins ; une ligne par magasin choisi quand la portée n'est pas « tous » | Existe |
| clients\_confies | Société du cabinet | (societe\_id, user\_id) → users du cabinet ; (societe\_id, lien\_id) → liens\_cabinet (cabinet\_id, id) ; unique (lien\_id, user\_id) | Existe |
| comptes\_expert\_comptable | Lien | (societe\_id, lien\_id) → liens\_cabinet ; (societe\_id, user\_id) → users ; user\_id unique | Existe |
| invitations\_cabinet | Société du cabinet | (societe\_id, invitee\_par) → users ; une invitation ouverte par SIREN | Existe |

Le nouveau référentiel rend impossible, en base, d'accorder au cabinet la liste des clients, des fournisseurs ou des produits, ou la saisie d'un achat : la clé étrangère refuse toute autre valeur. La migration retire les lignes déjà enregistrées hors de ces huit clés et l'écrit au journal d'audit de chaque client concerné.

## Partie 3 · Ventes et achats vus par le cabinet

L'onglet « Ventes et achats » ne copie aucune pièce : il lit les tables du magasin (factures, avoirs, paiements, clôtures de caisse, factures d'achat, avoirs fournisseur) par le chemin de RG-BD-05. Il n'ajoute que deux tables de lien, pour ce que le cabinet écrit lui-même.

| Table | Niveau | Clés et relations | État |
| --- | --- | --- | --- |
| suivis\_pieces\_cabinet | Lien et magasin | (societe\_id, lien\_id) et (cabinet\_id, lien\_id) → liens\_cabinet ; (societe\_id, magasin\_id) → magasins ; une seule pièce par ligne, dans une des six colonnes facture\_id, avoir\_id, paiement\_id, cloture\_caisse\_id, facture\_achat\_id, avoir\_fournisseur\_id, chacune en (magasin\_id, x\_id) → sa table ; statut : à traiter, question au client, traitée ; traitee\_par → users du cabinet ; une seule ligne par pièce et par lien | Nouvelle |
| questions\_pieces | Lien et magasin | mêmes clés que suivis\_pieces\_cabinet ; texte de la question ; posee\_par → users du cabinet ; réponse, repondue\_par → (societe\_id, user\_id) users du client ; visible des deux côtés | Nouvelle |

Les tickets d'une journée et les encaissements d'un jour se suivent pièce par pièce : l'écran les regroupe, la base non. Une contrainte CHECK impose qu'une et une seule colonne de pièce soit remplie. L'export CSV d'un journal n'a pas de table : il s'écrit au journal d'audit du client, avec le compte du cabinet qui l'a fait.

Aucune table ne garde le nom d'un client ou d'un fournisseur du magasin : le nom affiché est celui écrit sur la pièce, lu dans la pièce elle-même.

## Partie 4 · Livre de police

La déclaration préalable appartient à la société ; le livre, ses rachats et leurs objets appartiennent à un seul magasin. Le cabinet n'écrit que ses contrôles, dans une table de lien.

| Table | Niveau | Clés et relations | État |
| --- | --- | --- | --- |
| declarations\_prealables | Société | societe\_id → societes ; numéro du récépissé, date, préfecture ; remplacee\_par → (societe\_id, id) de la même table, l'ancienne reste ; une seule en cours par société | Nouvelle |
| pieces\_declaration\_prealable | Société | (societe\_id, declaration\_id) → declarations\_prealables ; fichier du récépissé, empreinte ; remplacé sans être effacé | Nouvelle |
| livres\_police | Magasin | magasin\_id → magasins ; unique (magasin\_id, id) ; un seul livre ouvert par magasin ; ouvert\_le, clos\_le ; ancien livre papier : papier\_clos\_le, au plus tard le jour d'ouverture (CHECK), et son lieu de rangement | Nouvelle |
| rachats | Magasin | (magasin\_id, livre\_id) → livres\_police ; numéro d'ordre unique (magasin\_id, numero), suite sans trou par magasin ; vendeur particulier (identité, pièce d'identité) ou professionnel : (magasin\_id, fournisseur\_id) → fournisseurs et (magasin\_id, ligne\_achat\_id) → lignes\_achat, la ligne « Lot d'occasion » de sa facture saisie avant ; la somme des prix des rachats d'une ligne ne dépasse pas son total (déclencheur) ; représentant présent, facultatif ; prix, mode de paiement ; espèces au plus 1 000 € (CHECK) ; inscrit\_par → users | Nouvelle |
| objets\_rachetes | Magasin | (magasin\_id, rachat\_id) → rachats, plusieurs objets pour un rachat en lot ; description, IMEI ou numéro de série (facultatif si hors service), état ; part du prix du rachat (prix payé TTC, coût HT) ; le produit né de l'objet le vise par produits.objet\_rachete\_id, unique | Nouvelle |
| mentions\_rachat | Magasin | (magasin\_id, rachat\_id) → rachats ; texte, date, auteur ; ajout seulement | Nouvelle |
| pieces\_rachat | Magasin | (magasin\_id, rachat\_id) → rachats ; nature : photo de l'objet, bon signé ou copie de la pièce d'identité ; fichier, empreinte ; (magasin\_id, mention\_id) → mentions\_rachat quand la pièce est jointe après le rachat ; une copie de la pièce est obligatoire pour une pièce complétée après coup (contrôle à l'enregistrement de la mention) | Nouvelle |
| presentations\_livre | Magasin | (magasin\_id, livre\_id) → livres\_police ; date, auteur, période présentée, empreinte du PDF ; aussi au journal d'audit | Nouvelle |
| controles\_livre\_cabinet | Lien et magasin | (societe\_id, lien\_id) et (cabinet\_id, lien\_id) → liens\_cabinet ; (societe\_id, magasin\_id) → magasins ; (magasin\_id, rachat\_id) → rachats ; controle\_le, controle\_par → users du cabinet | Nouvelle |

Un rachat inscrit ne se modifie plus : un déclencheur refuse toute mise à jour de ses colonnes, et une pièce oubliée s'ajoute par une mention datée. Les vendeurs qui peuvent inscrire un rachat n'ont pas de table : c'est une nouvelle clé « Livre de police : inscrire un rachat » dans referentiel\_autorisations\_magasin, cochée par affectation.

### Du livre au stock : facture d'achat, lot et produit

Un objet d'occasion entre en stock une seule fois, et toujours par une facture d'achat. Pour un particulier, l'inscription crée cette facture : son numéro de facture est le n° de police, et chaque ligne est un objet (référence = n° de l'objet, description = l'objet, prix payé sans TVA). Pour un professionnel, sa facture d'achat est saisie d'abord, avec une ligne « Lot d'occasion » : une description et un total, sans nombre d'objets. Le livre la référence ensuite, en une ou plusieurs fois.

| Table | Niveau | Clés et relations | État |
| --- | --- | --- | --- |
| factures\_achat | Magasin | source : manuelle, api ou livre\_de\_police ; fournisseur\_id devient facultatif, vide seulement quand la source est livre\_de\_police (CHECK), et le nom du vendeur particulier est alors écrit sur la pièce (vendeur\_nom) ; numero\_fournisseur = n° de police, ou « premier à dernier » pour un lot ; (magasin\_id, rachat\_id) → rachats, unique ; créée validée, avec le bon de rachat signé en pièce | À changer |
| lignes\_achat | Magasin | type : produit, lot\_occasion ou objet\_occasion ; lot\_occasion : une description et ses montants, quantite = 1, sans produit\_id ni reference (CHECK) ; objet\_occasion : (magasin\_id, objet\_rachete\_id) → objets\_rachetes, unique, reference = n° de l'objet, taux\_tva 0 ; seule une ligne produit fait entrer du stock à la validation | À changer |
| produits | Magasin | origine : catalogue ou livre\_de\_police ; (magasin\_id, objet\_rachete\_id) → objets\_rachetes, unique ; reference = n° de l'objet, déjà unique dans le magasin ; code\_barres = IMEI ou n° de série ; prix\_vente\_ttc vide tant qu'il n'est pas fixé, et la vente le refuse ; regime\_tva : normal ou marge ; stock\_quantite 0 ou 1 (CHECK) | À changer |
| mouvements\_stock | Magasin | objet\_rachete\_id facultatif : (magasin\_id, objet\_rachete\_id) → objets\_rachetes, unique, pour l'entrée de l'objet ; les autres mouvements gardent leur source | À changer |

Cinq règles s'ajoutent aux règles d'isolation :

1. RG-OCC-01 · Une seule entrée en stock par objet. Ni la ligne lot\_occasion ni la ligne objet\_occasion ne font entrer de stock : l'entrée vient de l'objet inscrit, une fois (unicité de mouvements\_stock.objet\_rachete\_id).
2. RG-OCC-02 · Le lot se contrôle au montant, pas au nombre. « Reste à inscrire » = total de la ligne − somme des prix des rachats qui la visent ; une inscription au-delà est refusée.
3. RG-OCC-03 · Tout reste dans le magasin. La facture, sa ligne de lot, le rachat, l'objet et le produit portent le même magasin\_id, et chaque clé est composée : un livre ne peut pas viser la facture d'un autre magasin, même de la même société.
4. RG-OCC-04 · Rien ne se modifie. La facture créée par le livre suit le rachat (RG-BD-07) ; une erreur se corrige par une mention datée au livre et, pour la facture d'un professionnel, par un avoir fournisseur.
5. RG-OCC-05 · Un objet vendu ne se revend pas. Sa vente passe stock\_quantite à 0 et le retire des produits à vendre ; un avoir de vente le remet à 1.

## Parties suivantes

Chaque changement de la maquette ajoute ici ses tables et ses relations avant d'être codé. Les prochaines parties, dans l'ordre :

| Partie | Ce qu'elle couvre | Niveau principal |
| --- | --- | --- |
| 5 · Dossiers du cabinet et production comptable | dossiers et exercices du client, écritures préparées, rapprochements, questions au client | Lien |
| 6 · Charges et TVA | charges du magasin, catégories, validation par le cabinet, déclarations de TVA | Magasin et lien |
| 7 · Registre des objets, dépôt-vente, TVA sur la marge | objets d'occasion, contrats de dépôt, calcul de la marge | Magasin |
| 8 · Paie, juridique, missions et honoraires | lettres de mission, honoraires du cabinet, paie et actes juridiques | Cabinet et lien |
| 9 · Messages, notifications, téléchargements, audit côté cabinet | fils de messages, alertes, archives ZIP et CSV, journal d'audit du cabinet | Cabinet et lien |

Chaque partie suit les mêmes règles d'isolation : une clé composée pour toute référence, une table de lien dès que le cabinet touche une donnée du client, rien ne disparaît.
