"""Citations mortes des bandes de la vague B (ligne vide ou au-delà de la fin du fichier de règles au commit 348f0bf0) et la citation
juste de chacune, vérifiée sur le texte des règles à ce commit (questions.md Q60).

Une citation se lit au large : « fichier.md l. 103, 90 », « fichier.md l. 54, l. 57 et l. 58 » ; un nombre nu après une virgule ou
« et » n'en fait partie que s'il est suivi d'une fin (« ) », « , », « ; », « . », « et », fin de ligne), pour ne jamais lire
« l. 19, 20 factures » comme une citation de la ligne 20."""
import re
import subprocess

DEPOT = '/home/user/piliqiediteur'
COMMIT = '348f0bf0'
NON_REGLES = ('questions.md', 'consignes-ecrans.md', 'donnees-fixes-des-images.md')

NOMBRE = r'\d+(?=\)|,|;|\.(?!\d)|$| et\b| ;| —| ·)'
CITATION_LARGE = re.compile(r'([\w-]+\.md),? (l\. \d+(?:(?:,| et) (?:l\. \d+|' + NOMBRE + r'))*)')

# (fichier, ligne morte) -> (fichier, ligne juste) ; chaque cible relue au commit 348f0bf0 (voir verifier_cibles)
JUSTES = {
    ('api-et-webhooks.md', 21): ('api-et-webhooks.md', 16),
    ('abonnements-formules.md', 58): ('abonnements.md', 51),
    ('abonnements-formules.md', 60): ('abonnements-formules.md', 52),
    ('abonnements-formules.md', 61): ('abonnements-formules.md', 48),
    ('abonnements-formules.md', 62): ('abonnements-formules.md', 53),
    ('abonnements.md', 56): ('abonnements.md', 63),
    ('abonnements.md', 40): ('abonnements.md', 47),
    ('abonnements.md', 66): ('abonnements.md', 74),
    ('caisse-et-clotures.md', 143): ('conservation-et-effacements.md', 48),
    ('caisse-et-clotures.md', 147): ('conservation-et-effacements.md', 52),
    ('developpement.md', 35): ('developpement.md', 36),
    ('developpement.md', 115): ('vitesse-et-tables-de-totaux.md', 92),
    ('comptabilite.md', 90): ('comptabilite-cloture-banque-et-tresorerie.md', 35),
    ('comptabilite.md', 91): ('comptabilite-cloture-banque-et-tresorerie.md', 35),
    ('comptabilite.md', 92): ('comptabilite-cloture-banque-et-tresorerie.md', 37),
    ('comptabilite.md', 103): ('comptabilite-cloture-banque-et-tresorerie.md', 49),
    ('comptabilite.md', 80): ('comptabilite-cloture-banque-et-tresorerie.md', 24),
    ('comptabilite.md', 96): ('regime-micro-et-reel.md', 29),
    ('achats-et-stock.md', 118): ('achats-et-stock.md', 115),
    ('charges-et-tva.md', 109): ('prorata-et-credit-de-tva.md', 45),
    ('charges-et-tva.md', 107): ('prorata-et-credit-de-tva.md', 43),
    ('societe-et-etablissements.md', 134): ('activites-et-limites.md', 59),
    # nombres nus ou lignes que l'ancienne lecture (mortes.py) tenait pour prévues à tort
    ('comptabilite.md', 110): ('comptabilite.md', 12),
    ('comptabilite.md', 104): ('comptabilite-cloture-banque-et-tresorerie.md', 48),
    ('charges-et-tva.md', 119): ('charges-et-tva.md', 82),
    ('achats-et-stock.md', 117): ('achats-et-stock.md', 113),
    ('abonnements-formules.md', 63): ('abonnements.md', 81),
}

_LUES = {}


def regle(fichier):
    if fichier not in _LUES:
        r = subprocess.run(['git', '-C', DEPOT, 'show', '%s:.claude/rules/%s' % (COMMIT, fichier)], capture_output=True, text=True)
        _LUES[fichier] = r.stdout.split('\n') if r.returncode == 0 else []
    return _LUES[fichier]


def morte(fichier, k):
    lg = regle(fichier)
    return bool(lg) and (k > len(lg) or not lg[k - 1].strip())


def verifier_cibles():
    for (f, k), (g, j) in JUSTES.items():
        assert morte(f, k), ('pas morte', f, k)
        assert not morte(g, j) and regle(g), ('cible morte', g, j)


def groupes_morts(ligne):
    """[(texte cité tel quel, texte juste, [citations mortes])] des groupes de la ligne qui citent une ligne morte."""
    out = []
    for m in CITATION_LARGE.finditer(ligne):
        f = m.group(1)
        if f in NON_REGLES or not regle(f):
            continue
        nums = [int(x) for x in re.findall(r'\d+', m.group(2))]
        mortes = [k for k in nums if morte(f, k)]
        if not mortes:
            continue
        par_fichier = {}
        for k in nums:
            g, j = JUSTES[(f, k)] if (f, k) in JUSTES else (f, k)
            if morte(g, j):
                raise KeyError('citation morte sans citation juste : %s l. %d' % (f, k))
            lst = par_fichier.setdefault(g, [])
            if j not in lst:
                lst.append(j)
        juste = ' ; '.join('%s %s' % (g, ', '.join('l. %d' % j for j in lst)) for g, lst in par_fichier.items())
        out.append((m.group(0), juste, ['%s l. %d' % (f, k) for k in mortes]))
    return out


def mortes_de(texte):
    """Citations mortes d'un texte (fichier l. k)."""
    out = []
    for m in CITATION_LARGE.finditer(texte):
        f = m.group(1)
        if f in NON_REGLES or not regle(f):
            continue
        out += ['%s l. %d' % (f, k) for k in map(int, re.findall(r'\d+', m.group(2))) if morte(f, k)]
    return out
