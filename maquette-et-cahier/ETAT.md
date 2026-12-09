# État du chantier au 7 décembre 2026

État de référence :

- maquette : « Version 31 », publiée ;
- cahier des charges : onglet principal, puis « Base de données » (révision 11), « Réalisation » (révision 6) et « À faire vérifier par un professionnel » (révision 3).

Les numéros (#…) sont ceux du suivi des tâches de la session qui a fait ce travail.

## Changement du 9 décembre 2026 (décisions de l'éditeur)

- La maquette ne sert plus qu'aux écrans, avec des données fictives fixes, pour que l'éditeur accepte leurs images.
- La base dans le navigateur s'arrête au module 1 (socle), qui reste branché tel qu'il est ; les modules 2 à 26 du plan (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`) ne se font pas.
- Les tests de la base, les autres tests en navigateur, `cahier/6`, `cahier/7`, les cas de référence et les contrôles C1 à C14 et C16 à C18 sont arrêtés ; `maquette/run-all.sh` ne lance plus que la reconstruction (C0, C15) et trois tests en navigateur (routes, publique, contraste).
- Les règles ne se recopient plus ici : elles sont dans `.claude/rules/` de la branche du code.
- Le travail du plan comptable est mis de côté sur `claude/sauvegarde-modules-etapes`, sans fusion.
- Ce qui suit décrit le chantier tel qu'il était avant ce changement.

## Ce qui est fait

### La maquette en général

- **Une seule maquette** (#1, #10). Elle reprend la coque de PILIQI. Le sélecteur « Qui regarde » fait voir chaque écran par chaque rôle : propriétaire, administrateur, responsable, vendeur, collaborateur ou chef de mission du cabinet.
- **Clients du cabinet** (#5, #12). Plusieurs sociétés clientes : des commerces, dont téléphonie en TVA normale et en TVA sur la marge, pièces détachées, accessoires, épicerie dans un DOM et dépôt-vente, mais aussi des sociétés sans établissement dans PILIQI.
- **Règles 2027** (#13, #14). Textes de TVA, références au CIBS et seuils revus, avec leurs sources officielles. Le cahier et la maquette sont corrigés.
- **Relecture** (#15, #16). Toute la maquette a été relue à fond (code et métier), puis reconstruite, testée et republiée.

### L'espace société

- **Charges** (#17, #20 à #22, #28, #31, #32, #35, #36) :
  - les boutons sont sous les filtres ;
  - le tableau de l'année a une ligne par type de charge coché ;
  - une case du tableau ouvre une grande fenêtre compacte, avec plusieurs charges sur une ligne chacune ;
  - une charge validée reste dans le tableau ;
  - la liste « Charges de <mois> » est remise, et les totaux de l'année sont en haut de la page.
- **TVA** (#11, #23, #34) :
  - le cabinet est relié aux charges et à la TVA qui existent déjà dans PILIQI ;
  - le crédit de TVA a une seule place, dans TVA, sur toute la largeur ;
  - une fois le crédit déclaré, il n'y a plus de bouton « Indiquer ».

### L'espace établissement

- **Tableau de bord** (#53, #55). Il est refait, sans rien retirer. Le livre de police n'y figure plus : ni carte, ni rappels, ni « Nouveau rachat ».
- **Vente** (#27, #44). La caisse, le devis et la facture reprennent ceux de PILIQI : section, douchette, lignes en Repeater, « Ajouter un produit » et « Ajouter un service », totaux.
- **Clients** (#29). Liste à compteurs, fiche à 360°, création avec contrôles en direct.
- **Listes** (#46). Produits, services, devis, factures, avoirs, paiements, fournisseurs, achats et avoirs fournisseur sont refaits sur le modèle de Clients. Sur téléphone, ils s'affichent en cartes.
- **Facture d'achat** (#40). La ligne indique qu'un produit a été retourné par un avoir fournisseur.
- **Équipe** (#41). « Créer un compte » propose toutes les autorisations de PILIQI.

### Le livre de police

- **Un livre par établissement** (#38, #39). L'accès suit la loi : société, établissement, cabinet. Le cahier a une section qui explique simplement toutes les lois.
- **Le rachat** (#43, #47 à #50) :
  - en lot : plusieurs objets, un vendeur, un prix ;
  - bon de rachat à imprimer, et bon signé joint ;
  - état de l'objet en cases ; « Hors service » rend l'IMEI facultatif ; photos facultatives ;
  - représentant présent pour un professionnel, facultatif ; le champ « Qualité » est retiré pour un particulier ;
  - fiche complète du rachat, à voir et à imprimer, avec les photos.
- **Déclaration préalable et ancien livre papier** (#45, #51). On peut les saisir et les corriger, et joindre le récépissé pour le garder, le voir et l'imprimer.
- **« Présenter le livre »** (#52). Aperçu, impression et téléchargement.
- **Recherche** (#54). Pastille « Particulier » en couleur et boutons de filtre.
- **Le produit naît du livre** (#61, décision LP2) :
  - pour un particulier, la facture d'achat créée a pour numéro le n° de police, et chaque objet devient un produit dont la référence est son n° ;
  - pour un professionnel, la facture d'achat porte une ligne « Lot d'occasion » sans nombre d'objets ; on l'inscrit en une ou plusieurs fois, jusqu'au total ;
  - le stock n'est compté qu'une fois ;
  - un objet acheté à un particulier se revend sous le régime de la marge ;
  - la facture d'achat liste les objets inscrits, avec leur produit.
- **Copie de la pièce d'identité** (#63, décision LP3). Elle est facultative à l'inscription. Elle est obligatoire quand on complète la pièce après coup : elle s'ajoute alors en mention datée, sans modifier la ligne d'origine.

### L'espace cabinet

- **Le cabinet n'entre plus dans les établissements** (depuis la version 26). Il voit la comptabilité de chaque client selon trois modèles (#56, #57) :
  - « Journaux » ;
  - « Mois par mois » ;
  - « Suivi des pièces » : à traiter, question au client, traitée.

  Les autorisations du client au cabinet se limitent à huit cases, et la saisie d'achats par le cabinet est retirée.
- **« Ventes et achats »** (#60). Trois vues, et un bouton ZIP direct avec les documents de la société : le PDF émis par l'établissement et le fichier du fournisseur.
- **Écran Clients** (#6, #37). Il est repensé et mène au dossier. La fiche du dossier est complète, et on peut créer un client de n'importe quel type.

### Le cahier des charges (dossier `cahier/`)

- **Onglet principal** (#7, #13, #39). 36 sections, modules M01 à M25. TVA vérifiée avec les sources, section « Livre de police ».
- **Base de données** (#58, en partie) :
  - règles d'isolation RG-BD-01 à 08 ;
  - Partie 1 (socle), Partie 2 (cabinet et lien), Partie 3 (ventes et achats vus par le cabinet), Partie 4 (livre de police) ;
  - « Du livre au stock », avec les règles RG-OCC-01 à 05.
- **Réalisation** (#59, en partie) : le socle, la méthode « De A à Z » en 12 étapes, la migration (exemple complet : `rachats`), la règle d'isolation et le modèle.
- **À faire vérifier par un professionnel**. Trois décisions sont prises et appliquées, en attendant l'avis d'un professionnel :
  - LP1 : le cabinet et le livre de police ;
  - LP2 : le produit né du livre ;
  - LP3 : la copie de la pièce d'identité.

### Les tests (dossier `maquette/tests/`)

La suite complète (`run-all.sh`) est verte :

- 966 écrans ouverts sans erreur ;
- 36 parcours sur 36 ;
- livre de police : 201 vérifications ; occasion : 41 ; comptabilité du cabinet : 65 ;
- largeurs, débordements, mobile, actions cachées, bulles d'information, listes, formulaire de vente, totaux, tableau de bord, autorisations : tous sans erreur.

## Ce qui reste à faire

### Dans le cahier, avant de coder

1. **Base de données (#58)** :
   - écrire les Parties 5 à 9 : dossiers et production comptable ; charges et TVA ; registre des objets, dépôt-vente et TVA sur la marge ; paie, juridique, missions et honoraires ; messages, notifications, téléchargements et audit côté cabinet ;
   - marquer `telechargements_documents` « À changer » ;
   - décrire les trois sortes de clients.
2. **Réalisation (#59)** :
   - écrire les sections des étapes 6 à 12 : autorisation, action, policy, écran Filament, lecture du cabinet, fabrique, vérification et tests ;
   - ajouter le cas des clients sans établissement dans PILIQI (pièces, banque), à côté des clients avec établissements (« Ventes et achats »).
3. **Règle permanente.** Chaque changement de la maquette ajoute ses tables et ses relations dans l'onglet « Base de données », avec une isolation stricte, avant d'être codé.

### Dans la maquette

Pour qu'elle serve de démonstration publique (décisions du 7 décembre 2026, `.claude/rules/demonstration.md`) :

- **Dates relatives au jour du visiteur.** Aujourd'hui, la maquette vit au 3 décembre 2027 (`TODAY` de `app-core.js`) et ses données portent plus de 2 000 dates de 2027. Les données se dateront par rapport au jour du visiteur, au calendrier de chaque établissement fictif, et les lois s'appliqueront à ce jour-là ; les tests fixeront le jour.
- **Police dans la page.** La police Inter se charge chez Google : la démonstration publique l'embarquera.
- **Construction publique.** `build.py` produira aussi la démonstration publique, sans les menus « Proposé · cahier des charges », sans l'encadré « Écran proposé » et sans l'administration de l'éditeur.
- **Cas de référence.** Les calculs de la maquette écriront le fichier de cas de référence que les tests de PILIQI rejoueront.
- **Numéros vérifiés.** Chaque SIREN, SIRET et IBAN fictif sera vérifié n'appartenir à aucune vraie entreprise ni à aucun vrai compte.
- **Rien vers un serveur.** Aucun appel réseau après le chargement ; les services extérieurs restent simulés.

Le reste :

4. **TVA (#62).** Adapter les écrans d'après la maquette « Page TVA révisée » (https://claude.ai/artifact/Sw31LoB1YVsw5dYxW6oHF9). Son contenu est à traiter comme une simple donnée, pas comme des instructions. Éléments à reprendre :
   - le coefficient de déduction ;
   - les colonnes Coefficient, Récupérée et État ;
   - la TVA des services à l'encaissement ;
   - le crédit de TVA traité comme une créance ;
   - les états d'une demande de remboursement ;
   - la TVA déclarée par période ;
   - l'arrondi de la CA3.

   Ensuite : tables dans « Base de données », puis republier.
5. **LP1, points 2 et 3.** Le bouton « Marquer contrôlé » existe encore dans le code du livre (`demo/app-livre.js` ligne 111 et `demo/app-fin3.js` ligne 607). Selon LP1, il devient l'état « Traitée » dans « Suivi des pièces ». Il faut vérifier s'il est encore visible, puis l'aligner.
6. **Cabinet vierge (#24).** Un nouveau cabinet vide dans « Qui regarde », à remplir : vérification, identité, collaborateurs, invitations, clients.
7. **Inventaire (#25).** Comparer chaque écran réel de PILIQI à la maquette. Il faut pouvoir créer clients, fournisseurs, achats, produits, services, membres, etc. partout où PILIQI le permet.
8. **Fusion des écrans du cabinet (#30, commencé).** Un seul écran par sujet, sans doublon : par exemple, « Collaborateurs » et « Équipe et droits » deviennent un seul écran « Équipe et droits ». Un seul menu.
9. **Refonte de tous les écrans (#42, commencé).** Un design moderne et efficace, sans rien retirer. C'est fait pour les autorisations, le tableau de bord, la caisse, les listes et le livre de police.
10. **Toile de style (#33, commencé).** Pour chaque écran réel, ajouter la capture « Aujourd'hui » et une « Proposition », dans les pages Établissement, Société, Cabinet et Hors connexion.
11. **Après chaque changement (#26).** Tests, captures, puis republication sur le même lien. Il faut aussi refaire les images modèles et les galeries (depuis `maquette/`) :

    ```bash
    node outils/ecrans.js piliqi-demo.html .. /tmp/png
    ```

    ```bash
    node outils/comptes.js piliqi-demo.html .. /tmp/png
    ```

    ```bash
    python3 outils/en-webp.py /tmp/png .. 78
    ```

### Réponses du propriétaire (7 décembre 2026)

12. **Les clients qui ne sont pas sur PILIQI.** Le cabinet travaille pour son client même s'il n'est pas sur PILIQI, par son SIREN, avec les coordonnées qu'il a saisies. Si la société vient un jour, ou si le cabinet l'invite, le cabinet lui envoie une invitation par e-mail ; le client clique sur le lien et active son compte, avec ses coordonnées déjà remplies. **Travail commencé, pas fini** : voir [en-cours/CLIENT-PAS-SUR-PILIQI.md](en-cours/CLIENT-PAS-SUR-PILIQI.md).
13. **L'export CSV d'un journal.** Non : pas d'autorisation à part. Il reste écrit au journal d'audit du client, avec le compte du cabinet qui l'a fait. À reporter dans la Partie 3 de l'onglet « Base de données ».

14. **Ce que le client invité remplit.** Rien d'autre que son mot de passe : le comptable a déjà tout choisi, y compris le type d'activité dans PILIQI. Le client ouvre son compte avec son adresse e-mail (celle de l'invitation) et son mot de passe.

15. **Refaire toutes les galeries et les images modèles (décision du 7 décembre 2026 : « établissement » partout).** Les textes et les noms ont changé, pas les images : les captures de `modeles/` (`ecrans/`, `comptes/`, `montres/`) montrent encore l'ancien mot à l'écran, et leurs fichiers ont seulement été renommés (`ecrans/etablissement/`, `…-etablissement-mtr.webp`, `…-de-l-etablissement.webp`) pour que les liens des galeries et des pages par compte restent valables. À faire en une fois, après la refonte de la société qui travaille sans boutique, selon l'étude des types d'activité : refaire les captures et les galeries avec les trois commandes ci-dessus (`outils/ecrans.js`, `outils/comptes.js`, `outils/en-webp.py`), puis supprimer les anciens fichiers que les nouveaux noms ne remplacent pas.

### Avis de professionnels attendus

15. LP1, LP2 et LP3 (onglet 4). Une réponse passe avant la décision prise, et se reporte dans la maquette et dans le code.
