"""Schéma de la base de la maquette, tiré du dossier `cahier/2-base-de-donnees/` (plan de la base dans le navigateur, 1.3).

    python3 maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js

Le dossier a un fichier par table (`etablissements.md`), un fichier par partie (`partie-NN-….md`), `0-index.md`,
`0-tables-supprimees.md` et `0-controle-verifier-isolation.md` (les contrôles de la nuit qui ne sont propres à aucune
table, la liste des noms polymorphes que le script lit, « Clés composées » et « Déclencheurs »). Le script lit l'index, le
tableau de chaque partie et le fichier de chaque table des parties 1 à 17, hors les tables techniques de la partie 17
(sauf `password_reset_tokens`) et les tables supprimées, et écrit `base/schema.js`. Le fichier d'une table finit par sa
section « ## Contrôle de la nuit » (les requêtes de `app:verifier-isolation` pour cette table) : le script la lit pour
la contrôler (un bloc SQL, jamais vide ; une table d'une société, d'un établissement, d'un lien ou du cabinet en a une ;
le fichier commun n'a plus de section « ### `table` » sous « Contrôles par table »), mais elle n'entre pas dans le schéma
ni dans sa version. L'en-tête d'un fichier de table (partie, niveau, nom dans le code
existant, migration existante, état, ce qui change, et « Voir aussi » quand un texte d'une autre partie la concerne)
doit dire ce que dit l'index, et sa description (sous « ## Description ») le même niveau et le même ancien nom.
Toute ligne d'une table qu'il ne sait pas classer l'arrête, avec son fichier et son numéro de ligne : il ne saute
jamais une ligne.

`build.py` l'importe pour le contrôle C1 : le schéma regénéré en mémoire doit être, octet pour octet,
celui du dépôt.

Chaque prédicat (contraintes et unicités partielles) se compile par `SqlPredicat.compiler` de `base/sql.js`,
dans Node (`compiler_predicats.js`), le même code que la page : un prédicat hors de la grammaire arrête le script.
"""

import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys

FICHIER_DE_L_INDEX = '0-index.md'
FICHIER_DES_TABLES_SUPPRIMEES = '0-tables-supprimees.md'
FICHIER_DU_CONTROLE = '0-controle-verifier-isolation.md'
TITRE_DE_L_INDEX = '## Index des tables'
ENTETE_DE_L_INDEX = '| Table | Ancien nom | Partie | Niveau | État | Ce qui change, d\'où elle vient, ou pourquoi elle disparaît | Étude |'
SEPARATEUR_DE_L_INDEX = '| --- | --- | --- | --- | --- | --- | --- |'
ENTETE_DU_RECAPITULATIF = '| Table | Niveau | État | Rôle |'
ETIQUETTES_DE_L_ENTETE = ('Partie', 'Niveau', 'Nom dans le code existant', 'Migration existante', 'État', 'Ce qui change')
DEBUT_DE_VOIR_AUSSI = '- Voir aussi : '
TITRE_DE_LA_DESCRIPTION = '## Description'
TITRE_DU_CONTROLE_DE_LA_NUIT = '## Contrôle de la nuit'
PHRASE_DU_CONTROLE_DE_LA_NUIT = 'Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.'
TITRE_DES_CONTROLES_PAR_TABLE = '## Contrôles par table'
NIVEAUX_AVEC_CONTROLE_DE_LA_NUIT = ('societe', 'etablissement', 'lien', 'lien_etablissement', 'cabinet')

MESSAGE_C1 = "le schéma de la maquette n'est plus celui de `cahier/2` : relancer `generer_schema.py` et relire le diff"

PARTIE_DES_TABLES_TECHNIQUES = 17
PARTIE_DES_TABLES_SUPPRIMEES = 18
TABLES_TECHNIQUES_GARDEES = ('password_reset_tokens',)

NIVEAUX = {
    'Racine': ('racine', 'RACINE'),
    'Société': ('societe', 'SOCIETE'),
    'Établissement': ('etablissement', 'ETABLISSEMENT'),
    'Lien (société cliente)': ('lien', 'SOCIETE'),
    'Lien et établissement (société cliente)': ('lien_etablissement', 'SOCIETE'),
    'Cabinet (société du cabinet)': ('cabinet', 'SOCIETE'),
    'Dérivée': ('derivee', 'DERIVEE'),
    'Site (globale)': ('site', 'GLOBALE'),
    'Technique': ('technique', 'TECHNIQUE'),
}

METADONNEES = ('Ancien nom', 'Niveau', 'Modèle et scope', 'État', 'Étude', 'Source', 'Rôle')
LISTES = ('Unicités', 'Clés étrangères', 'Contraintes', 'Déclencheurs')
LISTES_VIDES = {
    'Unicités': ('aucune', 'aucune autre que la clé primaire'),
    'Clés étrangères': ('aucune',),
    'Contraintes': ('aucune',),
    'Déclencheurs': ('aucun',),
}
TITRE_PHRASES = 'Ce que font ses déclencheurs'
TITRE_LIGNES = 'Lignes'
TITRES_RESERVES = METADONNEES + LISTES + (TITRE_PHRASES, TITRE_LIGNES, 'Colonnes')

ENTETE_COLONNES = '| Colonne | Type | Nul | Défaut | Rôle |'
SEPARATEUR_COLONNES = '| --- | --- | --- | --- | --- |'
LIGNE_SANS_COLONNES = 'Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.'
PREFIXE_SECRET = 'secret'
PREFIXE_VUE_DE_LA_SOCIETE = 'vue de la société'
PREFIXE_VUE_DE_L_EQUIPE = 'vue de l\'équipe'
TABLE_DE_LA_VUE_DE_L_EQUIPE = 'users'
PREFIXE_REFERENCES_JSON = 'références json : '
REFERENCE_JSON = r'`([a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*)*)(\[\])?` → `([a-z][a-z0-9_]*)`'
TITRE_DES_NOMS_POLYMORPHES = '## Références polymorphes'
TITRE_DES_NOMS_POLYMORPHES_DE_L_EMPREINTE = '### Références polymorphes'
ENTETE_DES_NOMS_POLYMORPHES = '| Nom polymorphe | Table |'
SEPARATEUR_DES_NOMS_POLYMORPHES = '| --- | --- |'

TYPES_SIMPLES = ('bigint', 'integer', 'smallint', 'boolean', 'date', 'timestamptz', 'text', 'json', 'jsonb', 'uuid')
BORNES_ENTIERS = {
    'smallint': (-32768, 32767),
    'integer': (-2147483648, 2147483647),
    'bigint': (-9007199254740991, 9007199254740991),
}

SUFFIXE_CASCADE = ' ; en cascade'
MARQUE_DE_L_EXCEPTION = ' ; clé simple : '
NIVEAUX_D_UNE_SOCIETE = ('etablissement', 'societe', 'cabinet', 'lien', 'lien_etablissement')
NIVEAUX_DES_TABLES_D_UNE_SOCIETE = ('societe', 'cabinet', 'lien', 'lien_etablissement')
COLONNES_DE_LA_SOCIETE = ('societe_id', 'cabinet_id', 'client_societe_id')
TABLE_DES_COMPTES = 'users'

COMPILATEUR_DES_PREDICATS = pathlib.Path(__file__).resolve().parent / 'compiler_predicats.js'
DELAI_DE_NODE = 120

FAMILLES_DE_DECLENCHEURS = (
    ('ajoutSeul', r'{t}_ajout_seul_(?:delete|update|truncate)'),
    ('sansSuppression', r'{t}_sans_suppression_(?:delete|truncate)'),
    ('figee', r'{t}_[a-z0-9_]+_(?:figee|fige|figes|figees)'),
    ('effacementApresExpiration', r'{t}_effacement_apres_expiration_(?:delete|update|truncate)'),
    ('suppressionApresConservation', r'{t}_suppression_apres_conservation_(?:delete|truncate)'),
    ('gardeDocumentsEmis', r'garde_documents_emis_{t}'),
    ('gardeVente', r'garde_vente_{t}'),
    ('gardeRegimeTva', r'garde_regime_tva_{t}'),
)

NOM = r'[a-z][a-z0-9_]*'


class Ligne(int):
    """Le numéro d'une ligne, avec le fichier du dossier où elle est."""

    def __new__(cls, numero, fichier):
        ligne = super().__new__(cls, numero)
        ligne.fichier = fichier
        return ligne


class ErreurDeLecture(Exception):
    """Une ligne du dossier `cahier/2` que le script ne sait pas classer, ou une règle de structure violée."""

    def __init__(self, numero, message):
        fichier = getattr(numero, 'fichier', 'cahier/2')
        super().__init__(f'{fichier}, ligne {int(numero)} : {message}')
        self.numero = numero


class ErreurDeNode(Exception):
    """Node, qui compile les prédicats par `SqlPredicat.compiler`, est absent ou a échoué : rien n'est généré."""


def famille_du_declencheur(table, nom):
    """Rend le nom de la famille du déclencheur (plan, 1.5), ou None pour un déclencheur nommé."""
    for famille, motif in FAMILLES_DE_DECLENCHEURS:
        if re.fullmatch(motif.format(t=re.escape(table)), nom):
            return famille
    return None


def _cellules(ligne):
    if not (ligne.startswith('| ') and ligne.endswith(' |')):
        return None
    return [cellule.strip() for cellule in ligne[2:-2].split(' | ')]


def _code(texte):
    """Rend le texte d'une cellule `entre accents graves`, ou None."""
    m = re.fullmatch(r'`([^`]+)`', texte)
    return m.group(1) if m else None


def _lire_type(numero, texte):
    if texte == 'bigint identité':
        return {'type': 'identite'}
    m = re.fullmatch(r'(varchar|char)\(([1-9][0-9]*)\)', texte)
    if m:
        return {'type': m.group(1), 'longueur': int(m.group(2))}
    if texte in TYPES_SIMPLES:
        return {'type': texte}
    raise ErreurDeLecture(numero, f'type inconnu « {texte} »')


def _type_de_base(colonne):
    return 'bigint' if colonne['type'] == 'identite' else colonne['type']


def _lire_valeur(numero, colonne, texte, quoi):
    """Lit un défaut ou une valeur d'une ligne de référentiel selon le type de sa colonne ; « — » vaut NULL."""
    if texte in ('—', ''):
        return None
    sorte = colonne['type']
    if sorte == 'boolean':
        if texte not in ('true', 'false'):
            raise ErreurDeLecture(numero, f'{quoi} « {texte} » : un booléen s\'écrit true ou false')
        return texte == 'true'
    if sorte in BORNES_ENTIERS:
        if not re.fullmatch(r'-?[0-9]+', texte):
            raise ErreurDeLecture(numero, f'{quoi} « {texte} » : un entier est attendu')
        valeur = int(texte)
        minimum, maximum = BORNES_ENTIERS[sorte]
        if not minimum <= valeur <= maximum:
            raise ErreurDeLecture(numero, f'{quoi} « {texte} » hors des bornes du type {sorte}')
        return valeur
    if sorte in ('json', 'jsonb'):
        try:
            valeur = json.loads(texte)
        except ValueError:
            raise ErreurDeLecture(numero, f'{quoi} « {texte} » : texte JSON illisible') from None
        if not isinstance(valeur, (list, dict)):
            raise ErreurDeLecture(numero, f'{quoi} « {texte} » : un tableau ou un objet JSON est attendu')
        return valeur
    if sorte in ('varchar', 'char', 'text'):
        valeur = _code(texte)
        if valeur is None:
            m = re.fullmatch(r"'((?:[^']|'')*)'", texte)
            valeur = m.group(1).replace("''", "'") if m else texte
        if 'longueur' in colonne and len(valeur) > colonne['longueur']:
            raise ErreurDeLecture(numero, f'{quoi} « {valeur} » plus long que {colonne["longueur"]} caractères')
        return valeur
    raise ErreurDeLecture(numero, f'{quoi} « {texte} » : le type {sorte} ne prend pas de valeur écrite ici')


def _lire_liste_de_colonnes(numero, texte, colonnes, expressions_permises):
    """Lit « a, b, md5(c) » ; chaque nom doit être une colonne de la table."""
    resultat = []
    for morceau in [m.strip() for m in texte.split(',')]:
        m = re.fullmatch(r'md5\((' + NOM + r')\)', morceau)
        if m and expressions_permises:
            nom = m.group(1)
            element = {'expression': 'md5', 'colonne': nom}
        elif re.fullmatch(NOM, morceau):
            nom = morceau
            element = nom
        else:
            raise ErreurDeLecture(numero, f'« {morceau} » n\'est ni une colonne ni md5(colonne)')
        if nom not in colonnes:
            raise ErreurDeLecture(numero, f'colonne inconnue « {nom} »')
        resultat.append(element)
    return resultat


def compiler_les_predicats(predicats):
    """Compile chaque prédicat par `SqlPredicat.compiler` dans Node ; lève ErreurDeLecture au premier refusé.

    `predicats` est une liste de (numéro de ligne (Ligne), texte, colonnes de la table). Un seul processus Node pour tous.
    """
    if not predicats:
        return
    node = shutil.which('node')
    if node is None:
        raise ErreurDeNode('Node est nécessaire pour compiler les prédicats de `cahier/2` par `SqlPredicat.compiler` : '
                           'la commande « node » est introuvable')
    entree = json.dumps(
        [{'numero': int(numero), 'rang': rang, 'texte': texte, 'colonnes': colonnes} for rang, (numero, texte, colonnes) in enumerate(predicats)],
        ensure_ascii=False,
    ).encode('utf-8')
    try:
        resultat = subprocess.run(
            [node, str(COMPILATEUR_DES_PREDICATS)], input=entree, capture_output=True, timeout=DELAI_DE_NODE, check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as erreur:
        raise ErreurDeNode(f'Node n\'a pas pu compiler les prédicats de `cahier/2` : {erreur}') from None
    if resultat.returncode != 0:
        raison = resultat.stderr.decode('utf-8', 'replace').strip() or f'code de sortie {resultat.returncode}'
        raise ErreurDeNode(f'Node n\'a pas pu compiler les prédicats de `cahier/2` : {raison}')
    try:
        refus = json.loads(resultat.stdout.decode('utf-8'))
    except ValueError:
        raise ErreurDeNode('Node a rendu une réponse illisible en compilant les prédicats de `cahier/2`') from None
    if refus:
        premier = min(refus, key=lambda r: r['rang'])
        raise ErreurDeLecture(predicats[premier['rang']][0], f'prédicat refusé par SqlPredicat.compiler : {premier["erreur"]}')


class _Table:
    def __init__(self, nom, partie, numero):
        self.nom = nom
        self.partie = partie
        self.numero = numero
        self.lignes_du_texte = []
        self.metadonnees = {}
        self.niveau = None
        self.etat = None
        self.supprimee = False
        self.colonnes = {}
        self.cle_primaire_des_roles = []
        self.cle_primaire_listee = None
        self.unicites = []
        self.cles = []
        self.controles = []
        self.predicats = []
        self.declencheurs = []
        self.phrases = {}
        self.titre_phrases_vu = False
        self.entete_lignes = None
        self.lignes = []
        self.controle_de_la_nuit = None


def _lire_metadonnee(table, numero, titre, valeur):
    if titre in table.metadonnees:
        raise ErreurDeLecture(numero, f'« {titre} » écrit deux fois')
    table.metadonnees[titre] = valeur
    if titre == 'Niveau':
        m = re.fullmatch(r'(.+) · portée `([A-Z]+)`', valeur)
        if not m or m.group(1) not in NIVEAUX:
            raise ErreurDeLecture(numero, f'niveau inconnu « {valeur} »')
        niveau, portee = NIVEAUX[m.group(1)]
        if m.group(2) != portee:
            raise ErreurDeLecture(numero, f'la portée du niveau « {m.group(1)} » est `{portee}`, pas `{m.group(2)}`')
        table.niveau = niveau
    if titre == 'État':
        m = re.fullmatch(r'(existe|nouvelle|à changer|supprimée)(?: : .+)?', valeur)
        if not m:
            raise ErreurDeLecture(numero, f'état inconnu « {valeur} »')
        table.etat = m.group(1)
        table.supprimee = m.group(1) == 'supprimée'


def _lire_colonne(table, numero, ligne):
    cellules = _cellules(ligne)
    if cellules is None or len(cellules) != 5:
        raise ErreurDeLecture(numero, 'une ligne du tableau des colonnes a cinq cases : colonne, type, nul, défaut, rôle')
    nom = _code(cellules[0])
    if nom is None or not re.fullmatch(NOM, nom):
        raise ErreurDeLecture(numero, f'nom de colonne illisible « {cellules[0]} »')
    if nom in table.colonnes:
        raise ErreurDeLecture(numero, f'colonne « {nom} » écrite deux fois')
    colonne = _lire_type(numero, cellules[1])
    if cellules[2] not in ('non', 'oui'):
        raise ErreurDeLecture(numero, f'« Nul » vaut non ou oui, pas « {cellules[2]} »')
    colonne['nul'] = cellules[2] == 'oui'
    if colonne['type'] == 'identite':
        if colonne['nul']:
            raise ErreurDeLecture(numero, 'une colonne identité n\'est jamais nulle')
        if cellules[3] not in ('—', ''):
            raise ErreurDeLecture(numero, 'une colonne identité n\'a pas de défaut')
        colonne['defaut'] = None
    else:
        colonne['defaut'] = _lire_valeur(numero, colonne, cellules[3], 'défaut')
    if cellules[4].startswith('clé primaire'):
        table.cle_primaire_des_roles.append(nom)
    if cellules[4].startswith(PREFIXE_SECRET):
        if nom == 'id' or nom == 'uuid':
            raise ErreurDeLecture(numero, f'la colonne « {nom} » désigne la ligne : elle n\'est jamais secrète')
        colonne['secret'] = True
    if cellules[4].startswith(PREFIXE_VUE_DE_LA_SOCIETE):
        if nom == 'id' or nom == 'uuid' or nom.endswith('_id'):
            raise ErreurDeLecture(numero, f'la colonne « {nom} » désigne une ligne : elle n\'est pas « vue de la société »')
        colonne['vue_de_la_societe'] = True
    if cellules[4].startswith(PREFIXE_VUE_DE_L_EQUIPE):
        if table.nom != TABLE_DE_LA_VUE_DE_L_EQUIPE:
            raise ErreurDeLecture(numero, f'« vue de l\'équipe » n\'est connue que dans {TABLE_DE_LA_VUE_DE_L_EQUIPE}, pas dans {table.nom}')
        if nom == 'id' or nom == 'uuid' or nom.endswith('_id'):
            raise ErreurDeLecture(numero, f'la colonne « {nom} » désigne une ligne : elle n\'est pas « vue de l\'équipe »')
        colonne['vue_de_l_equipe'] = True
    if cellules[4].startswith(PREFIXE_REFERENCES_JSON):
        colonne['references'] = _lire_references_json(numero, colonne, cellules[4][len(PREFIXE_REFERENCES_JSON):])
    table.colonnes[nom] = colonne


def _lire_references_json(numero, colonne, texte):
    """Les références vers d'autres lignes dans une valeur json (cahier/2, « Désignation d'une ligne ») : une liste
    « `chemin` → `table` », séparée par des virgules et finie par « ; » ou la fin du rôle ; `chemin[]` pour une liste
    d'uuid. Chacune se projette comme une colonne : l'uuid quand le lecteur voit la ligne, vide sinon."""
    if colonne['type'] not in ('json', 'jsonb'):
        raise ErreurDeLecture(numero, 'seule une colonne json ou jsonb a des références json')
    liste = texte.split(' ; ', 1)[0]
    references = []
    for morceau in liste.split(', '):
        m = re.fullmatch(REFERENCE_JSON, morceau)
        if not m:
            raise ErreurDeLecture(numero, f'référence json illisible « {morceau} » (attendu : `chemin` → `table`, ou `chemin[]` → `table`)')
        if any(reference['chemin'] == m.group(1) for reference in references):
            raise ErreurDeLecture(numero, f'référence json « {m.group(1)} » écrite deux fois')
        references.append({'chemin': m.group(1), 'liste': m.group(2) is not None, 'table': m.group(3)})
    return references


def _lire_unicite(table, numero, texte):
    m = re.fullmatch(r'clé primaire \(([^()]+)\)', texte)
    if m:
        if table.cle_primaire_listee is not None:
            raise ErreurDeLecture(numero, 'clé primaire écrite deux fois')
        table.cle_primaire_listee = _lire_liste_de_colonnes(numero, m.group(1), table.colonnes, False)
        return
    m = re.fullmatch(r'(?:(' + NOM + r') : )?\(((?:[^()]|\([a-z0-9_]+\))+)\)(.*)', texte)
    if not m:
        raise ErreurDeLecture(numero, f'unicité illisible « {texte} »')
    nom, colonnes, reste = m.group(1), m.group(2), m.group(3)
    liste = _lire_liste_de_colonnes(numero, colonnes, table.colonnes, True)
    unicite = {'nom': None, 'colonnes': liste, 'ou': None}
    if reste.startswith(' où '):
        if nom is None:
            raise ErreurDeLecture(numero, 'une unicité partielle porte un nom')
        unicite['ou'] = reste[len(' où '):]
        table.predicats.append((numero, unicite['ou']))
    elif reste == ' NULLS NOT DISTINCT':
        unicite['nuls_distincts'] = False
    elif reste != '':
        raise ErreurDeLecture(numero, f'suite d\'unicité inconnue « {reste.strip()} »')
    if nom is None:
        if any(isinstance(c, dict) for c in liste):
            raise ErreurDeLecture(numero, 'une unicité sur une expression porte un nom')
        nom = f'{table.nom}_{"_".join(liste)}_unique'
    unicite['nom'] = nom
    table.unicites.append(unicite)


def _lire_cle(table, numero, texte):
    suppression = None
    exception = None
    if MARQUE_DE_L_EXCEPTION in texte:
        texte, declaration = texte.split(MARQUE_DE_L_EXCEPTION, 1)
        d = re.fullmatch(r'([^;`]*[^;` ]) ; gardée par `(' + NOM + r')`', declaration)
        if not d:
            raise ErreurDeLecture(numero, 'une clé simple déclarée donne sa raison et le déclencheur qui refuse tout compte '
                                          'd\'une autre société : « ; clé simple : raison ; gardée par `déclencheur` »')
        exception = {'raison': d.group(1), 'declencheur': d.group(2)}
    elif texte.endswith(SUFFIXE_CASCADE):
        texte = texte[:-len(SUFFIXE_CASCADE)]
        suppression = 'cascade'
    m = re.fullmatch(r'(?:(' + NOM + r')|\(([a-z0-9_, ]+)\)) → (' + NOM + r') \(([a-z0-9_, ]+)\)', texte)
    if not m:
        raise ErreurDeLecture(numero, f'clé étrangère illisible « {texte} »')
    sources = [m.group(1)] if m.group(1) else _lire_liste_de_colonnes(numero, m.group(2), table.colonnes, False)
    if sources[0] not in table.colonnes:
        raise ErreurDeLecture(numero, f'colonne inconnue « {sources[0]} »')
    vers = [c.strip() for c in m.group(4).split(',')]
    if len(vers) != len(sources):
        raise ErreurDeLecture(numero, 'une clé étrangère vise autant de colonnes qu\'elle en part')
    cle = {'nom': f'{table.nom}_{"_".join(sources)}_foreign', 'colonnes': sources, 'table': m.group(3), 'vers': vers}
    if suppression:
        cle['suppression'] = suppression
    if exception is not None:
        if len(sources) != 1 or m.group(3) != TABLE_DES_COMPTES:
            raise ErreurDeLecture(numero, f'{cle["nom"]} : seule une clé simple vers {TABLE_DES_COMPTES} se déclare « clé simple »')
        cle['exception'] = exception
    table.cles.append(cle)


def _lire_controle(table, numero, texte):
    m = re.fullmatch(r'`(' + NOM + r')` : `(.+)`', texte)
    if not m:
        raise ErreurDeLecture(numero, f'contrainte illisible « {texte} »')
    table.predicats.append((numero, m.group(2)))
    table.controles.append({'nom': m.group(1), 'sql': m.group(2)})


def _lire_declencheur(table, numero, texte):
    m = re.fullmatch(r'`(' + NOM + r')`', texte)
    if not m:
        raise ErreurDeLecture(numero, f'déclencheur illisible « {texte} »')
    if m.group(1) in table.declencheurs:
        raise ErreurDeLecture(numero, f'déclencheur « {m.group(1)} » écrit deux fois')
    table.declencheurs.append(m.group(1))


def _lire_phrase(table, numero, texte):
    m = re.fullmatch(r'`(' + NOM + r')` : (.+)', texte)
    if not m:
        raise ErreurDeLecture(numero, f'phrase de déclencheur illisible « {texte} » (« `nom` : phrase »)')
    nom = m.group(1)
    if nom not in table.declencheurs:
        raise ErreurDeLecture(numero, f'« {nom} » n\'est pas un déclencheur de la table')
    if nom in table.phrases:
        raise ErreurDeLecture(numero, f'deux phrases pour « {nom} »')
    table.phrases[nom] = m.group(2)


def _lire_ligne_de_referentiel(table, numero, ligne):
    cellules = _cellules(ligne)
    if table.entete_lignes is None:
        if cellules is None:
            raise ErreurDeLecture(numero, 'le tableau des lignes commence par l\'en-tête de ses colonnes')
        noms = [_code(c) for c in cellules]
        if noms != list(table.colonnes):
            raise ErreurDeLecture(numero, 'l\'en-tête des lignes nomme toutes les colonnes de la table, dans leur ordre')
        table.entete_lignes = noms
        return 'separateur'
    if cellules is None or len(cellules) != len(table.entete_lignes):
        raise ErreurDeLecture(numero, f'une ligne du référentiel a {len(table.entete_lignes)} cases')
    valeurs = {}
    for nom, cellule in zip(table.entete_lignes, cellules):
        colonne = table.colonnes[nom]
        valeur = _lire_valeur(numero, colonne, cellule, f'valeur de « {nom} »')
        if valeur is None and not colonne['nul']:
            raise ErreurDeLecture(numero, f'« {nom} » n\'est jamais nul')
        valeurs[nom] = valeur
    table.lignes.append((numero, valeurs))
    return 'lignes'


def _lire_table(table, lignes):
    """Lit le bloc d'une table, ligne par ligne, dans l'ordre fixe de `cahier/2`."""
    etape = 'metadonnees'
    liste = None
    listes_vues = []
    for numero, ligne in lignes:
        if etape == 'metadonnees':
            if ligne == '':
                continue
            m = re.fullmatch(r'- ([^:]+?) : (.+)', ligne)
            if m and m.group(1) in METADONNEES:
                _lire_metadonnee(table, numero, m.group(1), m.group(2))
                continue
            if ligne == ENTETE_COLONNES:
                etape = 'separateur_colonnes'
                continue
            if ligne == LIGNE_SANS_COLONNES:
                if not table.supprimee:
                    raise ErreurDeLecture(numero, 'seule une table supprimée n\'a aucune colonne')
                etape = 'fin'
                continue
            raise ErreurDeLecture(numero, f'ligne inattendue avant le tableau des colonnes : « {ligne} »')
        if etape == 'separateur_colonnes':
            if ligne != SEPARATEUR_COLONNES:
                raise ErreurDeLecture(numero, 'l\'en-tête des colonnes est suivi de « | --- | --- | --- | --- | --- | »')
            etape = 'colonnes'
            continue
        if etape == 'colonnes':
            if ligne == '':
                if not table.colonnes:
                    raise ErreurDeLecture(numero, 'tableau des colonnes vide')
                etape = 'listes'
                continue
            _lire_colonne(table, numero, ligne)
            continue
        if etape in ('separateur_lignes', 'lignes', 'avant_lignes'):
            if etape == 'avant_lignes':
                if ligne != '':
                    raise ErreurDeLecture(numero, '« - Lignes : » est suivi d\'une ligne vide, puis du tableau des lignes')
                etape = 'lignes'
                continue
            if etape == 'separateur_lignes':
                if ligne != '| ' + ' | '.join(['---'] * len(table.entete_lignes)) + ' |':
                    raise ErreurDeLecture(numero, 'l\'en-tête des lignes est suivi de sa ligne de séparation')
                etape = 'lignes'
                continue
            if ligne == '':
                if not table.lignes:
                    raise ErreurDeLecture(numero, 'tableau des lignes vide')
                etape = 'listes'
                liste = None
                continue
            etape = 'separateur_lignes' if _lire_ligne_de_referentiel(table, numero, ligne) == 'separateur' else 'lignes'
            continue
        if etape == 'fin':
            if ligne != '':
                raise ErreurDeLecture(numero, f'ligne inattendue après « Colonnes : aucune » : « {ligne} »')
            continue
        # étape « listes » : les quatre listes dans leur ordre, puis les phrases, les lignes et les notes de la table.
        if ligne == '':
            continue
        if ligne.startswith('  - '):
            texte = ligne[4:]
            if liste == 'Unicités':
                _lire_unicite(table, numero, texte)
            elif liste == 'Clés étrangères':
                _lire_cle(table, numero, texte)
            elif liste == 'Contraintes':
                _lire_controle(table, numero, texte)
            elif liste == 'Déclencheurs':
                _lire_declencheur(table, numero, texte)
            elif liste == TITRE_PHRASES:
                _lire_phrase(table, numero, texte)
            else:
                raise ErreurDeLecture(numero, 'élément de liste hors de toute liste')
            continue
        m = re.fullmatch(r'- ([^:]+?) :(?: (.*))?', ligne.rstrip(' '))
        titre = m.group(1) if m else None
        if titre in LISTES:
            attendue = LISTES[len(listes_vues)] if len(listes_vues) < len(LISTES) else None
            if titre != attendue:
                raise ErreurDeLecture(numero, f'« - {titre} : » attendu à sa place : {", ".join(LISTES)}, une fois chacune')
            listes_vues.append(titre)
            reste = (m.group(2) or '').strip()
            if reste == '':
                liste = titre
            elif reste in LISTES_VIDES[titre]:
                liste = None
            else:
                raise ErreurDeLecture(numero, f'« - {titre} : » est suivi de ses éléments ou de « {LISTES_VIDES[titre][0]} »')
            continue
        if len(listes_vues) < len(LISTES):
            raise ErreurDeLecture(numero, f'ligne inattendue avant la fin des quatre listes : « {ligne} »')
        if titre == TITRE_PHRASES and (m.group(2) or '').strip() == '':
            if table.titre_phrases_vu:
                raise ErreurDeLecture(numero, f'« - {TITRE_PHRASES} : » écrit deux fois')
            table.titre_phrases_vu = True
            liste = TITRE_PHRASES
            continue
        if titre == TITRE_LIGNES and (m.group(2) or '').strip() == '':
            if table.entete_lignes is not None or table.lignes:
                raise ErreurDeLecture(numero, f'« - {TITRE_LIGNES} : » écrit deux fois')
            etape = 'avant_lignes'
            liste = None
            continue
        if titre in TITRES_RESERVES:
            raise ErreurDeLecture(numero, f'« - {titre} : » n\'est pas à sa place')
        if ligne.startswith('- '):
            liste = None
            continue
        raise ErreurDeLecture(numero, f'ligne inattendue : « {ligne} »')
    if etape in ('metadonnees', 'separateur_colonnes'):
        raise ErreurDeLecture(table.numero, f'la table {table.nom} n\'a pas de tableau des colonnes')
    if etape in ('avant_lignes', 'separateur_lignes') or (etape == 'lignes' and not table.lignes):
        raise ErreurDeLecture(table.numero, f'la table {table.nom} a « - Lignes : » sans tableau des lignes')
    if etape != 'fin' and len(listes_vues) != len(LISTES):
        raise ErreurDeLecture(table.numero, f'la table {table.nom} n\'a pas ses quatre listes : {", ".join(LISTES)}')
    for titre in ('Niveau', 'État'):
        if titre not in table.metadonnees:
            raise ErreurDeLecture(table.numero, f'la table {table.nom} n\'a pas de ligne « - {titre} : »')
    if table.titre_phrases_vu:
        sans_phrase = [n for n in table.declencheurs if famille_du_declencheur(table.nom, n) is None and n not in table.phrases]
        if sans_phrase:
            raise ErreurDeLecture(table.numero, f'déclencheur nommé sans phrase dans {table.nom} : {", ".join(sans_phrase)}')
    if etape != 'fin':
        _fixer_cle_primaire(table)


def _fixer_cle_primaire(table):
    identites = [n for n, c in table.colonnes.items() if c['type'] == 'identite']
    if table.cle_primaire_listee is not None:
        cle = table.cle_primaire_listee
        if table.cle_primaire_des_roles and table.cle_primaire_des_roles != cle:
            raise ErreurDeLecture(table.numero, f'{table.nom} : la clé primaire listée et les rôles « clé primaire » diffèrent')
    elif table.cle_primaire_des_roles:
        cle = table.cle_primaire_des_roles
    else:
        raise ErreurDeLecture(table.numero, f'{table.nom} n\'a pas de clé primaire')
    if identites and identites != cle:
        raise ErreurDeLecture(table.numero, f'{table.nom} : la colonne identité est sa clé primaire')
    for nom in cle:
        if table.colonnes[nom]['nul']:
            raise ErreurDeLecture(table.numero, f'{table.nom} : la colonne « {nom} » de la clé primaire n\'est jamais nulle')
    table.unicites.insert(0, {'nom': f'{table.nom}_pkey', 'colonnes': list(cle), 'ou': None})
    vus = set()
    for unicite in table.unicites:
        if unicite['nom'] in vus:
            raise ErreurDeLecture(table.numero, f'{table.nom} : unicité « {unicite["nom"]} » écrite deux fois')
        vus.add(unicite['nom'])
    lignes_vues = set()
    for numero, valeurs in table.lignes:
        valeur_de_la_cle = tuple(valeurs[n] for n in cle)
        if valeur_de_la_cle in lignes_vues:
            raise ErreurDeLecture(numero, f'{table.nom} : ligne en double pour la clé primaire {valeur_de_la_cle}')
        lignes_vues.add(valeur_de_la_cle)


def _lire_les_noms_polymorphes(lignes, noms_des_tables):
    """La liste fermée de NomsPolymorphes (section « Références polymorphes » du contrôle) : nom → table, dans l'ordre du fichier.

    Le texte rendu avec les noms sert à l'empreinte, sous son titre au niveau « ### »."""
    debuts = [rang for rang, ligne in enumerate(lignes) if ligne == TITRE_DES_NOMS_POLYMORPHES]
    if len(debuts) != 1:
        raise ErreurDeLecture(Ligne(1, FICHIER_DU_CONTROLE), f'« {TITRE_DES_NOMS_POLYMORPHES} » est écrit une fois, avec la liste des noms polymorphes')
    rang = debuts[0] + 1
    while rang < len(lignes) and lignes[rang] != ENTETE_DES_NOMS_POLYMORPHES:
        if lignes[rang].startswith('#'):
            raise ErreurDeLecture(Ligne(rang + 1, FICHIER_DU_CONTROLE), f'la section « Références polymorphes » commence par la liste « {ENTETE_DES_NOMS_POLYMORPHES} »')
        rang += 1
    if rang + 1 >= len(lignes) or lignes[rang + 1] != SEPARATEUR_DES_NOMS_POLYMORPHES:
        raise ErreurDeLecture(Ligne(rang + 1, FICHIER_DU_CONTROLE), f'la liste des noms polymorphes a l\'en-tête « {ENTETE_DES_NOMS_POLYMORPHES} » et sa ligne de séparation')
    noms = {}
    rang += 2
    while rang < len(lignes) and lignes[rang] != '':
        cellules = _cellules(lignes[rang])
        if cellules is None or len(cellules) != 2 or not re.fullmatch(NOM, cellules[0]) or not re.fullmatch(NOM, cellules[1]):
            raise ErreurDeLecture(Ligne(rang + 1, FICHIER_DU_CONTROLE), 'une ligne des noms polymorphes a deux cases : le nom, puis sa table')
        if cellules[0] in noms or cellules[1] in noms.values():
            raise ErreurDeLecture(Ligne(rang + 1, FICHIER_DU_CONTROLE), f'nom polymorphe ou table écrits deux fois : {cellules[0]}, {cellules[1]}')
        if cellules[1] not in noms_des_tables:
            raise ErreurDeLecture(Ligne(rang + 1, FICHIER_DU_CONTROLE), f'la table {cellules[1]} du nom polymorphe {cellules[0]} n\'est pas une table de ce dossier')
        noms[cellules[0]] = cellules[1]
        rang += 1
    if not noms:
        raise ErreurDeLecture(Ligne(rang + 1, FICHIER_DU_CONTROLE), 'la liste des noms polymorphes est vide')
    return noms, '\n'.join([TITRE_DES_NOMS_POLYMORPHES_DE_L_EMPREINTE] + lignes[debuts[0] + 1:rang])


def lignes_du_fichier(texte):
    """Les lignes d'un fichier du dossier : un fichier finit par un saut de ligne, qui ne compte pas comme une ligne."""
    lignes = texte.split('\n')
    if lignes[-1] == '':
        lignes.pop()
    return lignes


def lire_dossier(chemin):
    """Lit chaque fichier .md du dossier `cahier/2-base-de-donnees/` : nom de fichier → texte."""
    dossier = pathlib.Path(chemin)
    if not dossier.is_dir():
        raise ErreurDeLecture(Ligne(1, str(chemin)), 'le dossier de la base de données du cahier est introuvable')
    return {f.name: f.read_text(encoding='utf-8') for f in sorted(dossier.glob('*.md'))}


def _lire_l_index(fichiers):
    """Le tableau d'« Index des tables » de `0-index.md` : nom → (cellules, rang de la ligne), dans l'ordre du fichier."""
    if FICHIER_DE_L_INDEX not in fichiers:
        raise ErreurDeLecture(Ligne(1, FICHIER_DE_L_INDEX), f'{FICHIER_DE_L_INDEX} est introuvable dans le dossier')
    lignes = lignes_du_fichier(fichiers[FICHIER_DE_L_INDEX])
    debut = [rang for rang, ligne in enumerate(lignes) if ligne == TITRE_DE_L_INDEX]
    if len(debut) != 1:
        raise ErreurDeLecture(Ligne(1, FICHIER_DE_L_INDEX), f'« {TITRE_DE_L_INDEX} » est écrit une fois')
    index = {}
    rang = debut[0] + 1
    while rang < len(lignes) and not lignes[rang].startswith('## '):
        ligne = lignes[rang]
        numero = Ligne(rang + 1, FICHIER_DE_L_INDEX)
        if ligne.startswith('| ') and ligne not in (ENTETE_DE_L_INDEX, SEPARATEUR_DE_L_INDEX):
            cellules = _cellules(ligne)
            if cellules is None or len(cellules) != 7:
                raise ErreurDeLecture(numero, 'une ligne de l\'index a sept cases : table, ancien nom, partie, niveau, état, ce qui change, étude')
            nom, fichier = _nom_et_lien_de_table(numero, cellules[0])
            if nom in index:
                raise ErreurDeLecture(numero, f'table « {nom} » écrite deux fois dans l\'index')
            etat = cellules[4]
            if etat not in ('existe', 'à changer', 'nouvelle', 'supprimée'):
                raise ErreurDeLecture(numero, f'état inconnu « {etat} » dans l\'index')
            if (etat == 'supprimée') != (fichier is None):
                raise ErreurDeLecture(numero, f'{nom} : une table en service a son lien, une table supprimée n\'en a pas')
            if not cellules[2].isdigit():
                raise ErreurDeLecture(numero, f'{nom} : la partie « {cellules[2]} » n\'est pas un numéro')
            index[nom] = (cellules, numero)
        rang += 1
    if not index:
        raise ErreurDeLecture(Ligne(debut[0] + 1, FICHIER_DE_L_INDEX), 'l\'index n\'a aucune table')
    return index


def _nom_et_lien_de_table(numero, cellule):
    """« `nom` » → (nom, None) ; « [`nom`](nom.md) » → (nom, 'nom.md')."""
    m = re.fullmatch(r'`([a-z][a-z0-9_.]*)`', cellule)
    if m:
        return m.group(1), None
    m = re.fullmatch(r'\[`([a-z][a-z0-9_.]*)`\]\(([a-z][a-z0-9_]*\.md)\)', cellule)
    if not m or m.group(2) != m.group(1) + '.md':
        raise ErreurDeLecture(numero, f'nom de table illisible « {cellule} » : `nom`, ou [`nom`](nom.md)')
    return m.group(1), m.group(2)


def _lire_une_partie(nom_du_fichier, fichiers):
    """Un fichier de partie : (numéro, titre, lignes du tableau des tables [(nom, lié, niveau, état, rang)], sections supprimées)."""
    lignes = lignes_du_fichier(fichiers[nom_du_fichier])
    m = re.fullmatch(r'partie-([0-9]{2})-[a-z0-9-]+\.md', nom_du_fichier)
    numero_de_partie = int(m.group(1))
    m = re.fullmatch(r'# Partie ([0-9]+) · (.+)', lignes[0]) if lignes else None
    if not m or int(m.group(1)) != numero_de_partie:
        raise ErreurDeLecture(Ligne(1, nom_du_fichier), f'le fichier commence par « # Partie {numero_de_partie} · … »')
    titre = m.group(2)
    entetes = [rang for rang, ligne in enumerate(lignes) if ligne == ENTETE_DU_RECAPITULATIF]
    if not entetes:
        raise ErreurDeLecture(Ligne(1, nom_du_fichier), f'la partie n\'a pas son tableau « {ENTETE_DU_RECAPITULATIF} »')
    tables = []
    rang = entetes[0] + 2
    while rang < len(lignes) and lignes[rang].startswith('| '):
        numero = Ligne(rang + 1, nom_du_fichier)
        cellules = _cellules(lignes[rang])
        if cellules is None or len(cellules) != 4:
            raise ErreurDeLecture(numero, 'une ligne du tableau d\'une partie a quatre cases : table, niveau, état, rôle')
        nom, fichier = _nom_et_lien_de_table(numero, cellules[0])
        tables.append((nom, fichier is not None, cellules[1], cellules[2], numero))
        rang += 1
    supprimees = []
    titres = [rang for rang, ligne in enumerate(lignes) if ligne.startswith('#')]
    for k, rang in enumerate(titres):
        m = re.fullmatch(r'## `([a-z][a-z0-9_.]*)`', lignes[rang])
        if m:
            fin = titres[k + 1] if k + 1 < len(titres) else len(lignes)
            supprimees.append((m.group(1), rang, lignes[rang + 1:fin]))
    return numero_de_partie, titre, tables, supprimees


def _lire_l_entete_d_une_table(nom, fichiers, cellules):
    """L'en-tête d'un fichier de table, contrôlé contre sa ligne `cellules` de l'index ; rend le rang de la ligne « ## Description »."""
    lignes = lignes_du_fichier(fichiers[nom + '.md'])
    fichier = nom + '.md'
    if len(lignes) < len(ETIQUETTES_DE_L_ENTETE) + 5 or lignes[0] != f'# `{nom}`' or lignes[1] != '':
        raise ErreurDeLecture(Ligne(1, fichier), f'le fichier commence par « # `{nom}` », une ligne vide, puis l\'en-tête')
    valeurs = {}
    for k, etiquette in enumerate(ETIQUETTES_DE_L_ENTETE):
        ligne = lignes[2 + k]
        debut = f'- {etiquette} : '
        if not ligne.startswith(debut):
            raise ErreurDeLecture(Ligne(3 + k, fichier), f'l\'en-tête a « - {etiquette} : » à cette ligne')
        valeurs[etiquette] = ligne[len(debut):]
    fin = 2 + len(ETIQUETTES_DE_L_ENTETE)
    if lignes[fin].startswith(DEBUT_DE_VOIR_AUSSI):
        for lien in lignes[fin][len(DEBUT_DE_VOIR_AUSSI):].split(' ; '):
            m = re.fullmatch(r'\[(.+)\]\((partie-[0-9]{2}-[a-z0-9-]+\.md)\)', lien)
            if not m or m.group(2) not in fichiers or f'## {m.group(1)}' not in lignes_du_fichier(fichiers[m.group(2)]):
                raise ErreurDeLecture(Ligne(fin + 1, fichier), f'« Voir aussi » : [titre d\'une section](fichier de partie), la section étant dans ce fichier : « {lien} »')
        fin += 1
    if lignes[fin] != '' or lignes[fin + 1] != TITRE_DE_LA_DESCRIPTION:
        raise ErreurDeLecture(Ligne(fin + 1, fichier), f'l\'en-tête est suivi d\'une ligne vide, puis de « {TITRE_DE_LA_DESCRIPTION} »')
    m = re.fullmatch(r'\[([0-9]+) · (.+)\]\((partie-[0-9]{2}-[a-z0-9-]+\.md)\)', valeurs['Partie'])
    if not m or m.group(3) not in fichiers or int(m.group(1)) != int(cellules[2]):
        raise ErreurDeLecture(Ligne(3, fichier), f'« Partie » : [{cellules[2]} · titre](fichier de la partie {cellules[2]}), d\'après l\'index')
    if f'# Partie {m.group(1)} · {m.group(2)}' != lignes_du_fichier(fichiers[m.group(3)])[0]:
        raise ErreurDeLecture(Ligne(3, fichier), f'« Partie » : le titre n\'est pas celui de {m.group(3)}')
    attendu_nom = 'aucun (nouvelle table)' if cellules[1] == '—' else cellules[1]
    if valeurs['Nom dans le code existant'] != attendu_nom:
        raise ErreurDeLecture(Ligne(5, fichier), f'« Nom dans le code existant » est « {attendu_nom} » dans l\'index')
    migration = valeurs['Migration existante']
    if cellules[1] == '—':
        if migration != 'aucune (nouvelle table)':
            raise ErreurDeLecture(Ligne(6, fichier), 'une table nouvelle n\'a pas de migration existante : « aucune (nouvelle table) »')
    elif not re.fullmatch(r'`database/migrations/[0-9A-Za-z_]+\.php`', migration):
        raise ErreurDeLecture(Ligne(6, fichier), 'la migration existante est le chemin d\'un fichier de `database/migrations/`')
    for etiquette, voulu in (('Niveau', cellules[3]), ('État', cellules[4]), ('Ce qui change', cellules[5])):
        if valeurs[etiquette] != voulu:
            raise ErreurDeLecture(Ligne(3 + ETIQUETTES_DE_L_ENTETE.index(etiquette), fichier), f'« {etiquette} » est « {voulu} » dans l\'index')
    return fin + 1


def lire(fichiers):
    """Lit le dossier `cahier/2-base-de-donnees/` (nom de fichier → texte) et rend un dictionnaire : tables générées
    (dans l'ordre des parties, puis de leur tableau), comptes et empreinte."""
    index = _lire_l_index(fichiers)
    noms_de_partie = {}
    for nom in fichiers:
        m = re.fullmatch(r'partie-([0-9]{2})-[a-z0-9-]+\.md', nom)
        if m:
            noms_de_partie[int(m.group(1))] = nom
    if sorted(noms_de_partie) != list(range(1, PARTIE_DES_TABLES_SUPPRIMEES)):
        raise ErreurDeLecture(Ligne(1, FICHIER_DE_L_INDEX), f'le dossier a un fichier de partie pour chaque partie de 1 à {PARTIE_DES_TABLES_SUPPRIMEES - 1}')
    for nom in (FICHIER_DES_TABLES_SUPPRIMEES, FICHIER_DU_CONTROLE):
        if nom not in fichiers:
            raise ErreurDeLecture(Ligne(1, FICHIER_DE_L_INDEX), f'{nom} est introuvable dans le dossier')
    # Les sections de la partie 18 : une par table supprimée, jamais lue plus loin.
    supprimees_de_la_partie_18 = [m.group(1) for ligne in lignes_du_fichier(fichiers[FICHIER_DES_TABLES_SUPPRIMEES])
                                  if (m := re.fullmatch(r'## `([a-z][a-z0-9_.]*)`', ligne))]
    blocs = []
    lues = len(supprimees_de_la_partie_18)
    hors_partie_18 = 0
    vues = set(supprimees_de_la_partie_18)
    for numero_de_partie in sorted(noms_de_partie):
        nom_du_fichier = noms_de_partie[numero_de_partie]
        _, _, tableau, supprimees = _lire_une_partie(nom_du_fichier, fichiers)
        sections = {nom: (rang, corps) for nom, rang, corps in supprimees}
        for nom, lie, niveau, etat, numero in tableau:
            if nom not in index:
                raise ErreurDeLecture(numero, f'{nom} n\'est pas dans l\'index')
            cellules = index[nom][0]
            if int(cellules[2]) != numero_de_partie or cellules[3] != niveau or cellules[4] != etat:
                raise ErreurDeLecture(numero, f'{nom} : la partie, le niveau et l\'état de ce tableau sont ceux de l\'index ({cellules[2]}, {cellules[3]}, {cellules[4]})')
            if nom in vues:
                raise ErreurDeLecture(numero, f'table « {nom} » écrite deux fois')
            vues.add(nom)
            lues += 1
            hors_partie_18 += 1
            if lie:
                fichier = nom + '.md'
                if fichier not in fichiers:
                    raise ErreurDeLecture(numero, f'{nom} est liée à {fichier}, qui n\'est pas dans le dossier')
                rang_de_la_description = _lire_l_entete_d_une_table(nom, fichiers, cellules)
                lignes = lignes_du_fichier(fichiers[fichier])
                table = _Table(nom, numero_de_partie, Ligne(1, fichier))
                table.lignes_du_texte.append((Ligne(1, fichier), f'### `{nom}`'))
                fin_du_texte = len(lignes)
                for k in range(rang_de_la_description + 1, len(lignes)):
                    if lignes[k] == TITRE_DU_CONTROLE_DE_LA_NUIT:
                        fin_du_texte = k
                        table.controle_de_la_nuit = Ligne(k + 1, fichier)
                        _lire_le_controle_de_la_nuit(nom, fichier, lignes, k)
                        break
                table.lignes_du_texte.extend((Ligne(k + 1, fichier), lignes[k]) for k in range(rang_de_la_description + 1, fin_du_texte))
                blocs.append(table)
            else:
                if nom not in sections:
                    raise ErreurDeLecture(numero, f'{nom} : table supprimée sans sa section « ## `{nom}` » dans {nom_du_fichier}')
                rang, corps = sections[nom]
                table = _Table(nom, numero_de_partie, Ligne(rang + 1, nom_du_fichier))
                table.lignes_du_texte.append((table.numero, f'### `{nom}`'))
                debut_du_corps = rang + 2
                table.lignes_du_texte.extend((Ligne(debut_du_corps + k, nom_du_fichier), ligne) for k, ligne in enumerate(corps))
                blocs.append(table)
        if len(sections) != sum(1 for _n, lie, *_ in tableau if not lie):
            raise ErreurDeLecture(Ligne(1, nom_du_fichier), 'une table supprimée du tableau a sa section, et chaque section est une ligne du tableau')
    if vues != set(index):
        raise ErreurDeLecture(Ligne(1, FICHIER_DE_L_INDEX), f'l\'index et les fichiers de partie diffèrent : {", ".join(sorted(vues ^ set(index)))}')
    for nom, (cellules, numero) in index.items():
        if (int(cellules[2]) == PARTIE_DES_TABLES_SUPPRIMEES) != (nom in supprimees_de_la_partie_18):
            raise ErreurDeLecture(numero, f'{nom} : l\'index et {FICHIER_DES_TABLES_SUPPRIMEES} ne sont pas d\'accord sur la partie 18')
    attendus = {nom + '.md' for nom, (cellules, _n) in index.items() if cellules[4] != 'supprimée'}
    en_trop = sorted(nom for nom in fichiers if nom not in attendus and not nom.startswith('partie-') and not nom.startswith('0-'))
    if en_trop:
        raise ErreurDeLecture(Ligne(1, en_trop[0]), 'ce fichier n\'est ni une table de l\'index, ni une partie, ni un fichier 0-')
    tables = []
    techniques_ecartees = []
    supprimees_ecartees = []
    noms_vus = set()
    for table in blocs:
        if table.nom in noms_vus:
            raise ErreurDeLecture(table.numero, f'table « {table.nom} » écrite deux fois')
        noms_vus.add(table.nom)
        _lire_table(table, table.lignes_du_texte[1:])
        if table.partie == PARTIE_DES_TABLES_TECHNIQUES and table.nom not in TABLES_TECHNIQUES_GARDEES:
            techniques_ecartees.append(table.nom)
        elif table.supprimee:
            supprimees_ecartees.append(table.nom)
        else:
            tables.append(table)
    for table in tables:
        cellules = index[table.nom][0]
        ancien_nom = table.metadonnees.get('Ancien nom')
        if ancien_nom != ('aucun (nouvelle table)' if cellules[1] == '—' else cellules[1]):
            raise ErreurDeLecture(table.numero, f'« Ancien nom » de la description est « {ancien_nom} » ; l\'index dit « {cellules[1]} »')
        niveau = table.metadonnees.get('Niveau', '').split(' · portée ')[0]
        if niveau != cellules[3]:
            raise ErreurDeLecture(table.numero, f'« Niveau » de la description est « {niveau} » ; l\'index dit « {cellules[3]} »')
    compiler_les_predicats([(numero, texte, table.colonnes) for table in blocs for numero, texte in table.predicats])
    _verifier_structure(tables)
    _verifier_les_controles_de_la_nuit(tables)
    lignes_du_controle = lignes_du_fichier(fichiers[FICHIER_DU_CONTROLE])
    _verifier_le_fichier_commun_du_controle(lignes_du_controle)
    noms_polymorphes, texte_des_noms = _lire_les_noms_polymorphes(lignes_du_controle, {table.nom for table in blocs if not table.supprimee})
    texte_des_tables = '\n'.join(
        '\n'.join(ligne for _, ligne in table.lignes_du_texte).rstrip('\n') for table in tables
    ) + '\n' + texte_des_noms
    return {
        'noms_polymorphes': noms_polymorphes,
        'tables': tables,
        'lues': lues,
        'hors_partie_18': hors_partie_18,
        'techniques_ecartees': techniques_ecartees,
        'supprimees_ecartees': supprimees_ecartees,
        'version': hashlib.sha256(texte_des_tables.encode('utf-8')).hexdigest(),
    }


def _lire_le_controle_de_la_nuit(nom, fichier, lignes, debut):
    """La section « ## Contrôle de la nuit » d'un fichier de table, qui en est la dernière : un titre, une ligne vide, la
    phrase d'introduction, une ligne vide, puis un bloc SQL qui a au moins une requête (une ligne `select …`), et rien après."""
    if lignes.count(TITRE_DU_CONTROLE_DE_LA_NUIT) != 1:
        raise ErreurDeLecture(Ligne(debut + 1, fichier), f'« {TITRE_DU_CONTROLE_DE_LA_NUIT} » est écrit une fois dans {fichier}')
    corps = lignes[debut + 1:]
    if len(corps) < 4 or corps[0] != '' or corps[1] != PHRASE_DU_CONTROLE_DE_LA_NUIT or corps[2] != '':
        raise ErreurDeLecture(Ligne(debut + 1, fichier), f'{nom} : « {TITRE_DU_CONTROLE_DE_LA_NUIT} » est suivi d\'une ligne vide, de la phrase « {PHRASE_DU_CONTROLE_DE_LA_NUIT} », d\'une ligne vide, puis du bloc SQL')
    if corps[3] != '```sql' or corps[-1] != '```' or any(ligne.startswith('```') for ligne in corps[4:-1]):
        raise ErreurDeLecture(Ligne(debut + 5, fichier), f'{nom} : « {TITRE_DU_CONTROLE_DE_LA_NUIT} » est un bloc SQL (```sql … ```), le dernier texte du fichier, sans autre bloc')
    if not any(ligne.startswith('select ') for ligne in corps[4:-1]):
        raise ErreurDeLecture(Ligne(debut + 5, fichier), f'{nom} : le bloc SQL de « {TITRE_DU_CONTROLE_DE_LA_NUIT} » n\'a aucune requête (« select … »)')


def _verifier_les_controles_de_la_nuit(tables):
    """Toute table d'une société, d'un établissement, d'un lien ou du cabinet a son « ## Contrôle de la nuit » : le contrôle
    de nuit de ses clés, de sa portée et de ses références vit dans le fichier de la table."""
    for table in tables:
        if table.niveau in NIVEAUX_AVEC_CONTROLE_DE_LA_NUIT and table.controle_de_la_nuit is None:
            raise ErreurDeLecture(table.numero, f'{table.nom}, table d\'un niveau contrôlé chaque nuit, n\'a pas de section « {TITRE_DU_CONTROLE_DE_LA_NUIT} » ; l\'écrire à la fin de {table.nom}.md')


def _verifier_le_fichier_commun_du_controle(lignes):
    """Sous « Contrôles par table » de `0-controle-verifier-isolation.md`, plus aucune section « ### `table` » : les
    contrôles d'une table sont dans le fichier de sa table."""
    titres = [k for k, ligne in enumerate(lignes) if ligne == TITRE_DES_CONTROLES_PAR_TABLE]
    if len(titres) != 1:
        raise ErreurDeLecture(Ligne(1, FICHIER_DU_CONTROLE), f'« {TITRE_DES_CONTROLES_PAR_TABLE} » est écrit une fois')
    for k in range(titres[0] + 1, len(lignes)):
        if lignes[k].startswith('## '):
            break
        if lignes[k].startswith('### '):
            raise ErreurDeLecture(Ligne(k + 1, FICHIER_DU_CONTROLE), f'« {lignes[k]} » sous « {TITRE_DES_CONTROLES_PAR_TABLE} » : les contrôles d\'une table sont dans « {TITRE_DU_CONTROLE_DE_LA_NUIT} » du fichier de sa table')


def _designee(table):
    """Vrai quand la table se désigne par un uuid : sa colonne uuid, ou sa clé primaire id quand elle est un uuid."""
    return any(nom in table.colonnes and table.colonnes[nom]['type'] == 'uuid' for nom in ('uuid', 'id'))


def _verifier_structure(tables):
    """Contrôles de structure du plan (1.3), chacun bloquant."""
    par_nom = {t.nom: t for t in tables}
    noms_d_index = {}
    for table in tables:
        for nom, colonne in table.colonnes.items():
            for reference in colonne.get('references', []):
                visee = par_nom.get(reference['table'])
                if visee is None:
                    raise ErreurDeLecture(table.numero, f'{table.nom}.{nom} : la référence json « {reference["chemin"]} » vise une table qui n\'est pas générée : {reference["table"]}')
                if not _designee(visee):
                    raise ErreurDeLecture(table.numero, f'{table.nom}.{nom} : la référence json « {reference["chemin"]} » vise {visee.nom}, qui n\'a pas d\'uuid')
        for unicite in table.unicites:
            if unicite['nom'] in noms_d_index:
                raise ErreurDeLecture(table.numero, f'nom d\'unicité « {unicite["nom"]} » déjà pris par {noms_d_index[unicite["nom"]]}')
            noms_d_index[unicite['nom']] = table.nom
        noms_des_regles = [u['nom'] for u in table.unicites] + [c['nom'] for c in table.cles] + [c['nom'] for c in table.controles]
        for nom in noms_des_regles:
            if noms_des_regles.count(nom) > 1:
                raise ErreurDeLecture(table.numero, f'{table.nom} : deux règles portent le nom « {nom} »')
        if table.niveau == 'etablissement':
            colonne = table.colonnes.get('etablissement_id')
            if colonne is None or colonne['nul']:
                raise ErreurDeLecture(table.numero, f'{table.nom}, table d\'un établissement, a etablissement_id non nul (RG-BD-03)')
        if table.niveau in ('societe', 'cabinet', 'lien', 'lien_etablissement'):
            colonne = table.colonnes.get('societe_id')
            if colonne is None or colonne['nul']:
                raise ErreurDeLecture(table.numero, f'{table.nom}, table d\'une société, a societe_id non nul (RG-BD-02)')
        for cle in table.cles:
            cible = par_nom.get(cle['table'])
            if cible is None:
                raise ErreurDeLecture(table.numero, f'{cle["nom"]} vise une table qui n\'est pas générée : {cle["table"]}')
            for source in cle['colonnes']:
                if source not in table.colonnes:
                    raise ErreurDeLecture(table.numero, f'{cle["nom"]} part d\'une colonne inconnue : {source}')
            for nom in cle['vers']:
                if nom not in cible.colonnes:
                    raise ErreurDeLecture(table.numero, f'{cle["nom"]} vise une colonne inconnue : {cible.nom}.{nom}')
            ensembles = [set(u['colonnes']) for u in cible.unicites
                         if u['ou'] is None and all(isinstance(c, str) for c in u['colonnes']) and len(u['colonnes']) == len(cle['vers'])]
            if set(cle['vers']) not in ensembles:
                raise ErreurDeLecture(table.numero, f'{cle["nom"]} vise ({", ".join(cle["vers"])}) de {cible.nom}, qui n\'est ni sa clé primaire ni une unicité non partielle')
            for source, nom in zip(cle['colonnes'], cle['vers']):
                if _type_de_base(table.colonnes[source]) != _type_de_base(cible.colonnes[nom]):
                    raise ErreurDeLecture(table.numero, f'{cle["nom"]} : {source} et {cible.nom}.{nom} ne sont pas du même type')
            if table.niveau == 'cabinet' and cible.niveau == 'etablissement':
                raise ErreurDeLecture(table.numero, f'{cle["nom"]} : une table du cabinet ne vise jamais une table d\'un établissement (RG-BD-05)')
            _verifier_la_portee_de_la_cle(table, cle, cible)


def _colonne_de_la_societe(table, colonne):
    """Vrai quand `colonne` de `table` porte une société : societe_id, ou une colonne dont la clé simple vise societes (id)."""
    return colonne == 'societe_id' or any(c['colonnes'] == [colonne] and c['table'] == 'societes' and c['vers'] == ['id'] for c in table.cles)


def est_ancre(table, cle):
    """La clé d'une table d'un établissement sans societe_id vers son établissement : etablissement_id → etablissements (id)."""
    return (table.niveau == 'etablissement' and 'societe_id' not in table.colonnes and cle['colonnes'] == ['etablissement_id']
            and cle['table'] == 'etablissements' and cle['vers'] == ['id'])


def portee_de_la_cle(table, cle, cible):
    """Ce que la clé d'une ligne de `table` vers `cible` doit porter de la ligne (CLAUDE.md, point 2) : 'societe' vers une
    table d'une société, 'etablissement' vers une table d'un établissement, None pour une table qui n'est pas d'une
    société (référentiel, table dérivée), la clé de la société de la ligne (vers societes) et l'ancre (est_ancre).
    cles-de-la-societe.test.js éprouve contre la base chaque clé en service qui a une portée, et C11 exige sa ligne dans
    cahier/6."""
    if table.niveau not in NIVEAUX_D_UNE_SOCIETE or cle['table'] == 'societes' or est_ancre(table, cle):
        return None
    if cible.niveau in NIVEAUX_DES_TABLES_D_UNE_SOCIETE:
        return 'societe'
    if cible.niveau == 'etablissement':
        return 'etablissement'
    return None


def lie_a_sa_societe(table, cle, cible):
    """Vrai quand une paire de colonnes de la clé va d'une colonne de la société de la ligne (societe_id, cabinet_id,
    client_societe_id) à la colonne de la société de la cible (societe_id, ou une colonne dont la clé vise societes)."""
    return any(source in COLONNES_DE_LA_SOCIETE and _colonne_de_la_societe(cible, vers) for source, vers in zip(cle['colonnes'], cle['vers']))


def lie_a_son_etablissement(cle):
    """Vrai quand une paire de colonnes de la clé va de etablissement_id de la ligne à etablissement_id de la cible."""
    return ('etablissement_id', 'etablissement_id') in zip(cle['colonnes'], cle['vers'])


def _verifier_la_portee_de_la_cle(table, cle, cible):
    """CLAUDE.md, point 2 : toute clé d'une table d'un établissement, d'une société, d'un cabinet ou d'un lien vers une
    table d'une société porte la société de la ligne (clé composée vers une unicité (societe_id, id)), et vers une table
    d'un établissement son établissement (clé composée (etablissement_id, …) vers une unicité (etablissement_id, id)) ;
    seules passent la clé d'une table d'un établissement vers son établissement (est_ancre) et la clé simple vers users
    que cahier/2 déclare, avec sa raison et le déclencheur nommé de la table qui refuse tout compte d'une autre société
    (sa phrase est exigée comme celle de tout déclencheur nommé)."""
    portee = portee_de_la_cle(table, cle, cible)
    if portee == 'etablissement' and not lie_a_son_etablissement(cle):
        raise ErreurDeLecture(table.numero, f'{cle["nom"]} vise une table d\'un établissement sans etablissement_id (clé composée)')
    exception = cle.get('exception')
    if exception is not None:
        if portee != 'societe':
            raise ErreurDeLecture(table.numero, f'{cle["nom"]} : « clé simple » déclarée sans objet, la clé n\'a pas à porter de société')
        if exception['declencheur'] not in table.declencheurs or famille_du_declencheur(table.nom, exception['declencheur']) is not None:
            raise ErreurDeLecture(table.numero, f'{cle["nom"]} est gardée par « {exception["declencheur"]} », qui n\'est pas un déclencheur '
                                                f'nommé de {table.nom}')
        return
    if portee == 'societe' and not lie_a_sa_societe(table, cle, cible):
        raise ErreurDeLecture(table.numero, f'{cle["nom"]} vise {cible.nom}, une table d\'une société, sans la société de la ligne : '
                                            'clé composée (societe_id, …) vers une unicité (societe_id, id), ou « ; clé simple : raison ; '
                                            'gardée par `déclencheur` » (CLAUDE.md, point 2)')


def lignes_du_referentiel(fichiers, nom_de_table):
    """Rend les lignes de la liste « - Lignes : » d'une table, chacune un dictionnaire colonne → valeur (contrôle C14)."""
    for table in lire(fichiers)['tables']:
        if table.nom == nom_de_table:
            return [valeurs for _, valeurs in table.lignes]
    raise KeyError(nom_de_table)


def _js(valeur):
    """Écrit une valeur en JavaScript, de façon stable."""
    if valeur is None:
        return 'null'
    if valeur is True:
        return 'true'
    if valeur is False:
        return 'false'
    if isinstance(valeur, int):
        return str(valeur)
    if isinstance(valeur, str):
        if "'" in valeur and '"' not in valeur:
            return '"' + valeur.replace('\\', '\\\\') + '"'
        return "'" + valeur.replace('\\', '\\\\').replace("'", "\\'") + "'"
    if isinstance(valeur, list):
        return '[' + ', '.join(_js(v) for v in valeur) + ']'
    if isinstance(valeur, dict):
        if not valeur:
            return '{}'
        return '{ ' + ', '.join(f'{_cle_js(k)}: {_js(v)}' for k, v in valeur.items()) + ' }'
    raise TypeError(type(valeur))


def _cle_js(cle):
    return cle if re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*', cle) else _js(cle)


def _liste_js(nom, elements, retrait):
    if not elements:
        return f'{retrait}{nom}: [],'
    return '\n'.join([f'{retrait}{nom}: ['] + [f'{retrait}  {_js(e)},' for e in elements] + [f'{retrait}],'])


def generer(fichiers):
    """Rend le texte de `base/schema.js`, d'après les fichiers du dossier (nom → texte)."""
    cahier = lire(fichiers)
    sortie = [
        '/* Schéma de la base de la maquette, généré par maquette/outils/generer_schema.py depuis cahier/2-base-de-donnees/.',
        '   Ne pas modifier à la main : changer cahier/2, relancer le script et relire le diff (plan, 1.3 ; contrôle C1). */',
        'const SCHEMA = Object.freeze({',
        f"  version: '{cahier['version']}',",
        '  tables: {',
    ]
    for table in sorted(cahier['tables'], key=lambda t: t.nom):
        sortie.append(f'    {table.nom}: {{')
        sortie.append(f'      partie: {table.partie},')
        sortie.append(f"      niveau: '{table.niveau}',")
        sortie.append('      colonnes: {')
        for nom, colonne in table.colonnes.items():
            sortie.append(f'        {nom}: {_js(colonne)},')
        sortie.append('      },')
        sortie.append(_liste_js('unicites', table.unicites, '      '))
        sortie.append(_liste_js('cles', table.cles, '      '))
        sortie.append(_liste_js('controles', table.controles, '      '))
        sortie.append(_liste_js('declencheurs', table.declencheurs, '      '))
        sortie.append('    },')
    sortie.append('  },')
    sortie.append('  nomsPolymorphes: {')
    for nom, table in cahier['noms_polymorphes'].items():
        sortie.append(f"    {nom}: '{table}',")
    sortie += [
        '  },',
        '});',
        '(function gelerEnProfondeur(objet) {',
        '  Object.values(objet).forEach((valeur) => {',
        "    if (valeur !== null && typeof valeur === 'object') {",
        '      Object.freeze(valeur);',
        '      gelerEnProfondeur(valeur);',
        '    }',
        '  });',
        '})(SCHEMA);',
        '',
    ]
    return '\n'.join(sortie)


def compte(fichiers):
    """Rend la phrase du compte des tables, imprimée par le script."""
    cahier = lire(fichiers)
    return (
        f"{cahier['lues']} tables lues, {cahier['hors_partie_18']} hors partie 18, {len(cahier['tables'])} générées "
        f"({len(cahier['techniques_ecartees'])} techniques de la partie 17 écartées : {', '.join(cahier['techniques_ecartees'])} ; "
        f"{len(cahier['supprimees_ecartees'])} supprimée écartée : {', '.join(cahier['supprimees_ecartees']) or 'aucune'})"
    )


def controle_c1(chemin_du_dossier, chemin_du_schema):
    """Contrôle C1 : rend None si le schéma du dépôt est celui que donne le dossier `cahier/2`, sinon le message d'échec."""
    try:
        attendu = generer(lire_dossier(chemin_du_dossier))
    except ErreurDeLecture as erreur:
        return f'{MESSAGE_C1} ({erreur})'
    except ErreurDeNode as erreur:
        return f'contrôle impossible : {erreur}'
    chemin = pathlib.Path(chemin_du_schema)
    if not chemin.exists() or chemin.read_bytes() != attendu.encode('utf-8'):
        return MESSAGE_C1
    return None


def main(arguments):
    if len(arguments) != 2:
        print('usage : python3 maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js', file=sys.stderr)
        return 2
    try:
        fichiers = lire_dossier(arguments[0])
        schema = generer(fichiers)
    except (ErreurDeLecture, ErreurDeNode) as erreur:
        print(erreur, file=sys.stderr)
        return 1
    sortie = pathlib.Path(arguments[1])
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_bytes(schema.encode('utf-8'))
    print(compte(fichiers))
    print('écrit', sortie, len(schema.encode('utf-8')), 'octets')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
