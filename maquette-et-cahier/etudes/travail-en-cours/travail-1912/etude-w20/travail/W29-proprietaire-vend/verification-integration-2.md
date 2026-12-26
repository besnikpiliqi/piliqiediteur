# Vérification indépendante de l'intégration de la vague A, maquette cliquable version 22 (vérification 2)

Vérificateur indépendant. Je n'ai rien corrigé, rien commité, rien poussé, rien publié. Je n'ai écrit que dans
`/tmp/claude-0/s/776445562285/scratchpad/verif-v22-2/` et dans ce fichier.

## Verdict

**Aucun défaut bloquant.** Sept défauts non bloquants, listés en section 8.

- La porte `porte-lot-w29.py` est à 0 de A à G.
- `controle-restauration.py` trouve 0 écart.
- Les essais relancés donnent 0 erreur.
- 42 parcours en navigateur depuis « Qui regarde » réussissent tous.
- Les listes de publication et `a-commiter-integration.txt` sont exactes.
- Rien n'a été écrit hors des dossiers permis.

**Un critère n'est pas rempli tel qu'il est écrit : Rennes, 9 cibles sur 24, et « Caisse » à dessiner.**
- Aucune des 24 cibles « MTR » de Rennes ne mène plus à Montreuil.
- 9 seulement mènent à une page de Rennes.
- Les 15 autres, et « Caisse » (menu et raccourci), sont « à dessiner » : aucune page de Rennes n'existe pour elles.
- Je le classe non bloquant :
  - le remplir demande de dessiner, ce qu'une intégration ne fait pas ;
  - `corrections-integration-1.md` a déjà écarté ce point pour cette vague.
- La décision revient au coordinateur (défaut 1).

## 1. Porte `porte-lot-w29.py`

Relancée sous `flock`, avec la sortie et une copie des empreintes dans `verif-v22-2/porte/`.

- Résultat : A 0, B 0, C 0, D 0, E 0, reste à dessiner 0, F 0, G 0, TOTAL 0, code de sortie 0.
- Les empreintes officielles n'ont pas changé.

La porte a changé depuis la vérification 1 : sha256 c23c0350… dans `sauvegardes-moteur/vague-a/avant-corrections-1/`, 28ff9ea9… aujourd'hui.
- Le changement ne fait qu'ajouter : la fonction `cle_du_chemin()`, et les clés des pages retirées tirées de leur chemin.
- Aucun contrôle n'est affaibli.

Témoins : une copie de la porte tourne sur un moteur témoin fait de liens symboliques. Tous les liens ont été remis en place ensuite.
- Sans changement : code 0.
- Lien injecté vers `1:B-cocher-je-vends`, `2:L2-lien-vente-mot-de-passe` ou `22:N22.3-creer-un-jeton-proprietaire-sans-vente` : B 1, G 1, code 1, pour chacun des trois.
- G n'est donc pas un contrôle vide.

## 2. `controle-restauration.py`

13 035 entrées des lots d'avant W25 sont contrôlées. **0 écart**, code 0.

| Catégorie | Entrées |
|---|---|
| Telle quelle, même index | 9 772 |
| Telle quelle, bouton à un autre index | 2 831 |
| Reprise par un lot postérieur | 382 |
| Reprise par le fichier de liens d'un lot | 1 |
| Page retirée | 27 |
| Bouton disparu de la page | 22 |

Les 22 boutons disparus :
- 15 l'étaient déjà en v21 : « Ouvrir » ×12 sur des pages du cabinet, « Factures reçues » ×3 sur E14.1.
- 5 sur F6.10, redessinée pour R. Diallo (vendeur) : Les caisses, Clôtures de caisse, Caisse sécurisée, Prix de vente, Relances.
- 2 sur N9.12 : « Équipe », bloc ôté par W29c.

Le contrôle a lui aussi changé (copie de l'ancienne version dans `avant-corrections-1/`).

L'ancienne version :
- comparait les boutons par leur index ;
- n'exemptait que les marques W25 ;
- ne renvoyait jamais 1.

Sur v21, elle donnait 10 987 entrées pareilles, 312 marques W25 et 1 736 écarts, sans échouer.

La nouvelle version :
- aligne les boutons par libellé (plus longue sous-suite commune) ;
- renvoie 1 dès qu'il y a un écart ;
- ajoute trois exemptions que l'ancienne n'avait pas : page retirée, reprise par un lot postérieur (marque absente de la référence, ou lien d'un fichier de liens d'un lot à partir de W25), bouton disparu (tous ses homonymes appariés).

Ce n'est pas un affaiblissement :
- les 1 736 « écarts » d'avant étaient pour l'essentiel des boutons décalés. Ils se retrouvent dans « telle quelle, bouton à un autre index » (2 831 en v22) ;
- chaque entrée exemptée est rangée dans une catégorie, que j'ai relue (détail v22 et v21 dans `verif-v22-2/restauration/`) ;
- les 22 boutons disparus sont expliqués un par un ci-dessus ;
- les contre-épreuves ci-dessous montrent que le contrôle attrape toujours une cible changée et une entrée ôtée.

Contre-épreuves :
- Sur le moteur v21 sauvegardé : 0 écart.
- Cible changée par un témoin : code 1.
- Entrée ôtée : code 1.
- Même cible marquée « W29 » : code 0. C'est une limite connue : toute marque d'un lot postérieur exempte l'entrée, par construction.

## 3. Essais relancés par moi

Les essais sont des copies dans `verif-v22-2/essais/`. Ils tournent sur le port 8796, avec un serveur lancé par mon `lancer.sh`, qui l'a arrêté à la fin.

| Essai | Résultat | Intégrateur |
|---|---|---|
| `essai-tout.js` | code 0, erreurs aucune | pareil |
| `essai-fenetres.js` | 1 041 pages à fenêtre (1280 : 639, 390 : 732 fenêtres plus hautes que l'écran), erreurs aucune | pareil |
| `essai-menu.js` (reagir) | code 0, 0 erreur JavaScript ; 8 clics sur « ⋯ » expirent, les mêmes qu'en v21 | pareil |
| `essai-gestes.js` | réagit 181, rien 118, introuvable 81, erreur 0 | pareil |
| `essai-entete.js` | code 0, 0 erreur JavaScript | pareil |
| Liens du voile, `essai.html` | 266 essayés (260 voile, 6 palette), 0 erreur | pareil |
| Liens du voile, `page.html` | 266 essayés (260 voile, 6 palette), 0 erreur | pareil |

J'ai effacé les images produites par les essais.

Les originaux des essais n'ont pas changé pendant l'intégration. Leurs dates de modification sont toutes antérieures à 08:40 le 24/12 :
- `essai-tout.js` : 20/12 ;
- `essai-fenetres.js` : 21/12 ;
- `essai-fenetres-liste.py` : 20/12 ;
- `reagir/essai-menu.js`, `reagir/essai-gestes.js`, `reagir/essai-entete.js` : 20/12 ;
- `essai-liens-voile.js` et `essai-liens-voile-liste.py` : 24/12 à 00:17 et 00:15, avant la publication de la v21 (01:53).

Mes copies ne diffèrent des originaux que par le port (8765 devient 8796) et par le dossier des captures. Aucune assertion n'est changée.

## 4. Maquette assemblée `publie-tout`

### 4.1 Contrôles sans navigateur

Script `verif-v22-2/scripts/statique.py`, sortie `o-statique.txt`. La maquette compte 3 670 pages en 36 parties.

- **Les 16 pages retirées et leurs images**, noms avec préfixes 1d compris : 0 mention.
  - Cherché dans les pages, le manifeste, `fichiers.json`, `essai.html`, `page.html` et les feuilles de style.
- **Liens `a[href]`** : 132 770, 0 cassé, 0 vers une page retirée.
- **Les 16 liens de `W29-liens.json`** : 16 sur 16 mènent à leur nouvelle cible.
  - Les 5 liens « Continuer » des parties 08 et 12 sont marqués « Autre exemple », car ils changent de partie.
- **Boutons ôtés**, qui ne mènent plus nulle part :
  - « Modifier » passe de 3 à 2 sur les trois L3 et sur `2b:L3-lien-adresse-introuvable`. Les deux qui restent mènent à `2b:A3-inscription-proprietaire-v2` et à `2:L1-lien-etablissements`.
  - « Modifier » passe de 3 à 2 sur `A-creation-etape-4`. Les deux qui restent mènent à `A-creation-etape-1` et à `A-creation`.
  - `B-equipe` n'a plus aucun interrupteur (`role="switch"`) ni aucun lien vers `B-cocher-je-vends`.
- **Texte « Je vends moi-même ici » à l'écran**, hors notes cachées : 2 pages, toutes deux connues et laissées à une vague suivante.
  - `24:E24.5-creation-derniere-etape-apres-la-validation` : vague B.
  - `roles:REF-13-menu-proprietaire-panneau-du-cabinet` : vague C, lot W28.
- **Texte « Votre vente » à l'écran** : 7 pages, toutes laissées aux vagues B et C.
  - A1, ses deux états (`-choisi`, `-refus`), `A2-inscription-cabinet`, `A2-cabinet-code`, l'ancienne `2:A3-inscription-proprietaire` et E24.5.

### 4.2 Rennes : `09-exemples:N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me`

Il y avait 24 cibles « MTR » en v21. Aucune ne mène plus à Montreuil.

**9 mènent à une page de Rennes, toutes marquées « Autre exemple » :**
- E8.3 « Nouvelle facture » ;
- E8.2 « Nouveau devis » ;
- E8.4 retenue échue ×2 : « Voir » et « Voir les factures à encaisser » ;
- E8.4 avoir de situation ;
- E8.4 facture de chantier ×2 : « Toutes les factures » et « FAC-RRN-2027-000391 » ;
- X9.8 ×2 : « Voir ».

**15 sont « à dessiner » :**
- Facture d'achat ;
- Les caisses ×2 ;
- Voir brouillon ;
- Voir devis ×2 ;
- Voir stock bas ;
- tickets TK-RRN-2027-008187 à 008192 (6) ;
- Produits en stock bas ;
- Carte microSD 128 Go.

**« Caisse » est « à dessiner »**, au menu comme dans le raccourci.

La vérification 1 et `corrections-integration-1.md` écrivent « 10 sur 24 » et « 14 à dessiner ». Leur liste compte deux fois « FAC-RRN-2027-000391 » : il est l'une des cinq E8.4. Le compte juste est 9 et 15 (défaut 2). En navigateur, je vois 16 boutons « à dessiner » dans le contenu (les 15 et le raccourci « Caisse »), et le 17e au menu.

Comme en v21, les entrées du menu de Rennes mènent aux pages de Montreuil de S. Haddad. « Factures » y mène maintenant à `23:E23.6-menu-etablissement-paiement-en-ligne` (S. Haddad, Montreuil), au lieu de F6.10.

### 4.3 Parcours en navigateur (42 parcours, 42 réussis)

Le script est `verif-v22-2/parcours/parcours.js` ; la sortie est `o-parcours-final.txt` avec le journal de chaque clic, et `resultats-parcours.json`.
- Navigateur : Playwright, `chromium.launch()` sans option, fenêtre de 1366 × 900.
- Serveur : le mien, sur 127.0.0.1:8797, arrêté à la fin.
- Chaque parcours part de `essai.html`, dans un contexte neuf, en choisissant le rôle dans « Qui regarde ».
- Chaque parcours échoue s'il y a une erreur JavaScript ou une requête en échec ; les 42 en ont 0.
- L'absence de « Je vends moi-même ici » est contrôlée sur les pages indiquées « vu » dans le journal, mais pas dans P26, P27, P28, P35, P39 ni P42, ni sur certaines pages de passage. Pour toute la maquette, c'est `scripts/je_vends.py` qui fait foi (section 4.1).
- Des pages s'ouvrent par « Tous les écrans » dans la barre du haut, en restant dans `essai.html` avec le rôle choisi :
  - `2:A2-inscription-siren` (P21) ;
  - `2:L1-lien-etablissements` (P22) ;
  - `2b:L3-lien-adresse-introuvable` (P23) ;
  - `2b:A2-diffusion-partielle-v2` (P24) ;
  - `2:V1-premieres-etapes` (P25 ; en P22 elle s'atteint par un clic) ;
  - F10.12, F17.20 et F18.8 (P28) ;
  - l'e-mail `2b:EM06-transmission-proposition` (P29) ;
  - `2:T7-transmission-caisse-ouverte` (P30) ;
  - `04:N4.1-fournisseurs-de-la-societe` (P31) ;
  - `09:N9.4-refuser-sans-motif` (P34) ;
  - `09-exemples:X9.7-refuser-doublon` (P36) ;
  - F20.5 et E20.8 (P37) ;
  - le tableau de bord de Rennes (P38, P39, P42) ;
  - `12:E12.6-a-faire-depots` (P19).
- L3, T1, T2, T3 et V1 s'atteignent ensuite par des clics.

J'ai regardé les captures, puis je les ai effacées.

| N° | Rôle | Parcours | Ce que je vois |
|---|---|---|---|
| P01 | S. Haddad, propriétaire, Montreuil | menu de référence, puis « Caisse » | Ventes commence par « Caisse » (Caisse, Clients, Devis, Factures…) ; bulle « Cet écran n'est pas encore dessiné. », on reste sur la page |
| P02 | idem | « MT Montreuil » vers E11.1, puis raccourci et menu « Caisse » | tableau de bord « Bonjour S. Haddad » avec les raccourcis Caisse, Nouvelle facture, Nouveau devis, Facture d'achat ; les deux « Caisse » donnent la bulle |
| P03 | idem | Avoirs, puis Paiements | pages N6.10 de S. Haddad ; Caisse en tête de Ventes |
| P04 | idem | Les caisses, puis Clôtures de caisse | idem |
| P05 | idem | E-reporting | « Les totaux journaliers des ventes aux particuliers… », « Journées préparées 51 », colonne « Journée » ; aucun envoi par transaction |
| P06 | idem | Postes reconnus, puis Retirer | arrivée sur `2c:PR1-postes-reconnus-proprietaire` |
| P07 | idem | Livre de police, puis menu du compte | le menu du compte s'ouvre sur place |
| P08 | idem | Factures | `23:E23.6` de S. Haddad à Montreuil (plus F6.10, devenue la page du vendeur) |
| P09 | idem | Factures d'achat, puis « Voir IR-2027-04418 » | X9.7, facture reçue signalée en doublon |
| P10 | L. Fontaine, administratrice, Montreuil | Équipe de l'établissement, puis Rôle et autorisations | B-equipe, marquée « Autre exemple » (C. Ferrand, Lyon, comme en v21) : propriétaire « Tous les droits », 3 comptes, aucun interrupteur « Je vends » ; puis B-autorisations-vendeur |
| P11 | idem | Équipe, puis Produits | F3.14 |
| P12 | R. Diallo, vendeur, Montreuil | Factures | fiche du ticket TK-MTR-2027-008192 « Créée par R. Diallo », sans « Créer un avoir » ; menu sans Les caisses, Clôtures de caisse, Caisse sécurisée, Prix de vente ni Relances ; « Ma caisse » donne la bulle |
| P13 | H. Perrin, responsable, Montreuil | E-reporting, Factures d'achat, puis « Reçue par la plateforme agréée » | N9.4, facture reçue refusée |
| P14 | J. Morel | Établissements, puis Créer un établissement, puis deux fois Continuer | étapes 1, 2 et 3 sur 3, sans « Votre vente » |
| P15 | idem | Établissements, puis Gérer | A-modification, sans bloc « Votre vente » |
| P16 | S. Haddad, espace de la société | Identité, Établissements (E8.8), puis Modifier | E8.8 « Étape 2 sur 3 », sans « Votre vente » ; puis A-creation |
| P17 | idem | E8.8, puis Continuer | A-creation-etape-4 : deux « Modifier », vers étape 1 et vers A-creation |
| P18 | idem | Établissements, puis Gérer | N9.12 sans bouton « Équipe » |
| P19 | idem | Stock et occasions, Clore, puis Annuler ; E12.6 | E12.1 et E12.6, sans « Je vends » |
| P20 | idem | Intégrations, puis Établissements | E23.9 |
| P21 | Visiteur, inscrire sa société | A1, « Continuer », puis A2 par « Tous les écrans », A3 v2, A4, « recommencez la demande » et Retour | A1 « Étape 1 sur 6 » (vague C, connu) ; sans type choisi, « Continuer » mène à `A1-inscription-type-refus`, car choisir un type est un geste d'affichage et `-choisi` ne s'ouvre que par « Retour » ; A2 « Étape 2 sur 5 » ; A3 v2 « Étape 3 sur 5 », frise Activité, Entreprise, Propriétaire, Établissements, Confirmation, sans « Votre vente » ; A4 ; « recommencez la demande » mène à A3 v2, « Retour » à A2 |
| P22 | idem | L1, L3, Modifier ×2, Retour, puis « Confirmer et envoyer le courrier recommandé » | L1 « Étape 4 sur 5 » ; L3 « Étape 5 sur 5 » ; premier Modifier vers A3 v2 (étape 3 sur 5), second vers L1 ; V1 au bout |
| P23 | idem | `2b:L3-lien-adresse-introuvable` | étape 5 sur 5 ; deux « Modifier », vers A3 v2 et vers L1 |
| P24 | idem | `2b:A2-diffusion-partielle-v2`, puis Continuer | étape 2 sur 5, puis A3 v2 étape 3 sur 5 |
| P25 | idem | V1 | sans « Votre vente » |
| P26 | L. Fontaine, espace de la société | Impôts et taxes (J. Masson), Noter un dépôt, puis Enregistrer le dépôt | e-reporting « à partir des ventes de chaque journée », avant et après le dépôt |
| P27 | S. Haddad, espace de la société | Contrôles, puis Déclarations | E3.12 : e-reporting par journée |
| P28 | idem | F10.12, F17.20, F18.8 | e-reporting par journée sur les trois |
| P29 | L. Fontaine, espace de la société | e-mail EM06, Voir la proposition, Refuser, Annuler, puis Accepter | T1 « Accepter la propriété de la société » : « vous aurez tous les droits… vente comprise » ; « S. Haddad devient administrateur : toutes les autorisations d'établissement sauf celles de vente » ; puis T2, retour à T1, puis T3 |
| P30 | idem | T7, caisse ouverte | sans « Je vends » |
| P31 | S. Haddad, espace de la société | Rechercher, puis N4.1 par « Tous les écrans », « Comptes » (fiche de L. Fontaine), puis Transmettre la propriété | la recherche s'ouvre sur place ; la fiche N4.13 est atteinte par N4.1 et « Comptes », pas par la recherche ; puis N4.13 « Transmission de la propriété » |
| P32 | idem | Vérification, À faire, Corriger, Voir la facture reçue, Refuser, Annuler, Refuser, puis Refuser la facture | N9.4, facture refusée |
| P33 | idem | Vérification, À faire, Attribuer, Annuler, puis Ouvrir | N9.4, facture à traiter |
| P34 | idem | refuser sans motif | la fenêtre demande un motif ; le bouton laisse sur la page |
| P35 | idem | À faire, compte bancaire à confirmer, puis Refuser | mène à X9.7-refuser-doublon (déjà en v21, voir le défaut 6) |
| P36 | S. Haddad, Montreuil | X9.7 refuser un doublon | motif doublon proposé |
| P37 | S. Haddad, espace de la société | F20.5 et E20.8 | sans « Je vends » |
| P38 | idem | tableau de bord de Rennes, Caisse, puis TK-RRN | « Rennes · Rénovation », « Bonjour S. Haddad » ; Caisse et le ticket donnent la bulle |
| P39 | idem | Rennes, « Nouvelle facture », retour, « Voir » (X9.8), puis nom de l'établissement | E8.3 et X9.8 montrent Rennes ; le nom de l'établissement ramène au tableau de bord de Rennes |
| P40 | S. Haddad, Montreuil | Clients, Devis, Produits, Services, Coordonnées, chaque fois avec Caisse | Caisse en tête de Ventes partout ; la bulle partout |
| P41 | idem | Fournisseurs, puis Caisse | lien marqué « Autre exemple » vers E4.7 de H. Perrin (comme en v21) ; sa « Caisse » mène à la caisse de H. Perrin (E6.1) |
| P42 | S. Haddad, espace de la société | Rennes, liste des boutons « à dessiner », puis menu « Factures » | 17 boutons « à dessiner » (le menu compris) ; « Factures » mène à E23.6 de Montreuil |

## 5. Listes de publication

Les fichiers vérifiés sont `a-publier-v22.json`, `a-publier-v22-1.json` et `a-publier-v22-2.json`.

- **Taille** : 38 fichiers, 47 592 120 octets en tout.
  - Moitié 1 : 27 fichiers, 23 024 917 octets.
  - Moitié 2 : 11 fichiers, 24 567 203 octets, `manifeste.json` compris.
  - Les deux moitiés sont sous 60 Mo, sans fichier commun, et leur union est la liste entière.
- **Fichiers changés** : 41 fichiers de `publie-tout` diffèrent de `etat-publie-publie-tout.json`, ou sont nouveaux.
  - 38 sont dans la liste, et la liste ne contient aucun fichier inchangé.
  - Les trois autres sont `essai.html`, `page.html` et `fichiers.json`. Ils ne sont ni dans `fichiers.json` ni dans l'état publié : c'est l'usage depuis la v21.
  - `page.html` se publie comme page de l'artefact, avec la dernière liste (`integration-v22.md`). Elle ne diffère de `essai.html` que par l'enveloppe `<html><head>…<body>`.

## 6. `a-commiter-integration.txt`

Le fichier est `W29-proprietaire-vend/a-commiter-integration.txt` : 0 octet, écrit à 09:57. Il est exact.

J'ai lu, sans rien y écrire, le dépôt de travail `/tmp/claude-0/s/776445562285/scratchpad/maquette`.
- Il est sur la branche `claude/sauvegarde-maquette-cahier`, au commit 28b7ae5c.
- Aucun fichier suivi n'est modifié ; `git diff HEAD` et `git diff --cached` sont vides.
- Les 24 entrées non suivies appartiennent à d'autres travaux :
  - `essai-factures-recues/` ;
  - `etudes/controles/__pycache__/` et `cache/` ;
  - `etudes/travail-en-cours/`, copie de W30 lot 2 et du dessin.
- Le plus récent de ces fichiers date de 08:45:22 et vient de W30 lot 2.

Le fichier ne contient aucun fichier interdit, puisqu'il est vide.

## 7. Écritures hors des dossiers permis

Recherche des fichiers écrits depuis 08:40 UTC, début de l'intégration :

- **`plan-parties/`, `historique/`, `regles-w30/`** : rien.
- **`notes/`** : `notes/notes/REPRISE-2026-11-23.md` a été changé à 11:10. Il est commité en 079ebcec, « Reprise : commission à 0,22 € TTC partout ». C'est le travail W30 lot 1 bis, pas l'intégration.
- **Fichiers interdits** :
  - aucun `depart-*`, `m01.js` ou `piliqi-demo.html` modifié ;
  - rien dans `maquette-et-cahier/maquette/` ni dans les cahiers, puisque aucun fichier suivi du dépôt n'est modifié ;
  - `/home/user/piliqiediteur` : `git status` est vide, et le dernier commit (348f0bf0, 07:41) est antérieur à l'intégration.
- **Moteur** : 247 fichiers ont changé depuis 08:40, hors `sortie/` et `__pycache__`.
  - 246 ont leur copie dans `sauvegardes-moteur/vague-a/` : `moteur/`, `racine/` et `avant-corrections-1/moteur-donnees.tgz` (252 fichiers).
  - Le dernier, `moteur/parties/26c/w20.json`, est un fichier nouveau, créé à 11:17. Il n'existait pas en v21 et n'avait donc pas de copie à garder.
- **Fichiers `__pycache__`** : aucun écrit depuis 08:40.
- **Depuis le début de ma vérification (11:50)** :
  - rien n'a changé dans `maquette-cliquable/`, dans `maquette/`, dans le dossier W29, dans la porte ni dans le dossier W25 ;
  - les 202 fichiers de `publie-tout` ont les mêmes sha256 au début et à la fin (`sha-publie-tout-debut.txt`, `sha-publie-tout-fin.txt`) ;
  - les écritures vues ailleurs (`ecrans-vagues/`, lots WB*, `verif-lot1bis-1/`) sont celles de la vague B et de W30, qui tournent en même temps.

## 8. Défauts

Tous sont non bloquants. Aucun ne casse un lien, un essai, la porte ou le contrôle.

1. **Rennes : le critère « les 24 cibles MTR et Caisse mènent à Rennes » n'est pas rempli tel qu'il est écrit. 9 sur 24 seulement, et « Caisse » est à dessiner.**
   - Pourquoi non bloquant :
     - le remplir demande de dessiner, ce que l'intégration ne fait pas ;
     - `corrections-integration-1.md` a déjà écarté ce point pour cette vague ;
     - aucune cible ne mène à un autre établissement.
   - Ce que je constate :
     - 15 cibles et « Caisse » (menu et raccourci) sont « à dessiner » ;
     - aucune ne mène à Montreuil ;
     - aucune page de Rennes n'existe pour elles.
   - Correction :
     - dessiner dans une vague suivante les écrans de Rennes, puis les relier par `moteur/parties/09-exemples/decisions.json`. Il manque : caisse, « Les caisses », liste des devis, factures en brouillon, fiches des tickets TK-RRN-2027-008187 à 008192, produits en stock bas, fiche « Carte microSD 128 Go », nouvelle facture d'achat ;
     - ou bien le coordinateur accepte « à dessiner » pour cette version.
2. **Compte faux dans deux documents.**
   - Où : `corrections-integration-1.md` (lignes 9 et 40) et `verification-integration-1.md` (lignes 7 et 96 à 100).
   - Ce qu'ils disent : « 10 sur 24 » et « 14 à dessiner ». Ils comptent deux fois FAC-RRN-2027-000391, qui est l'une des cinq E8.4.
   - Correction : écrire 9 sur 24 et 15 à dessiner (liste en section 4.2).
3. **« Je vends moi-même ici » et « Votre vente » encore à l'écran, hors de la vague A.**
   - Où :
     - E24.5 (vague B) ;
     - REF-13 (vague C, lot W28) ;
     - A1 et ses deux états, A2 du cabinet (deux pages), l'ancienne `2:A3-inscription-proprietaire` (vague C).
   - Conséquence : le parcours d'inscription montre « Étape 1 sur 6 » sur A1, puis 5 étapes ensuite.
   - Correction : à faire dans ces vagues, comme prévu par `integration-v22.md` et `recouvrements.md`.
4. **Pages qu'aucun chemin de liens n'atteint depuis la première page d'un rôle.**
   - Méthode : `scripts/chemins.py`, parcours en largeur sur les liens `a[href]` à partir de la première page de chacun des 18 rôles ; les gestes d'affichage et la recherche ne sont pas suivis.
   - Lesquelles :
     - L1, L3 et V1 ;
     - T1, T2, T3 et T7 (les seules pages de transmission que j'ai essayées) ;
     - F10.12, F17.20, F18.8 ;
     - le tableau de bord de Rennes ;
     - F20.5, E20.8, PR5 ;
     - `N9.4-refuser-sans-motif`, `2b:A2-diffusion-partielle-v2`, `2b:L3-lien-adresse-introuvable`.
   - Elles ne s'ouvrent que par « Tous les écrans ».
   - La cause pour l'inscription et la transmission :
     - les e-mails ont bien leur bouton vers l'écran suivant : EM01 « Continuer mon inscription » mène à L1, EM06 « Voir la proposition » mène à T1 ;
     - mais aucune page ne mène à ces e-mails : 0 lien entrant vers EM01 comme vers EM06 ;
     - T7 n'a aucun lien entrant ;
     - c'était déjà le cas avant la vague A, comme le disait la vérification 1.
   - Correction : dans une passe de liens, donner une entrée à EM01 (depuis A4 « Inscription envoyée ») et à EM06 (depuis N4.13 après la proposition), et une entrée aux autres pages.
5. **Vendeur R. Diallo : « Factures » mène à une fiche de ticket.**
   - Ce que je constate :
     - le « Factures » de REF-9 mène à `06:F6.10-fiche-ticket-sans-bouton-avoir`, page du même compte, au lieu de `N6.13-modeles-repetes-vendeur` marqué « Autre exemple » ;
     - c'est juste selon la règle 7, mais c'est une fiche et non une liste ;
     - sur F6.10, « Ma caisse » est « à dessiner », alors que le « Ma caisse » de REF-9 mène à E6.6 marqué « Autre exemple ».
   - Correction : dessiner la liste des factures du vendeur, ou garder ce lien. Le coordinateur peut aussi aligner « Ma caisse » de F6.10 sur E6.6, marqué « Autre exemple ».
6. **Liens étranges déjà présents en v21, que la vague A n'a pas touchés.**
   - J'ai vérifié chacun dans `sauvegardes-moteur/vague-a/liens-effectifs-avant.json` et `-apres.json` : la cible est la même avant et après.
   - Le « Refuser » d'un compte bancaire à confirmer (`20:N20.3-compte-bancaire-a-confirmer-proprietaire`, entrée 22) mène au refus d'une facture reçue en doublon (`09-exemples:X9.7-refuser-doublon`).
   - Le « Annuler » de la fenêtre de clôture du livre de police (`12:N12.1-cloture-livre-police-etablissement`, entrée 126 en v21, 127 en v22) mène à `12:E12.1-nouveau-depot`.
   - Les entrées du menu de Rennes mènent aux pages de Montreuil de S. Haddad. Seule la cible de « Factures » a changé : de F6.10 à E23.6, toutes deux à Montreuil.
   - Correction : à revoir dans une passe de liens, hors vague A.
7. **Publication en deux envois.**
   - Le risque : entre l'envoi de la liste 1 et celui de la liste 2, les données des parties de la liste 1 (dont 1, 1b, 1c, 2, 2b, 06, 08, 09) sont en ligne avec l'ancien manifeste.
   - Correction : envoyer la liste 2, avec `page.html`, aussitôt après la liste 1, comme `integration-v22.md` le demande.

Points connus, non comptés comme défauts :
- les 87 « Caisse » d'un propriétaire sont « à dessiner » (décision de Claude écrite dans `integration-v22.md`, au coordinateur d'en juger) ;
- les 8 « ⋯ » de l'essai du menu, les mêmes qu'en v21 ;
- les 57 anciennes feuilles de style restent en ligne.

## 9. Fichiers de la vérification

Tous sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-v22-2/` :
- `porte/` : sortie de la porte, et copie des empreintes ;
- `temoins/` : moteur témoin, copie de la porte, sorties des témoins ;
- `restauration/` : sortie du contrôle, détail des catégories en v22 et en v21 ;
- `essais/` : copies des essais, `lancer.sh`, `o-essais.txt`, et `tout.txt`, `fenetres.txt`, `menu.txt`, `gestes.txt`, `entete.txt`, `liens-voile-*.txt` ;
- `o-statique.txt` : sortie de `scripts/statique.py` ;
- `o-je-vends.txt` : sortie de `scripts/je_vends.py` ;
- `parcours/` : `parcours.js`, `o-parcours-final.txt`, `resultats-parcours.json`, `o-chemins.txt` (plus courts chemins de clics depuis chaque rôle, tirés de `scripts/chemins.py`) ;
- `sha-publie-tout-debut.txt`, `sha-publie-tout-fin.txt`, `moteur-changes.txt`.
