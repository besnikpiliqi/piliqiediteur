# Tour 2 : corrections des fichiers de la partie etablissement/tableau-de-bord (rapport du vérificateur et tâche du tour 2).
# Chaque remplacement doit trouver son texte exactement une fois ; les copies d'avant sont dans tour2/avant/.
import pathlib
import re
import sys

S = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement')


def lire(nom):
    return (S / nom).read_text(encoding='utf-8')


def ecrire(nom, texte):
    (S / nom).write_text(texte, encoding='utf-8')


def remplacer(texte, avant, apres, nom=''):
    n = texte.count(avant)
    if n != 1:
        sys.exit(f'{nom} : trouvé {n} fois : {avant[:90]!r}')
    return texte.replace(avant, apres)


def ligne_qui_commence(texte, debut, nouvelle, nom=''):
    lignes = texte.split('\n')
    idx = [i for i, l in enumerate(lignes) if l.startswith(debut)]
    if len(idx) != 1:
        sys.exit(f'{nom} : ligne « {debut} » trouvée {len(idx)} fois')
    lignes[idx[0]] = nouvelle
    return '\n'.join(lignes)


# ---------------------------------------------------------------- fichier principal
N = 'tableau-de-bord.md'
t = lire(N)
t = ligne_qui_commence(t, 'Aucune dans le découpage : la partie, L91 et L92 compris,',
    "Aucune dans le découpage : la partie, L91 et L92 compris, ne crée ni ne change aucune table, migration ni modèle de données "
    "(chaque table de totaux naît dans le lot de son premier écrivain), donc aucune fiche. Les tables et colonnes qui manquent sont proposées "
    "dans `tableau-de-bord.tables-proposees.json` (dix-neuf entrées : points ouverts 12 à 15) ; les lectures de la partie et ces tables, avec "
    "leurs contraintes, sont essayées sur PostgreSQL 18, hors celles dites « non essayées » (`tableau-de-bord.donnees-2.md`, « Index à demander et essai »).", N)
t = remplacer(t, "`factures` (dont `etat_transmission`, au lieu de `transmissions_pdp`, qui n'est plus lue)",
    "`factures` (dont `etat_transmission`, état d'une facture émise), `transmissions_pdp` (factures reçues à traiter seulement)", N)
t = remplacer(t, "- `totaux_clients_jour` · table de totaux · pris à etablissement/factures\n",
    "- `totaux_clients_jour` · table de totaux · pris à etablissement/factures\n- `LireLesTotauxDesVentes` · lecture · pris à etablissement/factures\n", N)

# section 7 : tests des gestes et du navigateur déplacés dans l'annexe des écrans (suite)
lignes = t.split('\n')
gestes = [l for l in lignes if l.startswith('- Gestes : chaque geste du catalogue')]
navig = [l for l in lignes if l.startswith('- Navigateur (`tests/Browser`) : chaque bouton')]
if len(gestes) != 1 or len(navig) != 1:
    sys.exit('tests des gestes ou du navigateur introuvables')
t = t.replace(gestes[0] + '\n', '- Gestes de chaque écran, et chaque bouton en navigateur (`tests/Browser`) : `tableau-de-bord.ecrans-2.md`, « Tests des gestes et du navigateur ».\n', 1)
t = t.replace(navig[0] + '\n', '', 1)
if navig[0] in t or gestes[0] in t:
    sys.exit('déplacement des tests incomplet')

t = remplacer(t, "trace dans `reprises_totaux` lue par `EtatDesTotaux` (point ouvert 12)",
    "trace dans `reprises_totaux` et `reprises_totaux_societe`, lue par `EtatDesTotaux` (point ouvert 12)", N)

t = ligne_qui_commence(t, '2. Question : établissement d\'un cabinet',
    "2. Trou : établissement d'un cabinet : tranché en attendant par `abonnements-formules.md:31` (tant que la page dédiée de l'abonnement "
    "d'un cabinet ne fixe pas ce qu'il prend, ni la garde ni les menus ne lui cachent ce qui lui sert) ; `:27` le met hors du forfait et des "
    "fonctions. Appliqué : chiffres clés et graphiques montrés sans « Chiffres clés », limités à ses factures, avoirs et paiements "
    "(`cabinets.md:102`), au propriétaire et au membre coché. Proposition : reste à la page de l'abonnement du cabinet de dire ce qu'il prend ; "
    "ce fichier la suivra.", N)
t = ligne_qui_commence(t, '9. Trou : « État des caisses »',
    "9. Trou : « État des caisses », « N caisses encore ouvertes » : aucune table ne dit qu'une caisse personnelle est ouverte, et un total "
    "du jour ne dit pas l'heure du relevé. Proposition : ouverte quand le vendeur a une vente ou un encaissement après son dernier relevé, "
    "quel qu'en soit le jour ; le sens change de la première proposition (« du jour », par `totaux_encaissements_jour`) : une vente d'un jour "
    "passé sans relevé laisse aussi la caisse ouverte, et `vitesse-et-tables-de-totaux.md:94` met les caisses ouvertes à part des totaux du "
    "jour ; lu pour chaque vendeur affecté sous la forme B05d (dernier relevé par `clotures_caisse_personnelles_derniere_idx`, puis une vente "
    "par `factures_vendeur_idx` ou un encaissement par `paiements_vendeur_idx`, à demander à etablissement/paiements) ; lecteur "
    "`CaissesOuvertes` à confirmer avec etablissement/les-caisses.", N)
t = ligne_qui_commence(t, '12. Trou : trace d\'une reprise des totaux',
    "12. Trou : trace d'une reprise des totaux (message de 30 jours, « Contrôle échoué ») : aucune table ne la garde (etablissement/factures "
    "la laisse ouverte). Proposition : `reprises_totaux`, table d'établissement tenue par L91 (table de totaux, jour obligatoire pour une table "
    "par jour, issue, écart et son unité, centimes ou nombre, date ; ajout seul), et `reprises_totaux_societe` pour les tables de la société ou "
    "du cabinet de `vitesse-et-tables-de-totaux.md:18` (liste fermée ; écart en octets, minutes, nombre ou centimes selon la table, que la page "
    "écrit dans son unité ; dossier des lignes à lettrer d'un cabinet), lues par (portée, table, created_at DESC) : dernière issue (B22, B22b), "
    "écarts des 30 jours (B22c) ; refus essayés (partie 5) ; à ajouter au découpage (`tableau-de-bord.tables-proposees.json`) ; message et état "
    "ne se codent qu'avec elles.", N)
t = ligne_qui_commence(t, '13. Trou : fin de l\'exercice en cours',
    "13. Trou : fin de l'exercice en cours (bornes de la période « Exercice ») : aucune table de `cahier/2` ne garde la date de "
    "`caisse-et-clotures.md:95`, `societes.mois_fin_exercice` ne suffisant pas (`tableau-de-bord.md:76`). Proposition : `fins_exercice`, table "
    "de la société tenue par etablissement/clotures-de-caisse (début et fin de l'exercice, ajout seul ; une seconde ligne pour un exercice "
    "seulement par un changement légal, qui le raccourcit, `caisse-et-clotures.md:93`–`94`), lue par sa fonction : la ligne la plus récente de "
    "chacun des deux derniers exercices (essai B21b ; après un changement, les deux dernières lignes décrivent le même exercice, B21) ; sans "
    "elle, pas de choix « Exercice ».", N)
t = ligne_qui_commence(t, '17. Trou : 25 des 26 noms',
    "17. Trou : 26 des 27 noms de « Noms partagés » (section 4) manquent au registre `donnees/noms-partages.tsv` ; chacun y est demandé à sa "
    "partie propriétaire, nommée sur sa ligne, avec la signature de `tableau-de-bord.noms.tsv` : les quatre que fournit cette partie, "
    "`TvaDeLaPeriode` (societe/tva), les neuf tables de totaux lues, les lecteurs que fixe etablissement/factures (`LireLesTotauxDesVentes`, "
    "`DernieresVentes`, `FacturesAEncaisser`, `PreuvesEtVisasASuivre`) et les autres lecteurs et actions (« nom à confirmer »). "
    "`RegistreDesTotaux` y est, mais etablissement/factures en fait l'écrivain : ici il ne fait que lister et recompter, l'écriture étant "
    "`TableDeTotaux::ajouter`, appelée par l'action du geste. Proposition : chaque nom inscrit au registre, « demandé », chaque partie "
    "propriétaire fixant le nom des siens.", N)
ecrire(N, t)
tests_deplaces = (gestes[0], navig[0])

# ---------------------------------------------------------------- annexe des écrans, suite : tests déplacés
N = 'tableau-de-bord.ecrans-2.md'
t = lire(N)
if 'Tests des gestes et du navigateur' in t:
    sys.exit('section déjà présente')
t = t.rstrip('\n') + '\n\n## Tests des gestes et du navigateur\n\nSuite de `tableau-de-bord.md`, section 7 (même protocole : aucun test ne se lance sur la machine, la CI les passe tous).\n\n' \
    + tests_deplaces[0] + '\n' + tests_deplaces[1] + '\n'
ecrire(N, t)

# ---------------------------------------------------------------- annexe des données
N = 'tableau-de-bord.donnees.md'
t = lire(N)
t = remplacer(t, "ou la source d'une entrée de l'« À faire » (contrat de `commun/a-faire`)",
    "ou la source d'une entrée de l'« À faire » (contrat `SourceDeLAFaire`, que tient cette partie en L29 ; `commun/a-faire` n'en porte que les règles)", N)
t = remplacer(t, "| « Chiffres clés » ; établissement d'un cabinet : sans elle (point ouvert 2) | « Chiffres clés et graphiques » ci-dessous | `tableau-de-bord.md:84`, `:86` ; `abonnements-formules.md:24`, `:27` |",
    "| « Chiffres clés » ; établissement d'un cabinet : sans elle (`abonnements-formules.md:31`, point ouvert 2) | « Chiffres clés et graphiques » ci-dessous | `tableau-de-bord.md:84`, `:86` ; `abonnements-formules.md:24`, `:27` (hors du forfait), `:31` |", N)
t = remplacer(t, "factures, avoirs, paiements seuls (`cabinets.md:102`), même sans « Chiffres clés » (`abonnements-formules.md:27`, point ouvert 2) |",
    "factures, avoirs, paiements seuls (`cabinets.md:102`), même sans « Chiffres clés » (`abonnements-formules.md:31`, point ouvert 2) |", N)
t = remplacer(t, "| établissement d'un cabinet | le forfait, les fonctions et leurs gardes ne valent que pour une société « Entreprise » (`abonnements-formules.md:27`) ; chiffres clés et graphiques montrés tant que la page de son abonnement ne dit pas ce qu'il prend (`:27`, point ouvert 2) |",
    "| établissement d'un cabinet | le forfait, les fonctions et leurs gardes ne valent que pour une société « Entreprise » (`abonnements-formules.md:27`) ; tant que la page de son abonnement ne dit pas ce qu'il prend, ni la garde ni les menus ne lui cachent ce qui lui sert (`:31`) : chiffres clés et graphiques montrés (point ouvert 2) |", N)
t = remplacer(t, "vendeur : `factures_a_encaisser_vendeur_idx`, demandé (B13d)",
    "vendeur : `factures_a_encaisser_vendeur_idx`, tenu par etablissement/factures (B13d)", N)
t = remplacer(t, "`factures_tri_restant_du_idx` (trop-perçu, F12) ; `factures_client_idx` (F14) |",
    "`factures_tri_restant_du_idx` (trop-perçu, F12) ; `factures_client_idx` (F14, F14b) |", N)
t = remplacer(t, "| `devis` | etablissement/devis | uuid (colonne demandée, point ouvert 15), numéro, statut, `date_validite`, `accepte_le` | entrées des devis | `tableau-de-bord.md:20` | `devis_a_suivre_idx`, demandé (F04) ; anonymisation devenue possible : `devis_client_en_cours_idx`, demandé (F15d) |",
    "| `devis` | etablissement/devis | uuid (colonne demandée, point ouvert 15), numéro, statut, `date_validite`, `accepte_le`, `client_id` | entrées des devis ; documents d'une fiche à anonymiser (N4.6) | `tableau-de-bord.md:20` ; `catalogue.md:33` | `devis_a_suivre_idx`, demandé (F04) ; anonymisation devenue possible : `devis_client_en_cours_idx`, demandé (F15d) ; documents d'une fiche : `devis_client_idx`, demandé (F14b) |", N)
t = remplacer(t, "| `clients` | etablissement/clients | nom ; dernière activité, nombre de documents des particuliers inactifs depuis 3 ans |",
    "| `clients` | etablissement/clients | nom ; dernière activité, nombre de documents (factures et devis) des particuliers inactifs depuis 3 ans |", N)
t = remplacer(t, "| `transmissions_pdp` (Établissement) | societe/facture-electronique | rien : l'état d'une facture émise (rejetée, refusée, non transmise) se lit sur `factures.etat_transmission`, que tient etablissement/factures (ligne `factures` ci-dessus, F11) ; l'index `transmissions_pdp_a_suivre_idx` n'est plus demandé | — | `tableau-de-bord.md:64` | — |",
    "| `transmissions_pdp` (Établissement) | societe/facture-electronique | factures reçues à traiter seulement : direction reçue, statut « à traiter » que fixe sa partie ; jamais une facture émise, dont l'état (rejetée, refusée, non transmise) se lit sur `factures.etat_transmission` (ligne `factures` ci-dessus, F11), `transmissions_pdp_a_suivre_idx` n'étant plus demandé | entrée N12c des factures reçues à traiter | `ecrans.md:101` ; `tableau-de-bord.md:64` | celui de sa partie, avec L40 (non essayé) |", N)
t = remplacer(t, "| aucune table : point ouvert 13 ; `fins_exercice` proposée, deux dernières lignes (B21) |",
    "| aucune table : point ouvert 13 ; `fins_exercice` proposée, la ligne la plus récente de chacun des deux derniers exercices par `debut_exercice` (B21b), jamais les deux dernières lignes (B21) |", N)
ecrire(N, t)

# ---------------------------------------------------------------- annexe des données, suite
N = 'tableau-de-bord.donnees-2.md'
t = lire(N)
t = remplacer(t, "| `clotures_caisse_personnelles_derniere_idx`, `factures_vendeur_idx`, `paiements_vendeur_idx` (B05d) ; point ouvert 9 | qui tient une caisse ;",
    "| `clotures_caisse_personnelles_derniere_idx`, `factures_vendeur_idx`, `paiements_vendeur_idx` (B05d) ; vente ou encaissement après le dernier relevé, quel qu'en soit le jour (point ouvert 9) | qui tient une caisse ;", N)
lignes = t.split('\n')
i = [k for k, l in enumerate(lignes) if l.startswith('Essai sur une grappe PostgreSQL 18 en mémoire')]
if len(i) != 1:
    sys.exit('paragraphe de l essai introuvable')
lignes[i[0]] = (
    "Essai sur une grappe PostgreSQL 18 en mémoire, refait au tour 2 (`plan-parties/travail/tableau-de-bord-correction-2/tour2/` : `essai.sql`, "
    "construit par `faire_essai.py` depuis l'essai du tour 1, sortie `essai.sortie.txt`, résumé `essai.resume.txt`, lancement `lancer-essai.sh`, "
    "codes de sortie `essai.codes.txt` : psql 0, arrêt 0, espace 0, effacement 0, dossier effacé ; 81 lectures, dont 80 avec leur plan, aucun "
    "parcours complet, 30 refus attendus, chacun par la contrainte ou le déclencheur visé) : squelettes des tables lues d'après la fiche de leur "
    "partie (`factures.donnees*.md`) ou `cahier/2`, tables de totaux sans fiche d'après `vitesse-et-tables-de-totaux.md:22`–`35` ; 3 sociétés "
    "et 5 établissements (un d'un cabinet), plus 3 000 sociétés pour le volume des petites tables ; 415 340 documents (250 300 dans "
    "l'établissement lu), 199 200 paiements, 384 000 lignes d'achat, 35 000 produits, 92 000 clients, 36 000 bordereaux de détaxe (1 800 "
    "annulés), 26 fiches à l'anonymisation refusée et leurs 1 680 factures soldées, quatre ans de totaux ; tables proposées : 900 reprises "
    "d'un établissement (200 sans jour), 15 006 reprises de la société, 12 007 fins d'exercice (un exercice en cours raccourci) ; celles du "
    "point ouvert 14 en squelette, avec leur sécurité au niveau des lignes : dans l'établissement lu, 20 000 contrats de location, 72 000 "
    "préparations de modèles répétés, 20 000 contrats de dépôt et 8 désignations d'attestations (48 016 dans la base) ; chaque lecture "
    "`EXPLAIN (ANALYZE, BUFFERS)` sous le rôle de PILIQI (`NOBYPASSRLS`), sécurité au niveau des lignes et contexte de la session posés, sans "
    "`enable_seqscan`. Une lecture passe quand elle suit son index et ne lit que ce qu'elle montre, ou ce qui reste à faire ; « relit "
    "l'historique » est un échec. Le planificateur peut changer de plan d'un passage à l'autre (F15c, G05, G05c) : la conclusion se tire des "
    "tampons et des lignes lues, jamais d'un seul plan.")
t = '\n'.join(lignes)
lignes = t.split('\n')
i = [k for k, l in enumerate(lignes) if l.startswith('| `factures_a_encaisser_vendeur_idx ON factures')]
if len(i) != 1:
    sys.exit('ligne factures_a_encaisser_vendeur_idx introuvable')
del lignes[i[0]]
t = '\n'.join(lignes)
t = ligne_qui_commence(t, '| `factures_client_ouvertes_idx ON factures',
    "| `factures_client_ouvertes_idx ON factures (etablissement_id, client_id) WHERE restant_du > 0 OR statut = 'brouillon'` | etablissement/factures "
    "| facture due ou brouillon d'une fiche dont l'anonymisation a été refusée | passe (F15d : une recherche par fiche, 123 tampons) ; sans lui (F15c), "
    "le plan dépend du planificateur : `factures_client_idx` relit les factures soldées de chaque fiche (65 par fiche sur 26 fiches, 1 766 tampons au "
    "tour 1), ou un OU de `factures_tri_restant_du_idx` et `factures_brouillons_vendeur_idx` relit les 1 606 factures ouvertes de l'établissement "
    "(1 389 tampons au total, au tour 2 et chez le vérificateur) ; lu par une jointure, il rend les 1 307 factures ouvertes de l'établissement (F15b) |", N)
t = ligne_qui_commence(t, '| `devis_client_en_cours_idx ON devis',
    "| `devis_client_en_cours_idx ON devis (etablissement_id, client_id) WHERE statut IN ('brouillon', 'envoye')`, valeurs que fixe la partie "
    "| etablissement/devis | devis envoyé sans réponse ou brouillon d'une telle fiche | passe (F15d ; gardé même avec `devis_client_idx`, F15d bis) ; "
    "par `devis_a_suivre_idx`, 420 devis lus et écartés par la jointure (F15 : 70 par fiche, 6 fiches) ; sans index par client (F15c), les 80 devis "
    "de `devis_a_suivre_idx` repassés pour chaque fiche, 1 725 lignes écartées par la jointure |\n"
    "| `devis_client_idx ON devis (etablissement_id, client_id)` | etablissement/devis | documents d'une fiche à anonymiser (N4.6), avec "
    "`factures_client_idx` pour ses factures | passe (F14b : 50 fiches, en moyenne 84 factures et 12 devis par fiche, comptés sur les deux index sans lire les lignes, 555 tampons, 0,9 ms) |", N)
t = remplacer(t, "Index existants qui passent (fiche de leur partie ou `cahier/2`) : unicités des tables de totaux (B01 à B07, B15, G01 à G07), `factures_liste_idx`, `factures_vendeur_idx`, `factures_brouillons_idx`, `factures_brouillons_vendeur_idx`, `factures_a_encaisser_idx`,",
    "Index existants qui passent (fiche de leur partie ou `cahier/2`) : unicités des tables de totaux et `totaux_produits_jour_produit_idx` (B01 à B07, B15, G01 à G07), `factures_liste_idx`, `factures_vendeur_idx`, `factures_brouillons_idx`, `factures_brouillons_vendeur_idx`, `factures_a_encaisser_idx`, `factures_a_encaisser_vendeur_idx` (tenu par etablissement/factures, fiche `factures` : B13c, B13d ; sans lui, filtre sur les factures ouvertes de l'établissement, B13),", N)
t = remplacer(t, "Tables proposées (`reprises_totaux`, `fins_exercice`) : lectures B21, B22 et refus de leurs contraintes et déclencheurs essayés (partie 5 de l'essai) ;",
    "Tables proposées : `reprises_totaux` (B22 dernière issue, B22c écarts des 30 jours, 8 lignes par son index), `reprises_totaux_societe` (B22b), `fins_exercice` (B21b : 3 lignes lues pour deux exercices ; B21, les deux dernières lignes, rend deux fois l'exercice raccourci), et les refus de leurs contraintes et déclencheurs (partie 5 de l'essai : jour, unité, liste des tables, dossier, écart nul, ajout seul, exercice allongé ou saisi deux fois) ;", N)
t = remplacer(t, "les meilleurs produits lisent 108 700 lignes de `totaux_produits_jour` à l'ouverture (G05, 127 à 137 ms selon le passage) ; le classement des dix premiers par période en prend 0,65 à 1,3 s (0,65 et 0,84 s au dernier passage)",
    "les meilleurs produits lisent 108 700 lignes de `totaux_produits_jour` à l'ouverture (G05, 105 à 137 ms selon le passage) ; le classement des dix premiers par période en prend 0,65 à 1,3 s (0,74 et 1,13 s au tour 2)", N)
t = remplacer(t, "| Bornes de la période « Exercice » | fin de l'exercice en cours gardée (`caisse-et-clotures.md:95`) | point ouvert 13 (B21) |",
    "| Bornes de la période « Exercice » | début et fin de l'exercice en cours et du précédent (`caisse-et-clotures.md:95`) | point ouvert 13 (B21b) |", N)
t = remplacer(t, "| `EtatDesTotaux`, sur la trace de chaque reprise (L91) | `vitesse-et-tables-de-totaux.md:19` ; point ouvert 12 (B22) |",
    "| `EtatDesTotaux`, sur la trace de chaque reprise (L91) | `vitesse-et-tables-de-totaux.md:19` ; point ouvert 12 (B22, B22c ; société : B22b) |", N)
t = remplacer(t, "| `clients` ; documents du client | partiel des particuliers inactifs (F14) ; compte par `factures_client_idx` (F14) ; « cochées » dans le navigateur |",
    "| `clients` ; documents du client : ses factures (tickets et avoirs compris) et ses devis | partiel des particuliers inactifs (F14) ; compte des factures par `factures_client_idx` et des devis par `devis_client_idx`, demandé (F14b) ; « cochées » dans le navigateur |", N)
t = remplacer(t, "exercice finissant le 31/12 : pas de choix « Exercice »,",
    "exercice en cours raccourci par un changement légal : bornes de la dernière ligne, exercice précédent par son propre début (B21b) ; exercice finissant le 31/12 : pas de choix « Exercice »,", N)
t = remplacer(t, "trace des reprises (`reprises_totaux`, une fois créée) : reprise refaite sans écart ou à écart nul, établissement d'une autre société, nom de table hors forme, modification et effacement refusés par la base, reprise valide acceptée, ligne invisible hors de son établissement ;",
    "trace des reprises (`reprises_totaux`, une fois créée) : reprise refaite sans écart ou à écart nul, établissement d'une autre société, nom de table hors forme, table par jour sans jour, unité hors des centimes et du nombre, modification et effacement refusés par la base, reprise valide acceptée, avec ou sans jour selon la table, ligne invisible hors de son établissement ; trace de la société (`reprises_totaux_societe`) : table hors de sa liste, unité contraire à la table (octets pour la place des documents, minutes pour le temps, nombre pour le compte des factures), jour contraire à la table, dossier hors des lignes à lettrer ou d'un autre cabinet, écart nul, effacement refusés ; ligne invisible hors de sa société ;", N)
ecrire(N, t)
print('textes mis à jour')
