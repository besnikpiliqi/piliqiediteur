"""Corrections de la relecture dans factures.donnees-2.md (F02, F03, F04, F05, F08, F10, F15) et
dans factures.donnees-3.md (F04, F06, F08, F09, F12, F18). Lancé par : python3 -I patch_donnees2.py <dossier>
"""
import sys

dossier = sys.argv[1]


def charger(nom):
    return open(f'{dossier}/{nom}', encoding='utf-8').read()


def remplacer(texte, avant, apres):
    n = texte.count(avant)
    assert n == 1, f'{n} occurrence(s) de : {avant[:90]!r}'
    return texte.replace(avant, apres)


# ---------------------------------------------------------------- donnees-2
t = charger('factures.donnees-2.md')
t = remplacer(t,
    "Colonnes communes à chaque table (`id`, `uuid`, `societe_id`, `etablissement_id`, `created_at`, `updated_at`)",
    "Colonnes communes à chaque table (`id`, `uuid`, `societe_id`, `etablissement_id`, `created_at`, `updated_at` ; ni `uuid` ni `created_at` aux tables de totaux)")
t = remplacer(t,
    "Lecture permise hors de l'établissement actif : avec la facture qu'elle prouve, dans « Ventes et achats » (`isolation-espace-de-la-societe.md:41`, `isolation-cabinets.md:23`).",
    "Lecture hors de l'établissement actif : aucune, ni `isolation-espace-de-la-societe.md:41` ni `isolation-cabinets.md:23` ne nommant les preuves (`factures.donnees-3.md`, point 15).")
t = remplacer(t,
    "le lien vers `fichiers_recus` (commun/emails-audit-et-fichiers) est un point ouvert.",
    "le lien vers `fichiers_recus` (commun/emails-audit-et-fichiers) : section 9, point 5.")
t = remplacer(t,
    "sa table n'est dans aucune partie : point ouvert (proposition :",
    "sa table n'est dans aucune partie : section 9, point 3 (proposition :")
t = remplacer(t,
    "la trace du remboursement est un point ouvert du fichier principal.",
    "la trace du remboursement : section 9, point 5.")
t = remplacer(t,
    "- Contrôle de chaque nuit : `app:verifier-totaux` (lot L91) recompose, une portée à la fois (établissement, jour),",
    "- Contrôle de chaque nuit : `app:verifier-totaux` (lot L91), hors de 2 h à 3 h heure de Paris, recompose, un établissement à la fois, chaque jour,")
t = remplacer(t,
    "le message de 30 jours et « Contrôle échoué » : `vitesse-et-tables-de-totaux.md:19`. La trace d'une reprise (pour le message) est un point ouvert.",
    "le message de 30 jours et « Contrôle échoué » : `vitesse-et-tables-de-totaux.md:19` ; un échec va aux journaux du système de l'éditeur. La trace d'une reprise (pour le message) : `factures.donnees-3.md`, point 7.")
t = remplacer(t,
    "- Les valeurs de `nature` sont une proposition, à confirmer avec declaration-de-tva et facture-electronique : point ouvert.",
    "- Les valeurs de `nature` sont une proposition, à confirmer avec declaration-de-tva et facture-electronique : `factures.donnees-3.md`, point 9.")

ancien_debut = t.index("### totaux_produits_jour\n")
ancien_fin = t.index("### Ce que voit l'établissement du compte des factures\n")
nouveau = """### totaux_produits_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:27`, `achats-et-stock.md:113`). Rang : après 167.

| Colonne | Type | Null / défaut | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| id | bigint | `GENERATED ALWAYS AS IDENTITY` | `totaux_produits_jour_pkey` | clé | base |
| societe_id, etablissement_id | bigint | non nul | `totaux_produits_jour_etablissement_fk (societe_id, etablissement_id) → etablissements` | portée | action seule |
| jour | date | non nul | — | jour de l'émission au calendrier du territoire | action seule |
| produit_id | bigint | non nul | `totaux_produits_jour_produit_fk (etablissement_id, produit_id) → produits` | produit vendu | action seule |
| quantite, ht, cout_sortie | bigint | 0 | — | quantité, HT et coût de sortie, nets des retours | action seule |
| updated_at | timestamptz | `now()` | — | dernière addition | action seule |

- Uniques `totaux_produits_jour_etablissement_id_unique (etablissement_id, id)`, `totaux_produits_jour_cle_unique (etablissement_id, jour, produit_id)` (clé de l'addition) ; sans `uuid`. Index `totaux_produits_jour_produit_idx (etablissement_id, produit_id, jour)` (ventes d'un produit, « Meilleurs produits » d'une période), `totaux_produits_jour_societe_etablissement_idx (societe_id, etablissement_id)` (clé).
- RLS : `totaux_produits_jour_lecture`, `totaux_produits_jour_ajout`, `totaux_produits_jour_modification` `TO piliqi_app` ; droits `SELECT, INSERT, UPDATE` à `piliqi_app`, `SELECT` à `piliqi_controle`, aucun `DELETE`. Modèle `TotalProduitsJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `RegistreDesTotaux`). `app:verifier-isolation` (essayée) : communes et `SELECT t.id FROM totaux_produits_jour t JOIN produits p ON p.id = t.produit_id WHERE p.etablissement_id <> t.etablissement_id;`.
- Tests : addition de deux ventes du même produit, produit de B refusé, suppression refusée (essayés) ; retour d'un article par un avoir (quantité et HT retranchés) ; vérification de la nuit ; concurrence : deux ventes du même produit le même jour, somme exacte.

### totaux_clients_jour

- Niveau : établissement. Partie : etablissement/factures. Nouvelle (`vitesse-et-tables-de-totaux.md:27`, `catalogue.md:83`). Rang : après 167.

| Colonne | Type | Null / défaut | Contrôle nommé | Sens | Saisie |
|---|---|---|---|---|---|
| id | bigint | `GENERATED ALWAYS AS IDENTITY` | `totaux_clients_jour_pkey` | clé | base |
| societe_id, etablissement_id | bigint | non nul | `totaux_clients_jour_etablissement_fk (societe_id, etablissement_id) → etablissements` | portée | action seule |
| jour | date | non nul | — | jour de l'émission au calendrier du territoire | action seule |
| client_id | bigint | non nul | `totaux_clients_jour_client_fk (etablissement_id, client_id) → clients` | client | action seule |
| ht_net | bigint | 0 | — | HT net des avoirs | action seule |
| updated_at | timestamptz | `now()` | — | dernière addition ou remise à zéro de la nuit | action seule |

- Uniques `totaux_clients_jour_etablissement_id_unique (etablissement_id, id)`, `totaux_clients_jour_cle_unique (etablissement_id, jour, client_id)` ; sans `uuid`. Index `totaux_clients_jour_client_idx (etablissement_id, client_id, jour)` (chiffre d'une fiche client, « Meilleurs clients »), `totaux_clients_jour_societe_etablissement_idx (societe_id, etablissement_id)` (clé).
- RLS : `totaux_clients_jour_lecture`, `totaux_clients_jour_ajout`, `totaux_clients_jour_modification` `TO piliqi_app` ; droits `SELECT, INSERT, UPDATE` à `piliqi_app`, `SELECT` à `piliqi_controle`, aucun `DELETE`. Modèle `TotalClientsJour`, `BelongsToEtablissement`, `$fillable = []`. `app:verifier-isolation` (essayée) : communes et `SELECT t.id FROM totaux_clients_jour t JOIN clients c ON c.id = t.client_id WHERE c.etablissement_id <> t.etablissement_id;`.
- Tests : client de B refusé, suppression refusée, remise à zéro de la nuit (essayés) ; avoir qui retranche ; concurrence : deux factures du même client le même jour, somme exacte.

### Compte des factures : table de societe/fonctions-et-options

- Section 9, point 1, option (a) : cette partie ne crée ni ne lit la table. L'émission appelle, dans sa transaction et sous le verrou de la série, `CompterFacture` (nom proposé) de societe/fonctions-et-options, avec l'établissement, le jour de l'émission au calendrier de l'établissement, `nature_document`, `facture_rectifiee_id` et `facture_remplacee_id`. Seule compte une `nature_document = 'facture'` sans l'un ni l'autre, dont la facture faite d'un ticket payé (T1) ; ni acompte, ni reçu, ni ticket, ni facture rectificative, ni facture de E4 ou de Y2 (`abonnements-formules.md:39`). La fiche, ses politiques limitées à la société du contexte (`tables-de-la-base.md:141`), sa lecture par la tâche de facturation (les jours non comptés s'y excluent, `abonnements.md:92`), les alertes et la page « Abonnement » sont à cette partie-là.
- Tests de cette partie : `CompterFacture` appelé une fois par facture comptée, jamais pour les autres ; transaction annulée : rien de compté ; aucun déclencheur de `factures` n'écrit le compte (essayé).

### Fonctions de lecture hors portée (`tables-de-la-base.md:137` à `:141`)

Chacune : `LANGUAGE sql STABLE SECURITY DEFINER`, propriété de `piliqi_migrations`, `SET search_path = pg_catalog, public, pg_temp`, noms qualifiés, `REVOKE ALL … FROM PUBLIC`, `EXECUTE` au seul `piliqi_app` ; la société (`piliqi.societe_id`), l'établissement et le compte (`piliqi.user_id`) se prennent dans le contexte, jamais dans ses paramètres ; seuls les documents émis (`numero IS NOT NULL`). Essayées, plans relevés par `auto_explain` sur 100 000 documents émis.

| Fonction (noms proposés) | Règle | Filtre | Rend | Index |
|---|---|---|---|---|
| `factures_ventes_et_achats_du_cabinet(p_dossier uuid, p_debut date, p_fin date)` | `isolation-cabinets.md:23` | dossier du cabinet du contexte ; lien actif ; case `factures` accordée ; établissements que le lien ouvre (tous, ou ceux de `etablissements_cabinet`) ; propriétaire, ou rôle du dossier qui lit les pièces (signataire, chef de mission, collaborateur comptable, assistant, consultation) ; `jour_emission` dans la période | uuid, numero, nature_document, jour_emission, client_nom tel qu'écrit, total_ht, total_tva, total_ttc, net_a_payer, restant_du, statut | `factures_jour_idx` |
| `factures_tenue_par_mon_cabinet(p_dossier uuid, p_debut date, p_fin date)` | `:31` | les mêmes, pour les seuls rôles comptables (signataire, chef de mission, collaborateur comptable) | les mêmes | `factures_jour_idx` |
| `lignes_facture_ventes_et_achats_du_cabinet(p_dossier uuid, p_facture uuid)` | `:23`, `:31` | les mêmes, pour une pièce émise | ordre, reference, description, quantite, taux_tva, montant_ht, montant_tva, montant_ttc | `lignes_facture_ordre_unique` |
| `factures_honoraires_de_la_mission(p_dossier uuid)` | `:40` | établissement de facturation et fiche client du dossier, société du contexte (le cabinet) ; propriétaire, signataire, chef de mission | uuid, numero, jour_emission, total_ttc, restant_du, date_echeance (retard calculé à la lecture) | `factures_client_idx` |
| `factures_chercher_par_nom(p_texte text) RETURNS SETOF bigint` | `tables-de-la-base.md:106` | établissement du contexte (`bigint` par `=`) ; 3 caractères au moins ; `\\`, `%` et `_` échappés ; sous-requête `MATERIALIZED` | `id`, relus sous la sécurité des lignes, la limite posée hors d'elle | `factures_recherche_trgm_idx` |

- Politiques `FOR SELECT TO piliqi_migrations` : `factures_lecture_cabinet_lie` et `lignes_facture_lecture_cabinet_lie` (lignes d'une société liée au cabinet du contexte par un lien actif, pièces émises), `factures_lecture_honoraires_mission` (documents émis de la société du contexte), `factures_recherche_par_nom` (`USING (true)` : option (a) du point 13 de `factures.donnees-3.md`). Les politiques permissives d'un même rôle s'additionnant, chaque fonction filtre elle-même société, lien, rôle et colonnes. Les tables du cabinet qu'elles lisent ont leurs politiques du rôle des migrations, limitées au cabinet du contexte, posées par leurs parties (point 17).
- La page de « Ventes et achats » (ordre, limite, après la dernière ligne vue) se fixe avec cabinet/dossiers, qui appelle ces fonctions (point 17).
- Tests (essayés) : chef de mission, assistant et propriétaire lisent les pièces émises de A, seul établissement ouvert ; aucun brouillon ; lignes d'une pièce de A, aucune d'un brouillon ni de A2 ; période sans pièce : rien ; assistant sans « Tenue par mon cabinet » ; membre hors de l'équipe, case retirée, lien terminé, autre cabinet, société absente du contexte : rien ; lien qui ouvre tous les établissements : A et A2 ; honoraires : la seule facture émise au client du dossier (ni l'autre client, ni le brouillon d'acompte), pour le propriétaire et le chef de mission, rien pour l'assistant ni hors de l'équipe ; requête ordinaire du cabinet sur ces factures : rien ; recherche : milieu du nom, `_` et `%` échappés, moins de 3 caractères, autre établissement ou sans établissement dans le contexte : rien ; aucune fonction du rôle des migrations exécutable par `PUBLIC` (`app:verifier-isolation`).

"""
t = t[:ancien_debut] + nouveau + t[ancien_fin:]
t = remplacer(t,
    "- Le forfait comprend 20 factures par mois ; l'option « factures en plus » en ajoute par dizaines, de 30 à 480 (0,20 € HT chacune), et chaque facture au-delà coûte 0,30 € HT, comptée à la fin du mois ; au-delà de 480 en plus (plus de 500 par mois), sur devis (`abonnements-formules.md:33`, `:34`).",
    "- Nombre compris, factures en plus, facture au-delà et devis au-delà de 500 par mois : `abonnements-formules.md:19`, `:33`, `:34` (partie societe/fonctions-et-options) ; aucun ne se lit ni ne s'affiche dans l'établissement.")
t = remplacer(t,
    "et `vitesse-et-tables-de-totaux.md:89` dit qu'aucun écran d'un établissement ne lit l'abonnement : point ouvert (proposé : écrire que la garde commune lit, filtrée par la société, le seul oui ou non d'une fonction ce jour-là).",
    "et `vitesse-et-tables-de-totaux.md:89` dit qu'aucun écran d'un établissement ne lit l'abonnement : section 9, point 12.")
open(f'{dossier}/factures.donnees-2.md', 'w', encoding='utf-8').write(t)
print('donnees-2', len(t))

# ---------------------------------------------------------------- donnees-3
t = charger('factures.donnees-3.md')
t = remplacer(t,
    "| `count(*)` sur `factures_statut_idx`, `statut = 'brouillon'` |",
    "| `count(*)` sur `factures_brouillons_idx` (vendeur : `factures_brouillons_vendeur_idx`) |")
t = remplacer(t,
    "| `totaux_ventes_jour` (nombres de la période) ; brouillons comptés à part sur `factures_statut_idx` |",
    "| `totaux_ventes_jour` (nombres de la période) ; brouillons comptés à part sur `factures_brouillons_idx` |")
t = remplacer(t,
    "| Recherche « / » | numéro : unique ; nom : `factures_recherche_trgm_idx` |",
    "| Recherche « / » | numéro : unique ; nom : `factures_chercher_par_nom` sur `factures_recherche_trgm_idx` dès 3 caractères, début du nom par bornes sur `factures_tri_client_idx` en deçà |\n"
    "| Vendeur sans `facture.view_toutes` | filtre `cree_par` : tri par défaut sur `factures_vendeur_idx`, « À émettre » sur `factures_brouillons_vendeur_idx` ; ses autres tris n'ont pas d'index qui commence par le vendeur (point 16) |")
t = remplacer(t,
    "Rien ne s'enregistre (impression seule) : point ouvert du fichier principal sur sa trace.",
    "Rien ne s'enregistre ni n'appelle le serveur : impression par le navigateur (`documents-de-vente.md:130`).")
t = remplacer(t,
    "1. Compte des factures : nom `totaux_factures_jour` et partie propriétaire (a ou b du fichier principal) ; lien « facture remplacée » sur `factures` pour exclure la facture refaite.",
    "1. Compte des factures : écrit par `CompterFacture` de societe/fonctions-et-options (option a du point 1 du fichier principal), qui reçoit `facture_rectifiee_id` et `facture_remplacee_id` pour exclure les factures qui en remplacent une.")
t = remplacer(t,
    "unicité de la facture rectifiée limitée à l'établissement ; `sequences_documents`",
    "unicité de la facture rectifiée limitée à l'établissement ; `facture_remplacee_id` et `lettre_mission_id` ajoutées ; `sequences_documents`")
t = t.rstrip('\n') + "\n" + """13. Recherche « contient » : `tables-de-la-base.md:106` (index par trigrammes lu par une fonction) et `:141` (politique du rôle des migrations limitée aux lignes de sa règle) ne tiennent pas ensemble : limitée à l'établissement du contexte, la politique empêche l'index (essai de la relecture, C11). Recommandation (a) : `factures_recherche_par_nom FOR SELECT TO piliqi_migrations USING (true)`, la fonction filtrant elle-même l'établissement du contexte (essayé) ; toute autre fonction du rôle des migrations sur `factures` filtre alors elle-même société, lien et colonnes, ce que font celles de cette partie. (b) : un quatrième rôle propriétaire de la seule fonction de recherche, contraire aux trois rôles de `tables-de-la-base.md:160`.
14. `lettres_mission` (cabinet/mission, rang 56 de `donnees/tables-ordre.txt`) doit être créée avant `factures` (rang 26), dont la clé `factures_lettre_mission_fk` la vise ; ses seules dépendances (`dossiers_cabinet`, rang 14, `societes`, `users`) le permettent. Recommandation (a) : refaire `tables-ordre.txt` avec cette clé.
15. Preuves d'opération hors de l'établissement : ni « Ventes et achats » de l'espace de la société (`isolation-espace-de-la-societe.md:41`) ni celle d'un cabinet (`isolation-cabinets.md:23`) ne nomment les preuves ; aucune lecture n'est donc prévue. Recommandation (a) : les ajouter aux pièces de ces deux lectures (le cabinet par une fonction de la base), si l'éditeur le veut.
16. Tris d'un vendeur sans `facture.view_toutes` : seuls l'ordre par défaut et « À émettre » ont un index qui commence par le vendeur ; les tris Numéro, Client, Statut, TTC, Reste dû, Échéance et Transmission trieraient ses lignes en mémoire, ce que `tables-de-la-base.md:101` refuse. Recommandation (a) : les index `(etablissement_id, cree_par, X, id)` de ces sept tris ; (b) : la liste du vendeur n'offre que l'ordre par défaut (image à faire accepter).
17. Noms supposés des tables du cabinet que lisent les fonctions : clé `factures` de la case de `autorisations_cabinet`, état `actif` de `liens_cabinet`, colonne `client_id` de `dossiers_cabinet` (fiche client du dossier dans son établissement de facturation), rôles de `equipes_dossier`, et la page de « Ventes et achats ». Recommandation (a) : societe/cabinet-comptable, cabinet/dossiers et cabinet/membres-et-equipes les nomment, avec les politiques du rôle des migrations sur leurs tables ; cette partie s'y aligne.
"""
t = remplacer(t,
    "| fonctions_societe | societe/fonctions-et-options | oui ou non d'une fonction ce jour-là, par la garde commune | point ouvert (`factures.donnees-2.md`, « Ce que voit l'établissement ») |",
    "| fonctions_societe | societe/fonctions-et-options | oui ou non d'une fonction ce jour-là, par la garde commune | section 9, point 12 |\n"
    "| lettres_mission | cabinet/mission | version signée de la lettre du dossier, pour l'acompte (provision sur honoraires) d'un établissement de cabinet (`documents-de-vente.md:109`) | société de l'établissement actif (le cabinet), `SocieteScope` |\n"
    "| liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, equipes_dossier | societe/cabinet-comptable, cabinet/dossiers, cabinet/membres-et-equipes | lien actif, case, établissements ouverts, dossier, rôles (fonctions de `factures.donnees-2.md`) | dans les seules fonctions de la base (point 17) |")
t = remplacer(t,
    "| totaux_factures_jour | societe/fonctions-et-options ou cette partie | déclencheur `factures_compter_emission` | émission d'une facture |",
    "| totaux_factures_jour | societe/fonctions-et-options (point 1 du fichier principal, option a) | `CompterFacture` (proposé) | émission d'une facture comptée |\n"
    "| totaux_a_encaisser | etablissement/paiements | `RegistreAEncaisser` (proposé) | émission : nombre et restant dû par échéance (`vitesse-et-tables-de-totaux.md:34`) |\n"
    "| totaux_pieces_jour | etablissement/factures-d-achat | `CompterPiece` (proposé) | émission d'une facture ou d'un ticket : une pièce du jour (`vitesse-et-tables-de-totaux.md:37`) |")
t = remplacer(t,
    "| `factures` de nature acompte du même `devis_id`, `factures_devis_idx` ;",
    "| `factures` de nature acompte du même `devis_id` (`factures_devis_idx`) ou, dans un cabinet, de la même `lettre_mission_id` (`factures_lettre_mission_idx`) ;")
t = remplacer(t,
    "| tables de chantier (point ouvert) ; `retenue_garantie`, `retenue_payee`,",
    "| tables de chantier (point 5) ; `retenue_garantie`, `retenue_payee`,")
t = remplacer(t,
    "| tables de chantier (point ouvert) ; `retenue_garantie` calculée ;",
    "| tables de chantier (point 5) ; `retenue_garantie` calculée ;")
t = remplacer(t,
    "brouillons préparés, `factures_statut_idx` (`statut = 'brouillon'`) joint aux préparations ;",
    "brouillons, préparés ou saisis à la main, `factures_brouillons_idx` (vendeur : `factures_brouillons_vendeur_idx`) joint aux préparations ;")
t = remplacer(t, "| point ouvert : tables à nommer et à ranger |", "| point 5 : tables à nommer et à ranger |")
open(f'{dossier}/factures.donnees-3.md', 'w', encoding='utf-8').write(t)
print('donnees-3', len(t))
