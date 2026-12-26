# Relevé 3 : base et vitesse, pour la place des documents déposés

Chemins courts : `R/` = `/home/user/piliqiediteur/.claude/rules/` ; `T` = `/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/tables.json` ; `C` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/`.
« Règle » = texte cité. « Proposé » = conséquence ou proposition de ce relevé, à trancher ou à écrire par le Claude principal.

Source de la limite (`C/decision-editeur.md`, fin) : fonction `stockage` prise ou non (`fonctions_societe`, datée), place comprise à ajouter dans `tarifs_abonnement` (`place_comprise_octets`), « table de totaux de la place utilisée par société » ; tout se lit « dans la transaction de l'écriture ».

## (a) Tenir une table de totaux

Règles :
- Écrite « par la base dans la même transaction que l'opération », depuis les montants enregistrés (`R/vitesse-et-tables-de-totaux.md:16`).
- Toute table de totaux est d'établissement, sauf une liste fermée d'exceptions (`:18`).
- Contrôle de chaque nuit : compare total et documents ; écart = la même nuit, refait « sous verrou, une portée à la fois », revérifié ; message pendant 30 jours sur la page ; échec : « Contrôle échoué… », repris chaque nuit ; l'éditeur l'apprend par les journaux du système (`:19`).
- `app:verifier-isolation` : chaque nuit, alerte dans l'espace de l'éditeur et e-mail d'alerte, sans donnée de personne (`R/developpement.md:30-31`) ; tenu à jour par chaque lot qui crée une table (`R/tables-de-la-base.md:192`).
- « Pièces et fournisseurs : aucune table de totaux, et aucune liste ni aucun compteur ne lit un fichier » (`R/vitesse-et-tables-de-totaux.md:61`).
- « aucun écran d'un établissement ne lit l'abonnement » (`:89`).
- Précédent d'un compteur tenu à l'écriture et « jamais recompté », avec une ligne par établissement (`:85`, `paiements_en_ligne_a_verser`).

Proposé :
- `R/vitesse…:18` : ajouter le total de la place (table de société) aux exceptions ; `:61` : ce total devient l'exception à « aucune table de totaux » ; `:89` : la garde de place lit le total et l'abonnement sans rien montrer à un écran d'établissement.
- `:19` suppose des documents qui « ne changent jamais ». La place baisse : charge ou brouillon supprimé (`R/conservation-et-effacements.md:46`), fichier d'import effacé à 30 jours (`:26`, s'il compte), exercice effacé après dix ans (`:44`), « Effacer maintenant » (`R/securite-du-code.md:40`). Chaque effacement, les fonctions `SECURITY DEFINER` comprises (`R/tables-de-la-base.md:169-172`), décrémente dans sa transaction. Un déclencheur d'ajout et de suppression sur chaque table de fichiers couvre tous les chemins. Attention : une fiche qui « vide » le chemin sans supprimer la ligne (imports, pièces vidées) doit aussi décrémenter.
- Le recalcul de nuit prend le même verrou que le dépôt, sinon il écrase un dépôt en cours. Il lit tous les établissements de la société (contexte posé par société, `R/tables-de-la-base.md:145`).
- Sécurité au niveau des lignes : les fonctions d'effacement tournent sous le rôle des migrations ; sans politiques `FOR SELECT` et `FOR UPDATE` de ce rôle sur la table de place, leur décrément touche zéro ligne **sans erreur** (`R/tables-de-la-base.md:141`).
- Le total se tient aussi quand « Stockage » est pris, sinon la place utilisée est inconnue au retrait de la case.

## (b) Deux gestes qui consomment la même limite

Règles :
- Numéros : pris dans la transaction, « sous le verrou de la série de son établissement » ; transaction annulée = rien de consommé (`R/documents-de-vente.md:36`) ; table `sequences_documents`, unicité (établissement, type, période).
- Factures comptées : écrites dans la transaction, sous le verrou de la série (`R/abonnements-formules.md:40`), mais **rien ne s'arrête au-delà** (`:35`). Ce n'est pas un précédent de limite bloquante, et son verrou n'est que celui d'un établissement.
- Limite au niveau d'une société : chaque geste « verrouille d'abord la ligne de la société et relit l'état », chaque paire de gestes testée en `concurrence` (`R/cabinets.md:42`).
- Verrouiller demande le droit de modifier ; une ligne d'une autre portée (cabinet chez son client) se verrouille par une fonction de la base (`R/tables-de-la-base.md:164-167`).
- Jeton unique lié au contenu : joindre, retirer, remplacer un fichier (`R/demandes-repetees.md:29`) ; les dépôts des échanges, paie, fiches de stock et imports ont le leur (`:25`, `:27`, `:28`) ; demande répétée = même résultat, sans doublon (`:35`), donc jamais compté deux fois.
- `lock_timeout`, `statement_timeout` 5 s (`R/tables-de-la-base.md:109`).

Proposé :
- Une ligne par société (total en `bigint`, octets). Elle **naît avec la société** : un `FOR UPDATE` sur une ligne absente ne verrouille rien, deux premiers dépôts passeraient.
- Contrôle qui fait foi et comptage : dans la transaction qui **insère la ligne définitive de la pièce**, sous `FOR UPDATE` de cette ligne ; seul point commun à toutes les tables. Un verrou par établissement laisserait deux établissements dépasser ensemble.
- Le contrôle à la demande d'envoi n'est qu'un refus anticipé. Un fichier peut donc être refusé pour place pleine après ses contrôles : prévoir ce cas dans `raison_refus`.
- Option, pour les seules tables d'attente : réserver à l'envoi. `fichiers_en_controle` ne vise que les achats et avoirs fournisseur, `fichiers_en_controle_societe` que les charges et fiches fournisseur ; les dépôts comptables, fiches de stock, livre de police, paie, décisions et imports n'ont aucune ligne d'attente dans `T`.
- Une ligne `accepte` reste 30 jours en table d'attente : ne jamais l'additionner avec la pièce.
- Dix fichiers par envoi (`R/emails-audit-fichiers.md:99`) : décider si l'envoi passe en entier ou fichier par fichier.
- Ordre de verrouillage le même partout (interblocages) ; jamais de verrou tenu pendant l'antivirus ou l'écriture dans le stockage objet.
- Fonction de la base qui lit le contexte et rend seulement oui ou non (modèle `R/tables-de-la-base.md:142-147`), aussi pour le dépôt du cabinet (`:127`, `:167`). La société active est dans le contexte d'un établissement (`:125`) : le total n'y est illisible que si le rôle de PILIQI n'a pas de lecture directe dans ce contexte (politique à écrire et à tester).

## (c) Réception d'un fichier et endroit où noter sa taille

Règles :
- Contrôle avant enregistrement, liste des fichiers reçus (`R/emails-audit-fichiers.md:83-89`) ; type lu dans le contenu, nom réécrit (`:90`) ; HEIC converti en JPEG (`:93`) ; PDF dangereux refusé (`:94`).
- Original gardé octet pour octet, SHA-256, dix ans (`:95`) ; photo réenregistrée sans métadonnées dans une copie nettoyée (`:97`) ; photo de facture papier aussi rangée dans un PDF (`:98`) ; photos « Une seule pièce » : un PDF « à côté des photos » (`:99`).
- 10 Mo, dix par envoi, navigateur puis serveur (`:99`, `:101`) ; logo 1 Mo (`:88`) ; import CSV 5 Mo (`:92`).
- Attente des contrôles « hors de toute pièce » ; accepté, rejoint sa pièce « dans la transaction qui relit son document » ; refusé, effacé aussitôt, sa taille au journal d'audit (`:102`). Antivirus au dépôt et au téléchargement (`:103`).
- Stockage objet S3, clé `<préfixe de la société>/<uuid>` (`R/securite-du-code.md:36`) ; compartiment sans verrou avant validation, verrouillé ensuite (`:37-39`) ; code actuel : `ControleDesFichiers::TAILLE_MAXIMALE_EN_OCTETS = 10 * 1024 * 1024` (`/home/user/piliqiediteur/app/Domain/Fichiers/ControleDesFichiers.php:44`).

Proposé :
- Taille à noter : `fichiers_en_controle(.taille)` et `fichiers_en_controle_societe(.taille)` à l'envoi (taille mesurée par le serveur, jamais annoncée par le navigateur), puis la colonne `taille` de la table de la pièce à l'acceptation, moment sûr pour compter.
- `taille` = « taille de l'original ». Copie d'affichage (`chemin_affichage`) et PDF assemblé n'ont pas de taille notée : ne pas les compter (documents faits par PILIQI), à écrire dans la règle.

## (d) Tables des fichiers

### Reçus, avec une taille (plan `T`)
| Table | Niveau | Colonne, type | `T` ligne | Remarque |
|---|---|---|---|---|
| `fichiers_en_controle` | Établissement | `taille` integer | 18733 | achats, avoirs fournisseur ; zone d'attente, ligne effacée à 30 j |
| `fichiers_en_controle_societe` | Société | `taille` integer | 19009 | charges, fiches fournisseur ; idem |
| `pieces_fournisseur` | Établissement | `taille` integer | 35964 | existe (migration `2026_10_07_100009…:50`, `unsignedInteger`) |
| `pieces_de_charge` | Société | `taille` integer | 34636 | existe (`2026_10_15_100004…:34`) ; `etablissement` à lire par la charge |
| `pieces_jointes_fournisseurs` | Société | `taille` integer | 36515 | documents de la fiche fournisseur |
| `pieces_fiche_stock` | Établissement | `taille` bigint | 35777 | |
| `pieces_rachat` | Établissement | `taille` integer | 36927 | livre de police ; effacement à terme (`effacee_le`) |
| `pieces_declaration_prealable` | Société | `taille` integer | 34924 | |
| `pieces_deposees` | Lien (société cliente) | `taille` integer | 35218 | dépôts pour le comptable |
| `pieces_paie` | Société | `taille` bigint | 36755 | déposées par le cabinet ou la société qui tient la paie |
| `decisions_associes` | Société | `taille` bigint | 9828 | PDF signé |
| `documents_remis` | Lien (société cliente) | `taille` bigint | 12484 | copie remise par le cabinet : déposé ou fait par PILIQI selon `source_nature` |
| `imports_fichiers` | Établissement | `taille_octets` bigint | 22045 | effacé à 30 j, hors inventaire d’ouverture appliqué |
| `imports_fournisseurs` | Société | `taille_octets` bigint | 22333 | effacé à 30 j |
| `pieces_verification` | Société | `taille` integer | 37144 | existe ; avant l'abonnement, effacée : hors place |

### Reçus, sans colonne de taille (à ajouter si comptés)
`ca3_societe.accuse_chemin` (`T:4174`, « reçu ou copié »), `dsn_societe.compte_rendu_chemin` (`T:13164`), `distributions.decision_justice_chemin` (`T:12207`), `lignes_distribution.piece_2777_chemin` (`T:26950`).

### Reçus selon les règles, sans table ni colonne trouvée dans `T`
Logo (`R/emails…:88`), carte grise (`:89`), attestation d'assurance, procès-verbal de réception et lettre d'opposition d'un chantier (`:84` ; « procès-verbal » n'existe dans `T` que comme libellé d'un document joint d'achat), copie de la mention de certification (`:83`), récépissé de déménagement, contrat de dépôt et restitution signés (`:85`, peut-être `pieces_rachat`), compte rendu EDI, lettre de mission signée hors PILIQI, accusé d'un dépôt (`:86`), e-mails reçus (`:83`, lot à part `:34`). Absence de `T` seulement : à vérifier partie par partie avant d'écrire.

### Hors place
- Faits par PILIQI : `factures_editeur`, `telechargements_documents` (`taille` bigint), `exports_personnes`, `fec_generes`, `archives_fiscales`, `attestations_editeur`, `estimations_is`, `demandes_personnes.reponse_chemin`, `envois_documents`.
- Reçus par la plateforme : `transmissions_pdp.chemin_fichier_archive` (`T:47920`). À vérifier : si la facture reçue devient une ligne de `pieces_fournisseur`, il lui faut une marque « reçue par la plateforme », sinon elle serait comptée.
- Cabinet (`societe_id` = le cabinet, abonnement à part) : `pieces_dossier` (`T:35476`), `pieces_jointes_cabinet` (`T:36308`), `releves_bancaires`, `imports_ecritures`, `paiements_sous_mandat.piece_chemin` (sans taille). Les pièces jointes d'un échange envoyées par la société à son comptable vivent dans la table du cabinet : dire à quelle place elles comptent.
- Éditeur : `pieces_demande_recuperation`, `gestes_a_deux`, `journal_editeur`, `ouvertures_editeur`, `modeles_attestation_editeur`.
- Faux amis : `produits.taille` (taille d'article), `sequences_documents`.

Types mêlés (`integer`, `bigint`, `taille` / `taille_octets`) : la somme est en `bigint` ; aucun index actuel ne sert à additionner, le total tenu évite toute somme à l'écran.

## (e) Tests demandés pour une limite

Règles :
- Permis et refusés, limites de part et d'autre, isolation de chaque donnée et saisie (sociétés, établissements, comptes, clients d'un cabinet), groupe `concurrence`, chaque geste en navigateur `tests/Browser` (`/home/user/piliqiediteur/CLAUDE.md:12`).
- Table : chaque contrainte, clé, déclencheur (`R/tables-de-la-base.md:198`) ; sans contexte aucune ligne, A ne voit pas B, écriture refusée = ligne inchangée, lectures permises (`:200-206`) ; rôle de PILIQI (`:196`) ; index et « vitesse » moins de 50 ms (`:110-112`, `:209`) ; seconde connexion hors transaction (`:197`).
- Faux disque, aucun réseau (`R/securite-du-code.md:44`) ; antivirus factice (`R/emails-audit-fichiers.md:103`).
- Modèle existant : `/home/user/piliqiediteur/tests/Feature/Charges/ChargesConcurrenceTest.php:38` (`concurrencerDesQueLaLigneEstVerrouillee`).

Proposé (cas à écrire) : exactement 1 Go accepté, 1 Go + 1 octet refusé ; 80 % de part et d'autre ; avec « Stockage » aucune limite ; prise, retrait à venir, retrait en vigueur avec plus de 1 Go (rien effacé, nouveaux dépôts refusés) ; société B pleine sans effet sur A ; deux premiers dépôts d'une société en même temps ; établissements A et B déposant en même temps au bord de la limite (un seul passe) ; dépôt et suppression en même temps ; dépôt pendant le recalcul de nuit ; refus, antivirus muet, double envoi du même jeton (compté une fois ou pas du tout) ; document fait par PILIQI et facture de la plateforme jamais comptés ni bloqués ; aucun chiffre de la société dans le HTML d'un écran d'établissement.

## Points qui changent la règle à écrire

1. Achat : il se valide déjà sans pièce, marqué « pièce du fournisseur manquante » (`R/achats-et-stock.md:25`) ; seule la charge exige sa pièce pour valider (`R/charges-et-tva.md:29`). La proposition « se valide dès la pièce déposée » ne vaut que pour la charge.
2. Isolation : dans un établissement, une place chiffrée laisserait deviner les autres établissements (CLAUDE.md, « Produit »). Message neutre, sans chiffre ; chiffres, alerte à 80 % et « Prendre Stockage » dans l'espace de la société seulement (précédent des alertes : `R/abonnements-formules.md:41`). Le refus lui-même révèle que la place commune est pleine : à assumer par écrit.
3. Doubles comptes : dépôt du comptable réutilisé dans une charge ou un achat, `documents_remis`, `pieces_dossier`, même fichier sur une charge et un achat. Dire : compté par fichier rangé, ou par empreinte.
4. Dépôts qu'une place pleine ne doit peut-être pas bloquer : pièces du livre de police, procès-verbal de réception, attestation d'assurance, justificatifs exigés par la loi, pièces de la vérification. À trancher.
5. À trancher aussi : fichiers retirés ou remplacés mais gardés dix ans (`R/conservation-et-effacements.md:21`), logo retiré (`R/emails…:88`), fichiers d'import ; 1 Go = 10^9 ou 2^30 octets (le code compte 10 Mo en 1024, donc 2^30 proposé).
6. Hors sujet, écart à vérifier (la carte a pu changer la règle, sans effet ici) : `C/releve-plan-et-tables.md` (T-10) exclut les factures d'acompte du compte, `R/abonnements-formules.md:39` les compte.
