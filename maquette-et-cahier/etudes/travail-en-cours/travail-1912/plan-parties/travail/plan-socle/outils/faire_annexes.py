"""Écrit sortie/commun/tables-de-la-base.donnees-2.md et .donnees-3.md : texte de ce script et blocs SQL tirés de
l'essai par extraire_sql.py (travail/plan-socle/extraits), recopiés sans retouche, hors le nom de la base. Les points
ouverts sont dans la section 9 du fichier principal (sortie/commun/tables-de-la-base.md), une ligne chacun."""
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
X = f'{P}/travail/plan-socle/extraits'


def sql(nom):
    t = open(f'{X}/{nom}.sql', encoding='utf-8').read()
    t = t.replace("ALTER DATABASE essai_socle SET timezone TO 'UTC';",
                  "ALTER DATABASE piliqi SET timezone TO 'UTC';  -- la base de l'environnement")
    return '```sql\n' + t + '```\n'


ENTETE = '---\npaths:\n  - "database/**"\n---\n\n'

D2 = ENTETE + """# Tables de la base · commun · lot de socle, verrous et essais

Lot de socle : L03 (cahier/5 § 3.1, « Sociétés, établissements et isolation »), qui crée les premières migrations et `jour_de_l_etablissement` avec `etablissements` ; L04 (« Comptes, rôles et autorisations ») crée les deux fonctions qui lisent `users` et `affectations`, nées avec ces tables ; L50 crée `garde_auteur_avec_expert_comptable` avec `comptes_expert_comptable`, qu'elle lit (tables-de-la-base.md:191). Chaque signature est celle de `tables-de-la-base.noms.tsv`, tirée de l'essai par script ; une partie la recopie mot pour mot. Les formes prises à d'autres parties et les requêtes de `app:verifier-isolation` sont dans `tables-de-la-base.donnees-3.md` ; les points ouverts, dans la section 9 du fichier principal.

## Noms du socle et leur lot

| Nom | Partie | Lot | Avant ce lot |
|---|---|---|---|
| `piliqi_migrations`, `piliqi_app`, `piliqi_controle` | commun/tables-de-la-base | L03 | script d'installation, le même en développement, en CI et en production |
| `ReglesDIsolation` | commun/tables-de-la-base | L03 | repris du code existant, niveaux de tables-de-la-base.md:29 |
| `poser_le_contexte`, `retirer_le_contexte`, `ContexteDeLaBase::dansLaTransaction` | commun/tables-de-la-base | L03 | — |
| `sans_casse_ni_accents`, `forme_compacte` | commun/tables-de-la-base | L03 | `sans_casse_ni_accents` passe de L06 à L03 (section 9, point « `sans_casse_ni_accents` ») |
| `garde_ajout_seul`, `garde_colonnes_figees` | commun/tables-de-la-base | L03 | — |
| `fuseau_du_territoire`, `jour_de_l_etablissement` | commun/tables-de-la-base | L03 | — |
| `garde_auteur_de_l_etablissement`, `verrouiller_proprietaire_de_la_societe` | commun/tables-de-la-base | L04 | d'ici là, aucune table n'a d'auteur ni de vente |
| `InscrireAuJournal` | commun/emails-audit-et-fichiers | L05 | d'ici là, les gestes de L03 et L04 ne s'inscrivent pas ; L05 les y inscrit, ses tests compris |
| `EnregistrerJeton` | commun/demandes-repetees | L08 | d'ici là, aucun geste de la liste de demandes-repetees.md:14 n'existe |
| `verrouiller_lien_du_cabinet` | societe/cabinet-comptable | L48 | d'ici là, aucun compte d'un cabinet n'agit chez un client ; L49 et L50 la remplacent, même signature |
| `garde_auteur_avec_expert_comptable` | commun/tables-de-la-base | L50 | d'ici là, l'expert-comptable déclaré n'écrit rien ; la table des charges (L34) porte la garde de L04 sous `WHEN (NEW.etablissement_id IS NOT NULL)`, et la migration de L50 remplace ce déclencheur par le sien |

## Premières migrations (L03)

Le fuseau par défaut (migration existante, L01), les extensions, puis les fonctions qui ne lisent aucune table, chacune par `CREATE OR REPLACE FUNCTION`, née sans droit pour `PUBLIC`. Les extensions sont déjà là, créées par le script d'installation, qui a retiré `EXECUTE` à `PUBLIC` sur leurs fonctions (`tables-de-la-base.donnees.md`) : `CREATE EXTENSION IF NOT EXISTS` n'y change rien, et le `down()` de cette migration ne les retire jamais.

""" + sql('premieres-migrations') + """
## Jour d'un établissement (L03, migration de `etablissements`)

""" + sql('jour') + """
Fuseaux de outillage.md:46. Le jour se calcule dans la base seulement là où une contrainte ou un déclencheur en a besoin ; partout ailleurs, `Calendrier` (section 9, point « fuseau »).

## Gardes nées avec les comptes (L04, migration de `affectations`)

`garde_auteur_de_l_etablissement` (déclencheur `<t>_20_auteur`, aux niveaux que dit `tables-de-la-base.donnees.md`, « Déclencheurs communs ») et `verrouiller_proprietaire_de_la_societe` (comptes-et-equipe.md:103), avec leurs politiques du rôle des migrations. La garde verrouille le compte seul dans sa requête, puis le relit : compte actif (`users.statut`, cahier/2/users.md:24), propriétaire, ou affecté à l'établissement de la ligne ; une ligne sans établissement lui est refusée, l'expert-comptable déclaré aussi, qui n'a aucune affectation (cabinets.md:61) :

""" + sql('gardes-l04') + """
## Garde de l'auteur avec l'expert-comptable déclaré (L50, migration de `comptes_expert_comptable`)

`garde_auteur_avec_expert_comptable` : déclencheur `<t>_20_auteur` d'une table « Société et établissement » que l'expert-comptable déclaré écrit (« Charges : voir, ajouter, saisir et valider », comptes-et-equipe.md:58). Posée sur une table dont `etablissement_id` est `NOT NULL`, elle refuse toute ligne (cabinets.md:61 : la garde de L04 y va). Elle verrouille la déclaration, puis le compte, chacun seul dans sa requête, et relit : compte actif ; propriétaire ; expert-comptable de la déclaration en cours (`etat = 'declare'`, son compte dans `comptes_expert_comptable`), pour « Toute la société » ou dans un établissement qu'elle ouvre ; administrateur pour « Toute la société » (comptes-et-equipe.md:57) ; sinon un compte affecté à l'établissement de la ligne :

""" + sql('gardes-l50') + """
## Concurrence

Chaque verrou a ses étapes, que le geste de la partie suit dans cet ordre, et son test du groupe `concurrence` (deux connexions du rôle de PILIQI, `lock_timeout` court : une attente rend `55P03`). Un verrou passe seul dans sa requête, les vérifications après lui ; quand un geste en prend deux, la ligne du lien passe toujours avant celle du compte.

### Vente du propriétaire contre transmission de la propriété

1. La vente, l'encaissement ou l'ouverture de caisse du propriétaire appelle d'abord `verrouiller_proprietaire_de_la_societe(<id du compte>)`, dans sa transaction, avant toute autre lecture.
2. La transmission de la propriété prend `FOR UPDATE` sur la ligne de la société du contexte, puis change les deux rôles.
3. Aucun geste qui a pris le verrou partagé ne demande ensuite `FOR UPDATE` sur la même ligne (section 9, point « deux ventes du propriétaire »).

Concurrence de `verrouiller_proprietaire_de_la_societe` (essai C2) : la transmission attend la vente en cours ; une vente de l'ancien propriétaire attend la transmission en cours, puis reçoit « compte non propriétaire ».

### Geste d'un cabinet contre fin du lien ou suspension du compte

1. Chaque geste d'un compte du cabinet, ou de l'expert-comptable déclaré, chez son client appelle d'abord `verrouiller_lien_du_cabinet(<uuid du lien>, <id du compte>, <case>, <uuid de l'établissement ou nul>, <geste>)`, seul dans sa requête : la fonction verrouille le lien, puis le compte, et relit l'un et l'autre (compte actif).
2. Il pose ensuite, dans sa transaction, le contexte du client par `ContexteDeLaBase::dansLaTransaction` : société cliente, établissements lisibles rendus par la fonction, établissements où écrire ceux du geste, la société où écrire pour une ligne de « Toute la société ».
3. La fin du lien, comme le retrait d'une case, d'un établissement ouvert par le lien, d'un membre de l'équipe du dossier ou le changement de son rôle, et le changement du compte de l'expert-comptable déclaré, prend d'abord `FOR UPDATE` sur la ligne du lien, par la politique de modification de la société cliente ou du cabinet, puis change sa table ; la suspension ou le retrait d'un compte prend d'abord `FOR UPDATE` sur sa ligne `users` : sans ces verrous, le verrou partagé du geste ne protège rien.

Concurrence de `verrouiller_lien_du_cabinet` (essais C1 et C8) : la fin du lien attend le geste en cours ; deux gestes du cabinet passent ensemble ; un geste attend la fin en cours, puis reçoit « lien fini » ; la suspension d'un membre attend son geste en cours ; un geste attend la suspension en cours, puis reçoit « compte suspendu ou retiré ». Chaque retrait de l'étape 3 a le même test en L48 et L49.

### Autres verrous communs

- Auteur (essais C3 et C7) : `garde_auteur_de_l_etablissement` prend `FOR SHARE` sur le compte ; le changement de rôle, la suspension, le retrait, et le retrait ou le changement d'une affectation, prennent d'abord `FOR UPDATE` sur la ligne `users` du compte, et attendent l'écriture en cours ; une écriture attend la suspension en cours, puis reçoit « compte suspendu ou retiré ». Une clé étrangère seule (`FOR KEY SHARE`) ne le retient pas.
- Expert-comptable déclaré (essai C9) : `garde_auteur_avec_expert_comptable` prend `FOR SHARE` sur la déclaration, puis sur le compte ; la fin de la déclaration attend sa charge en cours ; une charge attend la fin en cours, puis reçoit « expert-comptable hors de sa déclaration ».
- Jeton (essai C4) : deux demandes au même jeton ; la seconde attend la première, puis reçoit l'unicité (`23505`) ; sa transaction annulée, elle relit la ligne gagnante dans une nouvelle (section 9, point « `EnregistrerJeton` »).
- Journal (essai C5) : deux inscriptions d'une même chaîne se suivent sur sa ligne de tête (`FOR UPDATE`) ; une autre chaîne n'attend pas.
- Contexte (essai C6) : deux pages de deux sociétés sur la même connexion ; entre elles, aucun contexte, aucune ligne.

## Tests du lot de socle (serveur et base)

L03, L04 et L50 écrivent ces tests dans la CI (`tests/Feature/Base`), sous le rôle de PILIQI, chacun refait de l'essai (`travail/plan-socle/essai-socle.sql`, 247 vérifications, aucune erreur) :

- T00 rôle de PILIQI, fuseau UTC reçu de la base, collation `builtin` ; T01 sans contexte, aucune ligne, et les deux lectures fautives qui plantent.
- T02 et T03 niveau Établissement : lecture d'un seul établissement, écriture refusée ailleurs, modification et suppression hors portée à zéro ligne, établissement où écrire hors des lisibles refusé.
- T04 recherche : égalité sur la colonne générée par l'index B-tree ; « contient » par sa fonction, jamais un autre établissement, rien sous 3 caractères, `%` et `_` tapés cherchés tels quels (échappement par `!`) ; fonctions des extensions sans `EXECUTE` pour `PUBLIC`, la recherche passant encore par l'index.
- T05 niveau Société : unicité sans casse ni accents, auteur d'une autre société refusé par la clé, ouverture de l'éditeur en lecture seule ; T06 jetons dans la société ; T07 niveau Racine ; T08 niveaux Site et Éditeur.
- T09 et T10 niveau Lien et `verrouiller_lien_du_cabinet` : chacun de ses refus, l'expert-comptable déclaré, le contexte du client dans la transaction du geste.
- T11 et T12 contexte : point de sauvegarde, `finally`, `poser_le_contexte` local ou non, `retirer_le_contexte` qui garde fuseau et délais.
- T13 niveau Cabinet ; T14 auteur, figement et rang des déclencheurs ; T15 journal en ajout seul, tête de chaîne, fonction d'effacement qui garde le rang, l'empreinte du contenu et l'empreinte de chaîne ; T16 `verrouiller_proprietaire_de_la_societe`.
- T17 `fuseau_du_territoire` pour les dix territoires et `jour_de_l_etablissement` aux bascules de minuit (métropole en hiver et en été, La Réunion, Guadeloupe, Saint-Pierre-et-Miquelon), refus d'un établissement inconnu ou d'une autre société, d'un territoire nul et d'un instant nul ; plus le test qui compare chaque jour à `Calendrier`.
- T18 clé (etablissement_id, document_id) → (etablissement_id, id) entre deux tables d'un établissement : une ligne de A vers un document de B refusée (`23503`).
- T19 `garde_auteur_avec_expert_comptable`, sur une table « Société et établissement » : l'expert-comptable déclaré accepté pour « Toute la société » et dans un établissement ouvert, refusé sans sa déclaration, sur le lien d'un cabinet, dans un établissement que sa déclaration n'ouvre pas, après la fin de sa déclaration, et dans une table d'un établissement, même contexte ; administrateur d'une sélection accepté pour « Toute la société » et dans son établissement, refusé ailleurs ; vendeur refusé pour « Toute la société » et hors de son établissement ; auteur d'une autre société introuvable ; chaque garde mal posée refusée (la garde de L50 sur une table d'un établissement, celle de L04 sans `WHEN` sur une ligne sans établissement).
- T20 compte suspendu ou retiré : refusé par les deux gardes et par `verrouiller_lien_du_cabinet` (membre du cabinet, expert-comptable déclaré).
- T21 tables techniques de Laravel (annexe 1), sans contexte : chacune lue, écrite, modifiée et vidée par `DELETE` comme Laravel le fait (file, tâche en échec à l'uuid donné en texte, lot sans nom, cache par `ON CONFLICT … DO UPDATE` avec une échéance au-delà de 2038, verrou pris puis rendu, session sans compte puis connectée, sans en-tête `User-Agent`) ; identité écrite, file vide, uuid en double ou mal formé, `failed_at` absent, nombre de tâches négatif, navigateur au-delà de 500 caractères et `TRUNCATE` refusés.
- D01 et D02 déclencheurs face à un rôle qui aurait reçu `UPDATE` et `DELETE` par erreur ; C1 à C9 ci-dessus ; V00 à V14 : le rôle du contrôle, puis chaque requête à zéro ligne, chacune trouvant une faute posée exprès, V01 aussi sur une table sans aucune colonne de portée, V02 sur `USING (true)` sous un autre nom que `<t>_fn_recherche_lecture`, V05 et V11 sur une autre extension créée dans `public`, V08 et V09 sur les formes de `failed_jobs`, `migrations` et `password_reset_tokens` que Laravel crée seul, V01 exceptant ces deux dernières ; aucun contrôle sur `notifications` dans la forme de tables-de-la-base.md:58, V09 sur son `id` en texte ou en `bigint` et sur un `id uuid` d'une autre table.

## Plans lus (EXPLAIN) de l'essai

- Égalité sur la colonne générée, sous la sécurité au niveau des lignes : `Index Scan using documents_essai_etablissement_id_nom_cle_idx`, la politique dans l'`Index Cond`.
- Recherche « contient », lue de l'intérieur de sa fonction (`auto_explain`, `log_nested_statements`) : `Bitmap Index Scan on documents_essai_recherche_trgm_idx`, `Index Cond: ((etablissement_id = '1'::bigint) AND (nom_cle ~~ '%creme%'::text))`.
- La même requête sous la politique du rôle de PILIQI : l'`Index Cond` ne porte que l'établissement, `LIKE` reste un filtre (section 9, point « recherche »).
- Fonctions des extensions sans `EXECUTE` pour `PUBLIC` (script d'installation) : l'index par trigrammes se lit encore.
"""

D3 = ENTETE + """# Tables de la base · commun · formes proposées et requêtes de la vérification de chaque nuit

Blocs tirés de l'essai du socle par script, sans retouche ; les variables de l'essai y sont remplacées par leurs expressions entières (`tables-de-la-base.donnees.md`).

## Formes proposées aux parties propriétaires

### Verrou du lien (societe/cabinet-comptable, L48)

Corps proposé de `verrouiller_lien_du_cabinet`, avec les colonnes du cahier ; il verrouille le lien, puis le compte, chacun seul dans sa requête, et relit le statut du compte ; ses politiques `_fn_lien_` sont limitées à ce qu'il lit et verrouille (tables-de-la-base.md:167) :

""" + sql('lien') + """
### Effacement dans une table en ajout seul (exemple du journal)

La tâche des effacements vide une ligne par sa fonction, sans toucher au rang ni aux empreintes (tables-de-la-base.md:173) :

""" + sql('effacement') + """
### Recherche « contient » (exemple d'une table d'un établissement)

""" + sql('recherche') + """
## Requêtes de la vérification de chaque nuit

`app:verifier-isolation`, connectée par le rôle du contrôle, lance chaque requête ; chacune rend une ligne de texte par faute, zéro sur une base juste. V01 reçoit de `ReglesDIsolation` la liste des tables Site et Technique (dans l'essai, `taux_du_site`, les six tables techniques de l'annexe 1, `migrations` et `password_reset_tokens`, dont commun/outillage et acces/connexion écrivent la forme : section 9, point « formes de `migrations` et `password_reset_tokens` »), V09 celle des quatre tables à clé texte de tables-de-la-base.md:44 ; V09 laisse à `notifications` seule son `id uuid` (tables-de-la-base.md:58) et refuse tout autre type à son `id`. L'essai les passe à zéro, avec `notifications` sous la forme de cette règle, puis pose une faute de chaque sorte et vérifie que chacune la trouve.

"""

for k in range(1, 15):
    code = f'V{k:02d}'
    t = open(f'{X}/{code}.sql', encoding='utf-8').read()
    libelle, corps = t.split('\n', 1)
    D3 += f'### {code} : {libelle}\n\n```sql\n{corps}```\n\n'

open(f'{P}/sortie/commun/tables-de-la-base.donnees-2.md', 'w', encoding='utf-8').write(D2)
open(f'{P}/sortie/commun/tables-de-la-base.donnees-3.md', 'w', encoding='utf-8').write(D3.rstrip('\n') + '\n')
print(len(D2), len(D3))
