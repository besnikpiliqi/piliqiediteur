# Vérification de l'intégration de la vague A (W29a à W29j et W27i) dans la maquette cliquable, version 22

Vérification indépendante, première passe. Rien n'a été corrigé, commité, poussé ni publié. Mes essais, scripts et sorties sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/`.

Verdict : **aucun défaut bloquant**. Neuf défauts non bloquants sont relevés plus bas, pour le coordinateur. Deux critères ne sont pas tenus tels qu'ils sont écrits :
- `controle-restauration.py` donne 2 165 écarts au lieu de 0. La version 21 en avait déjà 1 736, et aucune décision n'est perdue ;
- à Rennes, 9 cibles « MTR » sur 24 mènent à Rennes. Les 15 autres et « Caisse » sont « à dessiner », et aucune ne mène à Montreuil.

La frise d'inscription mêle aussi 5 et 6 étapes jusqu'à la vague C.

État vérifié :
- maquette : `/tmp/claude-0/s/776445562285/scratchpad/maquette`, HEAD 28b7ae5c, aucun fichier suivi modifié ;
- moteur : `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur` ;
- maquette assemblée : `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout` ;
- vague A : 224 pages changées et 16 retirées (liste : `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/pages-vague-a.txt`).

## 1. Porte `porte-lot-w29.py`

Relancée avec `flock` sur le verrou de la porte. Sortie : `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/o-porte-lot-w29.txt`.

- Résultat : A à E 0, F 0, G 0, TOTAL 0, code 0.
- L'empreinte de la porte est inchangée (c23c0350…).
- Ma copie des empreintes est identique à l'officielle.

**Réserve sur la section G.** G construit la liste des clés retirées à partir des `sources.json` du moteur actuel, qui n'en contiennent plus aucune ; la sauvegarde de la version 21 en contenait 6. G passe donc à vide.

J'ai fait le contrôle moi-même (`/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/scripts/g_retirees.py` et `g_classer.py`, sorties `o-g-retirees.txt` et `o-g-classer.txt`) :
- aucune décision, aucune `cible`, aucun `_reliure`, aucun `_global` et aucune page HTML ne mène à une page retirée ;
- les seules mentions restantes sont des listes `candidats_hors` périmées (354 dans `inventaire.json`, 354 dans `liens-entre-parties.json`) et une entrée `pages_retirees` dans la partie 22. Elles sont sans effet sur les liens.

## 2. `controle-restauration.py`

Le résultat est **2 165 écarts, et non 0**. Mais la version 21 en avait déjà 1 736 avant toute modification, ce que l'intégrateur dit lui-même dans `integration-v22.md` :
- 312 entrées W25, les mêmes qu'en version 21 ;
- 10 558 pareilles (10 987 en version 21).

L'outil compare les décisions par leur index : il ne peut pas tomber à 0 quand une page change d'éléments. J'ai donc fait deux contrôles de plus :

1. `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/scripts/restauration_diff.py` applique la même logique au moteur sauvegardé de la version 21 et au moteur actuel (sortie `o-restauration-diff.txt`, `restauration-diff.json`) :
   - 429 écarts nouveaux, et aucun écart de la version 21 disparu ;
   - les 429 tombent tous sur les 96 pages dont les éléments ont changé, ou sur des pages retirées (B-cocher-je-vends, C1, C2).
2. `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/scripts/decisions_alignees.py` aligne les deux `inventaire.json` par difflib : d'abord sur (zone, libellé, balise, href, data-r, data-a), puis sur (zone, libellé, balise) dans chaque bloc. Sortie : `o-decisions-alignees.txt`.
   - 39 451 décisions pareilles et 669 pareilles avec un index décalé ;
   - 55 sur des pages retirées, 31 remplacées par une entrée W29, 140 nouvelles, toutes marquées W29 ;
   - 14 éléments disparus avec leur bloc retiré :
     - le bloc « Vous ne vendez pas ici / Équipe » sur A-modification, C3, les pages decocher-* et N9.12 (deux fois) ;
     - l'interrupteur de B-equipe ;
     - le troisième « Modifier » de L3 ;
     - le « Modifier » de A-creation-etape-4 qui menait à l'étape 3, retirée ;
     - les anciennes entrées du menu de F6.10, page redessinée pour R. Diallo, vendeur.
   - Les « PERDUE 3 / CHANGÉE 5 » sur les pages L3 viennent de libellés « Modifier » identiques. Vérifié à la main :
     - avant : n° 1 → A3, n° 2 → L1, n° 3 → L2 ;
     - après : n° 1 → A3, n° 2 → L1.
     C'est juste.
   - Règles changées : « continuer » de la partie 08 → 1:A-creation-etape-4 ; « continuer » de la partie 2 → L3-lien-confirmation ; la règle « voir les établissements » est retirée.

**Aucune décision n'est perdue sans une raison de la vague A.**

## 3. Essais

Ce sont des copies des essais, sur le port 8791 : `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/essais/`. Sortie générale : `o-essais.txt`.

- **essai-tout** : code 0, aucune erreur.
- **fenêtres** : code 0, aucune erreur, sur 1 041 pages à fenêtre.
- **échantillon** : 104 sortes, 380 essais.
- **menu** : code 0, 0 erreur JS.
  - 18 pages ont un « ⋯ », comme en version 21.
  - 8 délais dépassés sur « ⋯ », les **mêmes 8 pages qu'en version 21** :
    - 04:E4.3-fiche-client-reprendre-l-identite ;
    - 04:N4.7-importer-des-clients-apercu, -fichier, -fichier-refuse et -resultat ;
    - 19:E19.11-clients-fichier, -autre-entreprise et -resultat.
- **gestes** : code 0, réagit 181, rien 118, introuvable 81, erreur 0 (version 21 : 178 / 118 / 84 / 0).
  - Élément par élément, seuls 4 changent. Les interrupteurs de 1:A-creation-etape-3 (retirée) et de 1:B-autorisations-observateur, -vendeur et -vendeur-occasion sortent de l'échantillon.
  - Ils sont remplacés par 4 interrupteurs « Capital variable » des parties 13 (N13.2, N13.3, R13.5), qui réagissent.
  - Mon résultat est identique, octet pour octet, à `maquette-cliquable/reagir/essai-gestes.json` de l'intégrateur.
- **entête** : code 0, 0 erreur JS.
- **liens du voile** : 260 sur 66 pages, 0 vers une page absente.
  - essai.html : 266 liens essayés, 0 erreur ;
  - page.html : 266 liens essayés, 0 erreur.
- **publie-tout inchangé pendant les essais.** Les empreintes de manifeste.json, fichiers.json, essai.html et page.html sont revérifiées à la fin.
- Le serveur et les navigateurs que j'ai lancés sont arrêtés.

## 4. Maquette assemblée

### 4.1 Pages retirées, liens W29, boutons retirés

Script : `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/scripts/liens.py`, sortie `o-liens.txt`.

- Aucune mention des 16 pages retirées ni de leurs images dans les données publiées.
- 16 liens de `W29-liens.json` sur 16 mènent à leur nouvelle cible. Cinq cibles des parties 08 et 12 sont marquées « Autre exemple ».
- Les boutons retirés ont disparu : le troisième « Modifier » de L3 est introuvable dans le navigateur (parcours P28).
- Aucun lien ne mène à une page retirée.

### 4.2 Rennes

La page vérifiée est le tableau de bord `09-exemples:N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me`. Elle a 24 cibles « MTR » :
- 9 mènent à des pages de Rennes, marquées « Autre exemple » : E8.3, E8.2, E8.4 (cinq fois, dont « FAC-RRN-2027-000391 ») et X9.8 (deux fois) ;
- 15 sont « à dessiner » ;
- **aucune ne mène à Montreuil**.

Le raccourci « Caisse » est « à dessiner », au menu comme dans le contenu. Aucune page de caisse de Rennes, de liste de devis de Rennes ni de stock bas de Rennes n'existe ; l'intégrateur les range dans les écrans à dessiner. Comme en version 21, les entrées du menu de Rennes mènent aux pages de Montreuil de S. Haddad (règle 7 du moteur).

### 4.3 « Caisse » du propriétaire

87 boutons sont « à dessiner » :
- dans le contenu : Montreuil 3, Nantes 1, Rennes 1 ;
- au menu : Fort-de-France 1, Lyon 17, Montreuil 55, Nantes 5, Rennes 2, Vincennes 3 ;
- « Ma caisse » : 1.

Les seules pages avec `t:caisse` active et un propriétaire sont les 4 pages E6.13 « Les caisses de la société », au niveau de la société. Aucune caisse d'établissement d'un propriétaire n'est dessinée, donc « à dessiner » est cohérent. C'est une décision de Claude écrite dans `integration-v22.md`.

### 4.4 Fraîcheur des pages publiées

Script : `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/scripts/fraicheur.py`, sortie `o-fraicheur.txt`.

- 152 des 154 pages publiées de la vague A sont à jour.
- Les 2 « KO » (1:A-modification, 1:C3-refus-activite-utilisee) sont de faux positifs. Vu à la main : ni « Vous ne vendez pas ici » ni « Je vends moi-même », et la nouvelle annotation est présente.
- 70 pages ne sont reliées à aucune entrée de la maquette :
  - 4 pages d'index ;
  - 36 originaux, publiés par leur copie 1d modifiée ;
  - images-remises-p1-p2, ses copies 1d et SP3, qui ne sont dans aucune partie, ni en version 21 ni en version 22.
- 131 262 liens internes : tous mènent à une page du manifeste, hors les 3 670 liens `essai-retour` standard vers index.html.

### 4.5 Parcours dans le navigateur

42 parcours Playwright, avec `chromium.launch()` sans option. Le serveur est le mien, sur le port 8792.

Fichiers, dans `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/parcours/` :
- `parcours.js` et `parcours.json` ;
- sorties `o-parcours.txt`, `o-parcours-detail.txt` et `parcours-resultats.json`.

Comment les parcours commencent :
- chacun choisit d'abord son rôle dans « Qui regarde » ;
- 20 continuent ensuite par de vrais clics, au menu ou dans le contenu ;
- 22 ouvrent leur première page par « Tous les écrans », puis cliquent dans la page : P08 à P11, P15, P23 à P31, P33 à P37 et P39 à P41. Ces pages n'ont pas de chemin court depuis le rôle choisi ;
- P17 a un « Redonner l'accès » caché dans un menu « ⋯ » : le script le clique lui-même, et le parcours le dit.

Les vérifications portent sur la page d'arrivée de chaque parcours, et non sur les pages intermédiaires. Pour toutes les pages publiées, ce sont les sections 4.4 et 4.6 qui font foi (`fraicheur.py`, `restes_texte.py`).

**Résultat : 41 parcours sans défaut, 1 avec défaut (P25, voir 4.6).**

Le premier passage en avait 15 avec défaut. Presque tous venaient de mon script :
- la frise était lue dans `innerText` ;
- la zone principale excluait l'en-tête des pages ;
- la casse de « Tous les droits » n'était pas ignorée ;
- des liens cachés étaient comptés comme des défauts.

J'ai corrigé ces lectures. Une vérification a été assouplie : un clic sur un lien caché n'est plus compté comme un défaut quand le lien mène à la bonne page (P17). J'ai aussi changé les chemins de P14, P15, P24, P33, P39 et P40, puis tout relancé.

Ce que je vois :

- **« Caisse » en tête de « Ventes »** (P01 à P11, P39 à P42) :
  - le menu de S. Haddad, propriétaire à Montreuil, se lit « Ventes : Caisse, Clients, Devis, Factures » ;
  - un clic sur « Caisse », au menu ou en raccourci, montre la bulle « Cet écran n'est pas encore dessiné. » ;
  - capture vue : le menu de référence le dit, sans « Je vends moi-même ici ».
- **Rennes** (P08 à P11) :
  - l'en-tête « RR Rennes · Rénovation MOBILE EXPRESS · RRN » est présent ;
  - « Nouvelle facture » mène à 08:E8.3, avec l'en-tête de Rennes, marquée « Autre exemple » ;
  - « Voir les factures à encaisser » mène à 08:E8.4, de Rennes ;
  - « Caisse » est à dessiner ;
  - capture vue : le tableau de bord de Rennes et ses raccourcis.
- **Vente sans « Je vends moi-même ici »** (P01 à P07, P12 à P18, P22, P35 à P42) : aucune mention sur les pages d'arrivée.
  - P14 : l'équipe de l'établissement montre la carte du propriétaire « Tous les droits », sans case ni interrupteur (capture vue).
  - P15 : A-modification n'a plus de bloc « Votre vente ».
  - P18 : la fiche de ticket F6.10, vue par R. Diallo, vendeur, n'a pas « Avoirs : créer ».
- **Création d'un établissement en 3 étapes** (P19 à P23) :
  - A-creation affiche « Étape 2 sur 3 », et « Continuer » mène à A-creation-etape-4 « Étape 3 sur 3 » ;
  - « Retour » ramène à l'étape 2 ;
  - le premier « Modifier » mène à A-creation-etape-1 « Étape 1 sur 3 » ;
  - « Continuer » de E12.6 mène au récapitulatif ;
  - E8.8 affiche « Étape 2 sur 3 », sans « Votre vente ».
- **Inscription d'une société en 5 étapes** (P24 à P31, puis 4.5 bis) :
  - A2 « Étape 2 sur 5 », L1 « Étape 4 sur 5 », L3 « Étape 5 sur 5 » ;
  - « Continuer », « Retour » et les deux « Modifier » mènent où il faut, et le troisième « Modifier » a disparu ;
  - « Confirmer et envoyer le courrier recommandé » mène à V1 ;
  - les pages 2b (avertissement, adresse introuvable) mènent à la confirmation ou aux établissements ;
  - capture vue : la frise « Activité, Entreprise, Propriétaire, Établissements, Confirmation ».
  - A3-inscription-proprietaire reste à « Étape 3 sur 6 », avec « Votre vente » (voir 4.6). Le premier « Modifier » de L3 y mène aussi (P28).
- **E-reporting par journée** (P04, P32 à P34) :
  - présent sur N17.10 du propriétaire J. Masson ;
  - présent sur E3.12 : c'est la page du propriétaire N. Lebrun, ouverte depuis le rôle de Claire D., cabinet, et non une vue du cabinet ;
  - présent sur F10.12 ;
  - pas de « à partir des Z de caisse » sur ces trois pages ;
  - capture vue de N17.10 : « E-reporting des ventes aux particuliers (novembre) · Transmis automatiquement par la plateforme agréée à partir des ventes de chaque journée ».
- **Transmission de la propriété** (P35 à P38) :
  - T1 « Refuser la proposition » mène à T2 ;
  - « Accepter la propriété » mène à T3, marquée « Autre exemple » ;
  - T7 (caisse ouverte) s'affiche ;
  - depuis l'administratrice, « Voir » puis « Transmettre la propriété » mènent à N4.13 ;
  - capture vue de T1 (L. Fontaine) : « vous aurez tous les droits dans la société et dans chacun de ses établissements, vente comprise », boutons « Refuser la proposition » et « Accepter la propriété ».
- **Facture reçue refusée** (P07, P39 à P42) :
  - N9.4 « Refuser » ouvre la fenêtre de refus ;
  - les pages « refusée », « refuser sans motif » et « refuser en double » (X9.7) s'affichent, et X9.7 s'atteint par « Factures d'achat » puis « Refuser » ;
  - capture vue de la fenêtre N9.4-refuser-la-facture : motif tiré de la liste officielle, précision facultative, code d'authentification, « Annuler » et « Refuser la facture ».

Les captures de N17.10, de T1 et de la fenêtre de refus viennent d'un second script (4.5 bis). Toutes les captures ont été lues, puis effacées.

### 4.5 bis Inscription d'un bout à l'autre

`/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/parcours/suite/suite.js`, sur le port 8793. Sorties : `o-suite-inscription.txt`, `suite-inscription.json`, `o-suite-captures.txt`. Analyse des liens : `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/scripts/inscription.py`, `inscription2.py` et `inscription3.py`, sorties `o-inscription.txt`, `o-inscription2.txt` et `o-inscription3.txt`.

Le parcours part de « Qui regarde » avec le rôle v2 et avance par de vrais clics, sans retour en arrière. Il passe par « Tous les écrans » seulement là où aucun bouton ne mène à l'écran suivant.

| Geste | Page atteinte | Frise |
|---|---|---|
| Qui regarde → v2 | 2:A1-inscription-type | Étape 1 sur 6, « Votre vente » |
| « Continuer » (rien choisi) | 2:A1-inscription-type-refus | Étape 1 sur 6 |
| Tous les écrans (aucun bouton n'y mène) | 2:A1-inscription-type-choisi | Étape 1 sur 6, « Votre vente » |
| « Continuer » | 2:A2-inscription-siren | Étape 2 sur 5 |
| « Continuer » | 2:A3-inscription-proprietaire | **Étape 3 sur 6, « Votre vente »** |
| « Recevoir le lien d'inscription » | 2:A4-inscription-envoyee | aucune frise |
| Tous les écrans (aucun bouton n'y mène) | 2b:EM01-lien-inscription | aucune frise |
| « Continuer mon inscription » | 2:L1-lien-etablissements | Étape 4 sur 5 |
| « Continuer » | 2:L3-lien-confirmation | Étape 5 sur 5 |
| « Confirmer et envoyer le courrier recommandé » | 2:V1-premieres-etapes | aucune frise |

Résultats :
- 0 erreur JS, aucun lien cassé, aucun lien vers une page retirée.
- Les deux sauts par « Tous les écrans » existaient déjà avant la vague A (`sauvegardes-moteur/vague-a/liens-effectifs-avant.json`, identique sur ces pages). Le choix d'un type sur A1 est un geste d'affichage, et aucune page ne mène à l'e-mail EM01.
- Sur L3, le texte « Votre vente » est seulement dans l'annotation cachée de la maquette (« la frise passe de 6 à 5 étapes »), et non à l'écran.

`2b:A3-inscription-proprietaire-v2` est dans le manifeste. Elle montre « Étape 3 sur 5 », sans « Votre vente ». « Recevoir le lien d'inscription » y mène à 2:A4-inscription-envoyee, et « Retour » à 2:A2-inscription-siren. Une seule page y mène : 2b:A2-diffusion-partielle-v2.

Huit liens mènent encore à l'ancienne 2:A3-inscription-proprietaire, à 6 étapes :

| Page | Bouton |
|---|---|
| 2:A2-inscription-siren | « Continuer » |
| 2:A2-inscription-cabinet | « Continuer » |
| 2:A2-diffusion-partielle | « Continuer » |
| 2:A4-inscription-envoyee | « recommencez la demande » |
| 2:L3-lien-confirmation | « Modifier » |
| 2:L3-lien-case-non-cochee | « Modifier » |
| 2:L3-lien-trop-de-courriers | « Modifier » |
| 2b:L3-lien-adresse-introuvable | « Modifier » |

### 4.6 Anciens textes encore visibles, prévus pour les vagues B et C

Script : `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/scripts/restes_texte.py`, sortie `o-restes-texte.txt`. Chaque page est rangée d'après `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/recouvrements.tsv` et la liste `renvoyees_a_la_vague_c` de W27i.

| Ce qui reste | Pages publiées | Vague prévue |
|---|---|---|
| Frise en 6 étapes avec « Votre vente » | 2:A1-inscription-type, -choisi, -refus ; A2-inscription-cabinet ; A2-cabinet-code ; A3-inscription-proprietaire | C (W28) |
| « Je vends moi-même ici : cochée », 4 étapes | E24.5-creation-derniere-etape-apres-la-validation | B |
| « à partir des Z de caisse » | E3.13 ; F3.15 ; N17.10 expert-comptable déclaré (trois pages) ; F18.8-N17.10 | C |

Ce ne sont pas des défauts de l'intégration. Mais sur le parcours d'inscription, la frise change de longueur d'une étape à l'autre jusqu'à la vague C :
- A1 « 1 sur 6 » ;
- A2 « 2 sur 5 » ;
- A3 « 3 sur 6 » ;
- L1 « 4 sur 5 » ;
- L3 « 5 sur 5 ».

### 4.7 Pages sans chemin

Quelques pages de la vague A n'ont aucun chemin de clic depuis un rôle, par exemple E8.8-creation-premier-hebergement, F10.12, L1-lien-avertissement-v2 et F8.2. C'était déjà le cas en version 21, sans décision entrante. Elles s'ouvrent par « Tous les écrans ».

## 5. Listes de publication

- `etat-publie-publie-tout.json` est égal à sa sauvegarde. Il ne suit que le manifeste, les données et les styles.
- publie-tout a 202 fichiers, dont 41 changés ou nouveaux par rapport à l'état publié.
- `a-publier-v22.json` liste 38 fichiers, sans doublon. Les deux moitiés sont disjointes et leur union est la liste :
  - moitié 1 : 27 fichiers, 23,02 Mo ;
  - moitié 2 : 11 fichiers, 24,57 Mo, qui finit par `manifeste.json`.
  Chacune est sous 60 Mo.
- essai.html, fichiers.json et page.html ne sont pas listés, comme dans les listes des versions 20 et 21 ; page.html se publie comme page avec la dernière liste.
- 57 anciennes feuilles de style restent en ligne sans être lues. C'est sans effet.

**Conforme.**

## 6. Liste à commiter

- Le worktree `/tmp/claude-0/s/776445562285/scratchpad/maquette` est à HEAD 28b7ae5c, sans aucun fichier suivi modifié.
- Les fichiers non suivis sont antérieurs ou appartiennent à d'autres travaux.
- `a-commiter-integration.txt` est vide (0 octet), ce qui est exact : l'intégration ne change aucun fichier de la maquette.
- Il ne liste donc aucun fichier interdit.
- Aucun dossier `avant-integration/` n'existe, ce qui est cohérent avec cela.

**Conforme.**

## 7. Écritures hors des dossiers permis

Script : `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-1/scripts/sauvegardes.py`, sortie `o-sauvegardes.txt`.

- Rien n'a été écrit après 08:48 dans plan-parties, historique, notes ni regles-w30.
- `/home/user/piliqiediteur` est propre.
- Aucun fichier depart-*, m01.js, piliqi-demo.html, maquette-et-cahier/maquette/ ni aucun cahier n'a changé.
- 237 fichiers du moteur ont changé, chacun avec sa copie dans `sauvegardes-moteur/vague-a/`, hors les lots WB* de la vague B et les nouveaux fichiers a-publier. Aucun outil `.py` du moteur n'a changé.
- Neuf scripts de l'intégrateur sont restés à la racine du scratchpad (rennes.py, pages_touchees.py, idem.py, diff_w20.py, restaurer.py, diff_dec.py, etat_caisse.py, chercher_pages.py, caisses.py, de 08:48 à 09:07). La racine n'est pas un dossier interdit, mais ce rangement n'est pas soigné.

## Défauts relevés

Aucun n'est bloquant. Deux critères de la consigne ne sont pas tenus tels qu'ils sont écrits : les défauts 1 et 2.

1. **`controle-restauration.py` à 2 165 écarts au lieu de 0.**
   - Constat : 1 736 écarts existaient déjà en version 21. L'outil compare par index, donc il ne peut pas tomber à 0 après un décalage. Aucune décision n'est perdue (voir la section 2).
   - Proposition : faire aligner l'outil par libellé (zone, libellé, balise), comme mon script `decisions_alignees.py`. Le critère « 0 écart » reste le même.
2. **Rennes : 9 cibles « MTR » sur 24 mènent à Rennes, et non 24.**
   - Constat : les 15 autres et le raccourci « Caisse » sont « à dessiner », faute d'écran de Rennes (caisse, liste des devis, stock bas, fiches des tickets). Aucune ne mène à Montreuil (section 4.2).
   - Ce n'est pas bloquant : ces écrans n'existent pas, et la vérification ne doit pas les dessiner.
   - Proposition : dessiner ces écrans de Rennes dans une vague suivante, ou accepter « à dessiner ».
3. **Frise d'inscription mêlée, 5 et 6 étapes, jusqu'à la vague C.**
   - Constat : A1 et A3 sont en 6 étapes avec « Votre vente », A2, L1 et L3 en 5. Le parcours continu le montre : 1 sur 6, 2 sur 5, 3 sur 6, 4 sur 5, 5 sur 5 (section 4.5 bis).
   - Proposition : faire mener les huit liens entrants de 2:A3-inscription-proprietaire (tableau de la section 4.5 bis) à 2b:A3-inscription-proprietaire-v2. Cette page est dans le manifeste, montre 5 étapes, et son bouton continue vers A4. 2:A2-inscription-cabinet peut attendre la vague C avec le reste du parcours du cabinet. A1 reste à 6 étapes jusqu'à la vague C.
4. **Section G de la porte vide.**
   - Constat : G tire les clés retirées du moteur actuel, qui n'en a plus.
   - Proposition : lui faire lire la liste des 16 pages retirées depuis la sauvegarde de la version 21 ou depuis `a-retirer-vague-a.txt`.
5. **Listes `candidats_hors` périmées.**
   - Constat : 354 mentions dans `inventaire.json` et 354 dans `liens-entre-parties.json`, plus une entrée `pages_retirees` dans la partie 22. Elles sont sans effet sur les liens.
   - Proposition : les recalculer à la prochaine passe du moteur.
6. **Anciens textes prévus pour les vagues B et C encore visibles.**
   - Constat : E24.5-creation-derniere-etape-apres-la-validation et les six pages « à partir des Z de caisse ».
   - Proposition : les reprendre dans leur vague et le dire sur la page de revue de la version 22.
7. **« Caisse » du propriétaire à dessiner partout.**
   - Constat : 87 boutons, aucune caisse d'établissement d'un propriétaire n'étant dessinée.
   - Proposition : soit le coordinateur dessine la caisse d'un propriétaire dans un établissement, soit il accepte l'« Autre exemple » vers la caisse de H. Perrin proposé par l'intégrateur.
8. **Pages sans chemin de clic depuis un rôle**, comme en version 21.
   - Constat : E8.8-creation-premier-hebergement, F10.12, L1-lien-avertissement-v2, F8.2 et d'autres. Sur l'inscription, aucun bouton ne mène à 2:A1-inscription-type-choisi ni à l'e-mail 2b:EM01-lien-inscription ; c'était déjà le cas avant la vague A.
   - Proposition : leur donner une décision entrante à la prochaine passe.
9. **Scripts de l'intégrateur laissés à la racine du scratchpad.**
   - Constat : neuf scripts, de rennes.py à caisses.py.
   - Proposition : les ranger dans `etude-w20/travail/W29-proprietaire-vend/integration/`.

Remarque hors de la vague A : depuis le rôle de S. Haddad à Montreuil, l'entrée « Équipe de l'établissement » mène à 1:N1-reactiver-compte-suspendu-confirmation-apres. La même cible existait avant la vague A (`liens-effectifs-avant.json`, élément 25 de REF-6) ; elle est donc antérieure et je ne la compte pas.
