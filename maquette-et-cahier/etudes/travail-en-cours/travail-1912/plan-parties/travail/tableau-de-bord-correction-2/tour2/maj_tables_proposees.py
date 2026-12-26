# Tour 2 : tableau-de-bord.tables-proposees.json
#  - « colonnes » devient une chaîne (format de la tâche et des autres parties ; fusionner_propositions.py l'écrit dans un TSV) ;
#  - types : `text` avec contrainte nommée (tables-de-la-base.md:80), jamais varchar ;
#  - reprises_totaux, reprises_totaux_societe, fins_exercice : colonnes et raisons de l'essai du tour 2 ;
#  - etats_preuve_facture (point 2 de factures), questions_pieces (niveau du découpage), clients (F15d) ;
#  - doubles avec etablissement/factures déclarés dans la raison.
# Puis contrôle : chaque extrait mot pour mot dans sa ligne, chaque partie propriétaire connue, chaque table de colonne connue.
import json
import pathlib
import re
import sys

P = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties')
F = P / 'sortie/etablissement/tableau-de-bord.tables-proposees.json'
REGLES = pathlib.Path('/home/user/piliqiediteur/.claude/rules')
d = json.loads(F.read_text(encoding='utf-8'))


def texte_type(item):
    # varchar(n) -> text ; un état garde sa liste (CHECK IN) ; un texte libre prend une contrainte nommée de longueur
    m = re.search(r'varchar\((\d+)\)', item)
    if not m:
        return item
    n = m.group(1)
    item = item.replace(m.group(0), 'text')
    if 'CHECK IN' not in item:
        item += f', longueur ≤ {n} par une contrainte nommée'
    return item


par_table = {}
for e in d:
    cols = e['colonnes']
    if isinstance(cols, list):
        cols = [texte_type(c) for c in cols]
    else:
        cols = [texte_type(c) for c in cols.split(' ; ')]
    e['colonnes'] = cols
    par_table.setdefault(e['table'], []).append(e)


def une(table, colonne_seule=False):
    x = [e for e in par_table[table] if bool(e.get('colonne_seule')) == colonne_seule]
    if len(x) != 1:
        sys.exit(f'{table} : {len(x)} entrées')
    return x[0]


e = une('reprises_totaux')
e['colonnes'] = [
    "id bigint GENERATED ALWAYS AS IDENTITY",
    "societe_id bigint NOT NULL",
    "etablissement_id bigint NOT NULL, clé composée reprises_totaux_etablissement_fk (societe_id, etablissement_id) vers etablissements (societe_id, id) ON DELETE RESTRICT",
    "table_totaux text NOT NULL, CHECK reprises_totaux_table_ecrite (forme '^totaux_[a-z_]+$', longueur ≤ 63), table inscrite à RegistreDesTotaux",
    "jour date, CHECK reprises_totaux_jour_selon_la_table (obligatoire pour une table par jour, nom en « _jour » ; facultatif sinon, nul pour totaux_avoirs_ouverts)",
    "issue text NOT NULL, CHECK reprises_totaux_issue_connue IN ('refaite', 'echec')",
    "unite text NOT NULL DEFAULT 'centimes', CHECK reprises_totaux_unite_connue IN ('centimes', 'nombre')",
    "ecart bigint, CHECK reprises_totaux_ecart_d_une_reprise (non nul et différent de 0 si refaite, nul si echec)",
    "created_at timestamptz NOT NULL",
    "index reprises_totaux_lecture_idx (etablissement_id, table_totaux, created_at DESC)",
    "déclencheur reprises_totaux_ajout_seul (BEFORE UPDATE OR DELETE)",
    "sécurité au niveau des lignes : l'établissement de la session",
]
e['raison'] = ("Trace de chaque reprise de la nuit d'un total d'établissement : le message de 30 jours (écart et date) et « Contrôle échoué » tant que "
               "la dernière issue est un échec ; aucune table du découpage ni de cahier/2 ne la garde. Ajout seul, écrite par app:verifier-totaux (L91), "
               "lue par EtatDesTotaux sur son index : dernière issue de chaque table de la page (essai B22, 15 tampons) et écarts refaits des 30 derniers "
               "jours (B22c, 8 lignes). L'écart se compte en nombre pour une table qui ne garde que des nombres (compte des factures, totaux_factures_jour) "
               "ou quand seul un nombre diffère. Refus essayés (partie 5) : écart absent ou nul, établissement d'une autre société, nom hors forme, table "
               "par jour sans jour, unité inconnue, modification ; acceptées : reprise sans jour des avoirs ouverts, compte des factures en nombre.")

e = une('reprises_totaux_societe')
e['colonnes'] = [
    "id bigint GENERATED ALWAYS AS IDENTITY",
    "societe_id bigint NOT NULL, clé vers societes ON DELETE RESTRICT",
    "dossier_id bigint, clé composée reprises_totaux_societe_dossier_fk (societe_id, dossier_id) vers dossiers_cabinet (societe_id, id), seulement pour lignes_a_lettrer d'un dossier du cabinet (CHECK reprises_totaux_societe_dossier_des_lignes_a_lettrer)",
    "table_totaux text NOT NULL, CHECK reprises_totaux_societe_table_de_la_societe IN ('totaux_temps_jour', 'lignes_a_lettrer', 'place_documents', 'totaux_factures_jour')",
    "jour date, CHECK reprises_totaux_societe_jour_selon_la_table (obligatoire pour une table par jour, nul sinon)",
    "issue text NOT NULL, CHECK reprises_totaux_societe_issue_connue IN ('refaite', 'echec')",
    "unite text NOT NULL, CHECK reprises_totaux_societe_unite_de_la_table (octets pour place_documents, minutes pour totaux_temps_jour, nombre pour totaux_factures_jour, centimes ou nombre pour lignes_a_lettrer)",
    "ecart bigint, CHECK reprises_totaux_societe_ecart_d_une_reprise (non nul et différent de 0 si refaite, nul si echec)",
    "created_at timestamptz NOT NULL",
    "index reprises_totaux_societe_lecture_idx (societe_id, table_totaux, created_at DESC)",
    "déclencheur reprises_totaux_societe_ajout_seul (BEFORE UPDATE OR DELETE)",
    "sécurité au niveau des lignes : la société de la session",
]
e['raison'] = ("Même trace pour les tables de totaux que vitesse-et-tables-de-totaux.md:18 met hors de l'établissement (totaux_temps_jour du cabinet, "
               "lignes_a_lettrer de la société ou d'un dossier du cabinet, place_documents, compte des factures reçues « À attribuer ») : une table "
               "d'établissement ne peut pas les porter. La place des documents se compte en octets (vitesse-et-tables-de-totaux.md:97), le temps en "
               "minutes (:39), le compte des factures en nombre : l'écart porte son unité, que la page qui le montre écrit. Ajout seul, écrite par "
               "app:verifier-totaux (L91), lue par EtatDesTotaux. Essai B22b : dernière reprise de chaque table de la société par son index, 9 tampons, "
               "sur 15 006 reprises ; refus essayés (partie 5) : table hors liste, unité contraire à la table, jour contraire à la table, dossier hors "
               "des lignes à lettrer ou d'un autre cabinet, écart nul, effacement.")

e = une('fins_exercice')
e['colonnes'] = [
    "id bigint GENERATED ALWAYS AS IDENTITY",
    "societe_id bigint NOT NULL, clé vers societes ON DELETE RESTRICT",
    "debut_exercice date NOT NULL : premier jour de l'exercice (lendemain de la fin du précédent, ou début du premier), qui désigne l'exercice",
    "fin_exercice date NOT NULL, CHECK fins_exercice_dernier_jour_du_mois, CHECK fins_exercice_debut_avant_la_fin (debut_exercice < fin_exercice)",
    "origine text NOT NULL, CHECK fins_exercice_origine_connue IN ('saisie', 'proposee_confirmee', 'changement_legal')",
    "created_at timestamptz NOT NULL",
    "index fins_exercice_lecture_idx (societe_id, debut_exercice DESC, created_at DESC)",
    "déclencheur fins_exercice_raccourci_seulement (BEFORE INSERT : une seconde ligne d'un exercice seulement par un changement légal, et plus courte)",
    "déclencheur fins_exercice_ajout_seul (BEFORE UPDATE OR DELETE)",
    "sécurité au niveau des lignes : la société de la session",
]
e['raison'] = ("Bornes des périodes « Exercice en cours » et « Exercice précédent » des graphiques (tableau-de-bord.md:75–76) ; societes.mois_fin_exercice "
               "ne suffit pas (exercice raccourci) et aucune table de cahier/2 ni du découpage ne garde la date. Ajout seul ; la procédure n'accepte qu'un "
               "exercice raccourci (caisse-et-clotures.md:94). Lue par la ligne la plus récente de chacun des deux derniers exercices, DISTINCT ON "
               "(debut_exercice) sur son index (essai B21b : 3 lignes, 3 tampons) ; les deux dernières lignes ne suffisent pas, car après un changement "
               "légal elles décrivent le même exercice (B21). Refus essayés : fin hors du dernier jour d'un mois, effacement, exercice allongé, seconde "
               "fin saisie, début après la fin. Propriétaire : la partie qui tient la règle des clôtures de l'exercice.")

e = une('etats_preuve_facture')
if '(son point 3)' not in e['raison']:
    sys.exit('etats_preuve_facture : renvoi introuvable')
e['raison'] = e['raison'].replace('(son point 3)', '(section 9, point 2 de factures.md)')

e = une('questions_pieces', True)
e['niveau'] = 'Lien (société cliente)'

e = une('clients', True)
e['raison'] = ("Rien dans clients (cahier/2) ne garde qu'une anonymisation a été refusée : l'entrée « anonymisation devenue possible » ne peut se lire "
               "sans relire toutes les fiches. Essai F15d : l'index partiel rend les 26 fiches refusées, puis une facture ouverte et un devis en cours "
               "sont cherchés pour chaque fiche par factures_client_ouvertes_idx et devis_client_en_cours_idx (index demandés à etablissement/factures "
               "et etablissement/devis), 123 tampons ; par factures_client_idx et devis_a_suivre_idx (F15c), 1 389 à 1 766 tampons selon le plan.")

for t in ('attestations_assurance', 'attestations_assurance_etablissements', 'preparations_modele_repete'):
    e = une(t)
    note = (" Proposée aussi par etablissement/factures (factures.tables-proposees.json), même propriétaire : une seule entrée se garde à la "
            "fusion des propositions, celle-ci ne disant que ce que lit l'« À faire ».")
    if t == 'attestations_assurance_etablissements':
        note += (" Niveau : « Établissement » ici (une ligne par établissement désigné, lue par la sécurité de l'établissement), « Société » chez "
                 "etablissement/factures : à accorder à la fusion.")
    if 'Proposée aussi par etablissement/factures' not in e['raison']:
        e['raison'] += note

# chaînes, contrôles
_pp = json.loads((P / 'donnees/parties.json').read_text(encoding='utf-8'))['parties']
parties = set(_pp) if isinstance(_pp, dict) else {p['id'] for p in _pp}
tables = {}
for l in (P / 'donnees/tables-par-partie.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    c = l.split('\t')
    tables[c[0]] = (c[1], c[2])
for e in d:
    e['colonnes'] = ' ; '.join(e['colonnes'])
    fich, n = e['regle'].rsplit(':', 1)
    ligne = (REGLES / fich).read_text(encoding='utf-8').split('\n')[int(n) - 1]
    assert e['extrait'] in ligne, (e['table'], 'extrait absent')
    assert e['partie_proprietaire'] in parties, (e['table'], 'partie inconnue')
    assert 'varchar' not in e['colonnes'], (e['table'], 'varchar')
    if e.get('colonne_seule'):
        assert e['table'] in tables and tables[e['table']][0] == e['partie_proprietaire'], (e['table'], 'table de colonne')
        assert tables[e['table']][1] == e['niveau'], (e['table'], 'niveau', tables[e['table']][1], e['niveau'])
    else:
        assert e['table'] not in tables, (e['table'], 'table déjà connue')
F.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(len(d), 'entrées ; extraits, parties, niveaux et types contrôlés')
