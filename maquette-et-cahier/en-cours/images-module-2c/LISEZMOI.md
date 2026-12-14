# Module 2c : ajouts et corrections de la partie 2 (section « 7 bis » de l’étude)

Images **proposées**, à accepter ou refuser par l’éditeur : les ajouts A5 à A22, les corrections F1 à F9, le choix par défaut (a) de Q12 à Q17 et les repères R38 et R39 (décisions D8 et D9), pour trois sujets : « Postes reconnus », « Vérification du cabinet » et « Vérification de la société ». Rien n’est modifié dans `images-module-2/` ni dans `images-module-2b/`, ni dans les images acceptées de `modeles/ecrans/` ; aucun écran de la maquette unique n’est redessiné à la main.

## Comment lire ce dossier

- `index.html` montre les images, groupées comme ci-dessous. Pour chaque écran, l’image « Départ » (l’écran tel que la maquette unique le montre aujourd’hui) est à côté de la proposée ; pour F1 et F6 (PR2, VC1), l’image acceptée de `modeles/ecrans/` est aussi montrée. Chaque écran a ses points numérotés, à qui l’éditeur répond Oui ou Non, et ses questions (Q12 à Q17) avec leur choix par défaut. Les six questions sont en tête, avec les écrans qu’elles changent.
- Chaque écran a sa page HTML autonome, du même nom que ses images : sans script ni appel extérieur, police Inter et icônes intégrées ; fenêtres dessinées ouvertes, page derrière `inert`. Chaque page porte en haut une bande « Annotation de maquette · ne se code pas » : sa marque, ses références (A…, F…, Q…, R…) et ses choix par défaut. La bande ne fait pas partie de l’interface.
- Chaque écran existe en clair et en sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2, pleine page : `<écran>-<clair|sombre>-<1280|390>.webp`.
- Pour chaque page marquée Ajout ou Correction proposée, l’écran de départ existe en clair, à 1 280 et à 390 px : `depart-<écran>-clair-<1280|390>.webp`. Pour VS1, VS2 et VS3 (vérification de la société), le départ est la page correspondante du module 2 (V2, V3, V4, V6, V8), car la maquette unique ne montre pas ces états : l’ancien écran de la société n’a qu’une phrase (voir l’étude, 7 bis.3). Aucun départ pour un Nouvel écran.
- Les pages de la maquette (postes, cabinet) sont des copies fidèles de l’écran réel de la maquette unique, prises dans l’état voulu, où seuls les éléments ajoutés ou corrigés diffèrent. Une copie non modifiée a été comparée à l’écran vivant (clair et sombre, 1 280 et 390 px) : le corps de l’écran, sous l’en-tête, est identique au pixel près ; seul l’en-tête (menu, notifications, compte) est décalé de quelques pixels, parce que la barre de démonstration, retirée ici comme dans le module 2b, le tenait 36 px plus bas dans l’écran vivant. L’écran vivant charge Inter par internet ; l’image de départ l’embarque, comme les pages.
- Styles : les feuilles de la maquette et `module-2c.css`, qui n’ajoute que l’annotation, les cadres de mise en évidence, la carte de poste sur téléphone et les composants de la vérification du cabinet. **`module-2b.css` n’a pas de cadre de mise en évidence** : `module-2c.css` en définit deux, un cadre bleu plein pour un ajout (`.ajout`) et un cadre en tirets orange pour une correction (`.corrige`). Ils sont hors de l’interface et ne se codent pas.
- Les crochets jaunes `[…]` sont ce que l’éditeur de PILIQI remplit : aucun écran de ce module n’en a besoin.

## Les trois marques

| Marque | Sens |
|---|---|
| **Ajout** | une fonction, un état ou une mention s’ajoute à un écran existant ; le reste est identique à l’écran de départ ; l’ajout est dans un cadre bleu |
| **Correction proposée** | quelque chose est faux sur l’image acceptée (un SIREN, un texte qui contredit une règle, une mise en page) ; une phrase dit ce qui change ; les éléments corrigés sont dans un cadre en tirets orange ; les pages portent le suffixe « -v2 » |
| **Nouvel écran** | rien n’existe : écran dessiné dans le style des images du module 2b |

Les marques sont dans chaque page, dans sa bande d’annotation, et dans l’index.

## Données fictives ajoutées

Celles de la maquette unique et du module 2 (jour d’ancrage : 03/12/2027), plus :

| Donnée | Valeur | Écrans |
|---|---|---|
| Comptes qui attendent un poste, à Lyon · Les Halles | trois comptes jamais connectés : S. Mercier (vendeur), A. Colin (observateur), J. Poirier (responsable) ; seuls les nombres 3 (propriétaire) et 2 (responsable) s’affichent | PR1-proprietaire, PR1-responsable, PR1-vide |
| Poste retiré d’office | « Ordinateur du bureau » : reconnu le 15/09/2026 par M. Joseph, dernière connexion 20/10/2026, retiré d’office le 20/11/2027 par PILIQI | PR1, PR2 (v2), PR4, PR5 |
| Dernières connexions des postes | Caisse 1 : 03/12/2027 ; Comptoir arrière : 02/12/2027 ; Ancienne tablette (retirée par C. Ferrand le 30/06/2027) : 29/06/2027 | PR1 à PR5 |
| Poste du cabinet | « Poste du cabinet », reconnu par Claire D. le 12/03/2027, dernière connexion 03/12/2027 | PR6 |
| Destinataire du courrier du cabinet | Claire D., gérante de Cabinet Exemple, 12 rue des Archives, 69003 Lyon | VC3-courrier-attente, VC3-courrier-epuise |
| Inscription à l’Ordre | N° 14-0042871, conseil régional Auvergne-Rhône-Alpes ; motif d’un refus : « aucun cabinet inscrit à ce numéro ne correspond à votre SIREN et à l’adresse de votre siège » | VC2, VC4, VC7 |
| Dates du cabinet | histoire H26 (inscription et contrôle du code le 07/12/2026, validation le 14/12/2026, Ordre vérifiée le 15/12/2026, relu le 02/12/2027) ; histoire H27 (contrôle du code le 22/11/2027, validation le 01/12/2027, déclaration le 02/12/2027) | VC1, VC2, VC4 |
| Administrateurs de société (A20) | J. Bonnet (Brasserie du Quai), C. Roux (Garage Lambert), A. Morel (Librairie Vasseur) | VS1 |
| Société invitée par un cabinet (A21) | SARL Garage Lambert, SIREN 009 324 625, propriétaire J. Lambert ; invitation de Cabinet Exemple reçue le 01/12/2027, société inscrite et validée le 02/12/2027 à 14:05 | VS2 |
| Propriété transmise (A22) | C. Marchand, propriétaire de la SAS Brasserie du Quai depuis le 09/12/2027 ; code saisi par É. Garnier le 06/12/2027 | VS3 |
| Adresses | toutes en `@exemple.fr` (aucune n’est affichée dans ce module) | — |

SIREN utilisés, tous passant la clé de Luhn (calcul fait) : 009 900 119 (Cabinet Exemple), 006 371 298 (Brasserie du Quai), 009 324 625 (Garage Lambert), 009 214 891 (Librairie Vasseur) ; SIRET 006 371 298 00016 et 006 371 298 00024 (déjà dans V2). **SIREN corrigé** : celui de l’image acceptée 211 (F6) ne passe pas la clé ; il n’est plus montré, et l’annotation de VC1 ne le cite plus. « 512 846 391 » de l’image 104 n’est plus montré : V2 à V8 la remplacent, et VS1 à VS3 partent de V2 à V8.

## Les écrans

### Postes reconnus (7 bis.1)

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `PR1-postes-reconnus-administrateur` · Postes reconnus · l’administrateur | Ajout | A6, A7, A8, Q14, R38 | La page « Postes reconnus » s’ouvre à l’administrateur autorisé à « nommer et retirer les responsables » ; l’écran est celui du responsable, avec les ajouts A6 et A8. |
| `PR1-postes-reconnus-bulle` · Postes reconnus · la bulle « i » ouverte | Ajout | A6 | La bulle « i » du sous-titre, ouverte : ses trois phrases ; le reste de l’écran est celui de PR1. |
| `PR1-postes-reconnus-proprietaire` · Postes reconnus · le propriétaire | Ajout | A6, A7, A8, Q15, R38 | La bulle « i », la carte des comptes qui attendent un poste, la pastille d’état et les colonnes « Dernière connexion » et « Retiré » s’ajoutent à l’écran accepté (024 et 062) ; le reste de l’écran est inchangé. À 390 px, les lignes s’affichent en cartes (F2, page PR2). |
| `PR1-postes-reconnus-responsable` · Postes reconnus · le responsable | Ajout | A6, A7, A8, Q15, R38 | Les mêmes ajouts que pour le propriétaire, vus par M. Joseph, responsable de l’établissement. |
| `PR1-postes-reconnus-vide` · Postes reconnus · aucun poste | Ajout | A7, Q15 | L’état vide dit que les comptes qui attendent un poste ne peuvent pas se connecter ; la carte A7 reste au-dessus. |
| `PR2-postes-reconnus-telephone-v2` · Postes reconnus · cartes sur téléphone (v2) | Correction proposée | F1, F2, F3 | L’image acceptée à 390 px montre un tableau coupé qui défile de côté ; une carte par poste la remplace, comme la liste des factures du même panneau. À 1 280 px, l’écran est identique à l’image acceptée. |
| `PR3-reconnaitre` · Reconnaître ce navigateur | Ajout | A5, R38 | La fenêtre garde son titre, son champ et ses boutons ; une alerte d’avertissement et une bulle « i » s’ajoutent sous le champ. |
| `PR3-reconnaitre-bulle` · Reconnaître ce navigateur · bulle ouverte | Ajout | A5, R38 | La bulle « i » de la fenêtre, ouverte : ses deux paragraphes. |
| `PR3-reconnaitre-refus-deja-pris` · Reconnaître ce navigateur · nom déjà pris | Ajout | A5 | Nouveau refus : deux postes actifs du même nom ne se distingueraient pas dans la fenêtre « Retirer ». |
| `PR3-reconnaitre-refus-long` · Reconnaître ce navigateur · nom trop long | Ajout | A5 | Le refus s’affiche sous le champ, en alerte claire ; la fenêtre reste ouverte. |
| `PR3-reconnaitre-refus-vide` · Reconnaître ce navigateur · nom manquant | Ajout | A5 | Le refus s’affiche sous le champ, en alerte claire ; la fenêtre reste ouverte. |
| `PR4-retirer` · Retirer un poste | Ajout | A9, Q12 | Le titre nomme le poste et une ligne dit ce que deviennent les sessions ; le texte d’origine et les boutons restent. |
| `PR4-retirer-ce-navigateur` · Retirer un poste · ce navigateur | Ajout | A9, Q12 | Quand le poste est ce navigateur, une ligne s’ajoute. |
| `PR4-retirer-deja-retire` · Retirer un poste · déjà retiré | Ajout | A9, Q12 | Le poste a été retiré dans un autre onglet : refus en alerte claire, rien n’est écrit. |
| `PR5-lecture-seule-cede` · Postes reconnus · établissement cédé | Ajout | A10, Q13 | « Reconnaître ce navigateur » ne se montre plus ; « Retirer » reste. Un geste forcé est refusé en alerte claire. |
| `PR5-lecture-seule-suspendu` · Postes reconnus · établissement suspendu | Ajout | A10, Q13 | L’équipe de l’établissement se gère encore : « Retirer » et « Reconnaître ce navigateur » restent. |
| `PR6-postes-reconnus-etablissement-cabinet` · Postes reconnus · établissement d’un cabinet | Nouvel écran | A13 | L’écran « Postes reconnus » d’un établissement du cabinet, ouvert seulement à son propriétaire : le sous-titre change, la carte A7 ne s’affiche jamais. L’écran est celui de l’établissement (image PR1), avec ces deux seuls changements. |

### Vérification du cabinet (7 bis.2)

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `VC1-verification-cabinet-v2` · Vérification du cabinet (v2) | Correction proposée | F4, F5, F6, F7, F8, F9, R39 | Cinq textes de l’image acceptée 211 sont faux ou contredisent une règle ; l’écran est refait à l’identique, avec ces seuls textes changés (cadre en tirets). |
| `VC2-verification-cabinet-69-20Y-attestation` · Vérification du cabinet · 69.20Y et attestation | Ajout | A15, A16, A17, R39 | Même écran que VC2 avec un code 69.20Y (NAF 2025, que le répertoire donne dès le 01/01/2027) et une inscription vérifiée sur l’attestation du conseil régional. |
| `VC2-verification-cabinet-verifiee` · Vérification du cabinet · vérifié | Ajout | A15, A16, A17, Q16, R39 | La seconde phrase de la première carte devient quatre lignes cochées une à une ; les deux autres cartes gardent leurs deux lignes et reçoivent leur pastille d’état. Les corrections de textes sont sur VC1. |
| `VC3-courrier-attente` · Vérification du cabinet · courrier en attente | Ajout | A14, A15, A16, Q17 | Avant la validation, la carte « Où en est votre cabinet » reprend V2 : chronologie du courrier, saisie du code, destinataire, nouveau courrier et dépôt de pièces. |
| `VC3-courrier-epuise` · Vérification du cabinet · courrier épuisé | Ajout | A14, A15, Q17 | Le seul nouveau courrier permis est parti (état de V6) : « Demander un nouveau courrier » dit « Déjà demandé », le dépôt de pièces est possible. |
| `VC4-declarer` · Déclarer l’inscription à l’Ordre | Nouvel écran | A17, Q17, R39 | Fenêtre nouvelle, ouverte depuis « Déclarer l’inscription » : n° d’inscription, conseil régional de l’Ordre et, facultative, l’attestation d’inscription. |
| `VC4-ordre-a-declarer` · Vérification du cabinet · inscription à déclarer | Ajout | A15, A17, Q17 | La carte « Inscription au tableau de l’Ordre » propose « Déclarer l’inscription » au propriétaire du cabinet. |
| `VC4-ordre-a-reverifier` · Vérification du cabinet · SIREN corrigé | Ajout | A15, A16, A17 | Une correction du SIREN par la procédure de l’éditeur remet à faire le contrôle du code d’activité et la vérification à l’Ordre. |
| `VC4-ordre-en-attente` · Vérification du cabinet · inscription en attente de l’éditeur | Ajout | A15, A17, Q17 | L’inscription est déclarée ; « Modifier » reste tant que l’éditeur n’a pas décidé. |
| `VC4-ordre-introuvable` · Vérification du cabinet · inscription introuvable | Ajout | A15, A17, Q17 | L’éditeur n’a pas trouvé l’inscription : son motif s’affiche, avec « Corriger » et « Déposer l’attestation ». |
| `VC4-ordre-radiee` · Vérification du cabinet · inscription radiée | Ajout | A15, A17 | La radiation de l’Ordre, constatée par l’éditeur, met fin aux liens du cabinet avec ses clients. |
| `VC5-code-en-attente` · Vérification du cabinet · code d’activité en attente | Ajout | A15, A16 | Le répertoire Sirene ne donne pas de code utilisable : l’éditeur le contrôle, et aucun courrier ne part avant. |
| `VC6-cabinet-resilie` · Vérification du cabinet · résilié | Ajout | A15, A18 | La ligne « Cabinet actif » passe en rouge et dit ce que cela change. |
| `VC6-cabinet-revoque` · Vérification du cabinet · révoqué | Ajout | A15, A18 | La ligne « Cabinet actif » passe en rouge et dit ce que cela change. |
| `VC6-cabinet-suspendu` · Vérification du cabinet · suspendu | Ajout | A15, A18 | La ligne « Cabinet actif » passe en rouge et dit ce que cela change. |
| `VC7-membre-a-declarer` · Vérification du cabinet · membre, inscription à déclarer | Ajout | A17, A19, Q17 | Dans l’état « À déclarer », le membre du cabinet ne voit pas « Déclarer l’inscription ». |
| `VC7-membre-verifiee` · Vérification du cabinet · membre du cabinet | Ajout | A15, A19, Q17 | Un membre du cabinet (Paul R., chef de mission) lit les trois cartes ; une ligne grise dit que le propriétaire mène la vérification. |

### Vérification de la société (7 bis.3)

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `VS1-verification-administrateur-attente` · Vérification de la société · administrateur · en attente du code | Ajout | A20, Q17 | La page V2 du module 2, vue par un administrateur de la société (« en attente du code ») : la chronologie et l’état restent ; les gestes disparaissent ; une ligne grise le dit. |
| `VS1-verification-administrateur-courrier-epuise` · Vérification de la société · administrateur · dernier courrier envoyé | Ajout | A20, Q17 | La page V6 du module 2, vue par un administrateur de la société (« dernier courrier envoyé ») : la chronologie et l’état restent ; les gestes disparaissent ; une ligne grise le dit. |
| `VS1-verification-administrateur-expire-bientot` · Vérification de la société · administrateur · code qui expire bientôt | Ajout | A20, Q17 | La page V4 du module 2, vue par un administrateur de la société (« code qui expire bientôt ») : la chronologie et l’état restent ; les gestes disparaissent ; une ligne grise le dit. |
| `VS1-verification-administrateur-piece-deposee` · Vérification de la société · administrateur · pièces déposées | Ajout | A20, Q17 | La page V8 du module 2, vue par un administrateur de la société (« pièces déposées ») : la chronologie et l’état restent ; les gestes disparaissent ; une ligne grise le dit. |
| `VS1-verification-administrateur-valide` · Vérification de la société · administrateur · validée | Ajout | A20, Q17 | La page V3 du module 2, vue par un administrateur de la société (« validée ») : la chronologie et l’état restent ; les gestes disparaissent ; une ligne grise le dit. |
| `VS2-verification-invitation-cabinet` · Vérification de la société · validée par l’invitation d’un cabinet | Ajout | A21 | La page V3 du module 2 pour une société inscrite par le lien d’invitation de son cabinet : une autre chronologie, sans courrier ni code. |
| `VS3-verification-propriete-transmise` · Vérification de la société · propriété transmise | Ajout | A22 | La page V3 du module 2 vue par le nouveau propriétaire : la chronologie reste, le code saisi garde le nom de l’ancien propriétaire, une ligne s’ajoute. |

## Couverture de A5 à A22 et de F1 à F9

| Repère | Où il est dessiné |
|---|---|
| A5 | PR3-reconnaitre (fenêtre), PR3-reconnaitre-bulle, trois refus : -refus-vide, -refus-long, -refus-deja-pris |
| A6 | PR1 (propriétaire, responsable, administrateur), PR1-bulle (bulle ouverte) |
| A7 | PR1-proprietaire (3), PR1-responsable (2), PR1-administrateur (aucune carte), PR1-vide |
| A8 | PR1 (pastille d’état, « Dernière connexion », « Retiré le … par … »), PR2 en téléphone |
| A9 | PR4-retirer, PR4-retirer-ce-navigateur, PR4-retirer-deja-retire |
| A10 | PR5-lecture-seule-suspendu, PR5-lecture-seule-cede |
| A11 | rien de visible : non dessiné |
| A12 | rien de visible : non dessiné |
| A13 | PR6-postes-reconnus-etablissement-cabinet (Nouvel écran) |
| A14 | VC3-courrier-attente, VC3-courrier-epuise |
| A15 | VC2, VC3, VC4, VC5, VC6, VC7 (les quatre conditions) |
| A16 | VC2, VC3-courrier-attente, VC4-ordre-a-reverifier, VC5-code-en-attente |
| A17 | VC2, VC4 (à déclarer, déclarer, en attente, introuvable, radiée, à revérifier), VC7-membre-a-declarer |
| A18 | VC6-cabinet-suspendu, -resilie, -revoque |
| A19 | VC7-membre-verifiee, VC7-membre-a-declarer |
| A20 | VS1-verification-administrateur-attente, -valide, -expire-bientot, -courrier-epuise, -piece-deposee |
| A21 | VS2-verification-invitation-cabinet |
| A22 | VS3-verification-propriete-transmise |
| F1, F2, F3 | PR2-postes-reconnus-telephone-v2 |
| F4, F6, F7, F8, F9 | VC1-verification-cabinet-v2 (cadres en tirets) |
| F5 | VC1 laisse la phrase telle qu’elle est ; A15 la remplace (VC2 et suivantes) |
| D8, D9 (R38, R39) | R38 dans PR1, PR3 (pastille « Retiré d’office », témoin de 13 mois) ; R39 dans VC1, VC2, VC4 (« Vérifiée … par l’éditeur, sur l’annuaire de l’Ordre » ou « … sur l’attestation du conseil régional », déclaration à l’Ordre) |

## Choix par défaut dessinés (Q12 à Q17)

| Question | Choix a dessiné | Écrans qu’elle change |
|---|---|---|
| **Q12** · Retirer un poste : sessions ouvertes sur lui | le retrait ferme, dans la même transaction, toutes les sessions ouvertes depuis ce poste, sauf celle de qui retire (ligne dans la fenêtre « Retirer ») | `PR4-retirer`, `PR4-retirer-ce-navigateur`, `PR4-retirer-deja-retire` |
| **Q13** · Reconnaître et retirer en lecture seule | « Retirer » toujours permis ; « Reconnaître ce navigateur » refusé dans un établissement cédé ou fermé pour cessation | `PR5-lecture-seule-cede`, `PR5-lecture-seule-suspendu` |
| **Q14** · Un administrateur et les postes reconnus | l’administrateur autorisé à nommer et retirer les responsables ouvre la page et reconnaît ou retire les postes de sa portée | `PR1-postes-reconnus-administrateur` |
| **Q15** · Premier mot de passe égal à l’identifiant | l’identifiant ne sert qu’une fois ; la carte A7 ne compte que les comptes jamais connectés | `PR1-postes-reconnus-proprietaire`, `PR1-postes-reconnus-responsable`, `PR1-postes-reconnus-vide` |
| **Q16** · Revérifier un cabinet déjà vérifié | une fois par an ; la carte montre « Relu le … » et « Revérifiée le … » | `VC2-verification-cabinet-verifiee` |
| **Q17** · Les gestes de la vérification | la page est en lecture pour tout administrateur et tout membre du cabinet ; les gestes sont au propriétaire seul | `VC3-courrier-attente`, `VC3-courrier-epuise`, `VC4-declarer`, `VC4-ordre-a-declarer`, `VC4-ordre-en-attente`, `VC4-ordre-introuvable`, `VC7-membre-a-declarer`, `VC7-membre-verifiee`, `VS1-verification-administrateur-attente`, `VS1-verification-administrateur-courrier-epuise`, `VS1-verification-administrateur-expire-bientot`, `VS1-verification-administrateur-piece-deposee`, `VS1-verification-administrateur-valide` |

## Ce qui n’est pas dessiné, et pourquoi

- **A11** (journal d’audit) et **A12** (isolation, tests) : l’étude dit « rien ne change à l’écran » et « rien de visible ».
- **Page « Page introuvable. »** d’un poste d’un autre établissement (A12) : écran existant de la maquette, non redessiné.
- **Q16, écart à la revérification** : l’alerte au propriétaire et à l’éditeur n’est décrite par aucun texte de l’étude ; non dessinée.
- **V5 et V7** (fenêtres « Nouveau courrier » et « Dépôt de pièces ») pour un administrateur : il n’a pas les boutons qui les ouvrent (A20).
- **Liste complète des conseils régionaux** (fenêtre « Déclarer l’inscription », VC4-declarer) : la liste déroulante ne montre que la valeur choisie ; l’étude ne donne pas la liste.
- **Page « Cookies et traceurs »** (D8, partie 9 du cahier) : hors de la partie 2.
- **Le texte de la bulle « i » (A6) pour un établissement de cabinet** : ni l’étude ni les règles ne l’écrivent ; PR6 n’en a pas.
- **Le menu d’un établissement de cabinet** : l’étude ne dit pas ce qu’il garde ; PR6 montre le menu d’un établissement ordinaire.

## Ce qui reste pour l’étude de la partie 13

- **F5** : `ETAPES_CAB.activite` (« Faire contrôler votre code d’activité 69.20Z ») et `TEXTE_NON_VERIFIE` (`app-cabr.js`) ne citent que 69.20Z, sans 69.20Y ni « actif ». Rien n’est dessiné pour ces textes hors de l’écran de la vérification.
- **F8** : « Membres du cabinet » à la place de « Collaborateurs » est corrigé sur VC1 seulement ; les autres écrans de l’espace du cabinet portent ce mot dans leur menu (et « Collaborateurs et droits » dans la section « Cabinet »). À décider avec la partie 13, qui porte ces écrans. Les pages VC2 à VC7 gardent donc « Collaborateurs » pour rester identiques à leur départ.
- **F9** : « Vérifiée … par l’éditeur, sur l’annuaire de l’Ordre » est dessiné ; la donnée `VERIF_CAB.voie` et les autres écrans qui la citent restent à la partie 13.

## Choix de présentation et points de doute

- **Claire D. est le propriétaire du cabinet** dans la maquette (`PROPRIETAIRE_CAB = 'claire'`) ; l’étude l’appelle « membre ». Les pages du propriétaire (VC1 à VC6, PR6) utilisent son compte ; VC7 montre un vrai membre, Paul R.
- **A14** : les composants de V2 (chronologie du courrier, saisie du code, destinataire, nouveau courrier, dépôt de pièces) sont repris dans l’aspect de l’écran du cabinet (cartes « fi-sec »), non dans celui des cartes du module 2.
- **A15** : la ligne « En attendant, vous créez et travaillez vos dossiers non liés. » est affichée aussi avant la validation ; elle peut contredire `cabinets.md` (« validé » crée…). À vérifier.
- **A20** : le bouton « Revérifier auprès de l’INSEE » de V2 reste pour l’administrateur : ni A20 ni Q17 ne le citent parmi les gestes du propriétaire. À trancher. Le bandeau vert « Pièce déposée : l’éditeur est prévenu. » de V8 suit le geste du propriétaire : il n’est pas montré à l’administrateur. L’en-tête de l’administrateur dit « Administrateur · <nom de la société> » sans la forme juridique, pour tenir dans l’en-tête.
- **F3** : les images P1 et P9 du module 2b disent « Ce poste » et « Poste de la caisse » ; PR2 prend « Ce navigateur » comme l’étude le propose. À aligner plus tard ; non touché ici.
- **Pastilles** : sur ces images, le texte des pastilles vertes (« Actif », « Fait », « Possible ») et orange (« En attente ») est assombri, car celui de la maquette unique donne 3,15 et 3,07 contre 4,5 attendus (jetons du module 1). À reporter dans le code.
- **Mode sombre** (pages PR et VC ; les pages VS gardent le rendu des images du module 2, où ces règles ne changent rien) : la maquette unique pose `data-theme="dark"` par script, et une partie de ses règles de composants n’existe que sous cet attribut. `module-2c.css` les reprend pour le réglage du système, afin que les pages sombres montrent ce que la maquette montre en sombre.
- **Contrastes hérités de la maquette** (non modifiés, pour rester identiques à leur départ) : bouton principal bleu ou violet, blanc sur fond, 4,10 contre 4,5 (« Valider », « Déclarer », « Déclarer l’inscription ») ; libellé « Proposé · cahier des charges » du menu du cabinet, 3,05 ; lien « Parcourir », 3,92 à 4,03 ; bouton « i » de la bulle en sombre, 2,45 ; lien « Retirer » en clair. Texte coupé d’un point de suspension dans l’en-tête de la maquette (« Responsable de l’établissement Lyon… », « Administrateur · Mobile Express… ») et dans le nom de l’établissement : c’est le comportement de la maquette.
- **Cellule « Retiré — »** d’une carte de poste sur téléphone : un peu plus haute que les autres, car la maquette utilise la classe `.ph` (en-tête de page) pour le tiret. Hérité du départ.
- **Bulle « i » ouverte** (PR1-bulle, PR3-reconnaitre-bulle) : elle s’ouvre vers la gauche et cache une partie de la page, ce qu’une bulle ouverte fait.
- **Le mot « magasin »** apparaît dans l’annotation de PR2 (citation de l’image acceptée à corriger, F1), jamais dans l’écran.

## Textes écrits en plus (à relire)

Les textes entre guillemets des écrans sont ceux de l’étude `etudes/partie-02.md` (7 bis) ou de la maquette. Écrits en plus :

- A7 : « <n> comptes de l’établissement ont encore leur identifiant pour mot de passe : ils ne s’ouvrent que sur un poste reconnu. » (une seule forme dessinée : au pluriel).
- A10 : le bandeau « Cet établissement est suspendu : il est en lecture seule… » est écrit sur le modèle de « cédé » et « fermé ».
- A6 et Q14 : le texte de la bulle « i » pour un administrateur autorisé (« Seuls le propriétaire, les responsables … et les administrateurs autorisés à nommer et retirer les responsables reconnaissent et retirent un poste. »).
- A15 : « Votre cabinet n’est pas encore validé : le courrier recommandé part une fois son code d’activité contrôlé. » (VC5) ; « Votre inscription au tableau de l’Ordre n’est pas encore déclarée. » (VC4).
- A21 : le titre de la carte « Votre courrier » devient « Votre inscription » (il n’y a pas de courrier) ; les deux lignes sont écrites « Invitation de Cabinet Exemple reçue » (01/12/2027) et « Société inscrite et validée par l’invitation » (02/12/2027 à 14:05) : la date est sur la ligne du dessous, comme dans V3.
- A22 : « Propriété transmise à C. Marchand » (09/12/2027).
- A20 : « Seul le propriétaire mène la vérification. » (texte de l’étude) ; A13 : le sous-titre (texte de l’étude).

## Contrôles faits

- Les 41 pages ont été ouvertes en clair et en sombre, à 1 280 et à 390 px : pas de défilement de côté, pas d’élément hors de l’écran, aucune requête extérieure, police Inter chargée.
- Un contrôle de contraste des textes a été fait ; les écarts restants sont ceux de la maquette (voir ci-dessus).
- Le SIREN de chaque écran a été vérifié par le calcul de la clé de Luhn (voir plus haut).
- Quelques captures de chaque famille ont été relues à l’œil : annotation, cadres, cartes de téléphone, fenêtres, mode sombre.


## Balayage des données du 14/12/2026

- Gardé volontairement · le code 69.20Z (NAF rév. 2) reste dans 1 page, parce qu’elle montre exprès un code NAF rév. 2 (le répertoire en donne encore un, ou la règle cite « 69.20Y ou 69.20Z ») : VC1-verification-cabinet-v2.
- Bande · les quatre lignes F6 (VC1, VC1 v2, index, ce fichier) qui citaient en exemple un SIREN à la clé fausse sans le numéro de la table sont réécrites sans le numéro : le remplacer par un SIREN valide aurait fait dire à la ligne que ce numéro-là échoue au contrôle de la clé.
- Images · 1 page recapturée sur 1 modifiée (4 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : VC1-verification-cabinet-v2.
