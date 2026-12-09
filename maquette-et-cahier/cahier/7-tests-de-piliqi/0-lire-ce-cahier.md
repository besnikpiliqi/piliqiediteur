# Cahier des tests de PILIQI

8 décembre 2026

Ce cahier décrit en entier, avant tout code, chaque test de PILIQI, pour qu'aucun ne s'oublie (décision de l'éditeur
du 08/12/2026, `nouveau-piliqi.md`, « Le cahier des tests » ; `outillage.md`, « Chaque test de PILIQI est décrit en entier »).
Chaque lot de `cahier/5-plan-de-construction.md` commence par écrire ses tests tels que ce cahier les décrit, puis le
code qu'ils protègent. Un test qu'aucune entrée ne décrit ne s'écrit pas : le cahier se complète d'abord.

## Ce que contient ce dossier

| Fichier | Contenu | Écrit |
| --- | --- | --- |
| `0-lire-ce-cahier.md` | ce mode d'emploi | maintenant |
| `registre.md` | une ligne par règle de l'éditeur : le fichier de ce cahier qui décrit son test, ses lots, la sorte du test | maintenant, tenu à jour à chaque changement des règles |
| `tests-generaux.md` | les tests communs à tout PILIQI : schéma réel de PostgreSQL, vérification de nuit, modèles et scopes, adresses, erreurs, demandes répétées, concurrence, cas de référence, navigateur, heures, qualité du code | maintenant, étendu par les lots qu'il nomme |
| `module-01-socle.md` | module 1 de la maquette : sociétés, établissements, comptes, autorisations, journal d'audit, panneaux | à la fin de la conception du module 1 |
| `module-02-inscription-et-connexion.md` | module 2 : inscription, vérification, connexion, double authentification | quand le module 2 est conçu |
| `module-03-parametres-fiscaux.md` | module 3 : paramètres fiscaux, régime de TVA, taux | quand le module 3 est conçu |
| `module-04-catalogue.md` | module 4 : clients, fournisseurs, services | quand le module 4 est conçu |
| `module-05-produits-achats-et-stock.md` | module 5 : factures d'achat, produits, grand livre du stock, inventaire d'ouverture, barème | quand le module 5 est conçu |
| `module-06-ventes-et-caisse.md` | module 6 : calcul des ventes, registre signé, factures, clôtures, paiements, avoirs, caisse | quand le module 6 est conçu |
| `module-07-devis-et-envois.md` | module 7 : devis, envois et relances, guichet unique OSS | quand le module 7 est conçu |
| `module-08-activites-des-etablissements.md` | module 8 : restauration, hébergement, chantiers, location | quand le module 8 est conçu |
| `module-09-facture-electronique.md` | module 9 : SUPER PDP, factures émises et reçues, e-reporting | quand le module 9 est conçu |
| `module-10-charges-et-tva.md` | module 10 : charges, TVA de la société, CA3, banque | quand le module 10 est conçu |
| `module-11-tableaux-de-bord.md` | module 11 : téléchargements, tableaux de bord, espace de la société, écritures | quand le module 11 est conçu |
| `module-12-livre-de-police.md` | module 12 : livre de police, objets d'occasion, TVA sur la marge, dépôt-vente | quand le module 12 est conçu |
| `module-13-cabinets.md` | module 13 : inscription et équipe du cabinet, dossiers, invitations et liens | quand le module 13 est conçu |
| `module-14-lectures-du-cabinet.md` | module 14 : autorisations du lien, expert-comptable déclaré | quand le module 14 est conçu |
| `module-15-echanges-et-mon-cabinet.md` | module 15 : messagerie, « Mon cabinet », vue miroir | quand le module 15 est conçu |
| `module-16-production-comptable-1.md` | module 16 : dossiers et exercices, plan comptable, saisie, collecte, lettrage, éditions | quand le module 16 est conçu |
| `module-17-production-comptable-2.md` | module 17 : TVA du dossier, immobilisations, inventaire, révision, clôture, FEC, liasse, plaquette, greffe, gestion du cabinet | quand le module 17 est conçu |
| `module-18-autres-missions.md` | module 18 : social et paie, juridique, conseil, fiscalité du dirigeant, missions et secteurs particuliers | quand le module 18 est conçu |
| `module-19-stock-avance.md` | module 19 : fiches de comptage et de casse, catégories, unités, import d'un catalogue et d'un inventaire d'ouverture, cession d'un établissement | quand le module 19 est conçu |
| `module-20-pieces-jointes-et-contacts.md` | module 20 : pièces jointes isolées par établissement, contacts des clients et des fournisseurs, coordonnées bancaires des fournisseurs | quand le module 20 est conçu |
| `module-21-donnees-personnelles.md` | module 21 : export et anonymisation d'un client, effacements à leur échéance, inscriptions jamais validées, démonstration sans traceur | quand le module 21 est conçu |
| `module-22-api-et-webhooks.md` | module 22 : jetons et ressources de l'API v1, limitation de débit, pagination, webhooks signés | quand le module 22 est conçu |
| `module-23-integrations-et-paiement-en-ligne.md` | module 23 : paiement en ligne d'une facture, outils comptables et outils du client | quand le module 23 est conçu |
| `module-24-abonnements.md` | module 24 : plans, abonnements, factures et paiements de l'éditeur, suspension, résiliation et réactivation | quand le module 24 est conçu |
| `module-25-administration-de-l-editeur.md` | module 25 : opérateurs, écrans des procédures de l'éditeur, ouvertures d'un établissement, récupération de la propriété, attestations, statistiques, journaux du système | quand le module 25 est conçu |
| `module-26-ecrans-communs.md` | module 26 : écrans communs, matrice des écrans, démonstration publique, contrôle final | quand le module 26 est conçu |
| `tests-existants/` | l'état des lieux des tests du PILIQI existant (`tests/`) : un fichier par fichier de `tests/`, au chemin miroir ; pour chaque test, son sort (garder, adapter, remplacer, retirer), son module, sa clé dans ce cahier et toutes ses assertions ; la méthode et les totaux dans `tests-existants/0-index.md` | maintenant (décision de l'éditeur du 08/12/2026), tenu à jour par chaque module |

Chaque module de la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 2) écrit son fichier quand il est conçu, dans
le même envoi que la maquette, `cahier/2` et `cahier/6` : les règles de la base et leurs clés, les gestes, les écrans
et les calculs du module. Les lots de chaque module sont ceux de sa « Phase de `cahier/5` » ; L35 et L57 vont au
module 10 (qui les conçoit), L45 au module 7. L85, L87 et les campagnes CT1 à CT5 n'ont pas de module : leurs tests
sont dans `tests-generaux.md`.

Le code part du PILIQI existant (décision de l'éditeur du 08/12/2026) : chaque fichier de module reprend aussi les tests
existants qui lui reviennent, ceux que `tests-existants/` range dans son module. Il écrit une entrée qui porte chacune de
leurs assertions, telle quelle pour un test « garder », réécrite selon ses codes pour un test « adapter » (ou nomme
l'entrée qui le reprend, pour un test « remplacer »), puis remplace dans `tests-existants/` « à reprendre par le module N »
par la clé de cette entrée, et l'entrée cite le test en retour dans son champ « Tests existants repris » ; un test
« retirer » n'a pas d'entrée, sa raison est écrite dans `tests-existants/`. Le contrôle C18 vérifie ce lien dans les deux
sens (ci-dessous).

## Une entrée

Une entrée décrit un test, et un seul. Elle s'écrit ainsi, champ par champ, dans cet ordre :

```markdown
### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_siren_unique`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_siren_unique`
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
- **Données de départ** : …
- **Geste** : …
- **Résultat attendu** : …
- **Variantes d'isolation** : …
- **Tests existants repris** :
  - `tests/Feature/Societe/InscriptionSocieteTest.php` · `test_la_base_refuse_une_seconde_societe_du_meme_siren_tant_que_la_premiere_le_garde`
```

- **Titre (la clé)** : le fichier du test, sans `.php`, depuis la racine du dépôt, puis ` · `, puis le nom de la
  méthode, chacun entre accents graves. C'est exactement la forme de la colonne « Test de PILIQI » de `cahier/6` : le
  nom d'un test dans `cahier/6` est sa clé ici.
  - Le fichier suit l'arborescence de `cahier/5`, 2.4 et 2.8 : `tests/Unit/<Domaine>/…Test`,
    `tests/Feature/<Domaine>/…Test`, `tests/Browser/<Domaine>/…Test` ; le refus d'une règle de la base,
    `tests/Feature/<Domaine>/ReglesDeLaBase/<Modèle>Test` · `test_<nom de la règle>` ; un test du groupe
    `concurrence` est dans une classe dont le nom finit par `ConcurrenceTest`.
  - PHPUnit (`tests/Unit`, `tests/Feature`) : une méthode publique `test_<snake_case>`, sans attribut `#[Test]`.
  - Pest (`tests/Browser` seulement) : `test('test_<snake_case>', function () { … });`, la description étant le nom
    de la méthode, pour que la clé ait la même forme partout.
- **Lot** : le lot de `cahier/5` qui écrit le test, en tête du champ (`L03`, `CT1`) ; puis, s'il y en a, les lots
  qui l'étendent et ce que chacun y ajoute. Un lot qui étend un test ne change pas sa clé : il ajoute un cas au
  fournisseur de données, une ligne à une liste fermée, ou une table au catalogue que le test lit.
- **Groupe** : `aucun`, `concurrence` (deux processus réels sur PostgreSQL, jamais une simulation), `navigateurs` (le
  petit groupe passé aussi sous Firefox et WebKit) ou `protections` (sous le compte de l'application, dès L87).
- **Règles protégées** : une sous-puce par règle, dans l'une de ces deux formes :
  - `` `fichier.md` · <extrait> `` : l'extrait est celui de la colonne « Extrait » de `registre.md`, recopié mot pour
    mot (`CLAUDE.md` pour une puce de `CLAUDE.md`) ; la ligne du registre de cet extrait nomme le fichier de l'entrée ;
  - `` `cahier/2` · RG-BD-0n `` ou `` `cahier/2` · `table.règle` `` : une règle de la base de `cahier/2`.
- **Données de départ** : ce qui existe avant le geste, créé par les fabriques (`database/factories`) et leurs états
  nommés, en passant par les actions quand une garde en base l'exige ; des données fictives nommées (la société
  « Atelier Morel », SIREN fictif, l'établissement « Morel Lyon ») ; l'horloge figée par `Carbon::setTestNow()` à un
  instant écrit avec son fuseau ; le calendrier de chaque établissement ; pour un test d'isolation, au moins deux
  sociétés et deux établissements dans la première (`cahier/5`, 2.8).
- **Geste** : ce que fait le test, exactement : la route HTTP et sa méthode (`POST /app/{uuid}/factures`), l'appel
  de l'action (`EmettreUneFacture::executer(...)`), la commande (`php artisan app:verifier-isolation`), la requête SQL
  directe, ou le geste en navigateur (clic, frappe) avec l'écran.
- **Résultat attendu** :
  - un refus : l'exception (`RefusMetier`, `QueryException`), le SQLSTATE et le nom de la contrainte pour un refus de
    la base, la clé du catalogue des messages et son texte français, le statut HTTP, et « base inchangée » (les
    tables touchées comptées avant et après) ;
  - un montant : le renvoi au cas de référence (`cahier/5`, 2.11 : la famille et l'identifiant du cas), jamais un
    nombre recopié ici ;
  - un geste qui ne change que l'affichage : zéro requête réseau pendant le geste ;
  - une réussite : ce qui est écrit, et rien d'autre.
- **Variantes d'isolation** : le même geste tenté depuis une autre société, depuis un autre établissement de la même
  société, par un autre compte (chaque rôle, et chaque autorisation retirée une à une), et par un compte d'un cabinet
  ou l'expert-comptable déclaré d'un client ; pour chacune, le résultat attendu, qui ne révèle jamais l'autre donnée
  (même réponse qu'une donnée qui n'existe pas). Un test sans donnée d'une société le dit (« sans objet », avec la
  raison).
- **Tests existants repris** (seulement pour une entrée qui reprend des tests du PILIQI existant) : une sous-puce par
  test repris, sur une seule ligne, dans la forme de `tests-existants/` : `` `tests/X.php` · `méthode` `` pour une
  méthode PHPUnit, `` `tests/X.php` · « description » `` pour un test Pest. Ce champ vient après « Variantes
  d'isolation ». Les assertions du test restent dans son fichier miroir de `tests-existants/` : l'entrée ne les recopie
  pas, elle les porte dans ses champs (telles quelles pour un test « garder », réécrites selon ses codes pour un test
  « adapter »). Chaque test cité nomme cette entrée dans sa « Clé », et un test n'est cité que par une entrée.

Un test qui en vérifie plusieurs cas par un fournisseur de données reste une entrée : ses cas s'écrivent dans le champ
« Données de départ » ou « Résultat attendu », un par puce.

## Le registre

`registre.md` a une ligne par puce de chaque fichier de `.claude/rules/`, à tous les niveaux, et par puce de
`CLAUDE.md` sous « Protocole de rigueur », « Produit » et « Décisions de l'éditeur ». Les sous-dossiers de
`.claude/rules/` ne se lisent pas : `laravel-boost/` tient les consignes qu'écrit Laravel Boost, qui ne sont pas des
règles de l'éditeur. Ses colonnes sont dites en tête du fichier. Il ne s'écrit pas à la main :

- `maquette/outils/registre_cahier7.py puces <règles> --claude <CLAUDE.md>` liste les puces et leurs extraits ;
- `maquette/outils/registre_cahier7.py completer <règles> --claude <CLAUDE.md> --plan cahier/5-plan-de-construction.md --registre cahier/7-tests-de-piliqi/registre.md`
  réécrit le registre dans l'ordre des règles : il garde chaque ligne remplie dont l'extrait désigne encore sa puce,
  ajoute chaque puce nouvelle avec les lots que lui donnent les citations de `cahier/5`, et nomme chaque ligne dont
  l'extrait ne désigne plus rien (règle réécrite ou retirée), à reprendre à la main ;
- le dossier des règles et `CLAUDE.md` se donnent toujours en argument : ce sont ceux du dépôt principal, à jour.

Une puce qu'aucun code de PILIQI ne porte (organisation du travail, conception des écrans, règle de la seule maquette)
a la sorte « aucun test : <raison> », dite franchement.

## Tenir le cahier à jour

- Un changement des règles de l'éditeur : `completer`, puis chaque ligne nouvelle ou reprise reçoit son fichier, ses
  lots et sa sorte, et le fichier qu'elle nomme reçoit l'entrée qui la cite (ou une entrée existante la cite).
- Un changement de la maquette, de `cahier/2` ou de `cahier/6` : le fichier du module change avec lui, dans le même
  envoi ; une ligne nouvelle de `cahier/6` y reçoit son entrée.
- Un lot qui écrit un test le prend ici tel quel ; un écart nécessaire (une donnée de départ impossible, un nom qui
  change) se corrige d'abord ici, dans le commit du lot.
- PILIQI garde la liste des entrées dans `tests/Fixtures/cahier-des-tests.json`, que produit
  `registre_cahier7.py cles --cahier cahier` et que chaque lot recopie quand le cahier change ; le test
  `tests/Unit/Qualite/CahierDesTestsTest` (voir `tests-generaux.md`) refuse un test de PILIQI qui n'y est pas.

## Le contrôle C16

`maquette/outils/verifier.py` lance C16 à chaque construction de la maquette (`registre_cahier7.py controler`). Il
échoue quand :

1. une puce des règles n'a pas sa ligne dans le registre, ou en a deux ;
2. un extrait du registre ne désigne aucune puce de son fichier (il n'y est plus mot pour mot), en désigne deux, ou
   compte moins de huit mots sans être toute sa puce ;
3. une ligne du registre a une colonne vide ou hors de ses valeurs (fichier de ce cahier inconnu, lot inconnu, sorte
   inconnue, « aucun test » sans sa raison ou avec un fichier ou un lot) ;
4. une clé de test de `cahier/6` n'a pas son entrée ici alors que tous les fichiers des modules sont écrits (avant,
   la clé va dans les notes, avec le nombre de clés qui attendent leur module) ;
5. une entrée n'est citée ni par `cahier/6`, ni par le registre (ses « Règles protégées » ne citent aucun extrait du
   registre ni aucune règle de `cahier/2`) ;
6. une entrée cite un extrait que le registre n'a pas, ou dont la ligne ne nomme pas le fichier de l'entrée ;
7. une ligne du registre nomme un fichier de ce cahier déjà écrit, et aucune entrée de ce fichier ne la cite ;
8. une clé est décrite deux fois, une entrée n'a pas l'un de ses sept champs, son fichier n'est pas sous
   `tests/Unit`, `tests/Feature` ou `tests/Browser`, son champ « Lot » ne commence pas par un lot de `cahier/5`, ou
   son champ « Groupe » n'est ni « aucun », ni `concurrence`, `navigateurs` ou `protections`.

Les notes de C16 disent aussi, pour chaque fichier de module pas encore écrit, combien de lignes du registre
l'attendent.

## Le contrôle C18

`maquette/outils/verifier.py` lance aussi C18 à chaque construction de la maquette. Il relit les tests de `tests/` (les
méthodes PHPUnit `test…` ou `#[Test]` des classes que `phpunit.xml` lance, chaque `test(` et `it(` de Pest) et échoue
quand :

1. un fichier de `tests/` n'a pas son état des lieux dans `tests-existants/`, au chemin miroir, avec son titre et son
   « Sort du fichier », ou un fichier de `tests-existants/` ne désigne aucun fichier de `tests/` ;
2. un test n'a pas d'entrée, en a deux, ou une entrée désigne un test qui n'existe pas (ou s'écrit `## `nom`` pour un
   test Pest, `## « description »` pour une méthode PHPUnit) ;
3. une entrée n'a pas de sort (garder, adapter, remplacer, retirer), de module (1 à 26, ou « tests généraux ») ou de
   clé ;
4. une entrée « garder », « adapter » ou « remplacer » d'un module dont le fichier est écrit (aujourd'hui le module 1,
   et les tests généraux) cite une clé qui n'est pas une entrée de ce fichier ; pour un module dont le fichier attend,
   sa clé n'est pas « à reprendre par le module N » ;
5. dans l'autre sens, par le champ « Tests existants repris » des entrées des fichiers écrits : un test « garder »,
   « adapter » ou « remplacer » d'un module écrit n'est cité par aucune entrée, ou l'est par plusieurs ;
6. une citation n'a pas la forme d'une citation (une par ligne, `méthode` pour PHPUnit, « description » pour Pest),
   désigne un test que `tests/` n'a pas, est écrite deux fois dans la même entrée, ou désigne un test « retirer » ;
7. l'état des lieux d'un test cité ne nomme pas, dans sa « Clé », l'entrée qui le cite (une autre entrée, une entrée
   de l'autre fichier, ou « à reprendre par le module N »).

Ainsi, quand un module écrit son fichier, chaque test existant qui lui revient doit y trouver son entrée.
