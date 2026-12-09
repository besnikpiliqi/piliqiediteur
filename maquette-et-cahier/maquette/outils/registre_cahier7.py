"""Le registre du cahier des tests de PILIQI (cahier/7-tests-de-piliqi/registre.md) et le contrôle C16.

Le registre relie chaque puce des règles de l'éditeur (les fichiers de .claude/rules/, et les puces de CLAUDE.md sous
« Protocole de rigueur », « Produit » et « Décisions de l'éditeur ») au fichier de cahier/7 qui décrit son test, à ses
lots de cahier/5 et à la sorte de son test. Ce script tire des règles la liste des puces et leurs extraits, pour
qu'aucun extrait ne se recopie à la main, et contrôle le cahier des tests (C16).

Commandes :
- `puces <règles> [--claude CLAUDE.md]` : chaque puce, avec son fichier, sa section, son niveau et son extrait ;
- `squelette <règles> [--claude CLAUDE.md] [--plan cahier/5]` : le registre complet, colonnes à remplir proposées
  depuis les citations des lots de cahier/5 (« Règles appliquées ») et le module de chaque lot ;
- `completer <règles> --registre registre.md [--claude CLAUDE.md] [--plan cahier/5]` : réécrit le registre dans
  l'ordre des règles, garde chaque ligne déjà remplie dont l'extrait désigne encore une puce, ajoute les puces
  nouvelles avec la proposition du squelette, et nomme les lignes dont l'extrait ne désigne plus rien ;
- `controler <règles> --claude CLAUDE.md --cahier <dossier cahier>` : le contrôle C16 ; rend 1 au moindre échec ;
- `cles --cahier <dossier cahier>` : la liste des entrées de cahier/7 (fichier de test, méthode, lot, groupe),
  en JSON, que PILIQI garde dans tests/Fixtures/cahier-des-tests.json (0-lire-ce-cahier.md).

Le dossier des règles et CLAUDE.md se donnent toujours en argument : les règles de l'éditeur à jour sont celles du
dépôt principal (.claude/rules/ de la branche de la maquette date d'avant leur réécriture).

C16 échoue quand :
1. une puce des règles n'a pas sa ligne dans le registre, ou en a deux ;
2. un extrait du registre ne désigne aucune puce de son fichier (il n'existe plus mot pour mot), ou en désigne deux,
   ou compte moins de huit mots sans être toute sa puce ;
3. une ligne du registre a une colonne vide ou hors de ses valeurs (fichier de cahier/7 inconnu, lot inconnu, sorte
   inconnue, « aucun test » sans sa raison, « aucun test » avec un fichier ou un lot) ;
4. une clé de test citée par cahier/6 n'a pas son entrée dans cahier/7, pour un fichier de cahier/7 déjà écrit (les
   autres clés vont dans NOTES, avec le fichier qu'elles attendent) ;
5. une entrée de cahier/7 n'est citée ni par cahier/6 ni par le registre (ses « Règles protégées » ne citent aucun
   extrait du registre, ni une règle de cahier/2) ;
6. une entrée cite un extrait que le registre n'a pas, ou un extrait dont la ligne ne nomme pas le fichier de l'entrée ;
7. une ligne du registre nomme un fichier de cahier/7 déjà écrit, et aucune entrée de ce fichier ne la cite ;
8. une clé est décrite deux fois dans cahier/7, une entrée n'a pas l'un de ses champs, son fichier n'est pas sous
   tests/Unit, tests/Feature ou tests/Browser, son champ « Lot » ne commence pas par un lot de cahier/5, ou son champ
   « Groupe » n'est ni « aucun », ni concurrence, navigateurs ou protections.
"""
import argparse
import pathlib
import re
import sys
import unicodedata

sys.dont_write_bytecode = True

MOTS_MINIMUM = 8
DESCENDANTES_HERITEES = 12
DOSSIER_DU_CAHIER_DES_TESTS = '7-tests-de-piliqi'
REGISTRE = 'registre.md'
TESTS_GENERAUX = 'tests-generaux.md'
LIRE_CE_CAHIER = '0-lire-ce-cahier.md'
CORRESPONDANCE = '6-correspondance-base-maquette.md'

# Les vingt-six modules de la maquette (PLAN-BASE-DANS-LE-NAVIGATEUR.md, partie 2) : le fichier de cahier/7 de chacun,
# et les lots de cahier/5 que sa « Phase de cahier/5 » lui donne. L35 (TVA de la société) va au module 10, qui la
# conçoit (le module 3 n'en prend que les taux) ; L57 (banque de la société) va au module 10, qui la nomme ; L45 (OSS)
# va au module 7, qui tient son compteur. L85, L87 et CT1 à CT5 n'ont pas de module : leurs tests sont généraux.
FICHIERS_DES_MODULES = {
    1: 'module-01-socle.md',
    2: 'module-02-inscription-et-connexion.md',
    3: 'module-03-parametres-fiscaux.md',
    4: 'module-04-catalogue.md',
    5: 'module-05-produits-achats-et-stock.md',
    6: 'module-06-ventes-et-caisse.md',
    7: 'module-07-devis-et-envois.md',
    8: 'module-08-activites-des-etablissements.md',
    9: 'module-09-facture-electronique.md',
    10: 'module-10-charges-et-tva.md',
    11: 'module-11-tableaux-de-bord.md',
    12: 'module-12-livre-de-police.md',
    13: 'module-13-cabinets.md',
    14: 'module-14-lectures-du-cabinet.md',
    15: 'module-15-echanges-et-mon-cabinet.md',
    16: 'module-16-production-comptable-1.md',
    17: 'module-17-production-comptable-2.md',
    18: 'module-18-autres-missions.md',
    19: 'module-19-stock-avance.md',
    20: 'module-20-pieces-jointes-et-contacts.md',
    21: 'module-21-donnees-personnelles.md',
    22: 'module-22-api-et-webhooks.md',
    23: 'module-23-integrations-et-paiement-en-ligne.md',
    24: 'module-24-abonnements.md',
    25: 'module-25-administration-de-l-editeur.md',
    26: 'module-26-ecrans-communs.md',
}
LOTS_DES_MODULES = {
    1: ('L01', 'L02', 'L03', 'L04', 'L05', 'L06', 'L08', 'L11', 'L12'),
    2: ('L07', 'L09'),
    3: ('L10',),
    4: ('L13', 'L14', 'L15'),
    5: ('L17', 'L18', 'L19'),
    6: ('L16', 'L20', 'L21', 'L22', 'L23', 'L24', 'L26'),
    7: ('L25', 'L27', 'L45'),
    8: ('L30', 'L31', 'L32', 'L33'),
    9: ('L38', 'L39', 'L40', 'L41'),
    10: ('L34', 'L35', 'L57'),
    11: ('L28', 'L29', 'L36', 'L37'),
    12: ('L42', 'L43', 'L44'),
    13: ('L46', 'L47', 'L48', 'L51'),
    14: ('L49', 'L50'),
    15: ('L52', 'L70'),
    16: ('L53', 'L54', 'L55', 'L56', 'L58', 'L59'),
    17: ('L60', 'L61', 'L62', 'L63', 'L64', 'L65', 'L66', 'L67', 'L68', 'L69'),
    18: ('L71', 'L72', 'L73', 'L74', 'L75', 'L76', 'L77'),
    19: ('L78',),
    20: ('L79',),
    21: ('L80',),
    22: ('L81',),
    23: ('L82',),
    24: ('L83',),
    25: ('L84',),
    26: ('L86', 'L88'),
}
LOTS_SANS_MODULE = ('L85', 'L87', 'CT1', 'CT2', 'CT3', 'CT4', 'CT5')
LOTS = tuple(f'L{n:02d}' for n in range(1, 89)) + ('CT1', 'CT2', 'CT3', 'CT4', 'CT5')
FICHIERS_DU_CAHIER = (TESTS_GENERAUX,) + tuple(FICHIERS_DES_MODULES.values())
SORTES = ('base', 'action', 'écran ou geste', 'calcul', 'concurrence', 'général')
AUCUN_TEST = 'aucun test'
SECTIONS_DE_CLAUDE = ('Protocole de rigueur', 'Produit', "Décisions de l'éditeur")
ENTETE_DU_REGISTRE = ('Niv.', 'Section', 'Extrait', 'Cahier des tests', 'Lots', 'Sorte')
CHAMPS_D_UNE_ENTREE = ('Lot', 'Groupe', 'Règles protégées', 'Données de départ', 'Geste', 'Résultat attendu', "Variantes d'isolation")
CLE_DE_TEST = re.compile(r'`(tests/[A-Za-z0-9_/]+)` · `([a-z0-9_]+)`')
ENTREE = re.compile(r'^### (`tests/[A-Za-z0-9_/]+` · `[a-z0-9_]+`)\s*$')
CITATION_D_UNE_REGLE = re.compile(r'^\s*- `([A-Za-z-]+\.md)` · (.+?)\s*$')
CITATION_DE_CAHIER_2 = re.compile(r'^\s*- `cahier/2` · (RG-BD-0[1-8]|`[a-z0-9_]+\.[a-z0-9_]+`)')
PUCE = re.compile(r'^( *)(?:- |(\d+)\. )(.*)$')
TITRE = re.compile(r'^(#{1,6}) (.*)$')


class Puce:
    """Une puce d'un fichier de règles : son fichier, sa section, son niveau (1 pour une puce de tête), son texte
    (sans le tiret ni l'indentation), sa ligne et l'indice de sa puce mère dans la liste du fichier (None en tête)."""

    def __init__(self, fichier, section, niveau, texte, ligne, mere, racine):
        self.fichier = fichier
        self.section = section
        self.niveau = niveau
        self.texte = texte
        self.ligne = ligne
        self.mere = mere
        self.racine = racine
        self.extrait = None


def normaliser(texte):
    """Le texte d'une puce, ses blancs réduits à une espace ; tout autre caractère reste tel qu'écrit."""
    return ' '.join(texte.split())


def sans_accents(texte):
    return ''.join(c for c in unicodedata.normalize('NFD', texte) if unicodedata.category(c) != 'Mn')


def section_de_claude(titre):
    for section in SECTIONS_DE_CLAUDE:
        if titre == section or titre.startswith(section + ' '):
            return section
    return None


def lire_puces(chemin, nom, claude=False):
    """Les puces d'un fichier, dans l'ordre. Un fichier de règles : tout ce qui suit son en-tête YAML. CLAUDE.md :
    seulement les sections de SECTIONS_DE_CLAUDE (le point numéroté du protocole est une puce de tête). Une ligne
    qui n'est ni un titre, ni une puce, ni vide, ni le paragraphe d'introduction d'une section arrête le script : une
    puce écrite sur deux lignes ne se lirait pas en entier."""
    lignes = pathlib.Path(chemin).read_text(encoding='utf-8').split('\n')
    debut = 0
    if not claude and lignes and lignes[0].strip() == '---':
        debut = 1
        while debut < len(lignes) and lignes[debut].strip() != '---':
            debut += 1
        debut += 1
    puces = []
    section = None
    gardee = not claude
    pile = []
    apres_une_puce = False
    for numero in range(debut, len(lignes)):
        ligne = lignes[numero]
        if claude and ligne.startswith('<'):
            gardee = False
            pile = []
            apres_une_puce = False
            continue
        titre = TITRE.match(ligne)
        if titre:
            texte_du_titre = titre.group(2).strip()
            pile = []
            apres_une_puce = False
            if claude:
                niveau_du_titre = len(titre.group(1))
                trouvee = section_de_claude(texte_du_titre)
                if trouvee:
                    gardee = True
                    section = texte_du_titre if niveau_du_titre <= 2 else f'{section_de_claude_courante(section)} › {texte_du_titre}'
                elif niveau_du_titre <= 2:
                    gardee = False
                elif gardee:
                    section = f'{section_de_claude_courante(section)} › {texte_du_titre}'
            else:
                if len(titre.group(1)) >= 2:
                    section = texte_du_titre
            continue
        if not gardee:
            continue
        puce = PUCE.match(ligne)
        if not puce:
            if not ligne.strip():
                apres_une_puce = False
                continue
            if ligne.startswith(' ') or apres_une_puce:
                raise ValueError(f'{nom}:{numero + 1} : ligne qui suit une puce sans en être une ; une puce s\'écrit sur une seule ligne')
            continue
        apres_une_puce = True
        retrait = len(puce.group(1))
        while pile and pile[-1][0] >= retrait:
            pile.pop()
        mere = pile[-1][1] if pile else None
        texte = puce.group(3)
        if puce.group(2):
            texte = f'{puce.group(2)}. {texte}'
        racine = puces[mere].racine if mere is not None else len(puces)
        puces.append(Puce(nom, section, len(pile) + 1, normaliser(texte), numero + 1, mere, racine))
        pile.append((retrait, len(puces) - 1))
    return puces


def section_de_claude_courante(section):
    if section is None:
        return ''
    return section.split(' › ')[0]


def poser_les_extraits(puces):
    """L'extrait de chaque puce : ses premiers mots, au moins MOTS_MINIMUM, allongés mot par mot jusqu'à n'apparaître
    qu'une fois dans le texte des puces du fichier ; toute la puce si elle est plus courte ou si elle n'est jamais seule
    (puce en double, que le contrôle signale). Un extrait qui couperait un passage entre accents graves s'allonge
    jusqu'à le refermer. Rend la liste des puces jamais seules."""
    textes = [p.texte for p in puces]
    tout = '\n'.join(textes)
    doubles = []
    for puce in puces:
        mots = puce.texte.split(' ')
        n = min(MOTS_MINIMUM, len(mots))
        while True:
            extrait = ' '.join(mots[:n])
            if extrait.count('`') % 2 == 0 and tout.count(extrait) == 1:
                break
            if n >= len(mots):
                if tout.count(extrait) != 1:
                    doubles.append(puce)
                break
            n += 1
        puce.extrait = ' '.join(mots[:n])
    return doubles


def puces_des_regles(dossier, claude=None):
    """{fichier: [Puce]} pour chaque fichier .md du dossier des règles (ordre alphabétique), puis CLAUDE.md."""
    resultat = {}
    for chemin in sorted(pathlib.Path(dossier).glob('*.md')):
        resultat[chemin.name] = lire_puces(chemin, chemin.name)
    if claude:
        resultat['CLAUDE.md'] = lire_puces(claude, 'CLAUDE.md', claude=True)
    for puces in resultat.values():
        poser_les_extraits(puces)
    return resultat


def designe(extrait, texte):
    """Un extrait désigne une puce quand il est le début de son texte, coupé entre deux mots."""
    return texte == extrait or texte.startswith(extrait + ' ')


def section_affichee(puce, puces):
    if puce.mere is None:
        return puce.section or ''
    mots = puces[puce.racine].texte.split(' ')
    tete = puces[puce.racine].texte.split(' : ')[0]
    if len(tete.split(' ')) > 6:
        tete = ' '.join(mots[:6]) + ' …'
    return f'{puce.section} › {tete}'


def echapper(texte):
    return texte.replace('|', '\\|')


def cellules(ligne):
    """Les cellules d'une ligne de tableau markdown, « \\| » rendu à « | »."""
    morceaux = re.split(r'(?<!\\)\|', ligne.strip())
    return [m.strip().replace('\\|', '|') for m in morceaux[1:-1]]


# ---------------------------------------------------------------------------------------------------------------------
# Les citations des règles dans cahier/5 : chaque lot cite ses règles par « `fichier.md`, « premiers mots de la puce » ».
# ---------------------------------------------------------------------------------------------------------------------

ORDINAUX = {'première': 1, 'deuxième': 2, 'troisième': 3, 'quatrième': 4, 'cinquième': 5, 'sixième': 6, 'septième': 7, 'huitième': 8, 'neuvième': 9, 'dixième': 10}


def guillemets(texte, debut):
    """Le contenu du passage « … » qui commence à `debut`, guillemets imbriqués compris, et la position qui le suit."""
    profondeur = 0
    for i in range(debut, len(texte)):
        if texte[i] == '«':
            profondeur += 1
        elif texte[i] == '»':
            profondeur -= 1
            if profondeur == 0:
                return texte[debut + 1:i].strip(), i + 1
    return texte[debut + 1:].strip(), len(texte)


def citations_d_une_ligne(ligne):
    """[(fichier, citation ou None pour « en entier », qualificatif)] d'une ligne de cahier/5. Le qualificatif est
    « tout » (« et ses sous-puces »), une liste de rangs de sous-puces, « dernière », ou None."""
    resultat = []
    for appel in re.finditer(r'`([a-z-]+\.md)`', ligne):
        fichier = appel.group(1)
        position = appel.end()
        suite = ligne[position:position + 12]
        if suite.startswith(' en entier'):
            resultat.append((fichier, None, None))
            continue
        while True:
            reste = ligne[position:]
            m = re.match(r'\s*(?:,|et|, et)?\s*«', reste)
            if not m:
                break
            debut = position + m.end() - 1
            citation, position = guillemets(ligne, debut)
            qualificatif = None
            apres = ligne[position:position + 80]
            q = re.match(r' et (?:toutes )?ses sous-puces((?: \d+ à \d+,?| \d+,?| et \d+)*)', apres)
            if q:
                rangs = q.group(1)
                if rangs.strip():
                    liste = []
                    for a, b in re.findall(r'(\d+)(?: à (\d+))?', rangs):
                        liste += list(range(int(a), int(b or a) + 1))
                    qualificatif = liste
                else:
                    qualificatif = 'tout'
                position += q.end()
            q = re.match(r' \((première|deuxième|troisième|quatrième|cinquième|sixième|septième|huitième|neuvième|dixième|dernière) sous-puce', apres)
            if q:
                qualificatif = 'dernière' if q.group(1) == 'dernière' else [ORDINAUX[q.group(1)]]
            resultat.append((fichier, citation, qualificatif))
    return resultat


def lots_des_citations(plan, regles):
    """{(fichier, indice de puce): {lots}} tirés des lots de cahier/5, et la liste des citations qui ne désignent
    aucune puce ou en désignent plusieurs (à corriger dans cahier/5). Une puce citée donne son lot à ses sous-puces
    quand la citation dit « et ses sous-puces », quand elle est un titre de partie (au plus MOTS_MINIMUM mots, ou
    finie par « : »), ou quand elle en a au plus DESCENDANTES_HERITEES ; la tête d'un thème entier (« Comptes et équipe », suivie de toutes les règles du fichier) ne donne son lot qu'à elle-même.
    Une citation qui nomme des sous-puces (« ses sous-puces 1 à 8 », « deuxième sous-puce ») ne donne le lot qu'à
    celles-là et à leurs propres sous-puces."""
    lots = {}
    problemes = []
    lot = None
    for ligne in pathlib.Path(plan).read_text(encoding='utf-8').split('\n'):
        titre = re.match(r'^#### ((?:L\d\d|CT\d)) · ', ligne)
        if titre:
            lot = titre.group(1)
            continue
        if ligne.startswith('## ') or ligne.startswith('### '):
            lot = None
            continue
        if lot is None:
            continue
        for fichier, citation, qualificatif in citations_d_une_ligne(ligne):
            puces = regles.get(fichier)
            if puces is None:
                problemes.append(f'{lot} : `{fichier}` n\'est pas un fichier de règles')
                continue
            if citation is None:
                for i in range(len(puces)):
                    lots.setdefault((fichier, i), set()).add(lot)
                continue
            cible = normaliser(citation)
            trouvees = [i for i, p in enumerate(puces) if designe(cible, p.texte) or p.texte.startswith(cible)]
            if not trouvees:
                trouvees = [i for i, p in enumerate(puces) if cible in p.texte]
            if not trouvees:
                cible_sans = sans_accents(cible).lower()
                trouvees = [i for i, p in enumerate(puces) if cible_sans in sans_accents(p.texte).lower()]
            if not trouvees:
                problemes.append(f'{lot} : `{fichier}`, « {citation} » ne désigne aucune puce')
                continue
            if len(trouvees) > 1:
                niveau = min(puces[i].niveau for i in trouvees)
                plus_hautes = [i for i in trouvees if puces[i].niveau == niveau]
                if len(plus_hautes) > 1:
                    problemes.append(f'{lot} : `{fichier}`, « {citation} » désigne {len(plus_hautes)} puces ; la première est prise (ligne {puces[plus_hautes[0]].ligne})')
                trouvees = plus_hautes[:1]
            mere = trouvees[0]
            lots.setdefault((fichier, mere), set()).add(lot)
            filles = [i for i, p in enumerate(puces) if p.mere == mere]
            titre_de_partie = len(puces[mere].texte.split(' ')) <= MOTS_MINIMUM or puces[mere].texte.endswith(':')
            if qualificatif == 'tout' or (qualificatif is None and (titre_de_partie or len(descendantes(puces, mere)) <= DESCENDANTES_HERITEES)):
                for i in descendantes(puces, mere):
                    lots.setdefault((fichier, i), set()).add(lot)
            elif qualificatif is not None and qualificatif != 'tout':
                rangs = [len(filles)] if qualificatif == 'dernière' else qualificatif
                for rang in rangs:
                    if 1 <= rang <= len(filles):
                        for i in [filles[rang - 1]] + descendantes(puces, filles[rang - 1]):
                            lots.setdefault((fichier, i), set()).add(lot)
                    else:
                        problemes.append(f'{lot} : `{fichier}`, « {citation} » n\'a pas de sous-puce {rang}')
    return lots, problemes


def descendantes(puces, indice):
    resultat = []
    for i in range(indice + 1, len(puces)):
        p = puces[i].mere
        while p is not None and p != indice:
            p = puces[p].mere
        if p == indice:
            resultat.append(i)
        elif puces[i].niveau <= puces[indice].niveau:
            break
    return resultat


def module_d_un_lot(lot):
    for module, lots in LOTS_DES_MODULES.items():
        if lot in lots:
            return module
    return None


def trier_les_lots(lots):
    return sorted(set(lots), key=lambda l: (l.startswith('CT'), int(l[1:]) if l.startswith('L') else int(l[2:])))


def fichiers_des_lots(lots):
    fichiers = []
    for lot in trier_les_lots(lots):
        module = module_d_un_lot(lot)
        fichier = FICHIERS_DES_MODULES[module] if module else TESTS_GENERAUX
        if fichier not in fichiers:
            fichiers.append(fichier)
    return sorted(fichiers, key=FICHIERS_DU_CAHIER.index)


def sorte_proposee(texte):
    """Une proposition de sorte, à relire : base, concurrence, calcul, écran ou geste, sinon action."""
    t = sans_accents(texte).lower()
    sortes = []
    if re.search(r'la base (le )?(refuse|garantit|tient|n.accepte)|en base|(contrainte|garde|cle|unicite)s? en base|\(unique en base\)', t):
        sortes.append('base')
    if re.search(r'simultan|en meme temps|concurren', t):
        sortes.append('concurrence')
    if re.search(r'arrondi|centime|taux|tva d.une|calcul|\d+ ?%|prorata|ht\b|ttc', t):
        sortes.append('calcul')
    if re.search(r'ecran|affiche|menu|bouton|page |onglet|fenetre|montre', t):
        sortes.append('écran ou geste')
    if not sortes or not ({'base', 'calcul'} & set(sortes)):
        sortes.insert(0, 'action')
    return ', '.join(dict.fromkeys(sortes))


# ---------------------------------------------------------------------------------------------------------------------
# Écriture et lecture du registre.
# ---------------------------------------------------------------------------------------------------------------------

def proposition(puce, lots):
    if not lots:
        return ('', '', sorte_proposee(puce.texte))
    return (' ; '.join(f'`{f}`' for f in fichiers_des_lots(lots)), ' ; '.join(trier_les_lots(lots)), sorte_proposee(puce.texte))


def ecrire_le_registre(regles, colonnes, entete):
    """Le texte du registre : l'en-tête donné, puis une section par fichier de règles, une ligne par puce.
    `colonnes[(fichier, indice)]` donne (cahier des tests, lots, sorte)."""
    lignes = [entete.rstrip('\n'), '']
    for fichier, puces in regles.items():
        lignes += [f'## `{fichier}`', '', '| ' + ' | '.join(ENTETE_DU_REGISTRE) + ' |', '| ' + ' | '.join('---' for _ in ENTETE_DU_REGISTRE) + ' |']
        for i, puce in enumerate(puces):
            cahier, lots, sorte = colonnes.get((fichier, i), ('', '', ''))
            lignes.append(f'| {puce.niveau} | {echapper(section_affichee(puce, puces))} | {echapper(puce.extrait)} | {cahier} | {lots} | {echapper(sorte)} |')
        lignes.append('')
    return '\n'.join(lignes)


def lire_le_registre(chemin):
    """[(fichier, extrait, cahier des tests, lots, sorte, numéro de ligne)] et le texte qui précède la première section."""
    lignes = pathlib.Path(chemin).read_text(encoding='utf-8').split('\n')
    resultat = []
    fichier = None
    entete = []
    for numero, ligne in enumerate(lignes, start=1):
        m = re.match(r'^## `([^`]+)`\s*$', ligne)
        if m:
            fichier = m.group(1)
            continue
        if fichier is None:
            entete.append(ligne)
            continue
        if not ligne.startswith('|'):
            continue
        c = cellules(ligne)
        if tuple(c) == ENTETE_DU_REGISTRE or set(''.join(c)) <= {'-', ' '}:
            continue
        if len(c) != len(ENTETE_DU_REGISTRE):
            resultat.append((fichier, None, None, None, None, numero))
            continue
        resultat.append((fichier, c[2], c[3], c[4], c[5], numero))
    return resultat, '\n'.join(entete)


def rattacher(regles, lignes_du_registre):
    """Rattache chaque ligne du registre à la puce que son extrait désigne (le plus long extrait l'emporte quand deux
    désignent la même puce). Rend {(fichier, indice): ligne}, et les échecs."""
    echecs = []
    par_puce = {}
    lignes_utilisees = set()
    for fichier, puces in regles.items():
        lignes = [l for l in lignes_du_registre if l[0] == fichier and l[1] is not None]
        for i, puce in enumerate(puces):
            candidates = [l for l in lignes if designe(l[1], puce.texte)]
            if not candidates:
                echecs.append(f'C16 : `{fichier}`, ligne {puce.ligne} : la puce « {puce.extrait} » n\'a pas sa ligne dans {REGISTRE}')
                continue
            meilleure = max(candidates, key=lambda l: len(l[1]))
            if (fichier, i) in par_puce:
                continue
            par_puce[(fichier, i)] = meilleure
            if meilleure[5] in lignes_utilisees:
                echecs.append(f'C16 : {REGISTRE}, ligne {meilleure[5]} : l\'extrait « {meilleure[1]} » désigne deux puces de `{fichier}` ; l\'allonger jusqu\'à ne désigner que la sienne')
            lignes_utilisees.add(meilleure[5])
    for ligne in lignes_du_registre:
        if ligne[1] is None:
            echecs.append(f'C16 : {REGISTRE}, ligne {ligne[5]} : ligne illisible (il faut {len(ENTETE_DU_REGISTRE)} colonnes)')
            continue
        if ligne[0] not in regles:
            echecs.append(f'C16 : {REGISTRE}, ligne {ligne[5]} : `{ligne[0]}` n\'est pas un fichier de règles')
            continue
        if ligne[5] not in lignes_utilisees:
            echecs.append(f'C16 : {REGISTRE}, ligne {ligne[5]} : l\'extrait « {ligne[1]} » ne désigne plus aucune puce de `{ligne[0]}` (il n\'y est plus mot pour mot)')
    doublons = {}
    for (fichier, i), ligne in par_puce.items():
        doublons.setdefault(ligne[5], []).append(i)
    return par_puce, echecs


def controler_les_colonnes(regles, par_puce):
    echecs = []
    for (fichier, i), (f, extrait, cahier, lots, sorte, numero) in sorted(par_puce.items(), key=lambda x: x[1][5]):
        puce = regles[fichier][i]
        if len(extrait.split(' ')) < MOTS_MINIMUM and extrait != puce.texte:
            echecs.append(f'C16 : {REGISTRE}, ligne {numero} : l\'extrait « {extrait} » compte moins de {MOTS_MINIMUM} mots sans être toute la puce')
        if sorte.startswith(AUCUN_TEST):
            if not re.match(rf'^{AUCUN_TEST} : \S', sorte):
                echecs.append(f'C16 : {REGISTRE}, ligne {numero} : « {AUCUN_TEST} » sans sa raison (« {AUCUN_TEST} : <raison> »)')
            if cahier not in ('—', '') or lots not in ('—', ''):
                echecs.append(f'C16 : {REGISTRE}, ligne {numero} : « {AUCUN_TEST} » ne nomme ni fichier de cahier/7 ni lot (« — »)')
            continue
        fichiers = re.findall(r'`([^`]+)`', cahier)
        if not fichiers:
            echecs.append(f'C16 : {REGISTRE}, ligne {numero} : aucun fichier de cahier/7')
        for nom in fichiers:
            if nom not in FICHIERS_DU_CAHIER:
                echecs.append(f'C16 : {REGISTRE}, ligne {numero} : `{nom}` n\'est pas un fichier de cahier/7 ({LIRE_CE_CAHIER})')
        noms_des_lots = [l.strip() for l in lots.split(';') if l.strip()]
        if not noms_des_lots:
            echecs.append(f'C16 : {REGISTRE}, ligne {numero} : aucun lot')
        for lot in noms_des_lots:
            if lot not in LOTS:
                echecs.append(f'C16 : {REGISTRE}, ligne {numero} : « {lot} » n\'est pas un lot de cahier/5 (L01 à L88, CT1 à CT5)')
        sortes = [s.strip() for s in sorte.split(',') if s.strip()]
        if not sortes:
            echecs.append(f'C16 : {REGISTRE}, ligne {numero} : aucune sorte de test')
        for s in sortes:
            if s not in SORTES:
                echecs.append(f'C16 : {REGISTRE}, ligne {numero} : sorte « {s} » inconnue ({", ".join(SORTES)}, ou « {AUCUN_TEST} : <raison> »)')
    return echecs


# ---------------------------------------------------------------------------------------------------------------------
# Les entrées de cahier/7.
# ---------------------------------------------------------------------------------------------------------------------

class Entree:
    def __init__(self, fichier, cle, ligne):
        self.fichier = fichier
        self.cle = cle
        self.ligne = ligne
        self.champs = set()
        self.valeurs = {}
        self.regles = []
        self.cahier2 = []


def lire_les_entrees(dossier):
    """Les entrées de chaque fichier de cahier/7 écrit (hors 0-lire-ce-cahier.md et registre.md) : une entrée est un
    titre « ### `tests/…` · `test_…` », suivi de ses champs en gras ; « Règles protégées » cite chaque puce par
    « - `fichier.md` · <extrait du registre> », une règle de cahier/2 par « - `cahier/2` · RG-BD-0n ». Les tests
    généraux d'une même suite se rangent sous un titre « ## »."""
    entrees = []
    for nom in FICHIERS_DU_CAHIER:
        chemin = pathlib.Path(dossier) / nom
        if not chemin.exists():
            continue
        entree = None
        dans_les_regles = False
        for numero, ligne in enumerate(chemin.read_text(encoding='utf-8').split('\n'), start=1):
            m = ENTREE.match(ligne)
            if m:
                entree = Entree(nom, m.group(1), numero)
                entrees.append(entree)
                dans_les_regles = False
                continue
            if ligne.startswith('#'):
                entree = None
                continue
            if entree is None:
                continue
            champ = re.match(r'^- \*\*([^*]+)\*\*\s*:?\s*(.*)$', ligne)
            if champ:
                entree.champs.add(champ.group(1).strip())
                entree.valeurs[champ.group(1).strip()] = champ.group(2).strip()
                dans_les_regles = champ.group(1).strip() == 'Règles protégées'
                continue
            if dans_les_regles:
                c = CITATION_D_UNE_REGLE.match(ligne)
                if c:
                    entree.regles.append((c.group(1), normaliser(c.group(2)), numero))
                    continue
                c = CITATION_DE_CAHIER_2.match(ligne)
                if c:
                    entree.cahier2.append(c.group(1))
                    continue
                if ligne.strip() and not ligne.startswith('  '):
                    dans_les_regles = False
    return entrees


GROUPES = ('concurrence', 'navigateurs', 'protections')


def lot_d_une_entree(entree):
    """Le lot qui écrit le test : le premier lot du champ « Lot »."""
    m = re.match(r'^(L\d\d|CT\d)\b', entree.valeurs.get('Lot', ''))
    return m.group(1) if m and m.group(1) in LOTS else None


def groupe_d_une_entree(entree):
    """Le groupe du test, None pour « aucun », False pour une valeur inconnue."""
    valeur = entree.valeurs.get('Groupe', '').rstrip('.').strip('`').strip()
    if valeur == 'aucun':
        return None
    return valeur if valeur in GROUPES else False


def cles_du_cahier(dossier):
    """Le fichier que lit tests/Unit/Qualite/CahierDesTestsTest : chaque entrée, son fichier de test, sa méthode,
    son lot et son groupe."""
    import json
    cles = []
    for entree in lire_les_entrees(dossier):
        m = re.match(r'^`(tests/[A-Za-z0-9_/]+)` · `([a-z0-9_]+)`$', entree.cle)
        groupe = groupe_d_une_entree(entree)
        cles.append({'fichier': m.group(1) + '.php', 'test': m.group(2), 'lot': lot_d_une_entree(entree), 'groupe': groupe or None, 'cahier': entree.fichier})
    return json.dumps({'origine': f'cahier/{DOSSIER_DU_CAHIER_DES_TESTS}', 'cles': cles}, ensure_ascii=False, indent=2)


def cles_de_la_correspondance(chemin):
    """Les clés de test de cahier/6, sans le modèle « <Domaine> » de son en-tête."""
    texte = pathlib.Path(chemin).read_text(encoding='utf-8')
    return sorted({f'`{a}` · `{b}`' for a, b in CLE_DE_TEST.findall(texte) if '<' not in a and '<' not in b})


def controler(dossier_regles, claude, dossier_cahier):
    """C16. Rend (échecs, notes)."""
    echecs = []
    notes = []
    dossier_cahier = pathlib.Path(dossier_cahier)
    dossier = dossier_cahier / DOSSIER_DU_CAHIER_DES_TESTS
    registre = dossier / REGISTRE
    if not registre.exists():
        return [f'C16 : {registre} absent'], notes
    try:
        regles = puces_des_regles(dossier_regles, claude)
    except ValueError as erreur:
        return [f'C16 : {erreur}'], notes
    for fichier, puces in regles.items():
        textes = [p.texte for p in puces]
        for p in puces:
            if textes.count(p.texte) > 1:
                echecs.append(f'C16 : `{fichier}`, ligne {p.ligne} : puce écrite deux fois mot pour mot ; le registre ne peut pas les distinguer')
    lignes_du_registre, _ = lire_le_registre(registre)
    par_puce, e = rattacher(regles, lignes_du_registre)
    echecs += e
    echecs += controler_les_colonnes(regles, par_puce)

    entrees = lire_les_entrees(dossier)
    ecrits = [nom for nom in FICHIERS_DU_CAHIER if (dossier / nom).exists()]
    vues = {}
    for entree in entrees:
        if entree.cle in vues:
            echecs.append(f'C16 : {entree.cle} est décrite deux fois ({vues[entree.cle].fichier}, ligne {vues[entree.cle].ligne} ; {entree.fichier}, ligne {entree.ligne})')
        vues[entree.cle] = entree
        for champ in CHAMPS_D_UNE_ENTREE:
            if champ not in entree.champs:
                echecs.append(f'C16 : {entree.fichier}, ligne {entree.ligne} : l\'entrée {entree.cle} n\'a pas son champ « {champ} »')
        if not re.match(r'^`tests/(Unit|Feature|Browser)/', entree.cle):
            echecs.append(f'C16 : {entree.fichier}, ligne {entree.ligne} : {entree.cle} n\'est ni sous tests/Unit, ni sous tests/Feature, ni sous tests/Browser (cahier/5, 2.4)')
        if 'Lot' in entree.champs and lot_d_une_entree(entree) is None:
            echecs.append(f'C16 : {entree.fichier}, ligne {entree.ligne} : le champ « Lot » de {entree.cle} ne commence pas par un lot de cahier/5')
        if 'Groupe' in entree.champs and groupe_d_une_entree(entree) is False:
            echecs.append(f'C16 : {entree.fichier}, ligne {entree.ligne} : le champ « Groupe » de {entree.cle} n\'est ni « aucun », ni {", ".join(GROUPES)}')

    correspondance = dossier_cahier / CORRESPONDANCE
    cles6 = cles_de_la_correspondance(correspondance) if correspondance.exists() else []
    attendues = [c for c in cles6 if c not in vues]
    if attendues:
        manquants = sorted({FICHIERS_DES_MODULES[n] for n in FICHIERS_DES_MODULES} - set(ecrits))
        notes.append(f'C16 : {len(attendues)} clés de cahier/6 n\'ont pas encore leur entrée dans cahier/7 ; elles attendent le fichier du module qui les conçoit (pas encore écrits : {", ".join(manquants) or "aucun"}) : ' + ' ; '.join(attendues[:5]) + (' …' if len(attendues) > 5 else ''))
        if all(nom in ecrits for nom in FICHIERS_DES_MODULES.values()):
            for cle in attendues:
                echecs.append(f'C16 : {cle}, citée par cahier/6, n\'a pas son entrée dans cahier/7')

    extraits_du_registre = {(l[0], l[1]): l for l in par_puce.values()}
    citees = set()
    for entree in entrees:
        if entree.cle not in cles6 and not entree.regles and not entree.cahier2:
            echecs.append(f'C16 : {entree.fichier}, ligne {entree.ligne} : l\'entrée {entree.cle} n\'est citée ni par cahier/6 ni par le registre (« Règles protégées » ne cite aucune puce ni aucune règle de cahier/2)')
        for fichier, extrait, numero in entree.regles:
            ligne = extraits_du_registre.get((fichier, extrait))
            if ligne is None:
                echecs.append(f'C16 : {entree.fichier}, ligne {numero} : « {extrait} » n\'est pas un extrait du registre pour `{fichier}`')
                continue
            citees.add((fichier, extrait, entree.fichier))
            if f'`{entree.fichier}`' not in ligne[2]:
                echecs.append(f'C16 : {entree.fichier}, ligne {numero} : la ligne du registre de « {extrait} » ne nomme pas {entree.fichier}')
    for (fichier, i), (f, extrait, cahier, lots, sorte, numero) in sorted(par_puce.items(), key=lambda x: x[1][5]):
        for nom in re.findall(r'`([^`]+)`', cahier or ''):
            if nom in ecrits and (fichier, extrait, nom) not in citees:
                echecs.append(f'C16 : {REGISTRE}, ligne {numero} : « {extrait} » (`{fichier}`) nomme {nom}, dont aucune entrée ne la cite')
    for nom in FICHIERS_DES_MODULES.values():
        if nom not in ecrits:
            attente = sum(1 for l in par_puce.values() if f'`{nom}`' in (l[2] or ''))
            if attente:
                notes.append(f'C16 : {nom} n\'est pas encore écrit : {attente} puces du registre l\'attendent')
    return echecs, notes


# ---------------------------------------------------------------------------------------------------------------------
# Ligne de commande.
# ---------------------------------------------------------------------------------------------------------------------

ENTETE_DU_SQUELETTE = f"""# Registre des règles

Squelette tiré par `maquette/outils/registre_cahier7.py squelette` : les colonnes « Cahier des tests », « Lots » et
« Sorte » sont des propositions, à relire puce par puce.
"""


def colonnes_proposees(regles, plan):
    colonnes = {}
    problemes = []
    if plan:
        lots, problemes = lots_des_citations(plan, regles)
    else:
        lots = {}
    for fichier, puces in regles.items():
        for i, puce in enumerate(puces):
            colonnes[(fichier, i)] = proposition(puce, lots.get((fichier, i), set()))
    return colonnes, problemes


def main():
    analyse = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    analyse.add_argument('commande', choices=('puces', 'squelette', 'completer', 'controler', 'cles'))
    analyse.add_argument('regles', nargs='?', help='dossier des règles de l\'éditeur (.claude/rules du dépôt principal) ; inutile pour cles')
    analyse.add_argument('--claude', help='CLAUDE.md du dépôt principal')
    analyse.add_argument('--plan', help='cahier/5-plan-de-construction.md, pour proposer les lots')
    analyse.add_argument('--registre', help='le registre à compléter')
    analyse.add_argument('--cahier', help='le dossier cahier/ (controler)')
    args = analyse.parse_args()
    if args.commande == 'cles':
        if not args.cahier:
            analyse.error('cles demande --cahier')
        print(cles_du_cahier(pathlib.Path(args.cahier) / DOSSIER_DU_CAHIER_DES_TESTS))
        return 0
    if not args.regles:
        analyse.error(f'{args.commande} demande le dossier des règles')
    if args.commande == 'controler':
        if not args.claude or not args.cahier:
            analyse.error('controler demande --claude et --cahier')
        echecs, notes = controler(args.regles, args.claude, args.cahier)
        for echec in echecs:
            print(echec)
        for note in notes:
            print('note :', note)
        return 1 if echecs else 0
    regles = puces_des_regles(args.regles, args.claude)
    if args.commande == 'puces':
        for fichier, puces in regles.items():
            for puce in puces:
                print(f'{fichier}\t{puce.ligne}\t{puce.niveau}\t{section_affichee(puce, puces)}\t{puce.extrait}')
        return 0
    colonnes, problemes = colonnes_proposees(regles, args.plan)
    if args.commande == 'squelette':
        print(ecrire_le_registre(regles, colonnes, ENTETE_DU_SQUELETTE))
        for probleme in problemes:
            print('cahier/5 :', probleme, file=sys.stderr)
        return 0
    if not args.registre:
        analyse.error('completer demande --registre')
    lignes, entete = lire_le_registre(args.registre)
    par_puce, echecs = rattacher(regles, lignes)
    for (fichier, i), ligne in par_puce.items():
        if ligne[2] and ligne[3] is not None and ligne[4]:
            colonnes[(fichier, i)] = (ligne[2], ligne[3], ligne[4])
    pathlib.Path(args.registre).write_text(ecrire_le_registre(regles, colonnes, entete) + '\n', encoding='utf-8')
    for echec in echecs:
        if 'ne désigne plus' in echec:
            print(echec)
    return 0


if __name__ == '__main__':
    sys.exit(main())
