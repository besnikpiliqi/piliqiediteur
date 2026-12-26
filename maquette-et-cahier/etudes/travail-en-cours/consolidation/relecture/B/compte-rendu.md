# Relecture du groupe B : compte rendu

**Fichiers relus** :
- integrations-et-paiement-en-ligne.md ;
- api-et-webhooks.md ;
- developpement.md ;
- outillage.md ;
- ecrans.md ;
- nouveau-piliqi.md ;
- organisation-du-travail.md ;
- demonstration.md ;
- feuille-de-route.md.

CLAUDE.md n'a pas été touché. Les copies faites avant mes premières corrections sont dans `relecture/B/avant/`.

## 1. Vérificateur

Commande : `python3 -I verifier.py`, lancée sur les neuf fichiers.

Résultat final : **journaux 9 ; erreurs 0 ; alertes 54**.

- **Au départ** : 1 ERREUR, le front matter d'api-et-webhooks.md avait été changé. Elle est corrigée (voir 2.1).
- **40 alertes** disent seulement « aucun journal ne le réclame » : elles visent les fichiers des autres groupes.
- **14 alertes** visent le groupe B. Je les garde toutes :
  - « Sxxx ne vise pas ce fichier », pour un élément appliqué ici à juste titre :
    - S254, à ecrans l. 15 et 18 ;
    - S257, à ecrans l. 56 ;
    - S247, à integrations l. 37 (cible fausse de la synthèse) ;
    - S250, à integrations l. 57, à outillage l. 28 et à organisation l. 30 ;
    - S236, à developpement l. 58, 61, 71 et 75 ;
    - S198, à developpement l. 68 ;
    - S096, à feuille-de-route l. 27.
  - « S256 vise organisation-du-travail.md : appliqué nulle part » : c'est voulu, car j'y ai remis la décision de l'éditeur (voir 2.1 bis).
- **Journaux** : les neuf se chargent en JSON.
- **Taille** : chaque fichier a moins de 40 000 caractères ; le plus long est developpement.md, avec 38 161.

## 2. Fautes corrigées

### 2.1 api-et-webhooks.md : les `paths` sont remis tels quels

**Ce qui a changé.** Le rédacteur avait retiré deux motifs : `app/Http/Resources/**`, et `Webhook` dans les deux motifs `**/*{…}*` (son choix 11). Je remets mot pour mot les dix `paths` d'origine. La seule règle du fichier ne change pas : « L'API publique, ses webhooks et OAuth 2.0 ne se font pas ».

**Pourquoi je les garde :**
- Les consignes interdisent de changer le front matter : consignes de consolidation, point 5 ; consignes de relecture, point 6.
- Le vérificateur compte un front matter changé comme une ERREUR. Plusieurs relecteurs ont vu cette erreur paraître puis disparaître : elle venait du changement du rédacteur, et ma remise en état l'a effacée.
- Le `disparait` de l'option a de S250 garde les chemins. Son `ou` G5-35 voulait les retirer tous, mais un fichier sans `paths` se chargerait dans toutes les sessions, ce qui serait pire.
- Le risque que voyait le rédacteur ne gêne rien. Si la règle se charge pendant le code des notifications de Stripe (motif `Webhook`) ou d'une ressource Laravel, elle dit seulement que l'API ne se fait pas. Elle range d'ailleurs elle-même « une notification de Stripe » parmi les sources d'écriture permises.

**Journal.** Les anciennes lignes 1 à 15 sont « inchangée ». Les anciennes lignes 16, 20 et 21 renvoient à la l. 16.

### 2.1 bis S256 : la décision de l'éditeur est remise, la question reste ouverte en une ligne

**Ce que la réécriture avait fait.** Elle appliquait l'option a de S256 (Filament 5, Livewire 4 et Pest 5 au lot L01, puis les versions correctives des failles) à la place de décisions de l'éditeur du 06/12/2026, prises au commit 6a27f98a :
- outillage.md, l. « Paquets : pendant le développement, aucune mise à jour » ;
- outillage.md, l. « Une CI rouge ne se répare que si » (« sans réparation ni blocage ») ;
- organisation-du-travail.md, l. 17 : « Avant la mise en production, l'échec de la tâche « Audit des dépendances » ne se répare pas et ne bloque rien ».

**Pourquoi c'est une faute.** organisation-du-travail.md l. 53 est une décision de l'éditeur du 13/12/2026, la même que les consignes citent pour appliquer l'option a. Elle dit : « Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite : la question qui la contredit reste ouverte, dite en une ligne. »

**Correction :**
- **outillage.md, « Paquets »** :
  - le texte du 06/12/2026 revient mot pour mot ;
  - une phrase s'ajoute à la fin : « Question ouverte : passer les paquets à leur dernière version, version majeure comprise (Filament 5, Livewire 4, Pest 5 avec PHPUnit 13), au premier lot du code (L01), puis chaque version corrective d'une faille publiée dans un commit à part ; Filament 3 n'a plus de correctif de sécurité après le 01/01/2027, et le verrou (Filament 3.3.55, Laravel 13.42.0) porte des failles publiées, corrigées en Filament 3.3.59 et Laravel 13.46.0 ; tant que l'éditeur n'a pas répondu, la règle de cette ligne vaut (`organisation-du-travail.md`, « Une recommandation ne remplace jamais ») (question posée à l'éditeur, 19/12/2026, S256). »
  - Au journal, elle est « réécrite » avec S256.
- **outillage.md, « Une CI rouge »** : le texte du 06/12/2026 revient. Au journal, « inchangée ».
- **organisation-du-travail.md l. 17** : le texte du 06/12/2026 revient. Au journal, « inchangée ».
- **Ce qui disparaît avec** : la note « `ecrans.md` se relit au même lot pour Livewire 4 ». Ce point est relevé en 3.3.

### 2.2 integrations-et-paiement-en-ligne.md, en-tête, mention perdue (« Le paiement d'une facture émise par un lien se fait avec Stripe »)

- **Avant** : « … avec Stripe (décision de l'éditeur du 15/12/2026) ; … »
- **Après** : « … avec Stripe, que l'éditeur a accepté avant le code, comme chaque service extérieur du cahier (décision de l'éditeur, voir « Outillage » ; décision de l'éditeur du 15/12/2026) ; … »
- **Pourquoi** : S251 demandait de garder la mention de l'ancienne l. 16. Au journal, cette ancienne ligne renvoie maintenant à la l. 12.

### 2.3 integrations-et-paiement-en-ligne.md, en-tête, renvoi après le partage de comptabilite.md (signalé par le relecteur E)

- **Avant** : « banque, `5118` et `4711` (« Comptabilité de la société ») ».
- **Après** : « `5118` (« Comptabilité de la société »), banque (`comptabilite-cloture-banque-et-tresorerie.md`, « La banque de la société entre dans PILIQI ») et `4711` (même fichier, « Compte d'attente : une opération bancaire ») ».
- **Pourquoi** :
  - la banque et le compte 4711 sont passés dans le nouveau fichier ;
  - le compte 5118 reste dans comptabilite.md ;
  - les deux ancres existent.
- **Journal** : `"citation"` s'ajoute à S251.
- **Recherche élargie** (« Comptabilit », Trésorerie, Contrôles, Liasse, Bilan d'ouverture, Travaux d'inventaire, Rapprochement, lettrage, 4711, Comptes annuels) sur les neuf fichiers : aucun autre renvoi ne vise une partie déplacée.
  - integrations l. 54 et ecrans l. 94 visent ce qui reste dans comptabilite.md : ce que lit l'expert-comptable, et le FEC.
  - Les autres résultats sont des noms d'écrans ou des contenus, pas des renvois.

### 2.4 integrations-et-paiement-en-ligne.md, l. 33 (S247, « pas avant le huitième jour »)

Le texte vient maintenant dans cet ordre : la règle et son message de refus d'abord, puis l'exception de l'intervention urgente (L. 221-10, 4°). Avant, on pouvait croire que le refus valait aussi dans le cas urgent.

### 2.5 organisation-du-travail.md, l. 30 (« Avant de dire qu'une fonctionnalité est finie »)

- « treize questions » devient « douze questions », et la question « faut-il une API ? » est retirée.
- Mention : S250, ligne « réécrite ».
- Pourquoi : l'API est refusée depuis le 15/12/2026.

### 2.6 ecrans.md, l. 58 (« politique de contenu : `default-src 'self'` »)

- **Avant** : « `form-action 'self'` ; ». Cela contredisait l. 56, qui permet SUPER PDP sur sa page de connexion.
- **Après** : « `form-action 'self'`, et en plus le site de SUPER PDP sur la seule page qui le connecte, comme le dit la règle ci-dessus ; ».
- La mention S243 est en fin de ligne. Au journal, la ligne passe de « inchangée » à « réécrite ».

### 2.7 feuille-de-route.md, étape 11

- « (`abonnements.md`, QP3) » devient « (`abonnements-formules.md`, QP3) ».
- Pourquoi : QP3 est passé dans ce fichier par S173.
- Journal : `"citation"` s'ajoute à S251.

### 2.8 feuille-de-route.md, étape 3

- J'ajoute « décision de l'éditeur du 11/11/2026 » après `organisation-du-travail.md`.
- Pourquoi : la note de S245 le demande. Le commit 71a217ab, « la mutation à la fin », est plus récent que la décision du 09/11/2026.

### 2.9 feuille-de-route.md, étape 12 (signalé par le relecteur A)

**Avant.** L'étape gardait l'ancien texte d'abonnements.md :
- « l'abonnement d'un établissement s'arrête à sa fermeture… » ;
- « une société sans établissement, hors un cabinet…, ne sont jamais facturées ».

Ce texte contredit la ligne réécrite par S096 (`abonnements.md`, « Étape 12 de la feuille de route »), qui dit trois choses : à l'année, l'année payée reste payée ; un cabinet n'est excepté que s'il a un lien actif ; une société ne paie rien un jour sans établissement ouvert.

**Après.** « … facturation des sociétés par l'éditeur, chaque société payant son propre abonnement, un cabinet d'expertise comptable comme les clients qu'il invite ; ce qui se facture, d'après les périodes d'activité des établissements tenues depuis l'étape 1, suit `abonnements.md`, « Étape 12 de la feuille de route » ; suspension, résiliation et réactivation au niveau de la société ; … »

**Mention.** Elle devient « S096, S253 », et le journal suit.

« Facturation des clients qu'il invite » est éclairé par `abonnements.md`, « Chaque société paie son propre abonnement ».

### 2.10 outillage.md, l. 28 (« chaque service extérieur du cahier », signalé par le relecteur A)

- J'ajoute aux services ouverts : « le prestataire d'encaissement de l'éditeur (Q24.4) et la plateforme agréée de ses propres factures (Q24.5) (voir « Abonnements ») ».
- Pourquoi : abonnements.md renvoie à « Outillage » pour Q24.4 et Q24.5, et ces deux points y sont dits ouverts (l. 15, 53 et 58).
- Journal : `"citation"` s'ajoute.

### 2.11 developpement.md (signalés par le relecteur C, vérifiés contre isolation-et-lectures.md et isolation-cabinets.md)

**« fils non lus » (S198).** Les fils du dossier sont des tables du cabinet. Ceux d'une déclaration sont des tables de la société (`isolation-et-lectures.md`, « Font exception les tables du dossier »). Dans une ligne, `societe_id` est la société qui la possède, et une ligne du client désigne le cabinet par `cabinet_id` (« Une ligne qui cite deux sociétés »).
- **Avant** : « visant le fil par (cabinet_id, fil_id) ou, pour une déclaration, par (societe_id, fil_id) ».
- **Après** : « visant le fil par (societe_id, fil_id) pour un compte du cabinet, par (cabinet_id, fil_id) et le lien par (societe_id, lien_id, cabinet_id) pour un compte de la société cliente, et, pour une déclaration, par (societe_id, fil_id) ».
- **Pourquoi le lien** : une ligne du client cite deux sociétés, et S198 veut qu'elle « les tienne par le lien ». La clé (cabinet_id, fil_id) seule ne prouve pas que ce cabinet est celui du client.

**« établissements ouverts » (S236).** Le mot voulait dire « ouverts au lien » :
- `totaux_pieces_jour` et « les nombres d'une file de travail » : « les établissements que le lien ouvre » ;
- « Mois par mois » et « le nombre de documents d'une période à télécharger », qui sont dans « « Ventes et achats » du comptable, dans le dossier comme dans l'espace de la société » : « que le lien ou la déclaration ouvre ».

Chaque ligne porte sa mention, et le journal passe de « inchangée » à « réécrite ».

### 2.12 Point laissé tel quel

feuille-de-route.md l. 10, « Factures d'achat (saisie, API) », est un fait passé de l'ancien code. « API » y veut dire « récupérée automatiquement » (`SourceFactureAchat::Api`), pas l'API publique.

## 3. Points signalés

### 3.1 Les autres groupes

Le cas de S256 peut se répéter. Partout où une option a de classe `editeur` réécrit une décision de l'éditeur déjà écrite, organisation-du-travail l. 53 demande de garder la décision et de dire la question en une ligne. Dans le groupe B, j'ai fait le tour de deux sortes de lignes :
- les éléments de classe `editeur` (S256, S257, S264) : seul S256 remplaçait une décision de l'éditeur ; S257 et S264 ne remplacent que des décisions de Claude, ou ajoutent une précision ;
- les 13 lignes réécrites ou supprimées dont l'ancien texte porte une mention de l'éditeur (sortie : `relecture/B/balayage-editeur.txt`) : chacune garde la décision de l'éditeur, ou suit une décision de l'éditeur plus récente (S245 du 11/11, S250 et S251 du 15/12, S253 et S254 du 19/12) ; S246 avance la double authentification à l'étape 1, comme `connexion-et-securite.md`.

Ce tour ne couvre pas les lignes changées sans aucune mention : pour elles, seul l'historique git dit si elles venaient de l'éditeur. C'est ainsi que S256 a été trouvé (commit 6a27f98a).

### 3.2 La synthèse se contredit sur S250

L'option a garde les `paths` d'api-et-webhooks, mais G5-35 les retire. J'ai suivi l'option a (voir 2.1).

### 3.3 Petits points sans faute

- **ecrans l. 58** fonde encore `'unsafe-eval'` et `style-src-attr` sur Livewire 3.8 et Filament 3.3. C'est juste tant que S256 reste ouvert. Si l'éditeur accepte la montée de version, cette ligne se relit au même lot.
- **outillage l. 78 et 79** : la l. 78 dit la page d'état « servie par PILIQI », la l. 79 « un serveur à part du logiciel ». Les deux ne se contredisent pas.
- **demonstration.md l. 26** veut des données « justes », et « Zéro erreur » dit qu'elles « ne s'accordent pas d'une page à l'autre ». Les deux ne se contredisent pas.
- **Le paiement par lien et la formule Complète** : integrations ne redit pas que le paiement par lien est dans la Complète seule. abonnements-formules.md le tient.

## 4. Questions à l'éditeur

**Q1. Unicités de `comptes_paiement_en_ligne` (developpement.md, « `comptes_paiement_en_ligne` est une table de la société »)**
- **Option a (recommandée)** : des unicités partielles, sur les seuls comptes non coupés :
  - (societe_id, identifiant Stripe) ;
  - (societe_id) pour le compte de la société ;
  - (societe_id, etablissement_id) pour le compte d'un établissement.
  - Un compte rebranché fait une ligne nouvelle.
- **Option b** : (societe_id, identifiant Stripe) sur toutes les lignes, un rebranchement reprenant la ligne, plus l'unicité partielle (societe_id, etablissement_id).

**Q2. `lignes_a_lettrer` (« société ou dossier », sans établissement)**
La ligne « Chaque table de totaux est une table d'établissement » n'excepte que `totaux_temps_jour`.
- **Option a (recommandée)** : la nommer comme table de la société ou du cabinet (`BelongsToSociete`, dossier visé par (societe_id, dossier_id)), contrôlée par `app:verifier-isolation`.
- **Option b** : lui donner un établissement, comme `soldes_comptes_jour`.

**Q3. S256, montée des paquets au lot L01**
Elle est écrite comme question ouverte dans outillage, « Paquets » (voir 2.1 bis).
- **Option a (recommandée par S256)** : passer les paquets au lot L01.
- **Option b** : garder la règle du 06/12/2026.

## 5. Choix du rédacteur

| Choix | Verdict |
|---|---|
| 1. S247 appliqué dans integrations | Tient (seul l'ordre de la phrase est repris, voir 2.4). |
| 2. API retirée de developpement et d'integrations | Tient. |
| 3. S254 aussi dans ecrans l. 15 et 18 | Tient. |
| 4. S256 écrit à la place des décisions du 06/12/2026 | Ne tient pas, à cause de l. 53 : défait (voir 2.1 bis). |
| 5. S255 à outillage l. 28 | Tient (Q24.4 et Q24.5 ajoutés, voir 2.10). |
| 6. S264 | Tient. |
| 7. Bloc « Le compte Stripe » | Tient. |
| 8. form-action avec SUPER PDP seul | Tient ; la l. 58 est alignée (voir 2.6). |
| 9. Étape 11 | Tient. |
| 10. Exception `totaux_temps_jour` | Tient ; voir aussi Q2. |
| 11. Front matter d'api-et-webhooks | Ne tient pas : remis tel quel (voir 2.1). |
| 12. « d'une notification de Stripe » | Tient. |
| 13. FOURNISSEURS-SOCIETE et TVA27 faits ; Q24.4, Q24.5, Q25.10 | Tient. |

**Vérifié en plus :**
- **Isolation des tables du paiement en ligne et du temps** :
  - `comptes_paiement_en_ligne` est une table de la société (`BelongsToSociete`), visée par (societe_id, etablissement_id) ;
  - `paiements_en_ligne_a_verser` est une table de l'établissement (`BelongsToEtablissement`), visée par (societe_id, compte_id) ;
  - `app:verifier-isolation` contrôle les deux ;
  - une notification se filtre par la société, puis par l'établissement ;
  - `totaux_temps_jour` est une table de la société.
- **S192** : les dépôts restent sur le lien, côté société, avec l'index (societe_id, lien_id, created_at).
- **« Zéro erreur » du 19/12/2026** : la décision est dite en entier, avec ses deux mentions.
- **l. 53** (questions facultatives) : inchangée.
- **Feuille de route** : les numéros des lots correspondent au plan.
- **Mentions à garder** : présentes.

## 6. Ce que je n'ai pas pu vérifier

- **Ordonnance n° 2025-1247, articles 19 et 20 (S265)** : Légifrance n'est pas lisible, et BOFiP a répondu 404. Seules les directives (UE) 2025/516 et 2025/1539 sont confirmées, sur EUR-Lex.
- **API de Stripe (S257, S258)** : le droit « compte en lecture » d'une clé restreinte, et `company.name` sans Connect. Aucune source officielle permise ne couvre ces deux points.
