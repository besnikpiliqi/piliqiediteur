# Étude de complétude · Partie 26 · Écrans communs et finition

Faite le 13/12/2026, sans rien modifier, sur :
- la maquette de la branche `claude/sauvegarde-maquette-cahier`, commencée au commit 1611312a (« Partie 24 : écrans de l'abonnement dessinés ») ; pendant l'étude sont arrivés les commits 4a1323db (cahiers de la partie 25 : `cahier/2`, `cahier/4`, `cahier/5`) et 4a019d5e (images de la partie 24, renvois remis sur les règles) :
  - ils ne touchent aucun écran commun cité ici ;
  - ils décalent les lignes citées du `cahier/5` (L86 : l. 2559 → 2564 ; L88 : l. 2609 → 2614) et du `cahier/4` (R26 : l. 2963 → 2991) ; les numéros cités sont ceux de 4a019d5e ;
  - le dossier `en-cours/images-module-25/` (206 fichiers) se dessine pendant l'étude, hors de tout commit : il n'est pas lu, sauf la liste de ses pages (N25.1, connexion de l'éditeur, avec ses états « session expirée » et « trop d'essais ») ;
- les règles du dépôt, commencées au commit e76f4c61 (parties 2 à 24 installées). Pendant l'étude est arrivé le commit df946a83 (« Règles de la partie 25 : administration de l'éditeur ») :
  - fichier nouveau `administration-de-l-editeur.md` (21 900 caractères) ; une ligne de plus dans `abonnements.md`, `cabinets.md`, `comptes-et-equipe.md`, `connexion-et-securite.md`, `emails-audit-fichiers.md`, `outillage.md`, `paiements-et-avoirs.md`, `societe-et-etablissements.md`, `tableau-de-bord.md`, deux dans `developpement.md`, une ligne changée dans `isolation-et-lectures.md` et `caisse-et-clotures.md` ;
  - ces règles priment désormais sur l'étude 25 : là où cette étude cite l'étude 25, c'est pour un point que les règles ne disent pas ;
  - les numéros de ligne et les tailles cités sont ceux de df946a83, mesurés après son arrivée (`LC_ALL=C.UTF-8 wc -m`).
- Q16.1, Q16.2, Q17.7, Q18.2, Q18.4, C19.12, Q22.1, Q23.1, Q23.6 à Q23.12 et Q25.10 restent ouvertes, et, pour le code, Q24.1, Q24.4, Q24.5 et Q25.7 : rien n'est bâti ici sur leur option a ; une entrée de menu qui en dépend (« API et webhooks », « Paiement en ligne », « Intégrations ») est marquée « si la question est acceptée ».

Le plan à 26 modules (module 26, « Écrans communs et finition ») est lu sur la branche `claude/sauvegarde-modules-etapes` (commit 4b7c5f4d, `maquette-et-cahier/PLAN-BASE-DANS-LE-NAVIGATEUR.md`), copie `plan-26-modules.md`, l. 3767 à 3807, et dans ses autres renvois au module 26 : l. 647 (`Calendrier.libelleHeure`, AM-13), l. 876 (« 966 écrans, 17 personnes, 36 étapes du parcours »), l. 1300 (S139 : les cartes de notification au module 26), l. 3412 (« le module 26 pose la politique de contenu »), l. 3849 (ligne 26 du tableau des modules), l. 3864 (taille de la page, police Inter intégrée), l. 4032 à 4105 (S139, S157, S160, S102, S57, AM-6, AM-10, AM-13 placés au module 26). Son « Contrôle final » (`tables-en-service.json`, `verifier.py` et C3, la disparition de `S`, `load()` et `save()`, C8 à C11, `cahier/6`, le test `aucune-requete.js` de la base) touche la base dans le navigateur, arrêtée par la décision de l'éditeur du 09/12/2026 : il ne se fait pas, et n'est pas compté comme un manque.

Lu pour l'étude :

- `CLAUDE.md` ; `.claude/feuille-de-route.md` (étape 15, l. 30).
- Les règles :
  - en entier : `ecrans.md`, `demonstration.md`, `nouveau-piliqi.md`, `organisation-du-travail.md`, `comptes-et-equipe.md`, `connexion-et-securite.md` ;
  - par passages : `tableau-de-bord.md` (l. 14 à 60), `administration-de-l-editeur.md` (l. 14 à 82, par les lignes sur les menus, la session, la page introuvable, la sécurité de l'espace et la démonstration), `developpement.md` (l. 33 à 45, « Vitesse » ; l. 124 à 150, « Sécurité »), `outillage.md` (l. 24 à 29, l. 60), `abonnements.md` (l. 32), `donnees-personnelles.md` (l. 18, 20, 40), `isolation-espace-de-la-societe.md` (l. 15 à 51), `caisse-et-clotures.md` (l. 28), `api-et-webhooks.md` (l. 35, 44), `inscription-et-verification.md` (l. 63 à 73), `echanges-cabinet-client.md` (l. 18), `cabinets.md` (l. 16, 38, 83, 107) ; la taille de chacun.
- `cahier/1` : § 30 (« Les sociétés de la maquette », l. 346), ENF-01 à ENF-24 (l. 1349 à 1372).
- `cahier/4` : R26 (l. 2991, « Pages publiques : mentions légales, témoins, langue, accessibilité »), R27.
- `cahier/5` : 2.11 (l. 248), lot du `Calendrier` (l. 403 à 408), L05 (l. 493 à 517), L86 (l. 2564), L87 (l. 2582), L88 (l. 2614), tableau des anciennes maquettes (n° 16, 29 et 32, l. 3126 à 3131), tableau des écrans retirés (l. 2848 à 2905).
- `cahier/9-site-public` : `pages-legales.md` (9.1 et 9.4, l. 48 à 80 et 292 à 330), `idees-des-pages.md` (§ 10 et 11, idées 132 à 140).
- `PARTIES-ET-ECRANS.md` en entier (l. 34 : partie 26 ; sections 1 à 3 : les 229 et les 86) ; `ETAT.md` (l. 1 à 40, 115 à 125) ; `README.md` (l. 16).
- Les études 2 à 25, par leurs passages sur « partie 26 », « écrans communs », « finition », « parcours guidé », « carte de notification », « page introuvable », « menu », « magasin », « uuid » (grep) ; l'étude 25 presque en entier, comme modèle, avec les en-têtes et les entrées de menu des études 21 à 24 (R21.1, E22.1, E22.2, R22.1, E23.6, E23.10, E24.4, R24.2, R25.2) ; les défauts F de chaque étude (section 6), par un script.
- Le code de la maquette : `app-real.js` (l. 136 à 160, 204 à 300 : barre du haut, menu du compte, menu de la société), `app-real3.js` (l. 13 à 30, fiches des sociétés), `app-real4.js` (l. 126 et 229), `app-etab.js` (l. 20, 35, 60 à 140 : données d'un établissement ; l. 272 à 300 : menu), `app-etab2.js` (l. 240 à 258 : fiche d'un produit et ses mouvements), `app-fin.js` (l. 22 à 45 : dossiers), `app-fin2.js` (l. 95 à 163 : menus ; l. 500 à 535 : parcours guidé des boutiques), `app-fin4.js` (l. 29 à 35), `app-cabr.js` (l. 39 à 44, 172, 178), `app-ui.js` (l. 134, 320 à 362 : parcours guidé ; l. 378 et suivantes : palette ; l. 489 : cloche ; l. 501 : thème), `app-core.js` (l. 22, 74 à 85), `app-init.js` (l. 19), `app-m1.js` (l. 140 à 148 : pages de refus), `messages-fr.json` (l. 45 à 47), `demonstration.js` (l. 8, 61), `build.py` (l. 100 à 140) ; les fichiers construits `piliqi-demo.html` et `piliqi-demo-publique.html`, par leurs adresses extérieures et leurs annotations.
- Les images :
  - vues : `modeles/ecrans/etablissement/022-coordonnees-etablissement-mtr.webp`, `modeles/ecrans/telephone/015-produits-etablissement-mtr.webp`, `modeles/ecrans/telephone/005-clients-etablissement-mtr.webp`, `modeles/ecrans/societe/075-bonjour-j-morel.webp`, `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp`, `modeles/ecrans/etablissement/015-produits-etablissement-mtr.webp` ;
  - mesurées sans être ouvertes : les 74 images de `modeles/ecrans/telephone/` (largeur) ; `modeles/ecrans/societe/095-paie.webp` (fichier vide, 0 octet) ;
  - par le texte de leur page HTML : `en-cours/images-module-05/E5.2-fiche-produit-mouvements.html`, `E5.11-tableau-de-bord-stock-a-surveiller.html`, `en-cours/images-module-2b/P1-profil-proprietaire-v2.html` ;
  - non ouvertes, citées seulement comme image « Tel qu'il est » : `modeles/ecrans/societe/102-journal-d-audit.webp`, `modeles/ecrans/societe/105-etablissements.webp`, `modeles/ecrans/cabinet/209-cabinet-exemple.webp`, `modeles/ecrans/cabinet/212-identite-du-cabinet.webp`, `modeles/ecrans/etablissement/040-tableau-de-bord-etablissement-lyo.webp`, `modeles/ecrans/telephone/021-livre-de-police-etablissement-mtr.webp`, `modeles/ecrans/telephone/029-la-societe-etablissement-vin.webp`, `modeles/ecrans/telephone/042-la-societe-etablissement-lyo.webp`.
- Le répertoire des entreprises (`recherche-entreprises.api.gouv.fr`, interrogé le 13/12/2026 pour 18 SIREN fictifs de la maquette : 4 réponses, 14 connexions coupées par le réseau ; section 8, [S14] ; F26.6).
- Les textes de droit et les guides de la section 8, lus le 13/12/2026, chacun avec ce qui n'en est lu qu'en résumé.

Décisions de l'éditeur appliquées :

- Écrans :
  - les écrans de la société et des établissements tirés de la maquette unique se gardent tels quels, complétés seulement de ce qu'une règle exige, à leur style, sans rien retirer ni changer d'autre (13/12/2026) ; un changement des seules données s'écrit « Données fixes » ;
  - les écrans de l'espace du cabinet se modernisent (10/12/2026, confirmée le 13/12/2026) ;
  - les écrans nouveaux se dessinent au style nouveau de `ecrans.md` (09/12/2026) ; chaque image est acceptée sauf refus de l'éditeur (13/12/2026) ;
  - un écran existant complété donne son image « Tel qu'il est » et la liste précise de ce qui change (13/12/2026) ; chaque « Retiré » ou « Changé » cite la règle qui le dit ;
  - un geste qui ne change que l'affichage n'appelle jamais le serveur ; aucun écran ne lit plus que ce qu'il montre (09/12/2026, `developpement.md`, « Vitesse ») ;
  - les pages du site public se proposent en idées numérotées, acceptées une à une (09/12/2026) : section 10, sans rien décider.
- La démonstration publique est la maquette, sans base dans le navigateur, avec des données fictives fixes (07/12/2026 et 09/12/2026, `demonstration.md`).
- PILIQI ne fait aucune opération de banque ; une facture émise ne change plus jamais ; ni une société, ni un établissement, ni une fiche ne se suppriment (12/12/2026).
- On dit « établissement », jamais « magasin » (07/12/2026) : le mot ne paraît ici que cité dans les images ou le code à corriger (F26.1), et dans un libellé officiel de l'INSEE (F26.2, C26.1).
- L'isolation des sociétés et des établissements est stricte : aucun écran commun ni aucun message ne laisse deviner un autre établissement ou une autre société ; chaque ligne se désigne par son uuid (section 3.4, IL26.1 à IL26.6).
- Chaque service extérieur se soumet à l'éditeur, un par un, avant le code (`outillage.md`, l. 27 à 29) : aucun n'est proposé ici ; une police, une image ou un script d'un autre site en serait un (F26.12).
- L'éditeur n'a jamais à répondre : chaque question porte une option a recommandée, la plus sûre pour la société, ses clients et l'éditeur, qui s'applique sans réponse ; elle ne remplace jamais une décision écrite (13/12/2026).

Repères utilisés :

- M26.1 à M26.33 : manques.
- D1 à D6 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur.
- Q26.1 à Q26.8 : questions à l'éditeur.
- Écrans :
  - E26.1 à E26.10 : écrans existants de la société et des établissements, complétés ;
  - R26.1 et R26.2 : écrans du cabinet, à moderniser ;
  - N26.1 à N26.8 : écrans nouveaux ;
  - F26.1 à F26.19 : défauts, dont les données fixes et les écarts entre parties ;
  - EM26.1 : e-mail (seulement sous Q26.3 c).
- IL26.1 à IL26.6 : lignes d'isolation à écrire ; LR26.1 à LR26.14 : lignes de règle à écrire.
- C26.1 à C26.9 : contradictions.
- [S1] à [S14] : sources (section 8).
- PC26.1 à PC26.2, CT26.1 à CT26.3, ML26.1, AC26.1 à AC26.3 : phrases pour les pages légales (section 9) ; idées 26.1 à 26.9 pour les pages de présentation (section 10).
- Repères d'autres textes : « cahier/4 · R26 » est une entrée existante ; « F12.13 de l'étude 12 » est un repère d'une autre étude ; « S102 du plan » et « AM-13 du plan » sont du plan à 26 modules ; « idée 136 » est un numéro de `cahier/9-site-public/idees-des-pages.md`.

Vocabulaire :

- Un « écran commun » sert dans plusieurs espaces ou sur tous les écrans d'un espace : barre du haut, menus, menu du compte, cloche et cartes de notification, pages d'erreur et d'état, palette Ctrl K, alertes et confirmations, bulles, pied du menu.
- Une « page d'état » est une page entière que PILIQI montre à la place de l'écran demandé : « Page introuvable. », « Cette page n'est pas ouverte à votre compte. », « Écran indisponible », session terminée, trop d'essais, lien refusé, erreur, maintenance.
- La « finition » est ce que L86 fait sur tous les écrans à la fois : téléphone, clavier, contraste, états, mots, données fixes justes et pareilles d'une partie à l'autre.
- Les « données fixes » sont les données fictives de la maquette, dans son code (`app-*.js`, `seed.json`) et dans ses images ; une correction qui ne touche qu'elles ne change pas l'écran.
- L'« espace de la société » est l'espace `societe` ; la maquette en a deux menus, « Administration de la société » (`sideSoc`, images 102 et 105) et « Espace client (proposé) » (`sideSocProp`, image 075) : C26.2.

Ce que couvre la partie 26, et où c'est défini :

| Sujet | Définition lue | Ce qu'elle en dit |
|---|---|---|
| Objet | `PARTIES-ET-ECRANS.md`, l. 34 ; plan, module 26, l. 3767 à 3772 | « Écrans communs et finition » ; « Ce qui vaut partout, puis le contrôle final » ; aucun écran rangé (section 3, ligne 26 : 0) |
| Lots | `cahier/5`, L86 (l. 2564) et L88 (l. 2614) | L86 : la matrice des tests en navigateur, compte par compte, et la finition (S54, S55, S102, clavier, chiffres alignés, S107, S108, S104, S105, ENF-18, ENF-19, S58, ENF-20) ; L88 : mise en ligne et démonstration publique |
| Téléphone | Plan, S102 et S160 ; `ecrans.md`, l. 34 | Listes de l'établissement en cartes ; images téléphone refaites ; le site sur téléphone, sans application ; la photo par le champ de fichier |
| Listes par période | Plan, S57 ; `ecrans.md`, l. 31 | Le mois en cours au départ ; une autre période, ou une recherche dans toutes, ouvre une nouvelle page |
| Police | Plan, S157 ; `ecrans.md`, l. 50 | Inter servie par PILIQI ; dans la démonstration, en `@font-face` `data:` |
| Notifications | Plan, S139 et AM-6 ; `ecrans.md`, l. 43 à 49 | Cartes du modèle A dans les trois espaces, huit secondes |
| Noms longs | Plan, AM-10 ; `cahier/5`, ancienne maquette n° 16 | Tronqués avec une bulle (001, 040, 075) |
| Heure répétée | Plan, AM-13 ; `outillage.md`, l. 60 ; `cahier/5`, L05 | « (heure d'été) » ou « (heure d'hiver) » au journal d'audit (102) et au journal des événements, nulle part ailleurs |
| Parcours guidé | Plan, l. 3781 et l. 876 ; `demonstration.md`, l. 25 | Ses étapes suivent les écrans réécrits ; 36 étapes aujourd'hui ; il reste dans la démonstration publique, jamais dans PILIQI |
| Pages de refus | `ecrans.md`, l. 59 à 61 ; `cahier/5`, S105 | « Cette page n'est pas ouverte à votre compte. », « Page introuvable. », jamais « Accès refusé » |
| Politique de contenu | Plan, l. 3412 et l. 3789 à 3797 ; `demonstration.md`, l. 30 ; `ecrans.md`, l. 51 ; `administration-de-l-editeur.md`, l. 69 | Celle de la démonstration (`connect-src 'none'`, `form-action 'none'`) ; celle de l'espace de l'éditeur ; aucune pour les trois espaces de PILIQI (M26.5) |
| Démonstration publique | `demonstration.md` en entier ; `cahier/5`, L88 | Ce qu'elle montre, ce qui n'y entre jamais (annotations, espace de l'éditeur), données fictives aux formats réels, rien vers un serveur |
| Site public | `cahier/9-site-public/` ; feuille de route, étape 15 | Hors de cette partie : la section 9 n'y laisse que ce que les écrans communs lui demandent (accessibilité, langue, témoins, mentions) ; la page publique « Abonnements » (N24.7 de l'étude 24) y reste |
| Contrôle final de la base | Plan, l. 3783 à 3807 | Arrêté avec la base dans le navigateur (09/12/2026) ; seuls la politique de contenu, la police, « Démonstration — sans valeur » et `build.py --publique` restent, par L88 et `demonstration.md` |

## 1. En bref

- **Les écrans communs existent presque tous, dans les règles, dans la maquette unique ou dans les dessins des parties 2 à 25 ; ce qui manque est leur réunion et leur fin.**
  - Ce qui existe :
    - les pages « Page introuvable. », « Cette page n'est pas ouverte à votre compte. » et « Écran indisponible » (`ecrans.md`, l. 59 à 63 ; `app-m1.js`, l. 140 à 148 ; `messages-fr.json`, l. 45 à 47) ;
    - la session terminée, l'attente après des essais manqués, le lien refusé, le compte fermé, la société suspendue ou résiliée (pages C1, C3, K3, L4, M2, C5, S1, S2 du module 2) ; « Connexion perdue » à la caisse (E6.1 de l'étude 6) ;
    - la palette Ctrl K, la cloche, le menu du compte, le thème clair ou sombre, les bulles « i », les fenêtres menées au clavier (code de la maquette ; `ecrans.md`, l. 40, 56, 57) ;
    - chaque entrée de menu ajoutée par les parties 13 à 25, chacune dans son étude.
  - Ce qui manque :
    - le menu final de chaque espace, rôle par rôle, qu'aucune étude ne réunit (section 3.3, tableau des menus) ; les deux menus de l'espace de la société que montre la maquette (C26.2, Q26.6) ;
    - « Votre profil », « Aide et contact » et « Assistance de PILIQI » dans le menu du compte ou dans les menus : la page du profil est dessinée (P1 à P16 du module 2), mais aucun écran ne dit où on l'ouvre (M26.12) ;
    - le chemin du propriétaire et de l'administrateur entre l'espace de la société et un établissement, dans les deux sens (M26.13, Q26.5) ;
    - les pages d'erreur hors de la connexion : erreur du serveur, maintenance, trop de demandes, connexion perdue hors de la caisse (N26.1 à N26.4) ;
    - la carte de notification du modèle A, dessinée nulle part (N26.5, R26.2) ;
    - le téléphone : les 74 images « téléphone » acceptées sont prises à 980 px de large, avec le menu de gauche et des tableaux, jamais en cartes (F26.10, S102 du plan).
- **Inventaire de la finition : sur les 229 écrans acceptés, 206 sont traités et dessinés par une étude, 15 sont retirés, 8 n'ont aucune entrée d'étude, dont 4 qu'aucune étude ne traitait (022, 060, 029, 042) : cette étude les traite (E26.3, E26.8).**
  - Les 15 retirés : 151, 165, 179, 197 à 208 (« Stock et occasions » du cabinet ; C14.3 et C14.4 de l'étude 14).
  - Les 8 sans entrée : 023 et 061 (« Équipe de l'établissement », redessinés et acceptés au module 1) ; 062 (« Postes reconnus », traité par l'étude 2, section 7 bis.1, images PR1 à PR6) ; 211 (« Vérification du cabinet », étude 2, section 7 bis.2, images VC) ; 029 et 042 (« La société » de Vincennes et de Lyon, même écran que 003, traité par E3.3) : E26.8 leur applique E3.3 ; 022 et 060 (« Coordonnées »), traités par aucune étude : E26.3 les complète.
  - Les 86 de l'`ECRANS.md` actuel : 81 suivent entièrement leurs correspondants dessinés ; 5 (« La société », « Coordonnées », « Équipe de l'établissement », « Postes reconnus », « Vérification du cabinet ») suivent les cas ci-dessus.
  - Défauts des études 2 à 24 sans page ni mention dans un `LISEZMOI.md` : 29, des études 13 à 23 ; 14 touchent un écran, 15 seulement le code, le plan ou un cahier (section 6, « Défauts des études 2 à 25 laissés ouverts ») ; ceux de l'étude 25 (11) attendent son dessin, en cours.
- **Les données fixes ont des numéros faux, un numéro réel et des écarts d'une partie à l'autre.**
  - Neuf des dix codes EAN-13 de Montreuil ont une clé fausse ; la cause est le tirage de `app-etab.js` (« 37 » suivi de onze chiffres au hasard, sans clé), et le préfixe 37 est celui de GS1 France : un code peut être celui d'un vrai produit (F26.3).
  - La carte microSD a un stock tiré au hasard, sans lien avec ses mouvements : son inventaire d'ouverture et ses ventes ne donnent pas 1 (F26.4).
  - Le libellé officiel des codes d'activité de Troc Multimédia et de Maison Ferrand a été réécrit « en etablissement » par le remplacement de « magasin » (F26.2, C26.1) ; la mission de Troc Multimédia dit que le cabinet contrôle le livre de police, ce qu'une règle interdit (F26.9, déjà F12.13 de l'étude 12).
  - Le SIREN de Mobile Express est 839 204 517 (clé de Luhn fausse) sur les images acceptées et 005 569 900 dans le code et les dessins (F26.5) ; le SIREN 777 888 991 de « SASU Nova Conseil » est inscrit au répertoire pour une vraie entreprise (F26.6) ; six SIREN de cabinets et le SIRET du fournisseur de secours n'ont pas leur clé (F26.7).
  - Les produits, clients, fournisseurs et documents se désignent dans les adresses et les gestes de la maquette par un numéro qui se suit (`p9`, `cl3`, `fo0`), jamais par un uuid (F26.8).
- **La démonstration publique ne suit pas encore `demonstration.md`.**
  - Elle charge la police Inter chez Google (`build.py`, l. 121 à 127) et n'a aucune politique de contenu (F26.12).
  - Les mots « Espace client (proposé) » et le badge « proposé » du groupe « Avec votre cabinet » ne passent pas par `PUBLIQUE` et restent dans la version publique (F26.13), alors que les encadrés « Écran proposé » et le groupe « Proposé · cahier des charges » en sortent.
  - Elle écrit dans le navigateur du visiteur (`localStorage`, IndexedDB du module 1) et y laisse son état après la fermeture (Q26.2).
  - Son parcours guidé mène à un écran retiré (208) et fait calculer la paie dans PILIQI (F26.11, C26.7).
- **Droit : six décisions, aucune obligation nouvelle lourde.**
  - Ni la directive (UE) 2019/882 ni l'art. 47 de la loi n° 2005-102 ne s'appliquent à PILIQI ; le niveau AA reste un choix de l'éditeur, et les pages vues par les clients particuliers des sociétés le tiennent (D1).
  - Le français partout, sans liste de termes imposée (D2) ; un stockage dans le navigateur qui ne sert ni la connexion ni sa sécurité se soumet à l'éditeur (D3, Q26.1, Q26.2) ; l'heure répétée suit la directive 2000/84/CE et le fuseau de chaque territoire (D4) ; les en-têtes de sécurité des trois espaces (D5) ; les informations légales atteignables de chaque espace (D6).
- **Isolation et vitesse : les règles tiennent ; deux trous.**
  - Une notification qui nomme un établissement sorti de la portée du compte reste dans sa cloche (IL26.2) ; aucune règle ne dit le code de réponse des pages de refus (IL26.1).
  - La table `notifications` n'a ni index de lecture ni colonne pour « déjà montrée en carte » (M26.25, M26.26).

## 2. Ce qui est complet

### 2.1 Ce que les règles tiennent déjà

| Écran commun ou point de finition | Règle | Ce que la maquette en montre |
|---|---|---|
| Écran de l'espace non ouvert au compte | `ecrans.md`, l. 59 | `pageNonOuverte()` (`app-m1.js`) ; `fi403` (`app-real.js`) |
| Fiche absente ou hors portée | `ecrans.md`, l. 59 à 61 | `pageIntrouvable()` ; la même page partout |
| Panneau d'un établissement : menu de son seul établissement, ni « Administration de la société » ni « Changer d'établissement » | `ecrans.md`, l. 61 | `A.umenu` (`app-real.js`, l. 218 à 232) : ces entrées ne paraissent pas quand la session est dans le panneau (`dansLePanneauDUnEtablissement`) |
| Erreur du code d'un écran | `ecrans.md`, l. 63 | « Écran indisponible » au catalogue (`messages-fr.json`) et en copie (`app-ui.js`, l. 99) |
| Alerte claire en français, jamais d'erreur technique | `ecrans.md`, l. 24 | Alertes des refus (images du module 1) |
| Fin de session, formulaire gardé | `connexion-et-securite.md`, l. 31 | Page C1 (module 2) |
| Attente après des essais manqués | `connexion-et-securite.md`, l. 26 | Pages C3 et K3 (module 2) |
| Une seule réponse pour un lien refusé | `connexion-et-securite.md`, l. 27 | Pages L4 et M2 (module 2) |
| Cartes de notification du modèle A | `ecrans.md`, l. 43 à 49 | Aucune image ; la cloche s'ouvre en liste (`app-ui.js`, l. 489) |
| Aucun menu n'affiche de nombre | `tableau-de-bord.md`, l. 31 | `navItem` ignore le nombre qu'on lui passe (étude 15, l. 106) ; aucune image de menu n'en montre |
| Palette Ctrl K des écrans permis, sans fiche | `ecrans.md`, l. 57 | `app-ui.js`, l. 378 et suivantes, l. 593 |
| Bulle « i » | `ecrans.md`, l. 56 | Images des modules 1 et 2 |
| Fenêtres au clavier, Échap, focus rendu | `ecrans.md`, l. 40 | Code des fenêtres de la maquette |
| Clair et sombre, contraste AA | `ecrans.md`, l. 53 et 54 | Chaque image des études en clair et en sombre |
| Montants alignés, chiffres de largeur fixe, état en couleur et en mot | `ecrans.md`, l. 55 | Images acceptées |
| Listes par période | `ecrans.md`, l. 31 | Listes de la maquette (« Ce mois-ci ») |
| Listes de l'établissement en cartes sur téléphone ; photo par le champ de fichier | `ecrans.md`, l. 34 | Aucune image en cartes (F26.10) |
| Rien d'un autre site ; Inter servie par PILIQI | `ecrans.md`, l. 50 | La maquette charge Inter chez Google (F26.12) |
| Aucun formulaire vers un autre site | `ecrans.md`, l. 51 | Aucun formulaire de la maquette n'a d'adresse extérieure |
| Message bref à la seule session qui l'a fait naître | `ecrans.md`, l. 64 | `toast`, `app-ui.js`, l. 311 |
| Version des règles en bas du menu (cabinet et société) | `ecrans.md`, l. 65 et 66 | « Règles à jour · 2027.4 » dans le bandeau de la démonstration ; `sideFoot` |
| Menu de la société selon les autorisations de l'administrateur | `ecrans.md`, l. 67 | `sideSoc` (`app-real.js`, l. 255 et suivantes) |
| Écrans d'une activité cochée seulement | `ecrans.md`, l. 58 | `ecranDUneActiviteNonCochee` (`app-etab.js`, l. 269) |
| Pas de vente hors ligne | `caisse-et-clotures.md`, l. 28 | E6.1 de l'étude 6 (« Connexion perdue ») |
| Heure répétée | `outillage.md`, l. 60 | Aucune entrée de la maquette à une heure répétée (E26.6) |
| Démonstration : bandeau, « Qui regarde », « Parcours guidé », « Réinitialiser » ; sans annotations ni espace de l'éditeur | `demonstration.md`, l. 25 ; `ecrans.md`, l. 19 | `PUBLIQUE` retire « Écran proposé » et « Proposé · cahier des charges » (`app-real.js`, l. 136 et 137 ; `app-cabr.js`, l. 172) ; pas d'espace de l'éditeur dans la maquette |
| Espace de l'éditeur : son sous-domaine, « Page introuvable. » pour tout compte d'une société, sa politique de contenu, jamais dans la démonstration | `administration-de-l-editeur.md`, l. 21, 69, 70 | Dessins de la partie 25 en cours |

### 2.2 Ce que la maquette fait déjà bien, et qui se garde

- La barre du haut : nom de l'espace, recherche et Ctrl K, cloche, compte avec son nom et son rôle.
- Le menu du compte d'une session dans le panneau d'un établissement ne nomme aucun autre établissement ni la société (`ecrans.md`, l. 61).
- Le menu de l'établissement suit les activités cochées (groupe « Achats » seulement avec « Revente d'articles ») et les autorisations (« Charges de l'établissement », « Télécharger les documents », « Équipe », « Postes reconnus »).
- Les annotations de travail se retirent de la version publique par une seule constante (`PUBLIQUE`), sauf deux (F26.13).
- Les dessins des parties 2 à 25 sont faits en clair et en sombre, à 1 280 et à 390 px ; ceux du module 2 tiennent toutes les pages hors connexion.

## 3. Ce qui manque

### 3.1 Le droit

| Repère | Manque | Où | Décision |
|---|---|---|---|
| M26.1 | Accessibilité des trois espaces et des pages vues par les clients des sociétés : `cahier/4` · R26 ne parle que des pages publiques ; il ne dit pas que la directive (UE) 2019/882 vise les services de commerce électronique des sociétés elles-mêmes, ni l'art. 47 de la loi n° 2005-102 | `cahier/4` · R26 ; `ecrans.md`, l. 55 | D1 |
| M26.2 | Langue de l'interface, des aides, des messages et des noms de menus (« API et webhooks », « Ctrl K ») : R26 ne dit que « Tout est en français » des pages publiques | `cahier/4` · R26 | D2 |
| M26.3 | Ce que PILIQI écrit dans le navigateur hors des témoins : le choix du thème (`localStorage` dans la maquette, comme le fait Filament), la saisie non envoyée gardée après la fin de la session (`connexion-et-securite.md`, l. 31), l'état de la démonstration ; ni R26 ni `ecrans.md`, l. 39, ne les nomment | `ecrans.md`, l. 39 ; `demonstration.md`, l. 28 | D3, Q26.1, Q26.2 |
| M26.4 | L'heure répétée est décidée (`outillage.md`, l. 60) sans source dans `cahier/4` | `cahier/4` | D4 (complément) |
| M26.5 | Aucune règle ne pose les en-têtes de sécurité ni la politique de contenu des trois espaces ni des pages publiques : seuls `form-action` (`ecrans.md`, l. 51), la démonstration et l'espace de l'éditeur en ont | `ecrans.md` ; `cahier/5`, L87 | D5 |
| M26.6 | Dans les trois espaces, aucun lien vers les mentions légales, la politique de confidentialité, « Cookies et traceurs » et « Aide et contact » : seules les pages publiques les portent (`ecrans.md`, l. 38) | `ecrans.md`, l. 38 | D6 |

### 3.2 Les besoins de chaque rôle, sur ordinateur et sur téléphone

| Repère | Qui | Où | Besoin | Ce que la maquette ne donne pas |
|---|---|---|---|---|
| M26.7 | Propriétaire, administrateur | Ordinateur | Savoir en un coup d'œil dans quel espace et quel établissement il est, et en changer | Le chemin retour d'un établissement vers la société n'existe pas dans le panneau (M26.13) |
| M26.8 | Vendeur, responsable | Téléphone | Lire une liste de l'établissement sans tableau qui défile de côté | Les 74 images « téléphone » sont des pages d'ordinateur à 980 px (F26.10) |
| M26.9 | Tout compte | Téléphone | Prendre une pièce en photo | Le champ de fichier n'est dessiné qu'à l'ordinateur ; son libellé sur téléphone n'est fixé nulle part (E26.10) |
| M26.10 | Tout compte | Partout | Être prévenu d'une notification pendant qu'il travaille | La carte du modèle A n'est dessinée nulle part (N26.5, R26.2) |
| M26.11 | Tout compte | Partout | Savoir que PILIQI ne répond plus, ou est en maintenance, sans croire qu'un geste est enregistré | Aucune page d'erreur ni de maintenance (N26.1 à N26.4) |
| M26.12 | Tout compte | Partout | Ouvrir son profil, écrire à l'éditeur, lire les pages légales | Le menu du compte n'a que « Thème clair ou sombre », « Changer de personne (démonstration) », « Déconnexion », et, selon l'espace, « Mes établissements », « Administration de la société », « Changer d'établissement » (`app-real.js`, l. 218 à 232) |
| M26.13 | Propriétaire, administrateur de tous les établissements ou d'une sélection | Panneau d'un établissement | Revenir à l'espace de la société | `ecrans.md`, l. 61, retire « Administration de la société » du menu du compte dans le panneau, et rien ne la remplace ; `comptes-et-equipe.md`, l. 31, dit seulement que le propriétaire arrive dans l'espace de sa société après son inscription |
| M26.14 | Propriétaire | Espace de la société | Ouvrir « Assistance de PILIQI », « Abonnement », « Données personnelles », « API et webhooks », « Intégrations » | Chaque entrée est dans son étude ; l'ordre final et le menu où elle va (l'un des deux menus de la société, C26.2) ne sont dits nulle part |
| M26.15 | Membre du cabinet | Espace du cabinet | Le même menu du compte que la société ; « Données personnelles », « API et webhooks », « Abonnement », « Assistance de PILIQI » pour le propriétaire du cabinet | R21.1, R22.1, R24.2, R25.2 chacun dans son étude ; le menu final du cabinet nulle part |
| M26.16 | Expert-comptable de la société | Espace de la société | Un menu qui ne montre que ce que ses huit cases et les partages de la société lui ouvrent, et « Mon expert-comptable » | Aucune règle ni aucune image ne donne son menu ; le deuxième tableau de la section 3.3 le donne (`cabinets.md`, l. 15 et 85) |
| M26.17 | Opérateur de l'éditeur | Espace de l'éditeur | Son menu, sa barre, sa page introuvable | Défini par l'étude 25 (section 6) et `administration-de-l-editeur.md` ; dessiné en cours : rien à ajouter ici, hors le tableau des menus |
| M26.18 | Personne malvoyante, ou qui travaille au clavier seul | Partout | Atteindre la cloche, le menu du compte, la palette et les cartes au clavier ; entendre une carte | Les règles le disent (l. 40, 49, 55) ; aucun dessin ne montre l'ordre du focus ni l'annonce d'une carte |
| M26.19 | Tout compte | Ordinateur | Imprimer une liste ou une fiche lisible (sans menu, sans barre, sans bandeau) | Aucune règle ni feuille d'impression ; seuls les PDF des documents et le ticket de 80 mm (`caisse-et-clotures.md`, l. 102) |

### 3.3 Les écrans et leurs états

**États des écrans communs.**

| État | Où | Texte | Existe | Manque |
|---|---|---|---|---|
| Page introuvable | Trois espaces, espace de l'éditeur, pages publiques | « Page introuvable. » | Règle (`ecrans.md`, l. 59 à 61) ; code (`app-m1.js`) ; images du module 1 | Code de réponse et délai identiques pour absent et hors portée (IL26.1) ; le point final dans `ecrans.md`, l. 59 (C26.5) |
| Page non ouverte au compte | Trois espaces | « Cette page n'est pas ouverte à votre compte. » | Règle, code, images du module 1 | Code de réponse (IL26.1) |
| Écran indisponible | Trois espaces | « Écran indisponible » | Règle (l. 63), catalogue | Aucune image ; N26.1 pour la page entière |
| Session terminée | Connexion | « Votre session a pris fin : reconnectez-vous. » | Page C1 (module 2) | Le même texte pour un formulaire envoyé après la fin (jeton de formulaire expiré) : LR26.2 |
| Trop d'essais (connexion, code) | Connexion | Attente de la règle | C3, K3 (module 2) | — |
| Trop de demandes (hors connexion) | Trois espaces | — | Rien | N26.3 |
| Lien refusé | Pages publiques | Réponse unique | L4, M2 (module 2) | — |
| Compte fermé, société suspendue ou résiliée, établissement suspendu par l'éditeur | Connexion, bandeaux | Textes des règles | C5, S1, S2 (module 2) ; partie 25 (en cours) | — |
| Lecture seule | Bandeau | Texte de la règle | S1, S2 | — |
| Erreur du serveur | Trois espaces, pages publiques | — | Rien | N26.1 |
| Maintenance | Partout | — | Rien ; ENF-02 dit seulement « la nuit ou le week-end » | N26.2, Q26.3 |
| Connexion perdue | Caisse | « Connexion perdue : la vente n'est pas encore enregistrée… » | E6.1 (étude 6) | Hors de la caisse : N26.4 |
| Liste vide | Chaque liste | « Aucun … » | Images des études | — |
| Chargement d'un geste | Chaque bouton | Bouton désactivé pendant l'envoi | Filament ; aucune règle | LR26.4 |
| Carte de notification | Trois espaces | Celui de la notification | Règle (l. 43 à 49) | N26.5, R26.2 |
| Menu du compte ouvert | Trois espaces | — | Code ; aucune image | E26.1, E26.2, R26.1 |
| Palette Ctrl K ouverte | Trois espaces | « Aller à un écran » | Code ; aucune image | N26.7 |
| Impression | Listes, fiches | — | Rien | N26.6, LR26.5 |
| Mode sombre | Partout | — | Images des études | Contrôle de L86 (l. 54) |

**Menus finaux, par espace et par rôle.** Chaque entrée suit la garde de son écran (`ecrans.md`, l. 62) : « ✓ » ouvert ; « aut. » selon une autorisation cochée ; « — » jamais. « si Q… » : seulement si la question est acceptée.

*Panneau d'un établissement* (image `modeles/ecrans/etablissement/015-produits-etablissement-mtr.webp`, vue ; groupes « Ventes », « Catalogue », « Achats », « Occasions », « Paramètres »).

| Entrée | Propriétaire | Tout autre compte de l'établissement (administrateur de sa portée, responsable, vendeur, observateur) | Source |
|---|---|---|---|
| Tableau de bord | ✓ | ✓ ; les graphiques selon « Tableau de bord : voir les graphiques », jamais à un vendeur ni à un observateur | 001 ; `comptes-et-equipe.md`, l. 57 |
| Charges de l'établissement | ✓ | Selon « Charges : ajouter », jamais à un vendeur ni à un observateur | 002 ; `comptes-et-equipe.md`, l. 58 |
| La société | ✓ | Selon la garde de l'écran | 003 ; E3.3 de l'étude 3 |
| Caisse | Là où il a coché « Je vends moi-même ici » | Selon l'autorisation de vendre | 004 ; `CLAUDE.md`, rappels |
| « Ma caisse » ou « Les caisses » | « Les caisses » | « Ma caisse » pour qui tient une caisse sans voir les relevés de tous ; « Les caisses » sinon | 010, 036 ; `caisse-et-clotures.md`, l. 83 et 84 |
| Clients, Devis, Factures, Avoirs, Paiements ; Clôtures de caisse, E-reporting, Caisse sécurisée, Télécharger les documents ; Produits, Services | ✓ | Selon l'autorisation de l'écran | 005 à 016 |
| Achats : Fournisseurs, Factures d'achat (onglet « Reçues »), Avoirs fournisseur, Inventaire d'ouverture | ✓, si « Revente d'articles » est cochée | Selon l'autorisation de l'écran, si l'activité est cochée | 017 à 020 ; `ecrans.md`, l. 58 ; `facture-electronique.md`, l. 37 |
| Occasions : Livre de police | ✓, si « Objets d'occasion » est cochée | Selon l'autorisation de l'écran, si l'activité est cochée | 021 ; `ecrans.md`, l. 58 |
| Écrans des autres activités (restauration, hébergement, chantiers, location) | Si l'activité est cochée | Selon l'autorisation de l'écran, si l'activité est cochée | `ecrans.md`, l. 58 ; études 8 et 19 |
| Paramètres : Coordonnées, Équipe de l'établissement, Postes reconnus, Factures et devis, Prix de vente, Relances | ✓ | Selon l'autorisation de l'écran | 022 à 027 |
| Paramètres : API et webhooks | ✓ | L'administrateur de sa portée, jamais sur un poste reconnu ; aucun autre compte | E22.2 ; si Q22.1 |
| Paramètres : Paiement en ligne | ✓ | Aucun | E23.6 ; si Q23.1 |

Pour tout compte autre que le propriétaire, le rôle ne fait que précocher des autorisations (`comptes-et-equipe.md`, l. 54 à 56) : le menu suit les autorisations cochées, jamais le rôle (`ecrans.md`, l. 62). Le test de L86 compare donc le menu de chaque compte aux gardes des écrans ; ce tableau sert à la relecture.

Sur un poste reconnu, « API et webhooks » ne paraît jamais (E22.2) ; dans le panneau, le menu du compte n'a ni « Administration de la société » ni « Changer d'établissement » (`ecrans.md`, l. 61).

*Espace de la société* (images `modeles/ecrans/societe/102-journal-d-audit.webp` et `105-etablissements.webp`, menu « Administration de la société » ; `075-bonjour-j-morel.webp`, vue, menu « Espace client (proposé) ») : sous Q26.6 a, un seul menu, qui garde chaque entrée des deux.

| Groupe et entrée | Propriétaire | Administrateur de tous les établissements | Administrateur d'une sélection | Expert-comptable de la société | Source |
|---|---|---|---|---|---|
| Tableau de bord | ✓ | ✓, chaque bloc selon sa garde | ✓, chaque bloc selon sa garde | ✓, chaque bloc selon ses cases | 075 ; `tableau-de-bord.md` |
| Activité : Ventes (ou Recettes), Achats et dépenses (ou Dépenses), Stock et occasions (ou Livre de police) | ✓ | aut. | aut. (sa portée) | selon ses huit cases | 075 ; `isolation-espace-de-la-societe.md`, l. 39 à 46 ; `cabinets.md`, l. 15 et 17 |
| Finances : Charges, TVA, Trésorerie, Impôts et taxes, Associés et dividendes | ✓ | ✓ | — | selon ses huit cases et les partages | `comptes-et-equipe.md`, l. 65 ; `cabinets.md`, l. 15 et 85 |
| Finances : Rémunérations | ✓ | avec « Paie » | avec « Paie », seule page des finances | sous le partage « paie » | `comptes-et-equipe.md`, l. 66 |
| Mon cabinet (vue d'ensemble, à faire, messages, documents, banque, comptabilité, déclarations, paie, juridique, mission, le dossier vu par le cabinet, liaison et partage) | ✓ | lecture | — | — | `comptes-et-equipe.md`, l. 65 et 67 ; `cabinets.md`, l. 16 (« Mon cabinet » n'existe qu'avec un cabinet lié) |
| Mon expert-comptable | ✓ | lecture | — | ✓ (son côté) | `comptes-et-equipe.md`, l. 68 |
| La société : Cabinet comptable | ✓ | — | — | — | 102 |
| La société : Comptes, Vérification, Identité, Établissements, Paramètres fiscaux, Les caisses, Télécharger les documents | ✓ | aut. | aut. (sa portée) | — | 102, 105 ; `ecrans.md`, l. 67 |
| La société : Journal d'audit | ✓ | — | — | — | `ecrans.md`, l. 67 |
| La société : Données personnelles | ✓ | ✓ | — | — | N21.1 ; `donnees-personnelles.md`, l. 20 |
| La société : API et webhooks | ✓ | ✓ | — | — | E22.1 ; si Q22.1 |
| La société : Intégrations | ✓ | ✓ | — | — | E23.10 ; si Q23.1 |
| La société : Abonnement | ✓ | lecture, sans bouton | — | — | E24.4 ; `abonnements.md`, l. 32 |
| La société : Assistance de PILIQI | ✓ | — | — | — | N25.19 ; `administration-de-l-editeur.md`, l. 39 et 42 |

En bas du menu : la version des règles et son lien (`ecrans.md`, l. 65 et 66), puis les liens de D6.

*Espace du cabinet* (image `modeles/ecrans/cabinet/212-identite-du-cabinet.webp`, non ouverte, citée par l'étude 22 ; code `sideCab`, `app-fin2.js`, l. 95 à 118).

| Entrée | Propriétaire du cabinet | Signataire, chef de mission, collaborateur comptable, assistant, consultation | Gestionnaire de paie | Juriste | Source |
|---|---|---|---|---|---|
| Tableau de bord, À traiter, Échéancier, Messagerie | ✓ | ✓ (ses dossiers) | Échéancier social, Messagerie | Échéancier, Messagerie | 110 ; code `sideCab` (comptes « sarah » et « marc ») |
| Clients (dossiers) | ✓ (tous) | ses dossiers | « Paie · <dossier> » de ses dossiers | « Juridique », ses dossiers | `cabinets.md` ; `equipe-du-cabinet.md` |
| Cabinet : Collaborateurs et droits, Veille et mises à jour | ✓ | Veille et mises à jour | Veille et mises à jour | Veille et mises à jour | 212 ; `ecrans.md`, l. 65 ; `equipe-du-cabinet.md` (seul le propriétaire gère les membres) |
| Cabinet : Journal d'audit | ✓ | — | — | — | 215, 221 |
| Cabinet : Données personnelles | ✓ | — | — | — | R21.1 |
| Cabinet : API et webhooks | ✓ | — | — | — | R22.1 ; si Q22.1 |
| Cabinet : Abonnement | ✓ | — | — | — | R24.2 |
| Cabinet : Assistance de PILIQI | ✓ | — | — | — | R25.2 |

Le cabinet facture ses honoraires dans ses établissements, par leur panneau (premier tableau).

*Espace de l'éditeur* (`administration-de-l-editeur.md` ; section 6 de l'étude 25, l. 867) : « Tableau de bord », « Sociétés », « À traiter », « Récupérations », « Ouvertures », « Abonnements », « Attestations », « Violations et demandes », « Journal de l'éditeur » ; pour l'administrateur de l'éditeur, aussi « Opérateurs », « Journaux du système », « Statistiques ». En tête : le nom de l'opérateur, son rôle, « Session jusqu'à HH:MM », « Se déconnecter ». Ni cloche de société, ni palette des écrans d'une société, ni « Aide et contact ». Sous Q26.3 a, aussi « Maintenances » (N26.8).

*Menu du compte, partout* (E26.1, E26.2, R26.1) : le nom, le rôle ; « Votre profil » ; « Mes établissements » (espace de la société, établissements de la portée) ; « Thème » (sous Q26.1) ; « Aide et contact » ; « Déconnexion ». Dans la démonstration seulement : « Changer de personne (démonstration) ».

**Manques d'écrans.**

| Repère | Manque | Suite |
|---|---|---|
| M26.20 | Menu final de chaque espace, et un seul menu de la société | E26.3, E26.4, R26.1 ; Q26.6 |
| M26.21 | Menu du compte : profil, aide, pages légales | E26.1, E26.2, R26.1 ; D6 |
| M26.22 | Pages d'erreur, de maintenance, de trop de demandes ; bandeau de connexion perdue | N26.1 à N26.4 |
| M26.23 | Carte de notification du modèle A | N26.5, R26.2 |
| M26.24 | Images « téléphone » en cartes ; noms longs avec bulle ; heure répétée au journal d'audit ; champ de photo | E26.5, E26.7 ; E26.6 ; E26.10 |

### 3.4 L'isolation

| Écran commun | Ce qui pourrait révéler un autre établissement ou une autre société | Ce que les règles tiennent | Ce qui manque |
|---|---|---|---|
| Pages de refus | Un code de réponse, un délai ou un texte différents pour une fiche d'un autre établissement et pour une fiche absente | Le texte (`ecrans.md`, l. 59 à 61) | Même code de réponse (404) et même chemin de code pour les deux ; « Cette page n'est pas ouverte à votre compte. » (403) seulement pour un écran de l'espace courant : IL26.1 |
| Cloche et cartes | Une notification qui nomme un établissement que le compte ne voit plus (administrateur dont la portée a changé, responsable déplacé) | La cloche ne montre que les notifications du compte (`ecrans.md`, l. 43) | Ne montrer que celles dont l'établissement et la société sont encore dans sa portée : IL26.2 |
| Menu du compte | La liste « Mes établissements » | La portée (`comptes-et-equipe.md`) | Seulement les établissements de la portée, jamais leur nombre dans la société : IL26.3 |
| Palette Ctrl K | Un écran d'un autre établissement, une fiche | Écrans permis, sans fiche, sans serveur (l. 57) | La liste de la palette se bâtit des gardes de la session, dans la page ; aucune adresse d'un autre établissement : IL26.4 |
| « Écran indisponible », erreur du serveur | Le texte d'une erreur (nom de table, d'établissement) | « sans le texte de l'erreur » (l. 63) | La référence montrée est tirée au hasard, jamais un `id` : IL26.5 |
| Démonstration | Un vrai numéro (SIREN, SIRET, IBAN, EAN) | `demonstration.md`, l. 33 | F26.3, F26.6, F26.7 ; IL26.6 |
| Adresses de la maquette | Un numéro qui se suit (`p9`, `cl3`) dit combien de fiches existent | `CLAUDE.md` (« une ligne ne s'y désigne jamais par son `id`, seulement par son uuid ») | F26.8 |

### 3.5 La vitesse

| Écran commun | Ce qu'il lit | Index ou table | Manque |
|---|---|---|---|
| Menus | Rien de plus que la session : les gardes lisent les autorisations du compte, déjà chargées ; aucun nombre (`tableau-de-bord.md`, l. 31) | — | — |
| Menu du compte | Les établissements de la portée : uuid, code, nom | `affectations` (compte, établissement) | — |
| Cloche | Le nombre de notifications non lues du compte, puis, à l'ouverture, les 20 dernières | `notifications` n'a aucun index (`cahier/2`, `notifications.md`) | M26.25 : index (notifiable_type, notifiable_id, created_at desc) et index partiel (notifiable_type, notifiable_id) où read_at est nul |
| Cartes (toutes les 30 secondes) | Les notifications du compte créées depuis la dernière lecture et jamais montrées en carte, trois au plus | Même index ; aucune colonne pour « montrée » | M26.26 : colonne `montree_en_carte_le` (timestamptz, nulle) ; la marque s'écrit à l'affichage, par un geste sans jeton, et n'écrit rien d'autre |
| Palette Ctrl K | Rien : la liste est dans la page | — | — |
| Pages de refus et d'erreur | Rien de plus que la garde | — | — |
| Bandeau de maintenance (Q26.3 a) | La prochaine maintenance annoncée | Table du site `maintenances` | M26.27 (sous Q26.3 a) |
| Thème (Q26.1 a) | La préférence du compte, lue avec la session | `users.theme` | M26.28 (sous Q26.1 a) |

### 3.6 Le lot du code

| Repère | Lot | Manque |
|---|---|---|
| M26.29 | L86 | La finition n'a ni le menu final de chaque espace, ni les pages N26.1 à N26.4, ni la carte du modèle A, ni l'impression ; « WCAG 2.1 niveau AA dans l'espace de la société et sur téléphone » (ENF-19) est plus étroit que `ecrans.md`, l. 55 (« les écrans visent le niveau AA ») : C26.4 |
| M26.30 | L86 | Tests en navigateur à ajouter : chaque page de refus et d'erreur dans les trois espaces (texte, code de réponse, aucune fuite) ; la carte (8 secondes, trois au plus, une à l'ouverture de la session, jamais revue, annoncée, sans glissement avec « réduire les animations ») ; le menu de chaque compte de `COMPTES.md` comparé aux gardes de ses écrans (`ecrans.md`, l. 62), le tableau de la section 3.3 servant à la relecture ; l'impression d'une liste ; le téléphone à 390 px (cartes) |
| M26.31 | L87 | Les en-têtes de sécurité et la politique de contenu de D5, avec un test qui lit les en-têtes de chaque espace et de chaque page publique |
| M26.32 | L88 | La police dans la page (S157), la politique de contenu de la démonstration en `meta` et du serveur, le retrait de « (proposé) » (F26.13), le stockage de Q26.2, la vérification de chaque numéro fictif (F26.3 à F26.7) avant la mise en ligne ; L88 cite encore « le champ `version` du fichier des cas de référence » et « les cas de référence de la version publiée » (C26.3) |
| M26.33 | `cahier/2` | `notifications` : M26.25, M26.26 ; sous Q26.1 a, `users.theme` ; sous Q26.3 a, la table du site `maintenances` (id, uuid, debut, fin, texte, annoncee_par, created_at), lue par tous les espaces, écrite dans l'espace de l'éditeur |

## 4. Décisions de droit

Six décisions, prises là où aucune règle ne décide, ou pour donner leurs sources à des règles qui n'en ont pas. Chacune est écrite comme une entrée du `cahier/4`, à numéroter par le coordinateur. Aucune ne fait appel à un service extérieur.

### Texte de D1

```markdown
## D1 · Accessibilité : aucune déclaration due par PILIQI ; le niveau AA gardé partout, par choix ; les pages vues par les clients des sociétés

**Question.** PILIQI doit-il une déclaration d'accessibilité, un schéma pluriannuel, un niveau fixé par la loi ? Qu'en est-il des pages que voient les clients particuliers des sociétés (devis, facture, paiement) ?

**Décision de Claude.** PILIQI est vendu à des entreprises : ce n'est pas un service « fourni aux consommateurs » au sens de la directive (UE) 2019/882, et l'éditeur n'est pas une personne visée par l'article 47 de la loi n° 2005-102. Aucune déclaration d'accessibilité ni aucun schéma ne sont dus. PILIQI garde, par choix de l'éditeur, le niveau AA du WCAG 2.1 dans ses trois espaces, ses pages publiques, sa démonstration et chaque page ouverte par un lien reçu par e-mail. Une société qui vend à des particuliers en ligne peut être tenue, pour elle-même, par la directive ; PILIQI lui donne des pages au niveau AA et ne fait aucune déclaration à sa place.

**Pourquoi**
- La directive vise, parmi les services, les services de commerce électronique et les logiciels dédiés fournis aux consommateurs après le 28 juin 2025 [S1, art. 2, § 2 ; art. 31, § 2] ; le consommateur est une personne physique qui agit hors de son activité professionnelle [S1, art. 3, point 22] ; le service de commerce électronique est fourni à la demande d'un consommateur en vue de conclure un contrat de consommation [S1, art. 3, point 30].
- Les microentreprises qui fournissent des services (moins de dix personnes, chiffre d'affaires ou bilan d'au plus 2 millions d'euros) en sont exemptées [S1, art. 3, point 23 ; art. 4, § 5].
- Le prestataire tenu donne, dans ses conditions générales, les informations de l'annexe V [S1, art. 13, § 2 ; annexe V].
- En France, les opérateurs économiques fournissent des services conformes aux exigences d'accessibilité, « sans préjudice des articles 47 et 48 de la loi n° 2005-102 » ; les entreprises de moins de dix personnes qui fournissent des services, au chiffre d'affaires ou au bilan d'au plus deux millions d'euros, en sont dispensées [S2, art. L. 412-13, I] ; parmi les services visés figure le commerce électronique [S2, art. D. 412-50, I, 5°] ; le prestataire de services est celui qui fournit un service sur le marché de l'Union ou propose de fournir un service aux consommateurs [S2, art. D. 412-50-1, 1°, issu du décret n° 2026-883 du 23 septembre 2026].
- L'article 47 de la loi n° 2005-102 vise les personnes publiques, les personnes chargées d'une mission de service public et les entreprises dont le chiffre d'affaires en France dépasse un seuil fixé par décret (250 millions d'euros) [S3] ; il n'est lu qu'en résumé.
- `ecrans.md`, l. 39 et 55, et ENF-19 fixent déjà le niveau AA.

**Ce que PILIQI fait**
1. Trois espaces, espace de l'éditeur, pages publiques, démonstration et pages des liens reçus par e-mail : niveau AA du WCAG 2.1, testé en clair et en sombre (`ecrans.md`, l. 54 et 55).
2. Une page publique « Accessibilité » dit ce que vise PILIQI et comment signaler une difficulté (« Aide et contact »), sans écrire « conforme » tant qu'aucun audit n'est fait (section 9, PC26.1).
3. Les pages d'un devis, d'une facture ou d'un paiement reçues par un client particulier gardent le niveau AA ; « Aide et contact » de PILIQI y renvoie vers la société, jamais vers l'éditeur pour le contenu.
4. Aucune déclaration ni aucun schéma pluriannuel ; aucune mention « conforme » ; rien dans les conditions générales des sociétés.

**Ce sur quoi repose la décision (à confirmer)**
- Directive (UE) 2019/882, art. 2, 3, 4, 13, 31 et 32, annexe V [S1].
- Code de la consommation, art. L. 412-13, D. 412-50 et D. 412-50-1 [S2], lus dans une copie de la base LEGI (Légifrance ayant refusé l'accès).
- Loi n° 2005-102, art. 47, et décret n° 2019-768 [S3], lus en résumé.

**Questions au professionnel**
- Le lien d'un devis ou d'un paiement qu'une société envoie à un client particulier fait-il d'elle un fournisseur de service de commerce électronique au sens de la directive, et PILIQI doit-il lui donner les informations de l'annexe V pour ses conditions ?
- Une page qui dit « PILIQI vise le niveau AA » sans audit est-elle permise ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D2

```markdown
## D2 · Langue : tout PILIQI en français

**Question.** Dans quelle langue PILIQI écrit-il ses écrans, ses messages, ses e-mails et ses documents ? Quels mots étrangers garde-t-il ?

**Décision de Claude.** Tout ce que PILIQI montre ou envoie est en français : écrans, menus, bulles, alertes, messages brefs, cartes, e-mails, PDF, exports lisibles, pages publiques, démonstration, espace de l'éditeur. Un mot étranger ne paraît que s'il n'a pas d'équivalent français en usage chez celui qui lit, et il s'explique une fois par la bulle « i » (« API », « webhooks », « Factur-X »). Le nom d'une touche reste celui du clavier (« Ctrl K »). Aucun message ne montre un nom de code, de classe, de table, de route, de file ou d'exception.

**Pourquoi**
- L'emploi du français est obligatoire dans la désignation, l'offre, la présentation, le mode d'emploi, la description de l'étendue et des conditions de garantie d'un bien ou d'un service, et dans les factures et quittances [S4, art. 2].
- Les listes de termes publiées au Journal officiel n'obligent que les services de l'État et les personnes chargées d'une mission de service public [S4] : PILIQI les suit quand elles donnent un mot courant, sans y être tenu.
- `ecrans.md`, l. 24, veut des alertes claires, en français, jamais d'erreur technique.

**Ce que PILIQI fait**
1. Le catalogue des messages est en français ; chaque texte nouveau y entre.
2. Les mots étrangers gardés : « API », « webhooks », « Factur-X », « e-reporting », « e-mail » ; chacun a sa bulle une fois par écran.
3. Les noms de touches restent ceux du clavier ; la palette dit « Aller à un écran ».
4. Aucune décision ici sur une traduction placée à côté du français dans les documents d'une société qui vend hors de France (`territoires-et-ventes-hors-de-france.md`).

**Ce sur quoi repose la décision (à confirmer)**
- Loi n° 94-665 du 4 août 1994, art. 2 [S4], lue par la page du ministère de la Culture ; Légifrance a refusé l'accès, et aucune copie de la base LEGI n'a été trouvée pour cette loi non codifiée.

**Questions au professionnel**
- Les mots « webhooks » et « e-reporting » sont-ils permis dans un service vendu en France, expliqués par une bulle ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D3

```markdown
## D3 · Ce que PILIQI garde dans le navigateur

**Question.** Hors des témoins de la connexion, que PILIQI peut-il écrire dans le navigateur (`localStorage`, `sessionStorage`, IndexedDB, cache) ? Et la démonstration ?

**Décision de Claude.** Tout ce qui est écrit ou lu dans le navigateur est un traceur au sens de la loi, quel que soit l'endroit. PILIQI n'en pose que de ceux que la loi exempte de consentement : la connexion et sa sécurité (témoins listés dans « Cookies et traceurs »), la saisie non envoyée gardée après la fin d'une session (`connexion-et-securite.md`, l. 31), le choix du thème s'il est gardé dans le navigateur (Q26.1). Chacun est listé dans « Cookies et traceurs », avec sa durée. Tout autre traceur se soumet d'abord à l'éditeur (`ecrans.md`, l. 39). La démonstration n'en pose aucun (`demonstration.md`) : son état vit en mémoire (Q26.2).

**Pourquoi**
- Tout accès ou toute inscription d'informations dans le terminal de l'utilisateur demande son consentement, sauf s'il a pour finalité exclusive de permettre ou faciliter la communication par voie électronique, ou s'il est strictement nécessaire à la fourniture d'un service expressément demandé [S6].
- La CNIL range parmi les traceurs exemptés ceux de l'authentification et de sa sécurité, ceux qui gardent le choix de l'utilisateur sur les traceurs, ceux de la personnalisation de l'interface (langue, présentation) quand elle est attendue par l'utilisateur, l'équilibrage de charge, le panier [S6, S7].

**Ce que PILIQI fait**
1. « Cookies et traceurs » liste chaque témoin et chaque autre écriture dans le navigateur : nom, finalité, durée (section 9, CT26.1 à CT26.3).
2. La saisie gardée après la fin d'une session est effacée dès qu'elle est envoyée ou abandonnée ; jamais un mot de passe ni un code.
3. Aucun traceur de mesure d'audience, ni de PILIQI ni d'un autre site.
4. La démonstration n'écrit rien dans le navigateur ; un rechargement la remet à son départ (Q26.2).

**Ce sur quoi repose la décision (à confirmer)**
- Loi n° 78-17, art. 82 [S6], lu par la page de la CNIL ; lignes directrices et recommandation de la CNIL du 17 septembre 2020 [S7], lues en résumé par la même page.

**Questions au professionnel**
- Le choix du thème gardé dans le navigateur est-il bien une personnalisation exemptée, sans bandeau ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D4

```markdown
## D4 · Heure légale et heure répétée : les sources de la règle

**Question.** Sur quoi repose la règle de l'heure répétée (`outillage.md`, l. 60), et quels territoires changent d'heure ?

**Décision de Claude.** Rien ne change à la règle : elle reçoit ses sources. L'heure d'été commence et finit à 1 heure du matin, temps universel, le dernier dimanche de mars et le dernier dimanche d'octobre, pour la France métropolitaine ; elle ne s'applique pas aux territoires d'outre-mer de l'Union ; Saint-Pierre-et-Miquelon change d'heure selon le calendrier nord-américain. PILIQI lit les dates dans la base des fuseaux de son serveur, à jour à chaque mise en production, jamais dans un tableau écrit à la main.

**Pourquoi**
- Directive 2000/84/CE, art. 2 et 3 (début et fin à 1 heure, temps universel, les derniers dimanches de mars et d'octobre), art. 6 (non applicable aux territoires d'outre-mer) [S9].
- Décret n° 2017-292 (temps universel coordonné, heure légale de chaque territoire) [S10], lu en résumé.

**Ce que PILIQI fait**
1. `outillage.md`, l. 60, tel quel : « (heure d'été) » ou « (heure d'hiver) » au journal des événements et au journal d'audit, à l'heure répétée seulement.
2. Les territoires sans changement d'heure (Guadeloupe, Martinique, Guyane, La Réunion, Mayotte, Saint-Martin, Saint-Barthélemy) n'ont jamais de mention.
3. Le test de L05 couvre la métropole (dernier dimanche d'octobre) et Saint-Pierre-et-Miquelon (premier dimanche de novembre).

**Ce sur quoi repose la décision (à confirmer)**
- Directive 2000/84/CE [S9] ; décret n° 2017-292 [S10].

**Questions au professionnel**
- Aucune.

**État.** Décision de Claude du 13/12/2026 (sources d'une règle existante).
```

### Texte de D5

```markdown
## D5 · Les en-têtes de sécurité des trois espaces et des pages publiques

**Question.** Quelle politique de contenu et quels en-têtes de sécurité PILIQI envoie-t-il dans les espaces des établissements, de la société et du cabinet, et sur ses pages publiques ?

**Décision de Claude.** Chaque réponse de PILIQI porte une politique de contenu qui n'ouvre que PILIQI lui-même, et les en-têtes qui empêchent l'inclusion dans un cadre, le flairage du type, la fuite d'adresse et la mise en cache des pages d'un compte. L'espace de l'éditeur garde les siens, plus stricts (`administration-de-l-editeur.md`, l. 69) ; la démonstration les siens (`demonstration.md`).

**Pourquoi**
- La CNIL demande de chiffrer les échanges, de protéger les témoins de session, de limiter ce qu'un site dit de l'existence d'un compte et de ne mettre aucune donnée personnelle dans une adresse [S11].
- Le guide de l'ANSSI sur la sécurisation des sites web recommande une politique de contenu, HSTS et des témoins protégés [S12], lu en résumé seulement (document introuvable à son adresse le 13/12/2026).
- Le responsable et le sous-traitant prennent les mesures de sécurité appropriées (RGPD, art. 32, cité par l'étude 25, non relu ici).

**Ce que PILIQI fait**
1. Politique de contenu : `default-src 'self'` ; scripts et styles de PILIQI seulement, chacun avec un nonce par réponse ; `img-src 'self' data: blob:` ; `font-src 'self'` ; `connect-src 'self'` ; `frame-src 'self'` (aperçu d'un PDF) ; `frame-ancestors 'none'` ; `form-action 'self'` (`ecrans.md`, l. 51) ; `base-uri 'self'` ; `object-src 'none'`. Si Filament, Livewire ou Alpine demandent davantage (`'unsafe-eval'`, `'unsafe-inline'`), L87 essaie d'abord leur version sans `eval`, puis soumet à l'éditeur ce qui reste.
2. `Strict-Transport-Security` de deux ans, avec les sous-domaines ; `X-Content-Type-Options: nosniff` ; `Referrer-Policy: same-origin`, et `no-referrer` sur les pages ouvertes par un lien secret ; `Permissions-Policy` qui ferme caméra, micro et localisation (la photo passe par le champ de fichier, `ecrans.md`, l. 34) ; `Cross-Origin-Opener-Policy: same-origin`.
3. `Cache-Control: no-store` sur chaque page d'un compte et chaque lien secret.
4. Les rapports de la politique de contenu vont à PILIQI lui-même, au journal technique, jamais à un autre site.
5. Un test de L87 lit les en-têtes de chaque espace, d'une page publique et d'un lien secret.

**Ce sur quoi repose la décision (à confirmer)**
- CNIL, « Sécuriser les sites web » [S11] ; ANSSI, recommandations pour la sécurisation des sites web [S12], en résumé.

**Questions au professionnel**
- Aucune ; à revoir par un audit de sécurité avant la production.

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D6

```markdown
## D6 · Les informations légales atteignables depuis chaque espace

**Question.** Les mentions légales, la politique de confidentialité, « Cookies et traceurs », les conditions générales et « Aide et contact » sont-elles atteignables depuis les espaces de PILIQI, et pas seulement depuis les pages publiques ?

**Décision de Claude.** Oui. Le menu du compte de chaque espace (établissement, société, cabinet) et le pied des pages de connexion portent « Aide et contact », puis un lien « Informations légales » qui ouvre, dans un nouvel onglet, la page publique qui réunit les mentions légales, la confidentialité, « Cookies et traceurs », l'accessibilité et les conditions générales. L'espace de l'éditeur ne les porte pas.

**Pourquoi**
- Les informations sur le traitement se donnent à la personne au moment où ses données sont collectées, et restent atteignables [S8, art. 13, § 1 et § 2] ; elles n'ont pas à être redonnées à qui les a déjà [S8, art. 13, § 4].
- Les mentions légales d'un service en ligne doivent être accessibles (loi n° 2004-575, art. 1-1 et 19, cités par `ecrans.md`, l. 39 ; lecture tentée le 13/12/2026 sans succès [S5]).
- `comptes-et-equipe.md`, l. 27 et 28, donne déjà une information courte sur les pages qui collectent et les droits par « Aide et contact ».

**Ce que PILIQI fait**
1. Menu du compte, dans les trois espaces : « Votre profil », « Aide et contact », « Informations légales », « Déconnexion » (E26.1, E26.2, R26.1).
2. Pages de connexion et pages des liens reçus par e-mail : les mêmes liens en pied de page.
3. Aucun texte légal recopié dans l'application : un seul texte, celui des pages publiques, daté.

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 13 [S8] ; loi n° 2004-575, art. 1-1 et 19 [S5], non lus (lecture tentée).

**Questions au professionnel**
- Aucune.

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Compléments d'entrées existantes de `cahier/4`

| Entrée | Complément |
|---|---|
| R26 (l. 2991, pages publiques : mentions légales, témoins, langue, accessibilité) | L'accessibilité vaut aussi pour les trois espaces, l'espace de l'éditeur, la démonstration et les liens reçus par e-mail, toujours sans déclaration due (D1) ; la langue vaut pour tout PILIQI (D2) ; « Cookies et traceurs » liste aussi ce qui s'écrit hors des témoins (D3) ; les liens légaux depuis les trois espaces (D6) ; question nouvelle au professionnel : celles de D1 |
| R23 (données de l'inscription et de la connexion) | La saisie non envoyée gardée après la fin d'une session est un traceur exempté, listé (D3) |

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | Maquette |
|---|---|---|---|---|
| D1 | Accessibilité | Aucune déclaration due ; niveau AA gardé partout par choix ; pages des clients au niveau AA, sans déclaration pour la société | LR26.9 | Page publique (PC26.1) |
| D2 | Langue | Tout en français ; mots étrangers gardés expliqués par une bulle ; aucun nom de code | LR26.10 | Toutes les images |
| D3 | Navigateur | Seulement des traceurs exemptés, tous listés ; rien dans la démonstration | LR26.8, LR26.11 | E26.1, F26.18 |
| D4 | Heure répétée | Sources de `outillage.md`, l. 60 | — | E26.6 |
| D5 | En-têtes de sécurité | Politique de contenu de PILIQI seul, HSTS, `no-store`, sans cadre | LR26.7 | — |
| D6 | Informations légales | « Aide et contact » et « Informations légales » au menu du compte des trois espaces | LR26.1 | E26.1, E26.2, R26.1 |

## 5. Questions à l'éditeur

Chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse ; elle ne remplace aucune décision écrite. Restent ouvertes, hors de cette partie, et rien ici ne bâtit sur leur option a : Q16.1, Q16.2, Q17.7, Q18.2, Q18.4, C19.12, Q22.1, Q23.1, Q23.6 à Q23.12, Q25.10 ; pour le code, Q24.1, Q24.4, Q24.5, Q25.7.

### Q26.1 · Où garder le choix du thème clair ou sombre ?

**Écrans.** E26.1, E26.2, R26.1.

**Le contexte.** La maquette garde le thème dans le navigateur (`localStorage`, `app-init.js`, l. 19 ; `app-ui.js`, l. 501), comme le fait Filament. `ecrans.md`, l. 39, soumet à l'éditeur tout traceur nouveau ; la CNIL exempte la personnalisation attendue (D3).

**Les options.**
- **a. Recommandée : le choix est gardé dans le compte, sur le serveur (« Comme l'appareil », « Clair », « Sombre », « Comme l'appareil » au départ) ; rien n'est écrit dans le navigateur.**
  - Conséquences : aucun traceur nouveau ; le choix suit la personne d'un appareil à l'autre ; une colonne `users.theme` (M26.28) ; le changement enregistre le choix sans jeton (ce n'est pas un geste de la liste de `paiements-et-avoirs.md`), puis change l'affichage dans la page.
- **b. Le choix gardé dans le navigateur, listé dans « Cookies et traceurs ».**
  - Conséquences : un traceur exempté de plus, à accepter par l'éditeur ; le choix se perd sur un autre appareil.
- **c. Aucun choix : le thème suit toujours l'appareil.**
  - Conséquences : rien à garder ; l'entrée « Thème » sort du menu du compte.

**État.** Option a par défaut.

### Q26.2 · Ce que la démonstration garde dans le navigateur

**Écrans.** Démonstration publique entière.

**Le contexte.** La maquette garde son état dans `localStorage` (`app-core.js`, l. 74 à 85), le thème aussi, et le module 1 écrit encore dans IndexedDB (`base/persistance.js`) ; `demonstration.md` dit « aucun traceur » et « aucun geste n'y calcule ni n'y enregistre rien ».

**Les options.**
- **a. Recommandée : rien n'est écrit dans le navigateur ; l'état vit en mémoire ; un rechargement ou « Réinitialiser » la remet à son départ ; le thème suit l'appareil.**
  - Conséquences : `demonstration.md` tenue sans exception ; `build.py --publique` retire `localStorage`, `sessionStorage` et IndexedDB, et un test du contrôle de L88 le vérifie.
- **b. `sessionStorage` seulement, effacé à la fermeture de l'onglet, listé sur la page de la démonstration.**
  - Conséquences : l'état survit à un rechargement ; un traceur exempté à écrire dans `demonstration.md`.
- **c. Comme aujourd'hui (`localStorage`).**
  - Conséquences : l'état reste après la fermeture ; contredit « aucun traceur ».

**État.** Option a par défaut.

### Q26.3 · Annoncer une maintenance

**Écrans.** N26.2, N26.8 ; EM26.1 (option c).

**Le contexte.** ENF-02 (`cahier/1`, l. 1350) interdit une maintenance planifiée en journée ouvrée et du 1er avril au 20 mai, et la place « la nuit ou le week-end » ; rien ne dit comment elle s'annonce ni ce que voit une personne pendant ce temps.

**Les options.**
- **a. Recommandée : l'éditeur annonce chaque maintenance dans son espace (N26.8) au moins 48 heures avant ; un bandeau d'information paraît dans les trois espaces et sur les pages de connexion pendant ces 48 heures ; pendant la maintenance, une page « PILIQI est en maintenance jusqu'à HH:MM. » (N26.2), sans aucun geste ; dans les 15 minutes qui précèdent, la caisse prévient « Maintenance dans 15 minutes : terminez la vente en cours. », sans rien bloquer.**
  - Conséquences : une table du site `maintenances` (M26.27) ; un écran de l'éditeur ; personne n'est surpris au milieu d'un geste.
- **b. La page seule, sans annonce.**
  - Conséquences : rien à écrire de plus ; une vente commencée échoue en maintenance.
- **c. L'option a, plus un e-mail au propriétaire de chaque société (EM26.1).**
  - Conséquences : un envoi de plus par maintenance à chaque société.

**État.** Option a par défaut.

### Q26.4 · Les codes EAN de la démonstration

**Écrans.** Données fixes des produits (F26.3).

**Le contexte.** Les codes commencent par 37 (attribué par GS1 France aux entreprises françaises) ; neuf sur dix ont une clé fausse ; un code juste pourrait être celui d'un vrai produit, ce que `demonstration.md` interdit pour les numéros d'entreprise et de compte.

**Les options.**
- **a. Recommandée : des codes de « circulation restreinte » (premier chiffre 2), que GS1 ne donne à aucun produit vendu partout, chacun avec sa clé juste ; `demonstration.md` ajoute « EAN » aux numéros vérifiés.**
  - Conséquences : aucun vrai produit possible ; le contrôle de la clé de L86 passe.
- **b. Des codes 37 avec leur clé juste, sans vérification possible dans la base de GS1.**
  - Conséquences : un code peut désigner un vrai produit.
- **c. Des codes 040 à 049 (usage interne d'une entreprise).**
  - Conséquences : aucun vrai produit ; codes de huit ou treize chiffres moins courants à la caisse.

**État.** Option a par défaut.

### Q26.5 · Passer de l'espace de la société à un établissement, et revenir

**Écrans.** E26.1, E26.2.

**Le contexte.** `ecrans.md`, l. 61, retire du menu du compte, dans le panneau d'un établissement, « Administration de la société » et « Changer d'établissement ». Le propriétaire et l'administrateur arrivent dans l'espace de la société (`comptes-et-equipe.md`, l. 31) et ouvrent un établissement par « Mes établissements » ; rien ne dit comment ils reviennent. Les règles parlent de « l'établissement de la session » (l. 61) et d'un « changement … d'établissement » qui touche la session (l. 64) : l'établissement tient à la session, non à l'onglet ; deux onglets partagent donc le même établissement.

**Les options.**
- **a. Recommandée : « Mes établissements » ouvre le panneau de l'établissement, dans le même onglet ; la session passe dans ce panneau ; dans le panneau, aucun chemin vers la société (l. 61 tenue) ; on revient à l'espace de la société par « Déconnexion » puis une nouvelle connexion, qui y mène.**
  - Conséquences : la règle reste entière ; une session n'a jamais deux établissements ; le test en navigateur vérifie qu'aucun lien vers la société n'existe dans le panneau ; un retour plus long pour le propriétaire.
- **b. Le panneau s'ouvre dans un nouvel onglet et l'onglet de la société reste ouvert, seulement si le code tient l'établissement par l'adresse (son uuid) et non par la session.**
  - Conséquences : change ce que les l. 61 et 64 appellent « l'établissement de la session » ; à décider avec L86.
- **c. Une entrée « Quitter l'établissement » dans le menu du compte, seulement pour une session ouverte dans l'espace de la société, jamais sur un poste reconnu.**
  - Conséquences : change l. 61 ; à décider par l'éditeur.

**État.** Option a par défaut.

### Q26.6 · Un seul menu de l'espace de la société

**Écrans.** E26.4.

**Le contexte.** La maquette montre deux menus pour le même espace : « Administration de la société » (images 102 et 105) et « Espace client (proposé) » (image 075), qu'on choisit dans le menu du compte (C26.2). PILIQI n'a qu'un panneau `societe`.

**Les options.**
- **a. Recommandée : un seul menu, qui garde chaque entrée des deux, en groupes : « Tableau de bord » ; « Activité » ; « Finances » ; « Mon cabinet » ou « Mon expert-comptable » ; « La société » (Comptes, Vérification, Identité, Établissements, Paramètres fiscaux, Les caisses, Télécharger les documents, Journal d'audit, Données personnelles, Abonnement, Assistance de PILIQI, et, si les questions sont acceptées, API et webhooks, Intégrations) ; un seul tableau de bord, celui de 075, qui reçoit les blocs de celui de « Administration de la société ».**
  - Conséquences : rien n'est retiré ; chaque entrée suit sa garde ; les deux images gardent leur contenu.
- **b. Deux menus, comme la maquette, avec un sélecteur dans le menu du compte.**
  - Conséquences : deux tableaux de bord à tenir ; un sélecteur de plus.
- **c. Le menu « Administration de la société » seul ; les finances et « Mon cabinet » dans son tableau de bord.**
  - Conséquences : retire des entrées acceptées ; à décider par l'éditeur.

**État.** Option a par défaut.

### Q26.7 · « Aide et contact » et « Contacter l'éditeur »

**Écrans.** E26.1, E26.2, R26.1 ; bandeaux de la partie 25.

**Le contexte.** Les bandeaux de suspension disent « Contacter l'éditeur » (`administration-de-l-editeur.md`, l. 53) ; les droits des personnes passent par « Aide et contact » (`comptes-et-equipe.md`, l. 28) ; la récupération de l'accès commence par cette page (l. 46) ; l'idée 132 du site public propose une adresse e-mail et une adresse postale, sans formulaire.

**Les options.**
- **a. Recommandée : « Aide et contact » au menu du compte ouvre, dans un nouvel onglet, la page publique « Aide et contact » (adresse e-mail et adresse postale de l'éditeur, sans formulaire) ; chaque « Contacter l'éditeur » y mène.**
  - Conséquences : rien de nouveau à garder ; aucun formulaire vers un autre site (`ecrans.md`, l. 51).
- **b. Un formulaire dans PILIQI, qui écrit dans « À traiter » de l'espace de l'éditeur.**
  - Conséquences : une table, une durée de conservation, des pièces jointes à contrôler.
- **c. Un lien `mailto:` seul.**
  - Conséquences : rien d'atteignable sans logiciel de messagerie.

**État.** Option a par défaut.

### Q26.8 · Connexion perdue hors de la caisse

**Écrans.** N26.4.

**Le contexte.** À la caisse, la vente attend et part au retour de la connexion (`caisse-et-clotures.md`, l. 28). Ailleurs, rien n'est dit ; Livewire montre par défaut une fenêtre d'erreur technique, ce que `ecrans.md`, l. 24, interdit.

**Les options.**
- **a. Recommandée : un bandeau « Connexion perdue : ce que vous venez de faire n'est pas encore enregistré. » ; les boutons qui écrivent se désactivent ; la saisie reste dans la page ; au retour de la connexion, le bandeau dit « Connexion revenue : renvoyez votre geste. » ; rien ne part de lui-même.**
  - Conséquences : aucune écriture en double ; le jeton de la demande rend un second envoi sans effet.
- **b. Le geste repart de lui-même au retour, avec son jeton, comme à la caisse.**
  - Conséquences : une file dans le navigateur pour chaque écran.
- **c. Rien : la fenêtre d'erreur de Livewire.**
  - Conséquences : contredit `ecrans.md`, l. 24.

**État.** Option a par défaut.

## 6. Écrans

### Ce qui vaut pour tous les écrans de la partie (dit ici une seule fois)

- Les écrans communs de la société et des établissements tirés de la maquette unique gardent leur aspect, complétés seulement de ce qu'une règle exige ; ceux du cabinet se modernisent ; les écrans nouveaux se dessinent au style nouveau de `ecrans.md` (modules 1 et 2), en clair et en sombre, à 1 280 et à 390 px.
- Les mots « magasin » des images existantes deviennent « établissement » à leur prochain dessin (07/12/2026 ; F26.1) : ce changement de mot vaut pour chaque image citée ici sans se répéter.
- Chaque fiche, établissement, société, notification se désigne par son uuid dans chaque adresse et chaque geste (`CLAUDE.md`, « Règles du projet ») ; jamais un numéro qui se suit (F26.8).
- Chaque geste qui ne change que l'affichage (ouvrir le menu du compte, la cloche, la palette, une bulle, fermer une carte, changer de thème à l'écran) n'appelle jamais le serveur (protocole, point 8) ; seul l'enregistrement du thème dans le compte (Q26.1 a) en appelle un, une fois.
- Aucun nombre dans un menu (`tableau-de-bord.md`, l. 31) ; la cloche n'est pas un menu et garde sa pastille (LR26.12).
- Données fictives des images : celles de la maquette, corrigées par F26.2 à F26.7 ; jamais une personne ni une société réelle.

### Écrans existants complétés

#### E26.1 · Barre du haut et menu du compte, panneau d'un établissement

- **Image « Tel qu'il est »** : `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp` (vue) ; code `app-real.js`, l. 204 à 232.
- **Tel qu'il est** : logo, mot de l'espace (« Magasin »), « Rechercher » avec « Ctrl K », cloche, bouton du compte (initiales, « H. Perrin », « Responsable du magasin de Montreuil ») ; menu du compte (code seul, aucune image) : « Thème clair ou sombre », « Changer de personne (démonstration) », « Déconnexion » ; hors du panneau, aussi « Administration de la société » et « Changer d'établissement ».
- **Ajout** :
  - au menu du compte, dans cet ordre : le nom et le rôle ; « Votre profil » (pages P1 à P16 du module 2) ; « Thème » (« Comme l'appareil », « Clair », « Sombre » ; Q26.1 a) ; « Aide et contact » et « Informations légales », chacun dans un nouvel onglet (D6, Q26.7 a) ; « Déconnexion » ;
  - une image du menu ouvert, en clair et en sombre, à 1 280 et à 390 px.
- **Changé** :
  - le rôle d'un administrateur se lit « Administrateur · <établissement> » (`ecrans.md`, l. 61) ;
  - « Thème clair ou sombre » devient « Thème », avec trois choix (Q26.1 a ; `ecrans.md`, l. 53 et 54).
- **Retiré** :
  - « Administration de la société » et « Changer d'établissement » du menu du compte dans le panneau, partout où la maquette les montre encore, la session étant toujours dans le panneau d'un établissement (`ecrans.md`, l. 61 ; Q26.5 a) ;
  - « Changer de personne (démonstration) » hors de la démonstration (`ecrans.md`, l. 19).
- **Vitesse** : rien de plus que la session.

#### E26.2 · Barre du haut et menu du compte, espace de la société

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/075-bonjour-j-morel.webp` (vue) ; `en-cours/images-module-2b/P1-profil-proprietaire-v2.html` (texte lu) ; code `app-real.js`, l. 204 à 232.
- **Tel qu'il est** : logo, « Espace client (proposé) », « Rechercher » avec « Ctrl K », cloche avec pastille « 2 », bouton du compte (« J. Morel », « Président · SAS Atelier Morel ») ; menu du compte (code) : « Mes établissements », « Thème clair ou sombre », « Changer de personne (démonstration) », « Déconnexion ».
- **Ajout** :
  - au menu du compte : « Votre profil » ; « Mes établissements » (établissements de la portée seulement ; ouvre le panneau de l'établissement, Q26.5 a ; IL26.3) ; « Thème » ; « Aide et contact » ; « Informations légales » ; « Déconnexion » ;
  - en bas du menu de gauche, sous la version des règles (`ecrans.md`, l. 65), rien de plus : les liens légaux sont au menu du compte.
- **Changé** :
  - « Espace client (proposé) » devient « Administration de la société », le mot que le code donne au menu de la société (`topbar`, `app-real.js`, l. 206) : une annotation de travail sort (`demonstration.md` ; F26.13), et l'espace n'a qu'un menu (Q26.6 a ; C26.2) ;
  - « Thème clair ou sombre » devient « Thème » (Q26.1 a).
- **Retiré** : « Changer de personne (démonstration) » hors de la démonstration (`ecrans.md`, l. 19).
- **Vitesse** : `affectations` du compte (uuid, code, nom des établissements de la portée).

#### E26.3 · Menu de l'établissement et « Coordonnées » (022 et 060)

- **Image « Tel qu'il est »** : `modeles/ecrans/etablissement/022-coordonnees-etablissement-mtr.webp` (vue) ; `modeles/ecrans/etablissement/015-produits-etablissement-mtr.webp` (vue) ; 060 (Lyon) suit 022.
- **Tel qu'il est** : menu de la section 3.3 (premier tableau) ; écran « Coordonnées » : carte « Le magasin » avec le nom, l'adresse et le SIRET (83920451700029), en lecture, et « Le nom, l'adresse et le SIRET du magasin se gèrent dans l'administration de la société » ; e-mail et téléphone ; « Références que vos fournisseurs vous donnent » (CLI-2473).
- **Ajout** : à la fin du groupe « Paramètres », pour qui y a droit, « API et webhooks » (E22.2, si Q22.1) et « Paiement en ligne » (E23.6, si Q23.1) ; rien d'autre : aucune règle lue n'ajoute de champ à « Coordonnées ».
- **Changé** :
  - « Charges du magasin », « Équipe du magasin », « Le magasin » et le texte de la carte disent « établissement » (07/12/2026 ; F26.1) ;
  - Données fixes : le SIRET de Montreuil suit le SIREN de Mobile Express choisi par F26.5.
- **Retiré** : rien.
- **Vitesse** : rien de plus.

#### E26.4 · Un seul menu de l'espace de la société

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/075-bonjour-j-morel.webp` (vue) ; `modeles/ecrans/societe/102-journal-d-audit.webp`, `modeles/ecrans/societe/105-etablissements.webp` (non ouvertes ; menu lu dans le code `sideSoc` et `sideSocProp`, `app-real.js`, l. 255 et suivantes).
- **Tel qu'il est** : deux menus (section 3.3, deuxième tableau, et C26.2).
- **Ajout** (Q26.6 a) : un seul menu, dans l'ordre du deuxième tableau de la section 3.3 ; dans « La société », après « Journal d'audit » : « Données personnelles » (N21.1), « API et webhooks » (E22.1, si Q22.1), « Intégrations » (E23.10, si Q23.1), « Abonnement » (E24.4), « Assistance de PILIQI » (N25.19).
- **Changé** :
  - « Magasins » (105) devient « Établissements » (F26.1) ;
  - les deux tableaux de bord deviennent un : celui de 075, qui reçoit les blocs du tableau de bord de « Administration de la société » (vérification, cabinet comptable, message de la TVA, graphiques) selon leurs gardes (Q26.6 a).
- **Retiré** : la carte « Ma démonstration » du tableau de bord (`app-real3.js`, l. 174 à 187 et 283 ; F26.17) : la démonstration d'une société n'existe plus (`demonstration.md`).
- **Vitesse** : rien de plus que la session.

#### E26.5 · Listes de l'établissement sur téléphone, en cartes

- **Image « Tel qu'il est »** : `modeles/ecrans/telephone/015-produits-etablissement-mtr.webp`, `modeles/ecrans/telephone/005-clients-etablissement-mtr.webp` (vues) ; les 74 images de `modeles/ecrans/telephone/` (mesurées).
- **Tel qu'il est** : des pages d'ordinateur rendues à 980 px de large : menu de gauche, tableaux à colonnes ; le bandeau de la démonstration chevauche « Règles à jour ».
- **Ajout** : chaque liste de l'établissement en cartes à 390 px (`ecrans.md`, l. 34 ; S102 du plan) : en tête le nom ou le numéro, l'état en mot et en couleur, le montant à droite ; une ligne d'informations ; le geste principal ; menu dans un tiroir ; les 74 images refaites à 390 px.
- **Changé** : rien du contenu.
- **Retiré** : rien.
- **Vitesse** : la même lecture que la liste (une page, la période du mois).

#### E26.6 · Journal d'audit : l'heure répétée

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/102-journal-d-audit.webp` (non ouverte) ; code `pgAudit`, `app-m1.js`, l. 1074.
- **Tel qu'il est** : colonnes Date, Catégorie, Action, Établissement, Auteur ; aucune entrée à une heure répétée.
- **Ajout** : Données fixes : deux entrées le dimanche 31/10/2027 à 02:30, l'une « 31/10/2027 02:30 (heure d'été) », l'autre « 31/10/2027 02:30 (heure d'hiver) » (`outillage.md`, l. 60 ; D4 ; AM-13 du plan).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : rien de plus (le libellé se calcule de l'instant UTC).

#### E26.7 · Noms longs

- **Image « Tel qu'il est »** : `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp` (vue), `modeles/ecrans/etablissement/040-tableau-de-bord-etablissement-lyo.webp` (non ouverte), `modeles/ecrans/societe/075-bonjour-j-morel.webp` (vue).
- **Tel qu'il est** : « Montreuil · Croix-de-Chav… » coupé sans bulle en tête du menu ; « Qui regarde » coupé (« … du magasin de Mont »).
- **Ajout** : la bulle du nom entier au survol et au focus, lue par les lecteurs d'écran (AM-10 du plan ; `ecrans.md`, l. 55).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : rien.

#### E26.8 · « La société » de Vincennes et de Lyon (029 et 042)

- **Image « Tel qu'il est »** : `modeles/ecrans/telephone/029-la-societe-etablissement-vin.webp`, `modeles/ecrans/telephone/042-la-societe-etablissement-lyo.webp` (non ouvertes).
- **Tel qu'il est** : le même écran que 003 (fonction `pgLaSociete`), sans entrée d'étude.
- **Ajout** : celui de E3.3 de l'étude 3, tel quel.
- **Changé** : Données fixes de chaque établissement.
- **Retiré** : rien.
- **Vitesse** : celle de E3.3.

#### E26.9 · Pages de refus

- **Image « Tel qu'il est »** : images du module 1 (pages « Page introuvable. » et « Cette page n'est pas ouverte à votre compte. ») ; code `app-m1.js`, l. 140 à 148.
- **Tel qu'il est** : conforme à `ecrans.md`, l. 59 à 61.
- **Ajout** : rien à l'image ; au code : le code de réponse et le chemin de code de IL26.1.
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : rien.

#### E26.10 · Le champ de photo, sur téléphone

- **Image « Tel qu'il est »** : `modeles/ecrans/telephone/021-livre-de-police-etablissement-mtr.webp` (non ouverte) ; code `app-livre.js`, l. 631 (« Ajouter des photos de l'objet », `image/*,.heic`), `app-real.js`, l. 98 (`.pdf,.jpg,.jpeg,.png`), `app-fin3.js`, l. 85 (« Photo ou PDF du justificatif »).
- **Tel qu'il est** : chaque champ a sa liste de types ; aucun n'est dessiné à 390 px.
- **Ajout** : à 390 px, le champ ouvert par le système (appareil photo ou fichier), sans attribut qui force l'appareil photo (`ecrans.md`, l. 34 ; S160 du plan).
- **Changé** : rien (les listes de types diffèrent d'un champ à l'autre ; aucune règle ne les unit).
- **Retiré** : rien.
- **Vitesse** : rien.

### Écrans du cabinet à moderniser

#### R26.1 · Barre du haut, menu du compte et menu du cabinet

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/212-identite-du-cabinet.webp` (non ouverte, citée par l'étude 22) ; `modeles/ecrans/cabinet/209-cabinet-exemple.webp` (non ouverte) ; code `sideCab`, `app-fin2.js`, l. 95 à 118.
- **Modernisé** : barre et menu du compte comme E26.2 (« Votre profil », « Thème », « Aide et contact », « Informations légales », « Déconnexion ») ; menu du cabinet du troisième tableau de la section 3.3, avec « Données personnelles » (R21.1), « API et webhooks » (R22.1, si Q22.1), « Abonnement » (R24.2), « Assistance de PILIQI » (R25.2) pour le propriétaire du cabinet ; la version des règles en bas (`ecrans.md`, l. 65 et 66).
- **Retiré** : le groupe « Proposé · cahier des charges » de 212 (annotation de travail, `demonstration.md`).
- **Vitesse** : rien de plus que la session.

#### R26.2 · Cloche et cartes de notification du cabinet

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/209-cabinet-exemple.webp` (non ouverte) ; code `app-ui.js`, l. 489.
- **Modernisé** : cloche, liste et cartes comme N26.5.
- **Vitesse** : celle de N26.5.

### Écrans nouveaux

#### N26.1 · Erreur du serveur

- **Où** : trois espaces, pages publiques, liens reçus par e-mail ; espace de l'éditeur à son style.
- **Contenu** : titre « Une erreur est survenue » ; « Votre dernier geste n'a peut-être pas été enregistré. Rechargez la page pour le vérifier. » ; « Référence : <8 caractères tirés au hasard> » (IL26.5) ; « Revenir au tableau de bord » ; menu du compte gardé ; jamais le texte de l'erreur (`ecrans.md`, l. 24 et 63).
- **États** : clair, sombre ; 1 280 et 390 px.
- **Vitesse** : rien (aucune lecture).

#### N26.2 · Maintenance (Q26.3 a)

- **Où** : partout, sauf l'espace de l'éditeur.
- **Contenu** : avant, un bandeau bleu « Maintenance prévue le JJ/MM/AAAA de HH:MM à HH:MM : PILIQI sera indisponible. » ; pendant, une page « PILIQI est en maintenance jusqu'à HH:MM. Vos données sont gardées. » sans aucun geste ; dans les 15 minutes qui précèdent, la caisse prévient « Maintenance dans 15 minutes : terminez la vente en cours. », sans bloquer aucune vente.
- **États** : bandeau ; page ; caisse ; clair, sombre ; 1 280 et 390 px.
- **Vitesse** : la prochaine maintenance (M26.27), lue avec la session.

#### N26.3 · Trop de demandes

- **Où** : trois espaces, hors de la connexion (qui a ses pages C3 et K3).
- **Contenu** : alerte « Trop de demandes en peu de temps : attendez une minute avant de recommencer. » ; le geste n'est pas fait.
- **États** : alerte dans un écran ; clair, sombre.
- **Vitesse** : rien.

#### N26.4 · Connexion perdue, hors de la caisse (Q26.8 a)

- **Où** : trois espaces.
- **Contenu** : bandeau orange en haut « Connexion perdue : ce que vous venez de faire n'est pas encore enregistré. » ; boutons qui écrivent désactivés ; au retour, bandeau vert « Connexion revenue : renvoyez votre geste. ».
- **États** : perdue, revenue ; clair, sombre ; 1 280 et 390 px.
- **Vitesse** : rien.

#### N26.5 · Carte de notification (modèle A)

- **Où** : établissement et société (le cabinet par R26.2).
- **Contenu** : en bas à droite (en bas, pleine largeur, à 390 px), au plus trois cartes ; chacune : icône, titre, une ligne, « Voir », croix ; huit secondes, arrêtées au survol et au focus ; à l'ouverture de la session, une seule carte « Vous avez N notifications non lues » ; une carte ne revient jamais ; elle n'écrit rien, hors la marque « montrée » (M26.26) ; annoncée aux lecteurs d'écran ; sans glissement avec « réduire les animations » (`ecrans.md`, l. 43 à 49 ; S139 et AM-6 du plan).
- **États** : une carte, trois cartes, ouverture de session ; clair, sombre ; 1 280 et 390 px.
- **Vitesse** : M26.25, M26.26.

#### N26.6 · Impression d'une liste et d'une fiche

- **Où** : listes et fiches des trois espaces.
- **Contenu** : la feuille sans menu, barre, bandeau ni boutons ; en tête le titre de l'écran, l'établissement ou la société, la période, « Imprimé le JJ/MM/AAAA à HH:MM » ; montants alignés à droite ; pied « Page n sur N » (LR26.5).
- **États** : liste, fiche ; A4 portrait.
- **Vitesse** : la même lecture que l'écran.

#### N26.7 · Palette « Aller à un écran » (Ctrl K)

- **Où** : trois espaces.
- **Contenu** : fenêtre au centre, champ « Aller à un écran », liste des écrans permis groupés comme le menu, touche Entrée, Échap ; aucun nom de fiche (`ecrans.md`, l. 57) ; à 390 px, ouverte par la loupe.
- **États** : vide, saisie, aucun résultat (« Aucun écran »), clair, sombre.
- **Vitesse** : rien (liste dans la page, IL26.4).

#### N26.8 · Maintenances, dans l'espace de l'éditeur (Q26.3 a)

- **Où** : espace de l'éditeur, administrateur de l'éditeur.
- **Contenu** : liste des maintenances (début, fin, texte, état « Annoncée », « En cours », « Terminée ») ; « Annoncer une maintenance » : début, fin, texte ; refus « Une maintenance s'annonce au moins 48 heures avant. », « Pas de maintenance en journée ouvrée (la nuit ou le week-end seulement), ni du 1er avril au 20 mai. » (ENF-02) ; inscrite au journal de l'éditeur.
- **États** : liste vide, annoncée, en cours ; clair, sombre ; 1 280 px.
- **Vitesse** : `maintenances` (debut), une page.

### E-mail

#### EM26.1 · Maintenance prévue (seulement sous Q26.3 c)

- **À** : le propriétaire de chaque société et de chaque cabinet.
- **Objet** : « PILIQI : maintenance prévue le JJ/MM/AAAA ».
- **Texte** : « PILIQI sera indisponible le JJ/MM/AAAA de HH:MM à HH:MM (heure de Paris). Vos données sont gardées. Terminez vos ventes en cours avant cette heure. »

### Défauts

Les données fixes y sont dites précisément : ce qui est faux, où, et ce qui le remplace. « Écart » : la même donnée diffère d'une partie à l'autre.

| Repère | Où | Ce qui est faux | Règle ou source | Correction |
|---|---|---|---|---|
| F26.1 | Images de `modeles/ecrans/` dessinées avant le 07/12/2026 : 001 et 022 (« Magasin », « Charges du magasin », « Équipe du magasin », « Le magasin », « Responsable du magasin de Montreuil »), 105 (« Magasins »), et les autres images de l'établissement ; déjà relevé par F1 de l'étude 2, F3.4, F4.1, F5.12, F6.2 | Le mot « magasin » ; le code n'en a plus aucun (0 occurrence dans `maquette/demo/*.js`) | Décision du 07/12/2026 (`CLAUDE.md`, rappels) | Chaque image prend les mots du code à son prochain dessin ; aucune image n'est redessinée pour ce seul mot |
| F26.2 | `app-fin.js`, l. 35 (Troc Multimédia) et l. 41 (Maison Ferrand) ; images `en-cours/images-module-03/E3.11-…`, `F3.15-…`, `en-cours/images-module-16/depart-R16.2-…` | « 47.79Z · Commerce de détail de biens d'occasion en etablissement » et « 47.29Z · Autres commerces de détail alimentaires en etablissement spécialisé » : le remplacement de « magasin » a réécrit un libellé officiel, sans accent | Libellés de la NAF rév. 2 (« … en magasin », « … en magasin spécialisé »), non relus sur le site de l'INSEE le 13/12/2026 ; C26.1 | Remettre le libellé officiel tel quel, cité entre guillemets comme libellé de l'INSEE ; le code de la NAF 2025 n'est pas cherché ici |
| F26.3 | Données fixes des produits (`app-etab.js`, l. 76 : `cb: '37' + 11 chiffres au hasard`) ; image `modeles/ecrans/etablissement/015-produits-etablissement-mtr.webp` | Neuf codes EAN-13 sur dix ont une clé fausse (3713831339465 : clé 7 attendue, 5 écrite ; 3714165906107, la carte microSD : 3 attendue, 7 écrite ; 3711952099042 ; 3712086319994 ; 3713898449941 ; 3711951113304 ; 3711884002828 ; 3714233016583 ; 3712019209518) ; seul 3712018223780 est juste ; le préfixe 37 est donné par GS1 France à de vraies entreprises | Clé EAN-13 (pondération 1 et 3) ; préfixes GS1 [S13], lus en résumé ; `demonstration.md` (« montants, mentions, numéros … sont justes ») | Q26.4 a : codes de circulation restreinte (premier chiffre 2), clé juste, fixés dans les données et non plus tirés |
| F26.4 | Carte microSD (SD-128) de Montreuil : `app-etab.js`, l. 76 (`stock` tiré au hasard), l. 130 à 138 (achats, inventaire) ; `app-etab2.js`, l. 246 à 257 (mouvements) ; images `modeles/ecrans/telephone/015-…` (stock 1, seuil 3), `en-cours/images-module-05/E5.2-fiche-produit-mouvements.html`, E5.10, E5.11 | Le stock affiché (1) ne découle pas des mouvements : l'inventaire d'ouverture du 12/01/2027 en compte entre 4 et 30 ; aucune facture d'achat validée n'en porte (seul le brouillon n° 4 en a 18 à 9,78 €) ; les ventes de la semaine montrée en retirent plus que le stock ; la colonne « après » de E5.2 est recalculée à rebours depuis 1 ; dans le scénario de caisse de E5.10 le stock passe à −1 alors que le tableau de bord dit qu'aucun stock n'est négatif ; les mouvements d'un même jour s'affichent du plus ancien au plus récent (tri stable sur la date seule) | `achats-et-stock.md` (le stock suit ses mouvements) ; `demonstration.md` (données justes) | Données fixes : fixer pour chaque produit l'inventaire, les achats validés et les ventes, et en déduire le stock ; trier les mouvements par instant, du plus récent au plus ancien |
| F26.5 | Mobile Express : images acceptées (022 : SIRET 83920451700029 ; images des remises des parties 1 et 2), étude 14, l. 511 (« MOBILE EXPRESS (839204517) ») ; code `app-fin.js` (0641 : 005 569 900) et `app-real3.js` (SIRET 00556990000029). SAS Atelier Morel : `app-core.js`, l. 22 (001 122 332) ; `cahier/5`, l. 2060 (« SIREN fictif 001 234 566 ») | Écart : deux SIREN pour la même société ; 839 204 517 a une clé de Luhn fausse ; deux SIREN pour Atelier Morel | `demonstration.md` (SIREN et SIRET avec leur clé) | Garder un numéro par société, à clé juste, vérifié absent du répertoire avant d'entrer : 005 569 900 pour Mobile Express (non vérifié le 13/12/2026, réseau coupé) ; 001 234 566 pour Atelier Morel (absent du répertoire le 13/12/2026), ou 001 122 332 une fois vérifié ; chaque image prend le numéro à son prochain dessin |
| F26.6 | `app-fin4.js`, l. 35 (« SASU Nova Conseil », SIREN 777 888 991) | Ce SIREN est inscrit au répertoire pour une vraie entreprise (recherche du 13/12/2026) ; son nom n'est pas recopié ici | `demonstration.md` (« aucun numéro n'appartient à une vraie entreprise ») ; IL26.6 | Le remplacer par un SIREN à clé juste vérifié absent du répertoire |
| F26.7 | `app-cabr.js`, l. 39 à 44 (402 118 539, 527 340 918, 531 902 774) ; `app-real4.js`, l. 126 (cabinets « vérifiés » : 488 203 915, 532 918 470, 794 512 036) ; `app-etab.js`, l. 74 et 75 (clients : SIREN tirés entre 300 000 000 et 999 999 999 ; fournisseurs : SIRET de quatorze chiffres et numéro de TVA tirés au hasard, sans lien entre eux ; fournisseur allemand (« GmbH », pays DE) avec un numéro de TVA « FR » ; fournisseur de secours « Grossiste Exemple » : SIRET 412 345 678 00021, clé fausse, TVA « FR32412345678 », clé attendue 23) | Six SIREN de cabinets à clé fausse ; des numéros tirés au hasard qui peuvent être ceux de vraies entreprises ; un numéro de TVA qui ne suit pas le SIREN ; un numéro français pour un fournisseur allemand ; les noms en capitales des cabinets « vérifiés » ressemblent à des extraits du répertoire et ne sont pas vérifiés | `demonstration.md` (formats réels, clé, vérification) ; IL26.6 | Données fixes : chaque numéro écrit une fois, à clé juste (SIREN, SIRET par Luhn ; TVA : 12 + 3 × (SIREN mod 97) mod 97), vérifié absent du répertoire ; le numéro de TVA tiré du SIREN ; un numéro de TVA allemand de forme juste pour un fournisseur allemand ; chaque nom de cabinet vérifié absent du répertoire |
| F26.8 | `app-etab.js`, l. 74 à 140 (`cl0`, `cp0`, `fo0`, `p9`, `s0`, `f12`, `pa`, `dv`, `ac`, `in0`, `po`) ; adresses et gestes de la maquette (`data-r`) ; déjà M4.41, M5.39 et C4, C7 des études 4, 5 et 7 pour `cahier/2` | Des numéros qui se suivent désignent les fiches ; ils disent combien il y en a | `CLAUDE.md` (« une ligne ne s'y désigne jamais par son `id`, seulement par son uuid ») | Données fixes : un uuid par fiche ; le code de PILIQI ne reprend jamais ces numéros |
| F26.9 | `app-fin.js` : missions de 0633 et 0641 (« Registre des téléphones et livre de police contrôlés chaque mois »), de 0655 (« Livre de police et registre des dépôts contrôlés chaque mois ») ; déjà F12.13 de l'étude 12 (non dessiné) | Le cabinet lié ne lit jamais le livre de police | `isolation-espace-de-la-societe.md`, l. 46 | Données fixes : « Tenue de la comptabilité et déclarations de TVA » pour chacune |
| F26.10 | Les 74 images de `modeles/ecrans/telephone/` (72 à 1 960 px, une à 1 811, une à 1 803 : 980 px CSS à deux pixels par point) | Des pages d'ordinateur, non des cartes ; le bandeau de la démonstration chevauche « Règles à jour » | `ecrans.md`, l. 34 ; S102 du plan | E26.5 |
| F26.11 | Parcours guidé (`app-ui.js`, l. 320 ; `app-fin2.js`, l. 510 et suivantes) | L'étape « Inès B. vérifie que la TVA sur marge du registre et des caisses concorde » ouvre l'écran 208, retiré (C14.3, C14.4) ; l'étape « Sarah V. calcule, contrôle et publie les bulletins » fait calculer la paie dans PILIQI (C26.7) | Étude 14 ; ENF-24 ; Q18.1 a de l'étude 18 | Remplacer chaque étape par une étape d'un écran gardé, au même compte ; le nombre d'étapes (36) se recompte |
| F26.12 | `build.py`, l. 121 à 127 ; `piliqi-demo.html` et `piliqi-demo-publique.html` (3,37 Mo) | La police Inter se charge chez Google (`fonts.googleapis.com`, `fonts.gstatic.com`) ; aucune politique de contenu en `meta` | `ecrans.md`, l. 50 ; `demonstration.md` (« aucune ressource d'un autre site ») ; S157 du plan | Inter en `@font-face` `data:` dans la page ; la politique de contenu du plan (l. 3789 à 3797) en `meta` et du serveur ; L88 |
| F26.13 | `app-real.js`, l. 206 (« Espace client (proposé) ») et l. 275 (badge « proposé » du groupe « Avec votre cabinet ») | Hors de la garde `PUBLIQUE` : la démonstration publique les montre | `demonstration.md` (« ni les annotations de travail ») | Les passer par `PUBLIQUE` ; un test du contrôle de L88 cherche « proposé » dans la page publique |
| F26.14 | `modeles/ecrans/societe/095-paie.webp` | Fichier vide (0 octet) ; déjà F18.1 de l'étude 18 | — | Reprendre l'image avec E18 de l'étude 18 |
| F26.15 | `cahier/9-site-public/pages-legales.md`, 9.4 (témoins de la démonstration `__Host-piliqi-demo`, `__Host-piliqi-demo-session`) ; étude 2, l. 2186 | Témoins d'un site de démonstration qui n'existe plus | `demonstration.md` | Retirer ces lignes ; CT26.3 dit ce que la démonstration n'écrit pas |
| F26.16 | Menu du compte (`app-real.js`, l. 218 à 232) | Ni profil, ni aide, ni informations légales ; « Thème clair ou sombre » à deux états | `connexion-et-securite.md`, l. 52 à 59 ; `comptes-et-equipe.md`, l. 28 ; D6 | E26.1, E26.2, R26.1 |
| F26.17 | Tableau de bord de « Administration de la société » (`app-real3.js`, l. 174 à 187 et 283) ; aucune image | Carte « Ma démonstration » (copie d'une société fictive, lien, 30 jours, « Recommencer à zéro ») pour le propriétaire ; F13.1 de l'étude 13 ne la retire que du cabinet | `demonstration.md` (le site de démonstration n'existe plus) | La retirer (E26.4) |
| F26.18 | `app-core.js`, l. 74 à 85 ; `app-init.js`, l. 19 ; `app-ui.js`, l. 501 ; `base/persistance.js` | La démonstration écrit son état et le thème dans `localStorage`, et le module 1 dans IndexedDB : ils restent après la fermeture | `demonstration.md` (« aucun traceur ») ; D3 | Q26.2 a |
| F26.19 | `cahier/5`, 2.11 (l. 248) et L88 (l. 2614) | Ils citent encore le « fichier des cas de référence » et sa version, arrêtés le 09/12/2026 (`ETAT.md`, l. 14) et absents de `demonstration.md` | `demonstration.md` ; `ETAT.md` | C26.3 |

### Défauts des études 2 à 25 laissés ouverts

Un script a relevé chaque défaut F des études 2 à 25 (section 6 de chacune) et cherché sa page dans `en-cours/images-module-*/` ou sa mention dans un `LISEZMOI.md`. Dessinés : 138 ; cités dans un `LISEZMOI.md` sans page : 106 ; ni l'un ni l'autre : 40, dont les 11 de l'étude 25, dont le dessin est en cours. Les 29 autres :

| Défaut | Nature | Suite |
|---|---|---|
| F13.3 (209 : « Statut : Validée », 0 établissement), F13.10 (219 : rôles), F13.14 (215 : journal d'audit), F13.18 (propriétaire signataire d'office), F13.20 (le cabinet ouvre un établissement d'un client), F14.6, F14.11, F15.5, F16.10, F16.18, F18.11, F18.13, F18.19, F20.4 | Touchent un écran | À vérifier dans les images R de chaque partie au prochain dessin ; L86 les relit |
| F13.4, F14.5, F18.22 | Code ou vitesse | Au lot du code de leur partie |
| F16.19, F16.20, F17.23, F17.25, F18.17, F18.18, F18.24, F21.4, F22.3, F23.2, F23.3, F23.4 | Cahier, plan ou code | Au coordinateur, avec les cahiers de leur partie |

Méthode : le script compte un défaut « dessiné » quand son repère paraît dans le nom ou le texte d'une page ; il ne vérifie pas que la page le corrige. Le nombre « cités » vient des `LISEZMOI.md`.

Suite du 14/12/2026 : chaque défaut a été relu sur les pages elles-mêmes (`etudes/partie-26-defauts-ouverts.md`). Sur 40 : 34 réglés (13 par une page, 21 par une règle ou un cahier), F20.4 plus dû, F14.11, F16.10 et F18.19 à dessiner, avec un défaut vu en passant (deux rôles de Claire D. sur le dossier 0655, `equipe-du-cabinet.md` l. 25) ; F17.25 corrigé dans `cahier/1` ; F23.2 complété dans l’étude 23 pour son lot. Le libellé du champ du type (« Type de société » sur l’écran 003, « Type d’activité » sur l’écran 100 et dans l’espace de l’éditeur) n’est fixé par aucune règle, qui ne dit que la valeur : chaque écran garde le sien.

### Inventaire de la finition

Chaque écran accepté, et ce qui le traite. Méthode : un script lit, pour chaque numéro, les entrées E et R des études 2 à 25 qui le citent comme image « Tel qu'il est », puis cherche leur page dans `en-cours/images-module-*/` ; « Dessiné » donne les entrées qui ont une page. Il ne vérifie pas que chaque page fait tout ce que dit son entrée : L86 le relit écran par écran.

**Les 229 écrans de `PARTIES-ET-ECRANS.md`** (état (a) : redessiné et accepté ; (b) : nouveau et accepté ; (c) : maquette unique, gardé tel quel et complété ; (d) : cabinet, à moderniser).

Bilan : 206 traités et dessinés par une entrée d'étude ; 15 retirés (151, 165, 179, 197 à 208 : C14.3 et C14.4 de l'étude 14) ; 8 sans entrée d'étude, chacun traité ci-dessous ou ailleurs (022, 060 : E26.3 ; 029, 042 : E26.8 ; 023, 061 : module 1 ; 062 : étude 2, 7 bis.1 ; 211 : étude 2, 7 bis.2). Aucun écran ne reste non traité.

| N° | Écran | Partie | État | Entrées des études | Traité |
|---|---|---|---|---|---|
| 001 | Tableau de bord · établissement MTR | 11 | (c) | E3.8, E5.11, E6.14, E7.9, E8.10, E9.8, E11.1, E15.6, E19.5, E22.9, E23.9 | Dessiné : E3.8, E5.11, E7.9, E8.10, E9.8, E11.1, E15.6, E19.5, E22.9, E23.9 |
| 002 | Charges de l'établissement · établissement MTR | 10 | (c) | E10.2, E20.6 | Dessiné : E10.2, E20.6 |
| 003 | La société · établissement MTR | 1 | (c) | E3.3 | Dessiné : E3.3 |
| 004 | Caisse · établissement MTR | 6 | (c) | E4.4, E4.9, E5.10, E6.1, E8.1 | Dessiné : E4.4, E5.10, E6.1, E8.1 |
| 005 | Clients · établissement MTR | 4 | (c) | E4.1 | Dessiné : E4.1 |
| 006 | Devis · établissement MTR | 7 | (c) | E7.1 | Dessiné : E7.1 |
| 007 | Factures · établissement MTR | 6 | (c) | E6.2, E9.3, E15.6 | Dessiné : E6.2, E9.3, E15.6 |
| 008 | Avoirs · établissement MTR | 6 | (c) | E6.4, E15.6 | Dessiné : E6.4, E15.6 |
| 009 | Paiements · établissement MTR | 6 | (c) | E6.5, E15.6 | Dessiné : E6.5, E15.6 |
| 010 | Les caisses · établissement MTR | 6 | (c) | E6.6, E8.9 | Dessiné : E6.6, E8.9 |
| 011 | Clôtures de caisse · établissement MTR | 6 | (c) | E6.7, E8.9, E9.4, E15.6, E23.5 | Dessiné : E6.7, E8.9, E9.4, E15.6 |
| 012 | E-reporting · établissement MTR | 9 | (c) | E6.14, E9.1, E9.4 | Dessiné : E9.1, E9.4 |
| 013 | Caisse sécurisée · établissement MTR | 6 | (c) | E6.8 | Dessiné : E6.8 |
| 014 | Télécharger les documents · établissement MTR | 11 | (c) | E5.12, E6.14, E7.9, E8.11, E9.13, E11.3, E19.6, E20.9 | Dessiné : E5.12, E7.9, E8.11, E9.13, E11.3, E19.6, E20.9 |
| 015 | Produits · établissement MTR | 5 | (c) | E5.1, E19.1 | Dessiné : E5.1, E19.1 |
| 016 | Services · établissement MTR | 4 | (c) | E4.5, E19.7 | Dessiné : E4.5, E19.7 |
| 017 | Fournisseurs · établissement MTR | 4 | (c) | E4.7 | Dessiné : E4.7 |
| 018 | Factures d’achat · établissement MTR | 5 | (c) | E5.4, E9.6, E15.6 | Dessiné : E5.4, E9.6, E15.6 |
| 019 | Avoirs fournisseur · établissement MTR | 5 | (c) | E5.7, E12.1, E15.6, E20.3 | Dessiné : E5.7, E12.1, E15.6, E20.3 |
| 020 | Inventaire d’ouverture · établissement MTR | 5 | (c) | E5.8, E19.4 | Dessiné : E5.8, E19.4 |
| 021 | Livre de police · établissement MTR | 12 | (c) | E12.1, E12.2 | Dessiné : E12.1, E12.2 |
| 022 | Coordonnées · établissement MTR | 1 | (c) | — | E26.3 (cette étude) |
| 023 | Équipe de l'établissement · établissement MTR | 1 | (a) | — | Redessiné et accepté au module 1 (état (a)) |
| 024 | Postes reconnus · établissement MTR | 2 | (c) | E22.2 | Dessiné : E22.2 |
| 025 | Factures et devis · établissement MTR | 7 | (c) | E3.9, E7.4, E8.12 | Dessiné : E7.4, E8.12 |
| 026 | Prix de vente · établissement MTR | 5 | (c) | E3.6, E5.9 | Dessiné : E3.6, E5.9 |
| 027 | Relances · établissement MTR | 7 | (c) | E7.5 | Dessiné : E7.5 |
| 028 | Tableau de bord · établissement VIN | 11 | (c) | E3.8, E5.11, E6.14, E7.9, E8.10, E9.8, E11.2, E15.6, E19.5 | Dessiné : E3.8, E5.11, E7.9, E8.10, E9.8, E11.2, E15.6, E19.5 |
| 029 | La société · établissement VIN | 1 | (c) | — | E26.8 (cette étude), comme E3.3 |
| 030 | Caisse · établissement VIN | 6 | (c) | E4.9, E5.10, E6.1, E8.1 | Dessiné : E5.10, E6.1, E8.1 |
| 031 | Clients · établissement VIN | 4 | (c) | E4.1 | Dessiné : E4.1 |
| 032 | Devis · établissement VIN | 7 | (c) | E7.1 | Dessiné : E7.1 |
| 033 | Factures · établissement VIN | 6 | (c) | E6.2, E9.3, E15.6 | Dessiné : E6.2, E9.3, E15.6 |
| 034 | Avoirs · établissement VIN | 6 | (c) | E6.4, E15.6 | Dessiné : E6.4, E15.6 |
| 035 | Paiements · établissement VIN | 6 | (c) | E6.5, E15.6 | Dessiné : E6.5, E15.6 |
| 036 | Ma caisse · établissement VIN | 6 | (c) | E6.6, E8.9, E18.3 | Dessiné : E6.6, E8.9, E18.3 |
| 037 | Produits · établissement VIN | 5 | (c) | E5.1, E18.4, E19.1 | Dessiné : E5.1, E18.4, E19.1 |
| 038 | Services · établissement VIN | 4 | (c) | E4.5, E19.7 | Dessiné : E4.5, E19.7 |
| 039 | Livre de police · établissement VIN | 12 | (c) | E12.1 | Dessiné : E12.1 |
| 040 | Tableau de bord · établissement LYO | 11 | (c) | E3.8, E5.11, E6.14, E7.9, E8.10, E9.8, E11.1, E15.6, E19.5 | Dessiné : E3.8, E5.11, E7.9, E8.10, E9.8, E11.1, E15.6, E19.5 |
| 041 | Charges de l'établissement · établissement LYO | 10 | (c) | E10.2, E20.6 | Dessiné : E10.2, E20.6 |
| 042 | La société · établissement LYO | 1 | (c) | — | E26.8 (cette étude), comme E3.3 |
| 043 | Caisse · établissement LYO | 6 | (c) | E4.9, E5.10, E6.1, E8.1 | Dessiné : E5.10, E6.1, E8.1 |
| 044 | Clients · établissement LYO | 4 | (c) | E4.1 | Dessiné : E4.1 |
| 045 | Devis · établissement LYO | 7 | (c) | E7.1, E16.1 | Dessiné : E7.1, E16.1 |
| 046 | Factures · établissement LYO | 6 | (c) | E6.2, E9.3, E15.6, E17.1 | Dessiné : E6.2, E9.3, E15.6, E17.1 |
| 047 | Avoirs · établissement LYO | 6 | (c) | E6.4, E15.6, E18.1 | Dessiné : E6.4, E15.6, E18.1 |
| 048 | Paiements · établissement LYO | 6 | (c) | E6.5, E15.6, E18.2 | Dessiné : E6.5, E15.6, E18.2 |
| 049 | Les caisses · établissement LYO | 6 | (c) | E6.6, E8.9, E17.2 | Dessiné : E6.6, E8.9, E17.2 |
| 050 | Clôtures de caisse · établissement LYO | 6 | (c) | E6.7, E8.9, E9.4, E15.6 | Dessiné : E6.7, E8.9, E9.4, E15.6 |
| 051 | E-reporting · établissement LYO | 9 | (c) | E6.14, E9.1 | Dessiné : E9.1 |
| 052 | Caisse sécurisée · établissement LYO | 6 | (c) | E6.8 | Dessiné : E6.8 |
| 053 | Télécharger les documents · établissement LYO | 11 | (c) | E6.14, E7.9, E8.11, E9.13, E11.3, E19.6, E20.9 | Dessiné : E7.9, E8.11, E9.13, E11.3, E19.6, E20.9 |
| 054 | Produits · établissement LYO | 5 | (c) | E5.1, E19.1 | Dessiné : E5.1, E19.1 |
| 055 | Services · établissement LYO | 4 | (c) | E4.5 | Dessiné : E4.5 |
| 056 | Fournisseurs · établissement LYO | 4 | (c) | E4.7 | Dessiné : E4.7 |
| 057 | Factures d’achat · établissement LYO | 5 | (c) | E5.4, E9.6, E15.6 | Dessiné : E5.4, E9.6, E15.6 |
| 058 | Avoirs fournisseur · établissement LYO | 5 | (c) | E5.7, E15.6, E20.3 | Dessiné : E5.7, E15.6, E20.3 |
| 059 | Inventaire d’ouverture · établissement LYO | 5 | (c) | E5.8, E19.4 | Dessiné : E5.8, E19.4 |
| 060 | Coordonnées · établissement LYO | 1 | (c) | — | E26.3 (cette étude) |
| 061 | Équipe de l'établissement · établissement LYO | 1 | (a) | — | Redessiné et accepté au module 1 (état (a)) |
| 062 | Postes reconnus · établissement LYO | 2 | (c) | — | Étude 2, section 7 bis.1 (images PR1 à PR6) |
| 063 | Factures et devis · établissement LYO | 7 | (c) | E3.9, E7.4, E8.12 | Dessiné : E7.4, E8.12 |
| 064 | Prix de vente · établissement LYO | 5 | (c) | E3.6, E5.9 | Dessiné : E3.6, E5.9 |
| 065 | Relances · établissement LYO | 7 | (c) | E7.5 | Dessiné : E7.5 |
| 066 | Créer Devis · établissement MTR | 7 | (c) | E4.10, E4.4, E5.10, E7.3, E8.2 | Dessiné : E4.10, E4.4, E5.10, E7.3, E8.2 |
| 067 | Créer Facture · établissement MTR | 6 | (c) | E4.10, E4.4, E5.10, E6.9, E7.8, E8.3, E9.5 | Dessiné : E4.10, E4.4, E5.10, E6.9, E7.8, E8.3, E9.5 |
| 068 | Nouvel avoir · établissement MTR | 6 | (c) | E5.10, E6.10, R17.5 | Dessiné : E5.10, E6.10, R17.5 |
| 069 | Nouveau paiement · établissement MTR | 6 | (c) | E6.11 | Dessiné : E6.11 |
| 070 | Nouveau produit · établissement MTR | 5 | (c) | E3.6, E5.3, E8.5, E16.2, R16.1, E19.3 | Dessiné : E3.6, E5.3, E8.5, R16.1, E19.3 |
| 071 | Nouveau service · établissement MTR | 4 | (c) | E3.6, E4.6, E8.6, E16.2, R16.1 | Dessiné : E3.6, E4.6, E8.6, R16.1 |
| 072 | Nouveau fournisseur · établissement MTR | 4 | (c) | E4.8, E16.2, R16.1, E20.4 | Dessiné : E4.8, R16.1, E20.4 |
| 073 | Nouvelle facture d’achat · établissement MTR | 5 | (c) | E4.11, E4.8, E5.5, E9.6, E16.2, R16.1, E20.1 | Dessiné : E4.11, E4.8, E5.5, E9.6, R16.1, E20.1 |
| 074 | Créer Client · établissement MTR | 4 | (c) | E4.2, E16.2, R16.1 | Dessiné : E4.2, R16.1 |
| 075 | Bonjour J. Morel | 11 | (c) | E3.13, E3.5, E3.8, E6.14, E9.8, E11.5, E15.7, E16.2, R16.1, E21.1, E22.9, E24.6, E25.8 | Dessiné : E3.13, E3.5, E3.8, E9.8, E11.5, E15.7, R16.1, E21.1, E22.9, E24.6 |
| 076 | Stock et occasions · Registre des objets | 12 | (c) | E12.3, E16.2, R16.1 | Dessiné : E12.3, R16.1 |
| 077 | Stock et occasions · Livre de police | 12 | (c) | E12.2 | Dessiné : E12.2 |
| 078 | Stock et occasions · Dépôt-vente | 12 | (c) | E12.4 | Dessiné : E12.4 |
| 079 | Stock et occasions · TVA sur marge | 12 | (c) | E12.5, E16.3, R16.7 | Dessiné : E12.5, R16.7 |
| 080 | Charges | 10 | (c) | E4.12, E9.7, E10.1, E10.6, E14.1, R18.2, E20.6 | Dessiné : E4.12, E9.7, E10.1, E10.6, E14.1, R18.2, E20.6 |
| 081 | TVA | 10 | (c) | E3.10, E3.5, E10.3, E14.2, R18.4 | Dessiné : E3.10, E3.5, E10.3, E14.2, R18.4 |
| 082 | Trésorerie | 10 | (c) | E3.13, E10.4, R18.3 | Dessiné : E3.13, E10.4, R18.3 |
| 083 | Impôts et taxes | 10 | (c) | E3.13, E10.5, R18.3 | Dessiné : E3.13, E10.5, R18.3 |
| 084 | Rémunérations | 18 | (c) | E18.3, R18.3, E21.3 | Dessiné : E18.3, R18.3, E21.3 |
| 085 | Associés et dividendes | 18 | (c) | E18.4, R18.3 | Dessiné : E18.4, R18.3 |
| 086 | Ventes | 6 | (c) | E6.12, E9.3, R18.3 | Dessiné : E6.12, E9.3, R18.3 |
| 087 | Achats et dépenses | 10 | (c) | E5.13, E9.7, E10.6 | Dessiné : E5.13, E9.7, E10.6 |
| 088 | Vue d’ensemble | 15 | (c) | E3.13, E15.1 | Dessiné : E3.13, E15.1 |
| 089 | À faire | 15 | (c) | E15.2, E15.3, E15.4, E15.5 | Dessiné : E15.2, E15.3, E15.4 |
| 090 | Messages | 15 | (c) | E15.3 | Dessiné : E15.3 |
| 091 | Documents | 15 | (c) | E15.4 | Dessiné : E15.4 |
| 092 | Banque | 10 | (c) | E10.7, E14.4 | Dessiné : E10.7, E14.4 |
| 093 | Comptabilité | 16 | (c) | E11.6, E14.4, E16.1 | Dessiné : E11.6, E14.4, E16.1 |
| 094 | Déclarations | 17 | (c) | E3.12, E3.5, E17.1 | Dessiné : E3.12, E3.5, E17.1 |
| 095 | Paie | 18 | (c) | E18.1 | Dessiné : E18.1 |
| 096 | Juridique | 18 | (c) | E18.2 | Dessiné : E18.2 |
| 097 | Mission et honoraires | 17 | (c) | E17.2 | Dessiné : E17.2 |
| 098 | SAS Atelier Morel | 15 | (c) | E3.13, E15.5 | Dessiné : E3.13 |
| 099 | Liaison et partage | 13 | (c) | E9.14, E13.1 | Dessiné : E9.14, E13.1 |
| 100 | Identité et paramètres fiscaux | 1 | (c) | E3.2, E3.5, E8.7, E9.9, E14.4 | Dessiné : E3.5, E8.7, E9.9, E14.4 |
| 101 | Comptes et rôles | 1 | (c) | E9.10, E21.2, E22.8 | Dessiné : E9.10, E21.2, E22.8 |
| 102 | Journal d’audit | 1 | (c) | E9.11, E20.12, E22.1, E22.6, E23.10, E24.11, E25.1 | Dessiné : E9.11, E20.12, E22.1, E22.6, E23.10, E24.11 |
| 103 | Cabinet comptable | 13 | (c) | E13.2 | Dessiné : E13.2 |
| 104 | Vérification de la société | 2 | (b) | E9.15 | Dessiné : E9.15 |
| 105 | Établissements | 1 | (a) | E9.12, E19.9, E24.4 | Dessiné : E9.12, E19.9, E24.4 |
| 106 | Paramètres fiscaux de la société | 3 | (c) | E3.1, E3.5, E9.9, E14.4 | Dessiné : E3.1, E3.5, E9.9, E14.4 |
| 107 | Les caisses | 6 | (c) | E6.13 | Dessiné : E6.13 |
| 108 | Télécharger les documents | 11 | (c) | E5.12, E6.14, E7.9, E8.11, E9.13, E11.4, E14.3, E19.6, E20.9 | Dessiné : E5.12, E7.9, E8.11, E9.13, E11.4, E14.3, E19.6, E20.9 |
| 109 | Stock et occasions | 12 | (c) | E5.14, E12.3, E19.8 | Dessiné : E5.14, E12.3, E19.8 |
| 110 | Bonjour Claire | 13 | (d) | R13.1, R13.2 | Dessiné : R13.1, R13.2 |
| 111 | Atelier Morel · Synthèse | 16 | (d) | E3.13, E16.2, R16.1 | Dessiné : E3.13, R16.1 |
| 112 | Atelier Morel · Fiche | 16 | (d) | E3.11, E3.5, R16.2 | Dessiné : E3.11, E3.5, R16.2 |
| 113 | Atelier Morel · Pièces | 16 | (d) | R16.3 | Dessiné : R16.3 |
| 114 | Atelier Morel · Charges | 14 | (d) | R14.2 | Dessiné : R14.2 |
| 115 | Atelier Morel · Banque | 16 | (d) | R16.4 | Dessiné : R16.4 |
| 116 | Atelier Morel · Écritures | 16 | (d) | R16.5 | Dessiné : R16.5 |
| 117 | Atelier Morel · Comptes | 16 | (d) | R16.5, R16.6 | Dessiné : R16.5, R16.6 |
| 118 | Atelier Morel · TVA | 17 | (d) | E3.10, E3.5, R17.1 | Dessiné : E3.10, E3.5, R17.1 |
| 119 | Atelier Morel · Contrôles | 17 | (d) | R17.2 | Dessiné : R17.2 |
| 120 | Atelier Morel · Conseil et IS | 18 | (d) | R18.1 | Dessiné : R18.1 |
| 121 | Atelier Morel · Mission | 17 | (d) | R17.4 | Dessiné : R17.4 |
| 122 | Atelier Morel · Échanges | 15 | (d) | R15.1 | Dessiné : R15.1 |
| 123 | Hôtel des Tilleuls · Synthèse | 16 | (d) | E3.13, E16.2, R16.1 | Dessiné : E3.13, R16.1 |
| 124 | Hôtel des Tilleuls · Fiche | 16 | (d) | E3.11, R16.2 | Dessiné : E3.11, R16.2 |
| 125 | Hôtel des Tilleuls · Pièces | 16 | (d) | R16.3 | Dessiné : R16.3 |
| 126 | Hôtel des Tilleuls · Charges | 14 | (d) | R14.2 | Dessiné : R14.2 |
| 127 | Hôtel des Tilleuls · Banque | 16 | (d) | R16.4 | Dessiné : R16.4 |
| 128 | Hôtel des Tilleuls · Écritures | 16 | (d) | R16.5 | Dessiné : R16.5 |
| 129 | Hôtel des Tilleuls · Comptes | 16 | (d) | R16.6 | Dessiné : R16.6 |
| 130 | Hôtel des Tilleuls · TVA | 17 | (d) | E3.10, R17.1 | Dessiné : E3.10, R17.1 |
| 131 | Hôtel des Tilleuls · Contrôles | 17 | (d) | R17.2 | Dessiné : R17.2 |
| 132 | Hôtel des Tilleuls · Conseil et IS | 18 | (d) | R18.1 | Dessiné : R18.1 |
| 133 | Hôtel des Tilleuls · Mission | 17 | (d) | R17.4 | Dessiné : R17.4 |
| 134 | Hôtel des Tilleuls · Échanges | 15 | (d) | R15.1 | Dessiné : R15.1 |
| 135 | Dr A. K. · Synthèse | 16 | (d) | E16.2, R16.1 | Dessiné : R16.1 |
| 136 | Dr A. K. · Fiche | 16 | (d) | E3.11, R16.2 | Dessiné : E3.11, R16.2 |
| 137 | Dr A. K. · Recettes et dépenses | 16 | (d) | R16.4 | Dessiné : R16.4 |
| 138 | Dr A. K. · Déclaration 2035 | 17 | (d) | R17.3 | Dessiné : R17.3 |
| 139 | Dr A. K. · Contrôles | 17 | (d) | E12.3, R17.2 | Dessiné : E12.3, R17.2 |
| 140 | Dr A. K. · Mission | 17 | (d) | R17.4 | Dessiné : R17.4 |
| 141 | Dr A. K. · Échanges | 15 | (d) | R15.1 | Dessiné : R15.1 |
| 142 | Lebrun Mobile · Synthèse | 16 | (d) | E3.13, E16.2, R16.1, R16.2, R17.4 | Dessiné : E3.13, R16.1, R16.2, R17.4 |
| 143 | Lebrun Mobile · Fiche | 16 | (d) | E3.11, R16.2 | Dessiné : E3.11, R16.2 |
| 144 | Lebrun Mobile · Pièces | 16 | (d) | R16.3, R18.2 | Dessiné : R16.3, R18.2 |
| 145 | Lebrun Mobile · Ventes et achats | 14 | (d) | R14.1 | Dessiné : R14.1 |
| 146 | Lebrun Mobile · Charges | 14 | (d) | R14.2 | Dessiné : R14.2 |
| 147 | Lebrun Mobile · Banque | 16 | (d) | R16.4 | Dessiné : R16.4 |
| 148 | Lebrun Mobile · Écritures | 16 | (d) | R16.5 | Dessiné : R16.5 |
| 149 | Lebrun Mobile · Comptes | 16 | (d) | R16.6 | Dessiné : R16.6 |
| 150 | Lebrun Mobile · TVA | 17 | (d) | E3.10, R17.1 | Dessiné : E3.10, R17.1 |
| 151 | Lebrun Mobile · Stock et occasions | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 152 | Lebrun Mobile · Contrôles | 17 | (d) | R17.2 | Dessiné : R17.2 |
| 153 | Lebrun Mobile · Conseil et IS | 18 | (d) | R18.1 | Dessiné : R18.1 |
| 154 | Lebrun Mobile · Mission | 17 | (d) | R17.4 | Dessiné : R17.4 |
| 155 | Lebrun Mobile · Échanges | 15 | (d) | R15.1 | Dessiné : R15.1 |
| 156 | Mobile Express · Synthèse | 16 | (d) | E3.13, E16.2, R16.1 | Dessiné : E3.13, R16.1 |
| 157 | Mobile Express · Fiche | 16 | (d) | E3.11, R16.2 | Dessiné : E3.11, R16.2 |
| 158 | Mobile Express · Pièces | 16 | (d) | R16.3 | Dessiné : R16.3 |
| 159 | Mobile Express · Ventes et achats | 14 | (d) | R14.1, R23.1 | Dessiné : R14.1, R23.1 |
| 160 | Mobile Express · Charges | 14 | (d) | R14.2 | Dessiné : R14.2 |
| 161 | Mobile Express · Banque | 16 | (d) | R16.4, R23.2 | Dessiné : R16.4, R23.2 |
| 162 | Mobile Express · Écritures | 16 | (d) | R16.5 | Dessiné : R16.5 |
| 163 | Mobile Express · Comptes | 16 | (d) | R16.6 | Dessiné : R16.6 |
| 164 | Mobile Express · TVA | 17 | (d) | E3.10, R17.1 | Dessiné : E3.10, R17.1 |
| 165 | Mobile Express · Stock et occasions | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 166 | Mobile Express · Contrôles | 17 | (d) | R17.2, E22.1, E23.10 | Dessiné : R17.2, E22.1, E23.10 |
| 167 | Mobile Express · Conseil et IS | 18 | (d) | R18.1 | Dessiné : R18.1 |
| 168 | Mobile Express · Mission | 17 | (d) | R17.4 | Dessiné : R17.4 |
| 169 | Mobile Express · Échanges | 15 | (d) | R15.1 | Dessiné : R15.1 |
| 170 | Troc Multimédia · Synthèse | 16 | (d) | E3.13, E16.2, R16.1 | Dessiné : E3.13, R16.1 |
| 171 | Troc Multimédia · Fiche | 16 | (d) | E3.11, R16.2 | Dessiné : E3.11, R16.2 |
| 172 | Troc Multimédia · Pièces | 16 | (d) | R16.3 | Dessiné : R16.3 |
| 173 | Troc Multimédia · Ventes et achats | 14 | (d) | R14.1 | Dessiné : R14.1 |
| 174 | Troc Multimédia · Charges | 14 | (d) | R14.2 | Dessiné : R14.2 |
| 175 | Troc Multimédia · Banque | 16 | (d) | R16.4 | Dessiné : R16.4 |
| 176 | Troc Multimédia · Écritures | 16 | (d) | R16.5 | Dessiné : R16.5 |
| 177 | Troc Multimédia · Comptes | 16 | (d) | R16.6 | Dessiné : R16.6 |
| 178 | Troc Multimédia · TVA | 17 | (d) | E3.10, R17.1 | Dessiné : E3.10, R17.1 |
| 179 | Troc Multimédia · Stock et occasions | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 180 | Troc Multimédia · Contrôles | 17 | (d) | R17.2 | Dessiné : R17.2 |
| 181 | Troc Multimédia · Conseil et IS | 18 | (d) | R18.1 | Dessiné : R18.1 |
| 182 | Troc Multimédia · Mission | 17 | (d) | R17.4 | Dessiné : R17.4 |
| 183 | Troc Multimédia · Échanges | 15 | (d) | R15.1 | Dessiné : R15.1 |
| 184 | Maison Ferrand · Synthèse | 16 | (d) | E3.13, E16.2, R16.1 | Dessiné : E3.13, R16.1 |
| 185 | Maison Ferrand · Fiche | 16 | (d) | E3.11, R16.2 | Dessiné : E3.11, R16.2 |
| 186 | Maison Ferrand · Pièces | 16 | (d) | R16.3 | Dessiné : R16.3 |
| 187 | Maison Ferrand · Ventes et achats | 14 | (d) | R14.1 | Dessiné : R14.1 |
| 188 | Maison Ferrand · Charges | 14 | (d) | R14.2 | Dessiné : R14.2 |
| 189 | Maison Ferrand · Banque | 16 | (d) | R16.4 | Dessiné : R16.4 |
| 190 | Maison Ferrand · Écritures | 16 | (d) | R16.5 | Dessiné : R16.5 |
| 191 | Maison Ferrand · Comptes | 16 | (d) | R16.6 | Dessiné : R16.6 |
| 192 | Maison Ferrand · TVA | 17 | (d) | E3.10, R17.1 | Dessiné : E3.10, R17.1 |
| 193 | Maison Ferrand · Contrôles | 17 | (d) | R17.2 | Dessiné : R17.2 |
| 194 | Maison Ferrand · Conseil et IS | 18 | (d) | R18.1 | Dessiné : R18.1 |
| 195 | Maison Ferrand · Mission | 17 | (d) | R17.4 | Dessiné : R17.4 |
| 196 | Maison Ferrand · Échanges | 15 | (d) | R15.1 | Dessiné : R15.1 |
| 197 | Mobile Express · Stock et occasions · Registre des objets | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 198 | Mobile Express · Stock et occasions · Livre de police | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 199 | Mobile Express · Stock et occasions · Dépôt-vente | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 200 | Mobile Express · Stock et occasions · TVA sur marge | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 201 | Troc Multimédia · Stock et occasions · Registre des objets | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 202 | Troc Multimédia · Stock et occasions · Livre de police | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 203 | Troc Multimédia · Stock et occasions · Dépôt-vente | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 204 | Troc Multimédia · Stock et occasions · TVA sur marge | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 205 | Lebrun Mobile · Stock et occasions · Registre des objets | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 206 | Lebrun Mobile · Stock et occasions · Livre de police | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 207 | Lebrun Mobile · Stock et occasions · Dépôt-vente | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 208 | Lebrun Mobile · Stock et occasions · TVA sur marge | 14 | (d) | R14.3 | Retiré (C14.3, C14.4) |
| 209 | Cabinet Exemple | 13 | (d) | E3.14, R13.1, R24.2, R25.2 | Dessiné : R13.1, R24.2 |
| 210 | Collaborateurs | 13 | (d) | R13.4 | Dessiné : R13.4 |
| 211 | Vérification du cabinet | 2 | (d) | — | Étude 2, section 7 bis.2 (images VC) |
| 212 | Identité du cabinet | 13 | (d) | R13.5, R21.1, R22.1 | Dessiné : R13.5, R21.1, R22.1 |
| 213 | Clients | 13 | (d) | R13.3, R24.1 | Dessiné : R13.3, R24.1 |
| 214 | Télécharger les documents | 14 | (d) | R14.4 | Dessiné : R14.4 |
| 215 | Journal d’audit | 13 | (d) | R13.6, R25.1 | Dessiné : R13.6 |
| 216 | À traiter | 15 | (d) | E3.13, R15.2 | Dessiné : E3.13, R15.2 |
| 217 | Échéancier | 17 | (d) | E3.13, E3.5, R17.5 | Dessiné : E3.13, E3.5, R17.5 |
| 218 | Messagerie | 15 | (d) | R15.3 | Dessiné : R15.3 |
| 219 | Équipe et droits | 13 | (d) | R13.4 | Dessiné : R13.4 |
| 220 | Veille et mises à jour | 3 | (d) | E3.4, E3.5 | Dessiné : E3.4, E3.5 |
| 221 | Journal d’audit | 16 | (d) | E16.3, R16.7, R25.1 | Dessiné : R16.7 |
| 222 | Atelier Morel · Paie et DSN | 18 | (d) | R18.2, R21.2 | Dessiné : R18.2, R21.2 |
| 223 | Atelier Morel · Juridique | 18 | (d) | R18.3 | Dessiné : R18.3 |
| 224 | Hôtel des Tilleuls · Juridique | 18 | (d) | R18.3 | Dessiné : R18.3 |
| 225 | Lebrun Mobile · Juridique | 18 | (d) | R18.3 | Dessiné : R18.3 |
| 226 | Mobile Express · Juridique | 18 | (d) | R18.3 | Dessiné : R18.3 |
| 227 | Troc Multimédia · Juridique | 18 | (d) | R18.3 | Dessiné : R18.3 |
| 228 | Maison Ferrand · Juridique | 18 | (d) | R18.3 | Dessiné : R18.3 |
| 229 | Juridique | 18 | (d) | E16.2, E16.3, R18.4 | Dessiné : R18.4 |

**Les 86 écrans de l'`ECRANS.md` actuel** (colonne « N° des 229 » de `PARTIES-ET-ECRANS.md`).

Bilan : 81 entièrement dessinés par leurs correspondants ; 5 traités par les cas ci-dessus.

| N° | Écran | Partie | N° des 229 | Traité |
|---|---|---|---|---|
| 001 | Tableau de bord | 11 | 001, 028, 040 | Dessiné |
| 002 | La société | 1 | 003, 029, 042 | Traité : 003 (E3.3) ; 029 et 042 (E26.8) |
| 003 | Clients | 4 | 005, 031, 044 | Dessiné |
| 004 | Devis | 7 | 006, 032, 045 | Dessiné |
| 005 | Factures | 6 | 007, 033, 046 | Dessiné |
| 006 | Avoirs | 6 | 008, 034, 047 | Dessiné |
| 007 | Paiements | 6 | 009, 035, 048 | Dessiné |
| 008 | Les caisses | 6 | 010, 036, 049 | Dessiné |
| 009 | Clôtures de caisse | 6 | 011, 050 | Dessiné |
| 010 | E-reporting | 9 | 012, 051 | Dessiné |
| 011 | Caisse sécurisée | 6 | 013, 052 | Dessiné |
| 012 | Télécharger les documents | 11 | 014, 053 | Dessiné |
| 013 | Produits | 5 | 015, 037, 054 | Dessiné |
| 014 | Services | 4 | 016, 038, 055 | Dessiné |
| 015 | Fournisseurs | 4 | 017, 056 | Dessiné |
| 016 | Factures d’achat | 5 | 018, 057 | Dessiné |
| 017 | Avoirs fournisseur | 5 | 019, 058 | Dessiné |
| 018 | Inventaire d’ouverture | 5 | 020, 059 | Dessiné |
| 019 | Livre de police | 12 | 021, 039 | Dessiné |
| 020 | Coordonnées | 1 | 022, 060 | Traité : 022 et 060 (E26.3) |
| 021 | Équipe de l’établissement | 1 | 023, 061 | Traité : 023 et 061 (module 1) |
| 022 | Postes reconnus | 2 | 024, 062 | Traité : 024 (dessiné) ; 062 (étude 2, 7 bis.1) |
| 023 | Factures et devis | 7 | 025, 063 | Dessiné |
| 024 | Prix de vente | 5 | 026, 064 | Dessiné |
| 025 | Relances | 7 | 027, 065 | Dessiné |
| 026 | Charges de l’établissement | 10 | 002, 041 | Dessiné |
| 027 | Caisse | 6 | 004, 030, 043 | Dessiné |
| 028 | Bonjour J. Morel | 11 | 075 | Dessiné |
| 029 | Comptes | 1 | 101 | Dessiné |
| 030 | Établissements | 1 | 105 | Dessiné |
| 031 | Journal d’audit | 1 | 102 | Dessiné |
| 032 | Charges | 10 | 080 | Dessiné |
| 033 | TVA | 10 | 081 | Dessiné |
| 034 | Trésorerie | 10 | 082 | Dessiné |
| 035 | Impôts et taxes | 10 | 083 | Dessiné |
| 036 | Rémunérations | 18 | 084 | Dessiné |
| 037 | Associés et dividendes | 18 | 085 | Dessiné |
| 038 | Ventes | 6 | 086 | Dessiné |
| 039 | Achats et dépenses | 10 | 087 | Dessiné |
| 040 | Vue d’ensemble | 15 | 088 | Dessiné |
| 041 | À faire | 15 | 089 | Dessiné |
| 042 | Messages | 15 | 090 | Dessiné |
| 043 | Documents | 15 | 091 | Dessiné |
| 044 | Banque | 10 | 092 | Dessiné |
| 045 | Comptabilité | 16 | 093 | Dessiné |
| 046 | Déclarations | 17 | 094 | Dessiné |
| 047 | Paie | 18 | 095 | Dessiné |
| 048 | Juridique | 18 | 096 | Dessiné |
| 049 | Mission et honoraires | 17 | 097 | Dessiné |
| 050 | SAS Atelier Morel | 15 | 098 | Dessiné |
| 051 | Liaison et partage | 13 | 099 | Dessiné |
| 052 | Identité et paramètres fiscaux | 1 | 100 | Dessiné |
| 053 | Cabinet comptable | 13 | 103 | Dessiné |
| 054 | Vérification de la société | 2 | 104 | Dessiné |
| 055 | Paramètres fiscaux de la société | 3 | 106 | Dessiné |
| 056 | Les caisses | 6 | 107 | Dessiné |
| 057 | Télécharger les documents | 11 | 108 | Dessiné |
| 058 | Stock et occasions | 12 | 109 | Dessiné |
| 059 | Cabinet Exemple | 13 | 209 | Dessiné |
| 060 | Collaborateurs | 13 | 210 | Dessiné |
| 061 | Vérification du cabinet | 2 | 211 | Traité : 211 (étude 2, 7 bis.2) |
| 062 | Identité du cabinet | 13 | 212 | Dessiné |
| 063 | Clients | 13 | 213 | Dessiné |
| 064 | Télécharger les documents | 14 | 214 | Dessiné |
| 065 | Journal d’audit | 13 | 215 | Dessiné |
| 066 | Bonjour Claire | 13 | 110 | Dessiné |
| 067 | À traiter | 15 | 216 | Dessiné |
| 068 | Échéancier | 17 | 217 | Dessiné |
| 069 | Messagerie | 15 | 218 | Dessiné |
| 070 | SAS Atelier Morel | 16 | 111 | Dessiné |
| 071 | SARL Hôtel des Tilleuls | 16 | 123 | Dessiné |
| 072 | Dr A. K., médecin | 16 | 135 | Dessiné |
| 073 | SAS Lebrun Mobile | 16 | 142 | Dessiné |
| 074 | SAS Mobile Express | 16 | 156 | Dessiné |
| 075 | SARL Troc Multimédia | 16 | 170 | Dessiné |
| 076 | SAS Maison Ferrand | 16 | 184 | Dessiné |
| 077 | Équipe et droits | 13 | 219 | Dessiné |
| 078 | Veille et mises à jour | 3 | 220 | Dessiné |
| 079 | Journal d’audit | 16 | 221 | Dessiné |
| 080 | SAS Atelier Morel | 18 | 222 | Dessiné |
| 081 | Juridique | 18 | 229 | Dessiné |
| 082 | SAS Atelier Morel | 18 | 223 | Dessiné |
| 083 | SARL Hôtel des Tilleuls | 18 | 224 | Dessiné |
| 084 | SAS Lebrun Mobile | 18 | 225 | Dessiné |
| 085 | SAS Mobile Express | 18 | 226 | Dessiné |
| 086 | SAS Maison Ferrand | 18 | 228 | Dessiné |

### Messages et « À faire » de la partie

Chaque texte entre au catalogue des messages (`messages-fr.json` dans la maquette ; le catalogue de PILIQI dans le code), en français (D2).

| Où | Texte |
|---|---|
| N26.1 | « Une erreur est survenue » ; « Votre dernier geste n'a peut-être pas été enregistré. Rechargez la page pour le vérifier. » ; « Référence : <référence> » ; « Revenir au tableau de bord » |
| N26.2 | « Maintenance prévue le JJ/MM/AAAA de HH:MM à HH:MM : PILIQI sera indisponible. » ; « PILIQI est en maintenance jusqu'à HH:MM. Vos données sont gardées. » ; « Maintenance dans 15 minutes : terminez la vente en cours. » |
| N26.3 | « Trop de demandes en peu de temps : attendez une minute avant de recommencer. » |
| N26.4 | « Connexion perdue : ce que vous venez de faire n'est pas encore enregistré. » ; « Connexion revenue : renvoyez votre geste. » |
| N26.5 | « Vous avez 1 notification non lue » ; « Vous avez N notifications non lues » ; « Voir » ; « Fermer » (nom de la croix pour les lecteurs d'écran) |
| N26.6 | « Imprimé le JJ/MM/AAAA à HH:MM » ; « Page n sur N » |
| N26.7 | « Aller à un écran » ; « Aucun écran » |
| N26.8 | « Annoncer une maintenance » ; « Une maintenance s'annonce au moins 48 heures avant. » ; « Pas de maintenance en journée ouvrée (la nuit ou le week-end seulement), ni du 1er avril au 20 mai. » ; « Annoncée », « En cours », « Terminée » |
| E26.1, E26.2, R26.1 | « Votre profil » ; « Mes établissements » ; « Thème » ; « Comme l'appareil », « Clair », « Sombre » ; « Aide et contact » ; « Informations légales » ; « Déconnexion » |
| Chaque bouton (LR26.4) | « Enregistrement… » |

« À faire » : rien de nouveau ; une maintenance annoncée n'est pas une chose à faire (`tableau-de-bord.md`, l. 31).

### Lignes d'isolation à écrire

Tailles mesurées par `LC_ALL=C.UTF-8 wc -m` au commit df946a83, sur des copies modifiées dans le dossier de travail `etude-p26/lr/`, effacées ensuite. « Taille après » : le fichier avec toutes les lignes de cette étude.

| Repère | Fichier et place | Texte | Taille de la ligne | Taille du fichier, avant → après |
|---|---|---|---|---|
| IL26.1 | `isolation-et-lectures.md`, après la l. 24 et ses sous-puces IL26.2 à IL26.4, au premier niveau | « Une fiche absente et une fiche hors de la portée du compte rendent la même « Page introuvable. », avec le même code de réponse (404), par le même chemin de code, sans lecture de plus ; « Cette page n'est pas ouverte à votre compte. » (403) ne vaut que pour un écran de l'espace courant (décision de Claude du 13/12/2026). » (section 3.4 ; E26.9) | 323 | 20750 → 21819 |
| IL26.2 | `isolation-et-lectures.md`, sous la l. 24 (« Une référence vers une ligne qu'un compte ne voit pas… »), deux espaces | « La cloche et ses cartes ne montrent une notification que si l'établissement et la société qu'elle nomme sont encore dans la portée du compte ; sinon elle reste en base sans sortir (décision de Claude du 13/12/2026). » (section 3.4 ; N26.5) | 219 | 20750 → 21819 |
| IL26.3 | Même place, après IL26.2, deux espaces | « « Mes établissements », au menu du compte, ne liste que les établissements de la portée du compte, jamais leur nombre dans la société (décision de Claude du 13/12/2026). » (section 3.4 ; E26.2) | 173 | 20750 → 21819 |
| IL26.4 | Même place, après IL26.3, deux espaces | « La palette Ctrl K se bâtit dans la page, des gardes de la session : elle ne porte aucune adresse d'un autre établissement ni d'une fiche (décision de Claude du 13/12/2026). » (section 3.4 ; N26.7) | 176 | 20750 → 21819 |
| IL26.5 | `isolation-et-lectures.md`, sous la l. 22 (« Aucun identifiant interne… »), deux espaces | « La référence d'une erreur montrée à l'écran est tirée au hasard ; elle ne se relie à la société et à l'erreur qu'au journal technique (décision de Claude du 13/12/2026). » (section 3.4 ; N26.1) | 173 | 20750 → 21819 |
| IL26.6 | `demonstration.md`, sous la l. 33 (« aucun numéro n'appartient… »), quatre espaces | « aucun numéro n'y est tiré au hasard : chaque SIREN, SIRET, numéro de TVA, IBAN et code EAN est écrit une fois dans ses données, avec sa clé, et les codes EAN sont de circulation restreinte (premier chiffre 2) (décision de Claude du 13/12/2026) ; » (F26.3 à F26.7 ; Q26.4 a) | 251 | 4170 → 4620 |

### Lignes de règle à écrire

Mêmes mesures. Chaque fichier reste sous 40 000 caractères ; `developpement.md` (38 393) et `societe-et-etablissements.md` (39 962) ne reçoivent rien.

| Repère | Fichier et place | Texte | Taille de la ligne | Taille du fichier, avant → après |
|---|---|---|---|---|
| LR26.1 | `ecrans.md`, après la l. 64 (message bref), deux espaces | « Le menu du compte des espaces de l'établissement, de la société et du cabinet porte, dans cet ordre : le nom et le rôle, « Votre profil », « Mes établissements » (espace de la société), « Thème », « Aide et contact » et « Informations légales » (dans un nouvel onglet), « Déconnexion » ; dans le panneau d'un établissement, aucun chemin ne mène à la société (décision de Claude du 13/12/2026). » (D6 ; Q26.5 a ; Q26.7 a ; E26.1, E26.2, R26.1) | 397 | 15712 → 19050 |
| LR26.2 | `connexion-et-securite.md`, sous la l. 31 (durée d'une session), quatre espaces | « Un formulaire envoyé après la fin de la session, ou avec un jeton de formulaire expiré, mène à la même page « Votre session a pris fin : reconnectez-vous. », sa saisie gardée de la même façon (décision de Claude du 13/12/2026). » (section 3.3) | 233 | 25042 → 25276 |
| LR26.3 | `ecrans.md`, sous la l. 63 (« Écran indisponible »), quatre espaces | « Une erreur du serveur affiche « Une erreur est survenue » et « Votre dernier geste n'a peut-être pas été enregistré. Rechargez la page pour le vérifier. », avec une référence tirée au hasard ; trop de demandes : « Trop de demandes en peu de temps : attendez une minute avant de recommencer. » ; une maintenance s'annonce par un bandeau 48 heures avant, puis « PILIQI est en maintenance jusqu'à HH:MM. », sans aucun geste (décision de Claude du 13/12/2026). » (N26.1 à N26.3 ; Q26.3 a) | 462 | 15712 → 19050 |
| LR26.4 | `ecrans.md`, après la l. 30 (retour à la liste), deux espaces | « Pendant l'envoi d'un geste, son bouton se désactive et dit ce qui se fait (« Enregistrement… ») ; rien d'autre ne change à l'écran avant la réponse du serveur (décision de Claude du 13/12/2026). » (section 3.3) | 198 | 15712 → 19050 |
| LR26.5 | `ecrans.md`, après la l. 33 (numéro de document), deux espaces | « Une liste ou une fiche s'imprime sans menu, barre, bandeau ni bouton : en tête le titre, l'établissement ou la société, la période et « Imprimé le JJ/MM/AAAA à HH:MM », en pied « Page n sur N » ; un document de vente s'imprime par son PDF (décision de Claude du 13/12/2026). » (N26.6) | 278 | 15712 → 19050 |
| LR26.6 | `ecrans.md`, après la l. 29 (afficher n'écrit jamais), deux espaces | « Hors de la caisse, une connexion perdue s'annonce par un bandeau « Connexion perdue : ce que vous venez de faire n'est pas encore enregistré. » ; les boutons qui écrivent se désactivent, la saisie reste dans la page et rien ne repart de soi-même ; au retour, « Connexion revenue : renvoyez votre geste. » (décision de Claude du 13/12/2026). » (N26.4 ; Q26.8 a) | 344 | 15712 → 19050 |
| LR26.7 | `ecrans.md`, sous la l. 51 (`form-action`), quatre espaces | « Les espaces de l'établissement, de la société et du cabinet et les pages publiques envoient une politique de contenu qui n'ouvre que PILIQI (`default-src 'self'`, scripts et styles par nonce, `frame-ancestors 'none'`, `object-src 'none'`, `base-uri 'self'`), HSTS de deux ans, `nosniff`, `Referrer-Policy: same-origin` (`no-referrer` sur un lien secret), une `Permissions-Policy` qui ferme caméra, micro et localisation, et `no-store` sur toute page d'un compte ; tout élargissement se soumet à l'éditeur (décision de Claude du 13/12/2026). » (D5) | 546 | 15712 → 19050 |
| LR26.8 | `demonstration.md`, entre la l. 28 et la l. 29, deux espaces | « rien ne s'écrit dans le navigateur (ni `localStorage`, ni `sessionStorage`, ni IndexedDB) : son état vit dans la page, qu'un rechargement remet à son départ (décision de Claude du 13/12/2026) ; » (D3 ; Q26.2 a) | 197 | 4170 → 4620 |
| LR26.9 | `ecrans.md`, sous la l. 55 (clavier, niveau AA), quatre espaces | « Le niveau AA du WCAG 2.1 vaut aussi pour l'espace de l'éditeur, la démonstration et les pages des liens reçus par e-mail ; aucune déclaration d'accessibilité n'est due, et aucune page ne dit « conforme » sans audit (décision de Claude du 13/12/2026). » (D1) | 256 | 15712 → 19050 |
| LR26.10 | `ecrans.md`, sous la l. 24 (alerte en français), deux espaces, en premier | « Tout ce que PILIQI montre ou envoie est en français ; un mot étranger (« API », « webhooks », « Factur-X », « e-reporting ») ne paraît que sans équivalent en usage, expliqué par une bulle « i » ; aucun message ne montre un nom de code, de classe, de table ou de route (décision de Claude du 13/12/2026). » (D2) | 307 | 15712 → 19050 |
| LR26.11 | `ecrans.md`, après la l. 39 (« Cookies et traceurs »), quatre espaces | « « Cookies et traceurs » liste aussi ce que PILIQI écrit dans le navigateur hors des témoins (la saisie gardée après la fin d'une session) ; le choix du thème se garde dans le compte, « Comme l'appareil » au départ, jamais dans le navigateur (décision de Claude du 13/12/2026). » (D3 ; Q26.1 a) | 282 | 15712 → 19050 |
| LR26.12 | `tableau-de-bord.md`, sous la l. 31 (aucun menu n'affiche de nombre), quatre espaces | « La cloche n'est pas un menu : sa pastille montre le nombre des notifications non lues du compte qu'il peut voir (décision de Claude du 13/12/2026). » (section 6, « ce qui vaut pour tous ») | 153 | 23113 → 23267 |
| LR26.13 | `ecrans.md`, sous la l. 67 (menu de la société), quatre espaces | « L'espace de la société a un seul menu, en groupes « Tableau de bord », « Activité », « Finances », « Mon cabinet » ou « Mon expert-comptable », « La société », et un seul tableau de bord ; chaque entrée suit sa garde (décision de Claude du 13/12/2026). » (Q26.6 a ; E26.4) | 258 | 15712 → 19050 |
| LR26.14 | `administration-de-l-editeur.md`, après la l. 71 (NIS 2), au premier niveau | « Maintenances (décision de Claude du 13/12/2026) : l'administrateur de l'éditeur annonce chacune au moins 48 heures avant (début, fin, texte), jamais en journée ouvrée (la nuit ou le week-end seulement), ni du 1er avril au 20 mai ; l'annonce s'inscrit au journal de l'éditeur ; les trois espaces et les pages de connexion montrent le bandeau, puis la page de maintenance. » (Q26.3 a ; N26.8) | 372 | 21900 → 22273 |

## 7. Contradictions

| Repère | Ce qui se contredit | Ce que l'étude applique en attendant | À trancher par |
|---|---|---|---|
| C26.1 | La décision « établissement, jamais magasin » (07/12/2026) et les libellés officiels de la NAF, qui disent « en magasin » : le remplacement en bloc a réécrit deux libellés (F26.2) | Un libellé officiel cité entre guillemets se garde tel quel ; le vocabulaire de PILIQI ne vaut que pour ses propres mots | L'éditeur (rien n'est écrit dans une règle) |
| C26.2 | Deux menus de l'espace de la société dans la maquette (« Administration de la société », images 102 et 105 ; « Espace client (proposé) », image 075), et un seul menu dans `ecrans.md`, l. 67, et dans le panneau `societe` | Q26.6 a : un seul menu, rien de retiré (E26.4, LR26.13) | L'éditeur, par Q26.6 |
| C26.3 | `cahier/5`, 2.11 (l. 248) et L88 (l. 2614), citent le « fichier des cas de référence » et sa version ; ce fichier est arrêté avec la base dans le navigateur (`ETAT.md`, l. 14, 09/12/2026) et `demonstration.md` n'en parle plus | Rien ne se bâtit sur ces cas ; L88 vérifie la démonstration par son contrôle (politique de contenu, police, « Démonstration — sans valeur », `--publique`) | Le coordinateur, au `cahier/5` (F26.19) |
| C26.4 | ENF-19 (`cahier/1`, l. 1367) : « Espace société et application mobile de Piliqi » ; `ecrans.md`, l. 34 : le site sur téléphone, sans application ; l. 55 : tous les écrans au niveau AA | Tous les écrans, sur ordinateur et sur téléphone, au niveau AA (D1, LR26.9) | Le coordinateur, au `cahier/1` |
| C26.5 | `ecrans.md`, l. 59 : « Page introuvable » (sans point) ; l. 60, le catalogue et le code : « Page introuvable. » | « Page introuvable. », avec le point, partout | Le coordinateur, à la prochaine écriture de `ecrans.md` |
| C26.6 | « Déconnexion » (maquette, E26.1) et « Se déconnecter » (espace de l'éditeur, étude 25) ; « Aide » (`ecrans.md`, l. 38, pied des pages publiques) et « Aide et contact » (`comptes-et-equipe.md`, l. 28 ; `administration-de-l-editeur.md`, l. 46) | Un mot pour chaque chose : « Déconnexion » et « Aide et contact » partout ; les images de la partie 25 en cours prennent « Déconnexion » à leur prochain dessin | L'éditeur |
| C26.7 | L'étape du parcours guidé « Sarah V. calcule, contrôle et publie les bulletins » et ENF-24 avec Q18.1 a de l'étude 18 (« Piliqi ne calcule pas la paie ») | L'étape change (F26.11) | Le coordinateur |
| C26.8 | La maquette écrit son état dans `localStorage` et IndexedDB, et `demonstration.md` dit « aucun traceur » | Q26.2 a (F26.18, LR26.8) | L'éditeur, par Q26.2 |
| C26.9 | La maquette montre « Administration de la société » et « Changer d'établissement » quand le propriétaire regarde un établissement depuis l'espace de la société ; dans PILIQI, un établissement ne se regarde que dans son panneau, où `ecrans.md`, l. 61, les retire | Q26.5 a : aucun chemin vers la société dans le panneau ; retour par « Déconnexion » et une nouvelle connexion (E26.1, LR26.1) | L'éditeur, par Q26.5 |

## 8. Sources lues

| Repère | Source | Lue le | Comment |
|---|---|---|---|
| [S1] | Directive (UE) 2019/882 du 17 avril 2019 relative aux exigences en matière d'accessibilité applicables aux produits et services, art. 2, 3, 4, 13, 31, 32, annexe V | 13/12/2026 | Texte lu sur EUR-Lex |
| [S2] | Code de la consommation, art. L. 412-13 (loi n° 2023-171 du 9 mars 2023, art. 16), D. 412-49 et D. 412-50 (décret n° 2023-931 du 9 octobre 2023), D. 412-50-1 et D. 412-51 (décret n° 2026-883 du 23 septembre 2026) | 13/12/2026 | Lus dans la copie de la base LEGI de `codes.droit.org` (fichier XML du code, mis à jour le 20/11/2026), Légifrance ayant refusé l'accès ; l'arrêté du 9 octobre 2023 n'est pas lu |
| [S3] | Loi n° 2005-102 du 11 février 2005, art. 47 ; décret n° 2019-768 du 24 juillet 2019 | 13/12/2026 | En résumé seulement (réponse publiée au Sénat, notes de cabinets, CNCPH) ; Légifrance a refusé l'accès, et `codes.droit.org` n'a que les codes |
| [S4] | Loi n° 94-665 du 4 août 1994 relative à l'emploi de la langue française, art. 2 | 13/12/2026 | Page du ministère de la Culture ; Légifrance a refusé l'accès ; `codes.droit.org` n'a que les codes (loi non codifiée) |
| [S5] | Loi n° 2004-575 du 21 juin 2004, art. 1-1 et 19 | 13/12/2026 (tentée) | Non lue : Légifrance a refusé l'accès, `codes.droit.org` n'a que les codes, la fiche F31228 de `entreprendre.service-public.gouv.fr` ne la cite pas ; citée par `ecrans.md`, l. 39, et `cahier/4` · R26 |
| [S6] | Loi n° 78-17 du 6 janvier 1978, art. 82 | 13/12/2026 | Page de la CNIL « Cookies et autres traceurs : que dit la loi ? » |
| [S7] | CNIL, délibérations n° 2020-091 (lignes directrices) et n° 2020-092 (recommandation) du 17 septembre 2020 | 13/12/2026 | En résumé, par la même page de la CNIL |
| [S8] | Règlement (UE) 2016/679, art. 13 | 13/12/2026 | Texte lu sur le site de la CNIL |
| [S9] | Directive 2000/84/CE du 19 janvier 2001 concernant les dispositions relatives à l'heure d'été, art. 1 à 6 | 13/12/2026 | Texte lu sur EUR-Lex |
| [S10] | Décret n° 2017-292 du 6 mars 2017 relatif à l'heure légale française | 13/12/2026 | En résumé seulement (page de l'Observatoire de Paris) |
| [S11] | CNIL, « Sécuriser les sites web », fiche du guide de la sécurité des données personnelles (édition 2024) | 13/12/2026 | Fiche lue sur le site de la CNIL |
| [S12] | ANSSI, recommandations pour la sécurisation des sites web (ANSSI-PA-009, version 2.0) | 13/12/2026 | En résumé seulement : le document n'était plus à son adresse (404) |
| [S13] | GS1, plages de préfixes des codes (200 à 299 : circulation restreinte ; 300 à 379 : GS1 France ; 040 à 049 : usage interne) | 13/12/2026 | En résumé, par une recherche ; le site de GS1 n'est pas ouvert |
| [S14] | Annuaire des entreprises, interface « recherche d'entreprises » (`recherche-entreprises.api.gouv.fr`) | 13/12/2026 | 18 SIREN de la maquette demandés : 001 234 566, 004 459 954 et 007 788 995 absents ; 777 888 991 inscrit (F26.6) ; 14 sans réponse (connexion coupée par le réseau) : 005 569 900, 006 679 310, 009 900 119, 001 122 332, 002 233 443, 003 344 553, 111 222 337, 222 333 445, 333 444 552, 444 555 668, 555 666 775, 666 777 883, 498 127 653, 839 204 517 |

Clés vérifiées par calcul, sans source à lire : Luhn pour les SIREN et SIRET ; clé du numéro de TVA français (12 + 3 × (SIREN mod 97)) mod 97 ; clé EAN-13 (pondération 1 et 3).

## 9. Pour les pages légales du site public

Le site public n'est pas de cette partie : seules ces phrases y vont, ce que les écrans communs lui demandent. La page publique « Abonnements » (N24.7 de l'étude 24) y reste.

### 9.1 Accessibilité et langue

- **PC26.1** (page « Accessibilité », nouvelle, sous Q26.7 a reliée à « Aide et contact ») : « PILIQI vise le niveau AA des règles pour l'accessibilité des contenus web (WCAG 2.1) sur tous ses écrans, ses pages publiques, sa démonstration et les pages ouvertes par un lien reçu par e-mail. PILIQI n'est pas tenu de publier une déclaration d'accessibilité, et aucun audit n'a encore été fait. Une page vous gêne ? Écrivez-nous par « Aide et contact » : nous vous répondons et vous donnons l'information par un autre moyen. »
- **PC26.2** (même page) : « PILIQI est en français : écrans, messages, e-mails et documents. »

### 9.2 Cookies et traceurs (complément de CT0 à CT6)

- **CT26.1** : « Saisie en cours : si votre session prend fin pendant que vous écrivez, votre saisie est gardée dans votre navigateur, jamais un mot de passe ni un code, jusqu'à ce que vous la renvoyiez ou l'abandonniez. »
- **CT26.2** : « Le choix du thème clair ou sombre est gardé dans votre compte, pas dans votre navigateur. » (Q26.1 a)
- **CT26.3** : « La démonstration ne pose aucun témoin et n'écrit rien dans votre navigateur : un rechargement la remet à son départ. » Les lignes des témoins `__Host-piliqi-demo` et `__Host-piliqi-demo-session` sortent de 9.4 (F26.15).

### 9.3 Mentions légales

- **ML26.1** (en tête de la page « Informations légales », que le menu du compte ouvre, D6) : « Mentions légales, politique de confidentialité, cookies et traceurs, accessibilité et conditions générales : tout est ici, et atteignable depuis le menu de votre compte. »

### 9.4 Aide et contact

- **AC26.1** : « Une question sur PILIQI ? Écrivez à l'adresse ci-dessous. Une question sur une facture, un devis ou un paiement d'une entreprise ? Adressez-vous à cette entreprise. »
- **AC26.2** : « Maintenances : PILIQI annonce chacune 48 heures avant, dans votre espace ; jamais en journée ouvrée (la nuit ou le week-end seulement), ni du 1er avril au 20 mai. » (Q26.3 a)
- **AC26.3** : « Une difficulté d'accessibilité ? Dites-nous la page et ce qui bloque. »

## 10. Idées pour les pages de présentation du site public

Proposées seulement, sans rien décider : chacune s'accepte une à une (09/12/2026), après les idées 1 à 140 de `cahier/9-site-public/idees-des-pages.md`.

| Idée | Titre | Ce qu'elle montrerait | D'où |
|---|---|---|---|
| 26.1 | PILIQI sur votre téléphone | Les listes en cartes, la photo d'une pièce prise par le champ de fichier, sans application à installer | `ecrans.md`, l. 34 ; E26.5, E26.10 |
| 26.2 | Tout au clavier | Ctrl K, les fenêtres menées au clavier, Échap, le focus rendu | `ecrans.md`, l. 40, 55, 57 ; N26.7 |
| 26.3 | Clair ou sombre | Le même écran dans les deux thèmes, contraste AA | `ecrans.md`, l. 53 et 54 |
| 26.4 | Vos notifications, sans rien d'extérieur | La cloche et les cartes, au rythme de 30 secondes, aucun service d'un autre site | `ecrans.md`, l. 43 à 49 ; N26.5 |
| 26.5 | La démonstration | Ce qu'on y essaie, « Qui regarde », le parcours guidé, rien d'enregistré ni d'envoyé | `demonstration.md` ; idées 136 à 140 |
| 26.6 | Accessibilité | La page PC26.1 | D1 |
| 26.7 | Disponibilité et maintenances | La disponibilité visée (ENF-01), aucune maintenance en journée ouvrée ni du 1er avril au 20 mai (ENF-02), l'annonce 48 heures avant | Q26.3 a |
| 26.8 | Vos pages ne parlent qu'à PILIQI | Aucune ressource d'un autre site, la police servie par PILIQI, les en-têtes de sécurité | `ecrans.md`, l. 50 et 51 ; D5 |
| 26.9 | Tout en français | Écrans, messages, e-mails et documents en français | D2 |
