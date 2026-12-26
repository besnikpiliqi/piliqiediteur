# Tour 2, dernière passe après relecture : nombres de F15c, tables nommées au point 14, signatures, compte rendu.
import json
import pathlib
import sys

S = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement')


def rem(nom, paires):
    p = S / nom
    t = p.read_text(encoding='utf-8')
    for a, b in paires:
        if t.count(a) != 1:
            sys.exit(f'{nom} : {t.count(a)} fois : {a[:80]!r}')
        t = t.replace(a, b)
    p.write_text(t, encoding='utf-8')


rem('tableau-de-bord.md', [
    ("14. Trou : sources sans table connue : taxe de séjour (etablissement/taxe-de-sejour), attestations d'assurance (societe/identite), dépôts de garantie (contrats-de-location), modèles répétés (factures), dépôts-vente échus (livre-de-police), opposition à une retenue (chantiers), réception d'une rétractation (devis), aucune dans `cahier/2` ni dans le découpage.",
     "14. Trou : sources sans table connue, aucune dans `cahier/2` ni dans le découpage : taxe de séjour (`periodes_taxe_sejour`, `reversements_taxe_sejour`), attestations d'assurance (`attestations_assurance`, `attestations_assurance_etablissements`), dépôts de garantie (`contrats_location`, `depots_garantie`), modèles répétés (`preparations_modele_repete`), dépôts-vente échus (`contrats_depot`, `rachats.nature`), opposition à une retenue (`oppositions_retenue`), réception d'une rétractation (`devis.retractation_recue_le`, `devis.retractation_piece`)."),
    ("avec la signature de `tableau-de-bord.noms.tsv` : les quatre que fournit cette partie, `TvaDeLaPeriode` (societe/tva), les neuf tables de totaux lues, les lecteurs que fixe etablissement/factures (`LireLesTotauxDesVentes`, `DernieresVentes`, `FacturesAEncaisser`, `PreuvesEtVisasASuivre`) et les autres lecteurs et actions (« nom à confirmer »).",
     "avec la signature de `tableau-de-bord.noms.tsv`, celle de etablissement/factures pour les siens, « nom à confirmer » pour un nom que sa partie n'a pas fixé."),
])

rem('tableau-de-bord.donnees-2.md', [
    ("`factures_client_idx` relit les factures soldées de chaque fiche (65 par fiche sur 26 fiches, 1 766 tampons au tour 1), ou un OU de `factures_tri_restant_du_idx` et `factures_brouillons_vendeur_idx` relit les 1 606 factures ouvertes de l'établissement (1 389 tampons au total, au tour 2 et chez le vérificateur) ; lu par une jointure, il rend les 1 307 factures ouvertes de l'établissement (F15b) |",
     "`factures_client_idx` relit les factures soldées de chaque fiche (65 par fiche sur 26 fiches, 1 781 tampons au total au tour 1), ou un OU de `factures_tri_restant_du_idx` et `factures_brouillons_vendeur_idx` relit les 1 606 factures ouvertes de l'établissement (1 389 tampons au total, au tour 2 et chez le vérificateur) ; lu par une jointure de fusion (F15b), il ne parcourt que 1 307 de ses 1 606 entrées, jusqu'à la dernière fiche refusée, 24 tampons en tout |"),
])

F = S / 'tableau-de-bord.tables-proposees.json'
d = json.loads(F.read_text(encoding='utf-8'))
n = 0
for e in d:
    if e['table'] == 'clients' and e.get('colonne_seule'):
        a = "par factures_client_idx et devis_a_suivre_idx (F15c), 1 389 à 1 766 tampons selon le plan."
        assert e['raison'].count(a) == 1
        e['raison'] = e['raison'].replace(a, "sans ces deux index (F15c), 1 389 à 1 781 tampons au total selon le plan que choisit le planificateur (factures soldées relues par factures_client_idx, ou factures ouvertes de l'établissement relues par factures_tri_restant_du_idx et factures_brouillons_vendeur_idx ; devis repassés par devis_a_suivre_idx).")
        n += 1
    if e['table'] == 'reprises_totaux_societe':
        a = "dossier hors des lignes à lettrer ou d'un autre cabinet, écart nul, effacement."
        assert e['raison'].count(a) == 1
        e['raison'] = e['raison'].replace(a, "dossier hors des lignes à lettrer, dossier absent des dossiers de la société (clé composée), écart nul, effacement.")
        n += 1
assert n == 2
F.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

T = S / 'tableau-de-bord.noms.tsv'
lignes = T.read_text(encoding='utf-8').rstrip('\n').split('\n')
m = 0
for i, l in enumerate(lignes):
    c = l.split('\t')
    if c[0] == 'FichesAAnonymiser':
        a = "particuliers inactifs depuis 3 ans, page de 50, avec le nombre de leurs documents (N4.6)"
        assert c[2].count(a) == 1
        c[2] = c[2].replace(a, "particuliers inactifs depuis 3 ans, page de 50, avec le nombre de leurs documents : factures (tickets et avoirs compris) par factures_client_idx et devis par devis_client_idx (N4.6, essai F14b)")
        m += 1
    if c[0] == 'EtatDesTotaux':
        a = "d'après reprises_totaux ou reprises_totaux_societe"
        assert c[2].count(a) == 1
        c[2] = c[2].replace(a, "écart dans l'unité de la trace (centimes, nombre, octets ou minutes), d'après reprises_totaux ou reprises_totaux_societe, par leur index (portée, table, created_at DESC)")
        m += 1
    lignes[i] = '\t'.join(c)
assert m == 2
T.write_text('\n'.join(lignes) + '\n', encoding='utf-8')

rem('tableau-de-bord.corrections-3.md', [
    ("`:31` est rendu au point 2 (`tableau-de-bord.md`, section 9), à `tableau-de-bord.donnees.md` (« Fonction × bloc », « Chiffres clés et graphiques », ligne « établissement d'un cabinet » de la portée)",
     "`:31` est rendu au point 2 (`tableau-de-bord.md`, section 9) et à `tableau-de-bord.donnees.md`, lignes 20 (« Blocs »), 35 (« Rôle × bloc ») et 50 (« Fonction × bloc »)"),
    ("`factures_client_idx` (65 factures soldées relues par fiche sur 26 fiches, 1 766 tampons au tour 1)",
     "`factures_client_idx` (65 factures soldées relues par fiche sur 26 fiches, 1 781 tampons au total au tour 1)"),
    ("La conclusion se tire des tampons : 123 avec les deux index demandés (F15d), phrase ajoutée au paragraphe de l'essai.",
     "La conclusion se tire des tampons : 123 avec les deux index demandés (F15d), phrase ajoutée au paragraphe de l'essai. Les 1 307 entrées de F15b sont celles que la jointure de fusion parcourt, jusqu'à la dernière fiche refusée, sur les 1 606 factures ouvertes : dit sur la même ligne."),
    ("123 tampons contre 1 389 à 1 766)", "123 tampons contre 1 389 à 1 781 au total)"),
    ("Contrôle par script : chaque extrait",
     "La raison de `reprises_totaux_societe` ne nomme que les refus essayés. Le niveau « Lien (société cliente) » ne sert pas à la fusion pour une colonne seule (`fusionner_propositions.py` ne lit le niveau que d'une table nouvelle). Contrôle par script : chaque extrait"),
    ("et deux redites", "et deux redites"),
] if False else [
    ("`:31` est rendu au point 2 (`tableau-de-bord.md`, section 9), à `tableau-de-bord.donnees.md` (« Fonction × bloc », « Chiffres clés et graphiques », ligne « établissement d'un cabinet » de la portée)",
     "`:31` est rendu au point 2 (`tableau-de-bord.md`, section 9) et à `tableau-de-bord.donnees.md`, lignes 20 (« Blocs »), 35 (« Rôle × bloc ») et 50 (« Fonction × bloc »)"),
    ("`factures_client_idx` (65 factures soldées relues par fiche sur 26 fiches, 1 766 tampons au tour 1)",
     "`factures_client_idx` (65 factures soldées relues par fiche sur 26 fiches, 1 781 tampons au total au tour 1)"),
    ("La conclusion se tire des tampons : 123 avec les deux index demandés (F15d), phrase ajoutée au paragraphe de l'essai.",
     "La conclusion se tire des tampons : 123 avec les deux index demandés (F15d), phrase ajoutée au paragraphe de l'essai. Les 1 307 entrées de F15b sont celles que la jointure de fusion parcourt, jusqu'à la dernière fiche refusée, sur les 1 606 factures ouvertes : dit sur la même ligne."),
    ("123 tampons contre 1 389 à 1 766)", "123 tampons contre 1 389 à 1 781 au total)"),
    ("Contrôle par script : chaque extrait",
     "La raison de `reprises_totaux_societe` ne nomme que les refus essayés. Le niveau « Lien (société cliente) » ne sert pas à la fusion pour une colonne seule (`fusionner_propositions.py` ne lit le niveau que d'une table nouvelle). Contrôle par script : chaque extrait"),
    ("l'énumération des dix-neuf tables proposées de la section 4 devient un renvoi au JSON et aux points 12 à 15, où chacune est déjà nommée,",
     "l'énumération des dix-neuf tables proposées de la section 4 devient un renvoi au JSON et aux points 12 à 15, où chacune est nommée (le point 14 nomme maintenant ses tables au lieu de leurs parties, contrôlé par script ; le point 17 renvoie aux signatures du TSV au lieu de les énumérer),"),
    ("Les décisions de l'éditeur relayées pour ce tour (cabinet gratuit tant qu'au moins un client lié est abonné, commission de 0,20 € HT par paiement Stripe montrée dans l'espace de l'éditeur, paiement par lien compris au forfait ; W29 : le propriétaire vend par défaut)",
     "Les décisions de l'éditeur relayées pour ce tour (cabinet gratuit, condition exacte à fixer dans les règles ; commission de 0,20 € HT par paiement Stripe montrée dans l'espace de l'éditeur ; paiement par lien compris au forfait ; W29 : le propriétaire vend par défaut)"),
    ("4. Noms partagés : la sous-section", "4. Noms partagés : `FichesAAnonymiser` (factures et devis comptés) et `EtatDesTotaux` (deux traces, unité de l'écart) ont leur signature mise à jour ; la sous-section"),
])
print('fait')
