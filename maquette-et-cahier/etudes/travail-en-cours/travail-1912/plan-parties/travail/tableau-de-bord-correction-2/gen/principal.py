T = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2'
S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'
a = open(f'{T}/avant/tableau-de-bord.md', encoding='utf-8').read()
noms = open(f'{T}/gen/noms-partages.md', encoding='utf-8').read().rstrip('\n')
def sec(debut, fin):
    i = a.index(debut); j = a.index(fin) if fin else len(a)
    return a[i:j]
entete_paths = a[:a.index('# Tableau de bord')]
s1_2 = sec('## 1. Boutons', '## 3. Écrans')
s6 = sec('## 6. Code existant repris', '## 7. Tests')
s7 = sec('## 7. Tests', '## 8. Lot')
geste = sec('### Geste × rôle', '## 6. Code existant repris')
def rep(t, old, new, n=1):
    assert t.count(old) == n, (old[:90], t.count(old))
    return t.replace(old, new)

tete = """# Tableau de bord de l'établissement · établissement

Page d'arrivée du panneau d'un établissement (route `/app/{uuid}`) : « Bonjour », raccourcis, « Aujourd'hui », chiffre d'affaires, « À faire » et « À surveiller », dernières ventes, factures et retenues à encaisser, stock à surveiller, avoirs non utilisés, puis, avec « Chiffres clés », quatre chiffres clés et dix-neuf graphiques ; tout chiffre se lit dans une table de totaux, jamais dans les documents. La partie n'a aucune table dans le découpage ; elle tient aussi le socle des tables de totaux (L91) et les compteurs des listes (L92), que le découpage lui donne.

À lire aussi : `commun/a-faire.md` (règles de l'« À faire », des raccourcis et des blocs du haut, `tableau-de-bord.md:13`–`66`), `commun/vitesse-et-tables-de-totaux.md`, `commun/isolation.md`, `commun/isolation-cabinets.md` (questions du comptable), `commun/isolation-espace-de-la-societe.md` (forme agrégée des chiffres, meilleurs clients), `commun/demandes-repetees.md` (jeton de W2), `commun/developpement-et-securite.md`, `commun/ecrans-et-gestes.md`, `commun/emails-audit-et-fichiers.md`, `commun/conservation.md`, `commun/outillage.md`, `commun/organisation.md`, `commun/fichiers-recus-et-place.md` (entrée des factures reçues à traiter), `commun/fonctions-de-la-societe.md` (garde commune des fonctions de chaque bloc), `commun/ce-que-voit-un-cabinet.md` (établissement d'un cabinet : « Honoraires », jamais de caisse).

Annexes : `tableau-de-bord.ecrans.md` (conventions, catalogue des gestes, écarts de la maquette, écrans C21b.1 à E23.9 et leurs boutons), `tableau-de-bord.ecrans-2.md` (écrans E3.8 à N9.8 et leurs boutons), `tableau-de-bord.donnees.md` (portée, blocs et leurs sources, fonction × bloc, rôle × bloc, chiffres clés et graphiques, tables lues), `tableau-de-bord.donnees-2.md` (entrées de l'« À faire », index à demander et essai SQL, champs des écrans) ; à côté, `tableau-de-bord.tables-proposees.json` (tables et colonnes qui manquent) et `tableau-de-bord.noms.tsv` (noms partagés, signature, lot, état).

"""

s3 = """## 3. Écrans

### Écrans de la partie

25 écrans, 41 pages, chacune `en-cours/images-module-NN/<page>.html` avec son image `<page>-clair-1280.webp` à côté (dossier, pages, qui les voit, leurs états et leurs écarts de la maquette, écran par écran : `tableau-de-bord.ecrans.md` et `tableau-de-bord.ecrans-2.md`) :

- tableau de bord : E11.1 (responsable ; propriétaire sans « Je vends moi-même ici »), E11.2 (vendeur), N6.15 (responsable), N9.8 (`images-module-09-exemples`, propriétaire qui ne vend pas, « Chantiers »), N7.5 (observateur, deux pages), N26.1 (établissement d'un cabinet), F11.1, F11.2, F11.3, F11.10, F12.14 ;
- états de l'« À faire » : C21b.1, E3.8, E4.1, E5.11, E7.9, E8.10 (chantiers, hébergement, location), E9.8, E12.6, E15.6, E19.5 (trois pages), E22.9 (administrateur de tous les établissements), E23.9 (propriétaire, responsable) ;
- pages ouvertes de l'« À faire », sans entrée de menu : N15.5 « Questions de votre comptable », N7.5 « Preuves et visas à suivre » (quatre groupes ; lecture seule d'une société suspendue, où les preuves se notent encore ; rien à suivre) ;
- fenêtre N4.6 « Fiches à anonymiser » (avec des fiches ; vide).

États de toute la page : premier jour sans vente (zéros, « Aucune vente aujourd'hui ») ; vendeur sans encaissement (pas de factures à encaisser) ; totaux refaits cette nuit (message de 30 jours) ; reprise des totaux en échec : « Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés. », jusqu'à la reprise réussie (`vitesse-et-tables-de-totaux.md:19` ; trace : point ouvert 12) ; société en lecture seule (les liens s'ouvrent, chaque geste suit sa garde) ; sans « Chiffres clés » (aucun chiffre clé ni graphique, hors l'établissement d'un cabinet : point ouvert 2).

Chaque écart de la maquette (image contraire à une règle) est écrit dans l'annexe des écrans à côté de son geste ou de son écran : le code suit la règle et l'image est à refaire accepter (protocole, point 8).

### Blocs, fonctions et gestes

- Chaque bloc, qui le voit, sa fonction, sa source et sa lecture : `tableau-de-bord.donnees.md`, « Blocs » ; ce que change chaque fonction prise : même annexe, « Fonction × bloc ». Un bloc soumis à une fonction appelle la garde commune de `societe/fonctions-et-options`, jamais une copie de sa condition (`abonnements-formules.md:55`).
- Gestes (A affichage, L lecture, W écriture, N navigation, X bouton d'une autre partie) : `tableau-de-bord.ecrans.md`, « Catalogue des gestes » (ce que fait chacun, droit, écriture, jeton, journal d'audit), puis chaque bouton de chaque écran sous son geste, dans les deux annexes des écrans (552 du relevé, 373 dessinés hors du relevé). Un bouton ne se montre que si le serveur accepterait son geste (`ecrans.md`, « Un bouton suit la garde de son geste »). Seul W2 porte un jeton unique (`demandes-repetees.md:30`) et une ligne au journal d'audit.

"""

s4 = """## 4. Données

Tables lues, colonnes, lectures, index, sources des entrées de l'« À faire », champs des écrans et essai SQL : `tableau-de-bord.donnees.md` et `tableau-de-bord.donnees-2.md`.

### Tables de la partie

Aucune dans le découpage : la partie, L91 et L92 compris, ne crée ni ne change aucune table du découpage, aucune migration, aucun modèle de données (chaque table de totaux naît dans le lot de son premier écrivain), donc aucune fiche. Ce qui manque est proposé dans `tableau-de-bord.tables-proposees.json`, huit entrées : `reprises_totaux` (établissement) et `reprises_totaux_societe` (société), trace des reprises que la partie tiendrait en L91 (point ouvert 12) ; `fins_exercice` à etablissement/clotures-de-caisse (point ouvert 13) ; `etats_preuve_facture` à etablissement/factures ; quatre colonnes (`questions_pieces.etablissement_id`, `clients.anonymisation_refusee_le`, `remboursements_signales.echec_le`, `devis.uuid`) (point ouvert 15). Chaque lecture de la partie, et ces tables avec leurs contraintes, sont essayées sur PostgreSQL 18 : `tableau-de-bord.donnees-2.md`, « Index à demander et essai ».

### Tables d'autres parties

Lues, chacune dans la portée de la session (`EtablissementScope`, ou `SocieteScope` pour une table de la société), par le lecteur de sa partie, aucune hors portée : les tables de totaux et `TvaDeLaPeriode` (forme agrégée, `vitesse-et-tables-de-totaux.md:94`), `etablissements`, `societes`, `regimes_tva_societe`, `fonctions_societe` (par la garde), `affectations`, `autorisations_affectations`, `preferences_tableau_de_bord`, `factures` (dont `etat_transmission`, au lieu de `transmissions_pdp`, qui n'est plus lue), `paiements`, `devis`, `produits`, `fiches_stock`, `clients`, `fournisseurs`, `factures_achat`, `lignes_achat`, `clotures_caisse_personnelles`, `preuves_operation`, `etats_preuve_facture` (proposée), `bordereaux_detaxe`, `visas_detaxe`, `annulations_bordereau_detaxe`, `remboursements_signales`, `paiements_en_ligne`, `demandes_personnes` ; `questions_pieces`, table du lien, par la seule lecture de `isolation-cabinets.md:82`–`83`. Écrites : `preferences_tableau_de_bord` par l'action de societe/tableau-de-bord (W1) ; `clients` par l'action d'etablissement/clients (W2).

### Noms partagés

""" + noms + """

Signature, partie, lot et état de chacun : `tableau-de-bord.noms.tsv` ; seul `RegistreDesTotaux` est déjà au registre, les autres y sont demandés (point ouvert 17).

### Champs des écrans

Chaque donnée affichée, sa source et son index ou son calcul : `tableau-de-bord.donnees-2.md`, « Champs des écrans ». Les compteurs des filtres d'urgence filtrent dans le navigateur ce qui est chargé (`tableau-de-bord.md:32`).

"""

s5 = """## 5. Droits

- Route : un compte affecté à l'établissement de la session, ou, dans celui d'un cabinet, le membre qui y a une autorisation ; l'établissement d'un autre, de la portée ou non, ou absent : « Page introuvable. », sans rien de l'établissement demandé (`ecrans.md:73`) ; compte d'un cabinet lié, expert-comptable déclaré : « Page introuvable. ».
- Chaque bloc suit la garde de ce qu'il montre ; chaque bouton, la garde de son geste, décidée par la fonction de l'écran que le test appelle, jamais une copie de la condition. Sans le droit, le bloc ou le bouton est absent, sans message ni place vide.
- Chaque bloc pour chaque rôle : `tableau-de-bord.donnees.md`, « Rôle × bloc ».

"""
g = geste
g = rep(g, "| propriétaire ; membre : case (point ouvert 6) |", "| propriétaire ; membre : case (point ouvert 2) |")
g = rep(g, "| non (point ouvert 20) | non |", "| non (écart de la maquette, E22.9) | non |")
g = rep(g, "| case (point ouvert 28) |", "| case (point ouvert 7) |")
g = rep(g, "| vente refusée (point ouvert 21) |", "| vente refusée (écarts de la maquette, E11.1 et N9.8) |")
g = rep(g, "(hors cabinet, point ouvert 6)", "(hors cabinet, point ouvert 2)")
g = rep(g, "l'estimation de ses seuls documents (point ouvert 23).", "l'estimation de ses seuls documents (point ouvert 6).")
open(f'{T}/gen/geste-role.md', 'w', encoding='utf-8').write(g.replace('### Geste × rôle', '## Geste × rôle', 1).rstrip('\n') + '\n')
s5 += "- Chaque geste pour chaque rôle (propriétaire avec et sans « Je vends moi-même ici », administrateurs, responsable, vendeur, observateur, cabinet) : `tableau-de-bord.ecrans.md`, « Geste × rôle », avec les règles des graphiques, de la TVA et de l'isolation qui le suivent.\n\n"

t7 = s7
t7 = rep(t7, "avec l'entrée des factures reçues (point ouvert 28).", "avec l'entrée des factures reçues (point ouvert 7).")
t7 = rep(t7, "seul l'écart des prix lit des lignes, par son index ;", "seul l'écart des prix lit des lignes, celles des achats validés de la période lues par leur clé (G09b), jamais par une jointure ;")
t7 = rep(t7, "- N15.5 :", """- Lectures (plan de la base, sur un jeu de données de plusieurs années) : chaque lecture suit l'index que lui donne l'essai (`tableau-de-bord.donnees-2.md`) et ne relit ni les lignes soldées ni l'historique : caisse ouverte sous la forme B05d (date comparée sans `coalesce`, cas sans relevé à part), jamais `DISTINCT ON` ; dernières ventes avec `date_emission IS NOT NULL` ; lignes à encaisser et avoirs par leurs partiels non soldés ; stock à surveiller répétant tout le prédicat de son index ; demandes d'une personne par le partiel des ouvertes ; questions du comptable sans le lien, par l'index de la règle.
- N15.5 :""")
t7 = rep(t7, "concurrence : deux gestes de même clé en même temps, somme des deux.", "concurrence : deux gestes de même clé en même temps, somme des deux ; trace des reprises (`reprises_totaux`, une fois créée) : reprise refaite sans écart ou à écart nul, établissement d'une autre société, nom de table hors forme, modification et effacement refusés par la base, reprise valide acceptée, ligne invisible hors de son établissement ; `EtatDesTotaux` : message les jours 1 à 30 après la reprise, « Contrôle échoué » tant que la dernière issue est un échec.")

# tests des données, des totaux et des lectures : vers l'annexe donnees-2
lignes = t7.split('\n')
partir = ('- Période des graphiques', '- Limites des montants', '- Totaux :', '- Lectures (plan de la base', '- L91 :', '- L92 :')
gardees, parties = [], []
for l in lignes:
    (parties if l.startswith(partir) else gardees).append(l)
assert len(parties) == 6, len(parties)
open(f'{T}/gen/tests-donnees.md', 'w', encoding='utf-8').write('## Tests des périodes, des montants, des totaux et des lectures\n\nSuite de `tableau-de-bord.md`, section 7 (même protocole : aucun test ne se lance sur la machine, la CI les passe tous).\n\n' + '\n'.join(parties) + '\n')
i = gardees.index('- Garde commune : chaque bloc avec chaque fonction prise et non prise, et à la limite d\'une période (dernier jour pris, premier jour retiré).')
gardees.insert(i + 1, "- Périodes des graphiques, limites des montants, totaux, plan de chaque lecture, socle des totaux (L91) et compteurs des listes (L92) : `tableau-de-bord.donnees-2.md`, « Tests des périodes, des montants, des totaux et des lectures ».")
t7 = '\n'.join(gardees)

s8 = """## 8. Lot

- L91 (avant L92, après L12) : le contrat `TableDeTotaux` (table d'établissement, ou de la société pour les exceptions de `vitesse-et-tables-de-totaux.md:18`), son écriture `INSERT … ON CONFLICT … DO UPDATE` qui ajoute, dans la transaction du geste, depuis les montants enregistrés ; la lecture d'une période qui additionne les jours ; le registre `RegistreDesTotaux` (documents sources et requête qui recompte, de chaque table) ; `app:verifier-totaux`, chaque nuit hors de 2 h à 3 h (Paris), une portée à la fois, filtrée par établissement (et par société) : recompte, refait sous verrou un total en écart sans recalculer de TVA, revérifie, message de 30 jours, « Contrôle échoué » et reprise chaque nuit, journal du système, trace dans `reprises_totaux` lue par `EtatDesTotaux` (point ouvert 12) ; `vitesse-et-tables-de-totaux.md:19` l'emporte sur `cahier/5`, L91, « sans jamais corriger le total en silence » : le total se refait la nuit, avec le message de 30 jours ; `app:verifier-isolation` reconnaît chaque table du registre. Dépend de L02, L03, L05, L08.
- L92 (après L91) : le composant de liste (tuiles qui suivent la période, onglet actif, pied « de 1 à 25 sur N », total ; une tuile n'est choisie que si rien d'autre ne filtre), le compte par la base sur les index de la liste, une requête par compteur, jamais en chargeant les lignes ; codé sur les listes de L04, L11, L12 et le journal d'audit ; chaque lot suivant le pose sur ses listes (`ecrans.md`, « Compteurs d'une liste »). Dépend de L06, L91.
- L29 (avec societe/tableau-de-bord) : la page, ses blocs, l'assemblage de l'« À faire » et ses filtres, les entrées des lots déjà faits, les chiffres clés et les graphiques sur les tables de totaux déjà là, W1. `cahier/5`, L29, dit « changer la période ou l'établissement : appel au serveur » : la règle l'emporte (`tableau-de-bord.md:87`, `ecrans.md:28`), tout se fait dans le navigateur et les tests la suivent. Dépend de L19, L24, L25, L27, de L90 (garde commune des fonctions), de L91, de L92. Ordre : … L12, L91, L92, L13 … L28, L29, L30 ….
- Arrivent avec le lot de leur source, ses tests compris : chiffre clé et graphique de la TVA avec L35 (`TvaDeLaPeriode`) ; N4.6 et W2 avec L80 ; N15.5 avec L52 ; N7.5 en L29, que `cahier/5` ne nomme pas, les preuves naissant en L21 (etablissement/factures), avant L29 ; les autres entrées avec le lot que donne le tableau des entrées de `tableau-de-bord.donnees-2.md`.
- Fait : CI verte.

"""

s9 = """## 9. Points ouverts

Questions à l'éditeur, chacune avec son option a, appliquée en attendant, et trous, chacun avec sa proposition. Les écarts de la maquette sont dans les annexes des écrans, à côté de leur geste ou de leur écran ; ce que la règle tranche contre `cahier/5` est en section 8.

1. Question : TVA dans les graphiques : `abonnements-formules.md:44` la cache sans « TVA en temps réel », `:24` met les graphiques dans « Chiffres clés ». Option a, appliquée : chiffre clé et graphique de la TVA avec les deux fonctions ; (b) avec « Chiffres clés » seule.
2. Question : établissement d'un cabinet : `abonnements-formules.md:27` met le cabinet hors du forfait et des fonctions, son abonnement suivant une page dédiée qui ne dit pas encore ce qu'il prend. Option a, appliquée : chiffres clés et graphiques montrés sans « Chiffres clés », limités à ses factures, avoirs et paiements (`cabinets.md:102`), au propriétaire et au membre coché ; (b) attendre la page de l'abonnement du cabinet.
3. Question : `vitesse-et-tables-de-totaux.md:89` : « aucun écran d'un établissement ne lit l'abonnement ». Option a, appliquée : la garde commune des fonctions n'est pas une lecture de l'abonnement ; l'écran n'appelle qu'elle.
4. Question : compte Stripe à reconnecter : la règle le met dans l'établissement ou dans l'espace de la société (`tableau-de-bord.md:58`) ; le propriétaire seul reconnecte, dans « Intégrations » de l'espace de la société (`integrations-et-paiement-en-ligne.md:23`, `:27`), que le panneau n'ouvre pas. Option a, appliquée : à l'« À faire » de l'espace de la société seulement ; « Reconnecter » d'E23.9 ne se code pas.
5. Question : graphiques « Achats » et « Meilleurs fournisseurs » d'un établissement sans « Revente d'articles », où la base refuse tout achat (`activites-et-limites.md:44`) : la règle ne cache que le chiffre clé (`tableau-de-bord.md:71`) et l'écart (`:81`). Option a, appliquée : proposés, à zéro, comme le dit la règle ; (b) ne pas les proposer.
6. Question : TVA dans le panneau d'une société à plusieurs établissements : la CA3, la période et le report sont de toute la société (`tableau-de-bord.md:72`, `:85`). Option a, appliquée : estimation des seuls documents de l'établissement, dite « estimation », sans période, report ni CA3 ; société à un seul établissement : la règle entière ; `TvaDeLaPeriode` filtrée par établissement, demandée à societe/tva (point 17).
7. Question : factures reçues à traiter dans l'établissement d'un cabinet : `cabinets.md:101` et `ecrans.md:101` lui gardent l'onglet « Reçues », `cabinets.md:102` dit que son tableau de bord ne compte que factures, avoirs et paiements ; N26.1 n'en dessine pas. Option a, appliquée : l'entrée se montre, à qui voit ses factures reçues, `:102` ne visant que ce qui se compte ; (b) jamais dans son tableau de bord.
8. Trou : N4.6 « Garder » : aucune règle ni colonne de `clients`. Proposition : bouton non codé jusqu'à une règle de `catalogue.md` ; puis colonne datée tenue par etablissement/clients, avec jeton et journal d'audit.
9. Trou : « État des caisses », « N caisses encore ouvertes » : aucune table ne dit qu'une caisse personnelle est ouverte, et un total du jour ne dit pas l'heure du relevé. Proposition : ouverte quand le vendeur a une vente ou un encaissement après son dernier relevé, lu pour chaque vendeur affecté sous la forme B05d de l'essai (dernier relevé par `clotures_caisse_personnelles_derniere_idx`, puis une vente par `factures_vendeur_idx` ou un encaissement par `paiements_vendeur_idx`, à demander à etablissement/paiements) ; lecteur `CaissesOuvertes` à confirmer avec etablissement/les-caisses.
10. Trou : index à demander, chacun essayé sur PostgreSQL 18 avec son résultat et les formes de lecture à éviter (`tableau-de-bord.donnees-2.md`, « Index à demander et essai »). Proposition : chaque partie propriétaire crée le sien dans son lot ; jusque-là l'entrée qui le lit ne se code pas.
11. Trou : `paths` qui recoupent : `app/Domain/TableauDeBord/**` ceux de societe/tableau-de-bord ; le composant de L92 sous `app/Filament/Concerns/**`, à commun/coquille-des-ecrans. Proposition : les `paths` actuels restent ; au prochain découpage, ce fichier ne garde que ses noms (`*Etablissement*`, `TableDeTotaux`, `RegistreDesTotaux`, `VerifierTotaux`, `CompteursDesListes`, `EtatDesTotaux`) ; (b) L92 à commun/coquille-des-ecrans.
12. Trou : trace d'une reprise des totaux (message de 30 jours, « Contrôle échoué ») : aucune table ne la garde (etablissement/factures la laisse ouverte). Proposition : `reprises_totaux`, table d'établissement tenue par L91 (établissement, table de totaux, jour, issue, écart, date ; ajout seul), lue par (etablissement_id, table_totaux, created_at DESC), et `reprises_totaux_societe` pour les totaux de la société (`vitesse-et-tables-de-totaux.md:18`), à ajouter au découpage (`tableau-de-bord.tables-proposees.json` ; essai B22 et refus de la partie 5) ; message et état ne se codent qu'avec elles.
13. Trou : fin de l'exercice en cours (bornes de la période « Exercice ») : aucune table de `cahier/2` ne garde la date de `caisse-et-clotures.md:95`, `societes.mois_fin_exercice` ne suffisant pas (`tableau-de-bord.md:76`). Proposition : `fins_exercice`, table de la société tenue par etablissement/clotures-de-caisse (ajout seul, dernier jour d'un mois), lue par sa fonction, les deux dernières lignes (essai B21) ; sans elle, pas de choix « Exercice ».
14. Trou : sources sans table connue : taxe de séjour (etablissement/taxe-de-sejour), attestations d'assurance (attestations-d-assurance), dépôts de garantie (contrats-de-location), modèles répétés (factures), dépôts-vente échus (livre-de-police), aucune dans `cahier/2` ni dans le découpage. Proposition : chaque entrée vient avec la table de sa partie ; jusque-là elle ne se code pas.
15. Trou : tables et colonnes que lisent des entrées et que ni `cahier/2` ni le découpage ne donnent : `etats_preuve_facture` (etablissement/factures, `territoires-et-ventes-hors-de-france.md:97`), `questions_pieces.etablissement_id` (cabinet/ventes-et-achats, `vitesse-et-tables-de-totaux.md:45`), `clients.anonymisation_refusee_le` (etablissement/clients, `tableau-de-bord.md:57`), `remboursements_signales.echec_le` (etablissement/paiement-en-ligne, `:58`), `devis.uuid` (etablissement/devis, `tables-de-la-base.md:60`). Proposition : chacune demandée à sa partie (`tableau-de-bord.tables-proposees.json`, essais F04, F08b, F09, F12, F15) ; l'entrée qui la lit ne se code qu'avec elle.
16. Trou : volume des meilleurs produits et des meilleurs clients : à l'ouverture, `totaux_produits_jour` rend 108 700 lignes (G05, 127 ms) et le classement des dix premiers de chaque période en SQL prend 0,65 à 1,3 s sur un établissement de 20 000 produits vendus rarement (G05b, G05c). Proposition : le lecteur rend les dix premiers de chaque période proposée, pas les lignes du jour ; mesure refaite en L29 ; au-delà, une table de totaux par mois et par produit (et par client) demandée à etablissement/factures.
17. Trou : 25 des 26 noms de « Noms partagés » (section 4) manquent au registre `donnees/noms-partages.tsv` ; chacun y est demandé à sa partie propriétaire, nommée sur sa ligne, avec la signature de `tableau-de-bord.noms.tsv` : les quatre que fournit cette partie, `TvaDeLaPeriode` (societe/tva), les neuf tables de totaux lues, et les lecteurs et actions d'autres parties (« nom à confirmer »). `RegistreDesTotaux` y est, mais etablissement/factures en fait l'écrivain : ici il ne fait que lister et recompter, l'écriture étant `TableDeTotaux::ajouter`, appelée par l'action du geste. Proposition : chaque nom inscrit au registre, « demandé », chaque partie propriétaire fixant le nom des siens.
"""

texte = entete_paths + tete + s1_2 + s3 + s4 + s5 + s6 + t7 + s8 + s9
open(f'{S}/tableau-de-bord.md', 'w', encoding='utf-8').write(texte)
print('principal brut', len(texte))
