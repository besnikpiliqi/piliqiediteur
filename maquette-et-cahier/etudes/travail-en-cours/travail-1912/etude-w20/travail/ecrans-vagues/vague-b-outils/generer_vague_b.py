"""Table de la vague B, écarts avec recouvrements.tsv, lots WBa à WBj et liens, d'après l'état actuel de la maquette (28b7ae5c)
et les règles (a38cd995). Lecture seule de la maquette, du moteur et des règles.
Lancer : python3 -I generer_vague_b.py
Écrit : ../vague-b-table.tsv, ../vague-b-ecarts.md (partie générée), ../../../lots/WB*.json, ../../../lots/WB-liens.json,
        ./generation.json (résumé pour vague-b.md et les consignes)."""
import csv
import html
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import vb_scan  # noqa: E402
import vb_groupes  # noqa: E402
from specs_vague_b import FAMILLES, AJOUTS, SOCIETES, MONTANTS, MONTANTS_PAGES, BULLE, R_PPL, GENERIQUES, SANS_LIGNE_PLAFOND_MOIS, NON_RETENUES  # noqa: E402
from specs_vague_b import BANDE_REMPLACER  # noqa: E402
from specs_vague_b import BULLE_ZERO, CHANGER, FORFAIT, PPL, R_CHANGER, R_COM_ANNONCE, R_FORFAIT  # noqa: E402
import carte_vague_b  # noqa: E402
from ecrans_vague_b import ECRANS, NON_DESSINES  # noqa: E402

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
V = W + 'travail/ecrans-vagues/'
LOTS_DIR = W + 'lots/'
MOTEUR = R + 'maquette-cliquable/moteur/'
n, visible, menus, lignes_bande, caisse_en_tete = vb_scan.n, vb_scan.visible, vb_scan.menus, vb_scan.lignes_bande, vb_scan.caisse_en_tete

CARTE_CONSIGNES = carte_vague_b.consignes()
PERIMES_CARTE = carte_vague_b.PERIMES
CALC = json.load(open(os.path.join(ICI, 'calculs-vague-b.json'), encoding='utf-8'))
CAS = {c['cas']: c for c in CALC['cas']}
REC = list(csv.DictReader(open(V + 'recouvrements.tsv', encoding='utf-8'), delimiter='\t'))
VAGUE = {r['page_vivante']: r['vague'] for r in REC}
B = [r for r in REC if r['vague'] == 'B']

LOTS = {
    'WBa': "Page « Abonnement » de la société : le forfait et les fonctions au lieu de la formule, le plafond, la place des documents déposés.",
    'WBb': "Choisir ses fonctions : fenêtre « Changer vos fonctions et vos options », premières étapes, passage à l'année, société invitée par son cabinet.",
    'WBc': "Factures de PILIQI et leur paiement : lignes du forfait et des fonctions, montants de la carte, facture des commissions.",
    'WBd': "E-mails de l'abonnement et changement de prix.",
    'WBe': "États de la société (suspension, résiliation, réactivation, révocation) et index du module 24.",
    'WBf': "« Paiement en ligne » de l'établissement : la commission dite, la case de la connexion, « Caisse » en tête de « Ventes ».",
    'WBg': "Compte Stripe de la société, page « Intégrations » et versements de Stripe : la commission retenue par Stripe.",
    'WBh': "Espace de l'éditeur : « Factures de PILIQI », onglet « Commissions », « À traiter », forfait propre, statistiques.",
    'WBi': "Les fonctions ailleurs dans PILIQI (achats, lien de paiement, guichet unique, régime micro, e-reporting par journée), "
           "pages d'une fonction non prise et place pleine.",
    'WBj': "Site public : les fonctions, la commission, plus de « moi-même ici », citation morte de la bande.",
}
APRES = {
    'WBa': 'vague A commitée (maquette 28b7ae5c) ; règles a38cd995',
    'WBb': 'vague A commitée (maquette 28b7ae5c) ; règles a38cd995',
    'WBc': 'vague A commitée (maquette 28b7ae5c) ; règles a38cd995',
    'WBd': 'vague A commitée (maquette 28b7ae5c) ; règles a38cd995',
    'WBe': 'WBa, WBb, WBc et WBd (l’index du module 24 montre leurs pages)',
    'WBf': 'vague A commitée (maquette 28b7ae5c) ; règles a38cd995',
    'WBg': 'vague A commitée (maquette 28b7ae5c) ; règles a38cd995',
    'WBh': 'vague A commitée (maquette 28b7ae5c) ; règles a38cd995',
    'WBi': 'WBc (les écrans nouveaux C24, W30-PLACE-COMPTABLE et W30-FIN-STOCKAGE partent de la page E24.6-a-faire-retard-et-suspension, que WBc corrige)',
    'WBj': 'WBa (l’accueil SP1 montre l’image de la page « Abonnement »)',
}
REGLE_VIVANTES = ("Quand une page a une copie dans images-module-1d ou images-module-1c, la page vivante est la copie 1d, sinon la copie 1c ; "
                  "une autre variante ne se corrige que si son texte visible est le même que celui de la page vivante, sinon elle est figée et "
                  "ne se touche pas ; les pages depart-* ne se touchent jamais.")
CONSIGNES_COMMUNES = [
    "Avant de toucher une page, la copier telle quelle dans etude-w20/<copies_avant>/<chemin avec / remplacé par __>.",
    "Chaque page se dessine une seule fois, avec tous les changements qui la touchent : W29, W27i, la carte et W30 lot 1.",
    "Aucun « Paiement par lien » vendu à la carte ni à 20 € ; sa bulle « i », là où la règle la met, dit « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. ».",
    "Jamais « neuf fonctions » ni une formule (Simple, Essentielle, Étendue, Complète) : le forfait et huit fonctions.",
    "Dans un menu du propriétaire, « Caisse » en tête du groupe « Ventes » ; jamais « Je vends moi-même ici » ni « Je facture moi-même ici ».",
    "Chaque montant vient d'un cas de travail/ecrans-vagues/vague-b-outils/calculs-vague-b.json (champ « calcul » de l'entrée), jamais d'un calcul à la main.",
    "Aucune marque de travail, aucune citation de règle hors de la bande, tableaux qui tiennent à 1 280 px, jamais le mot « magasin » ; captures avec cap-lot.sh.",
]

# motifs à ôter
from formule_regex import ANCIENNE_FORMULE as FORMULE  # noqa: E402
import citations_mortes  # noqa: E402

citations_mortes.verifier_cibles()
# comptes compris des anciennes formules (le forfait : 1 compte en plus de celui du propriétaire, abonnements-formules.md l. 19)
COMPTES_COMPRIS = re.compile(r"\b[23] comptes compris\b|\b3 comptes et \d+ factures compris\b|\b1 établissement, 3 comptes\b|"
                             r"\b1 établissement et 3 comptes compris\b")
AUTRES = [re.compile(x) for x in (r"neuf fonctions", r"moi-même ici", r"ne prend rien(?: dessus)?", r"trois mois offerts", r"« Stock »",
                                   r"[Ee]n attente de la clôture", r"ce que la clôture déclare")]
PPL20 = re.compile(r"[Pp]aiement par lien[^€]{0,80}?\b20(?:,00)? €|\b20(?:,00)? €[^€]{0,40}?[Pp]aiement par lien")
MONTANT = re.compile(r"(?<![\d,])(?<!\d )\d{1,3}(?: \d{3})*,\d{2}(?!\d)")


def lire(c):
    return open(EC + c, encoding='utf-8', errors='replace').read()


def montants_du_cas(cas):
    return set(MONTANT.findall(n(json.dumps(CAS[cas], ensure_ascii=False))))


def spec_de(chemin):
    for f in FAMILLES:
        if re.search(f['motif'], chemin):
            return f
    return None


def trouves(rx, texte):
    out = []
    for m in rx.finditer(texte):
        t = n(m.group(0))
        if t not in out:
            out.append(t)
    return out


def a_oter_visible(v):
    out = trouves(FORMULE, v)
    out += [t for t in trouves(COMPTES_COMPRIS, v) if t not in out]
    for rx in AUTRES:
        out += [t for t in trouves(rx, v) if t not in out]
    out += [t for t in trouves(PPL20, v) if t not in out]
    return out


def a_oter_bande(lignes, oter=(), mortes=True):
    """(à ôter de la bande, à y faire apparaître) : anciens textes, lignes à supprimer (oter : [(début de la ligne, consigne)]) et
    citations mortes, chacune remplacée par sa citation juste (citations_mortes.JUSTES, questions.md Q60)."""
    out, app = [], []
    toute = n(' '.join(lignes))
    for li in lignes:
        oteee = [c for debut, c in oter if li.startswith(debut)]
        if oteee:
            out.append({'texte': li, 'consigne': oteee[0]})
            continue
        if li.startswith('Retiré') and 'Caisse' in li:
            out.append({'texte': li, 'consigne': 'supprimer la ligne (W29 : « Caisse » revient en tête de « Ventes »)'})
            continue
        for t in trouves(FORMULE, li) + [x for rx in AUTRES for x in trouves(rx, li)] + trouves(PPL20, li):
            out.append({'texte': t, 'consigne': 'réécrire cette ligne de la bande sans ce texte, avec la règle de la raison'})
        for ancien, juste, mortes_ in (citations_mortes.groupes_morts(li) if mortes else []):
            out.append({'texte': ancien, 'consigne': 'citation morte au commit a38cd995 (%s, ligne vide ou au-delà de la fin du fichier) : '
                        'la remplacer, dans cette ligne, par « %s » (questions.md Q60)' % (' ; '.join('« %s »' % m for m in mortes_), juste)})
            # la citation juste déjà dans la bande (une autre ligne la cite) ne s'exige pas en plus : seule la morte doit disparaître
            if all(x['texte'] != juste for x in app) and n(juste) not in toute:
                app.append({'texte': juste, 'consigne': 'la citation juste, à la place de « %s »' % ancien})
    vus, res = set(), []
    for x in out:
        if x['texte'] not in vus:
            vus.add(x['texte'])
            res.append(x)
    return res, app


def compte_de(chemin, rec, sc):
    c = (rec or {}).get('compte_qui_regarde') or ''
    if not c:
        m = re.search(r'((?:Propriétaire|Administrateur|Responsable)[^·]{0,40}· [A-Z][^ ]* [^ ]+(?: [^ ]+)?)', sc['compte_tete'])
        c = m.group(1) if m else ''
    return c


BORD = r'(?<![\d,])(?<!(?<!\d)\d )(?<!(?<!\d)\d\d )(?<!(?<!\d)\d\d\d )'


def present(t, v):
    """Le texte t est-il sur la page v (normalisée) ; un montant ne compte pas s'il fait partie d'un plus grand nombre."""
    t = n(t)
    if re.match(r'^[\d ]+,\d{2} €$', t):
        return re.search(BORD + re.escape(t), v) is not None
    return t in v


def societes_de(v):
    return [k for k, marques in SOCIETES.items() if any(m in v for m in marques)]


def paires_montants(chemin, v):
    """Paires (ancien, nouveau, cas) des montants de la page, d'après sa société et les exceptions par page."""
    out, socs = [], societes_de(v)
    for motif, soc, pp in MONTANTS_PAGES:
        if re.search(motif, chemin):
            if soc and soc not in socs:
                socs.append(soc)
            out += pp
    for soc in socs:
        out += MONTANTS[soc]
    vus, res = set(), []
    for p_ in out:
        a, b, cas = p_[:3]
        raison = p_[3] if len(p_) > 3 else None
        if a not in vus:
            vus.add(a)
            res.append((a, b, cas, raison))
    return res, socs


def entree(lot, idx, chemin, sorte, variante_de, spec, rec, figees):
    s = lire(chemin)
    v = visible(s)
    sc = vb_scan.analyse(chemin)
    compte = compte_de(chemin, rec, sc)
    proprio = sc['proprietaire'] or compte.startswith('Propriétaire')
    admin = compte.startswith('Administrateur')
    menu_avant = menu_cible = None
    change = list(spec.get('change', []))
    regles = list(spec.get('regles', []))
    if sc['proprietaire'] and sc['menu_sans_caisse']:
        menu_avant = sc['menu_sans_caisse'][0]
        m = [x for x in menu_avant if x != 'Caisse']
        i = m.index('#Ventes')
        menu_cible = m[:i + 1] + ['Caisse'] + m[i + 1:]
        change.insert(0, "Menu (W29) : ajouter l'entrée « Caisse » en tête du groupe « Ventes » ; les autres entrées ne bougent pas (menu cible exact "
                         "dans menu_cible ; modèle : images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html pour la place et l'icône).")
        for r_ in ('comptes-et-equipe.md l. 33', 'caisse-et-clotures.md l. 18'):
            if r_ not in regles:
                regles.append(r_)
    apparaitre = list(spec.get('apparaitre', []))
    if proprio:
        apparaitre += spec.get('proprio', [])
    if admin:
        apparaitre += spec.get('admin', [])
    calcul = []
    for cas, champ in spec.get('montants', []):
        val = CAS[cas][champ]
        if val not in apparaitre:
            apparaitre.append(val)
        if cas not in calcul:
            calcul.append(cas)
    disp = a_oter_visible(v)
    if 'E24.5-creation-derniere-etape' in chemin and 'Votre vente' in v:
        disp.append('Votre vente')
    # montants de la société de la page
    pm, socs = paires_montants(chemin, v)
    montants_changes = []
    for a, b, cas, raison in pm:
        if present(a, v):
            if a not in disp:
                disp.append(a)
            if b is not None and b not in apparaitre:
                apparaitre.append(b)
            if cas not in calcul:
                calcul.append(cas)
            if b is None:
                montants_changes.append('« %s » disparaît, sans rien à sa place (cas %s : %s)' % (
                    a, cas, raison or 'la ligne devient les lignes du forfait et des fonctions, chacune à son prix HT'))
            else:
                montants_changes.append('« %s » devient « %s » (cas %s)' % (a, b, cas))
    for t_ in spec.get('disparaitre', []):
        if present(t_, v) and t_ not in disp:
            disp.append(t_)
    for cond_, ajouts_, cas_ in spec.get('apparaitre_si', []):
        if present(cond_, v):
            for t_ in ajouts_:
                if t_ not in apparaitre:
                    apparaitre.append(t_)
            if cas_ not in calcul:
                calcul.append(cas_)
    if montants_changes:
        change.append('Montants : ' + ' ; '.join(montants_changes) + '.')
    for a_, b_, r_ in GENERIQUES:
        if present(a_, v):
            if a_ not in disp:
                disp.append(a_)
            if b_ not in apparaitre:
                apparaitre.append(b_)
            change.append("« %s » devient « %s » (%s)." % (a_, b_, r_))
            if r_ not in regles:
                regles.append(r_)
    if any(x in SANS_LIGNE_PLAFOND_MOIS for x in socs) and not any(x not in SANS_LIGNE_PLAFOND_MOIS for x in socs):
        apparaitre = [t for t in apparaitre if t != '−3,00 €']
    # consigne de la carte, corrigée, et ses paires
    cc = CARTE_CONSIGNES.get(chemin) or (CARTE_CONSIGNES.get(variante_de) if variante_de else None)
    bande = lignes_bande(s)
    tb = n(' '.join(bande))
    bdisp, bapp = a_oter_bande(bande, spec.get('bande_oter', ()))
    # textes de la bande remplacés (citation glissée, état de la page qui change) : l'ancien doit disparaître, le nouveau apparaître
    for ancien_, nouveau_, consigne_ in list(BANDE_REMPLACER) + list(spec.get('bande_remplacer', [])):
        if n(ancien_) in tb:
            if all(x['texte'] != ancien_ for x in bdisp):
                bdisp.append({'texte': ancien_, 'consigne': '%s : « %s » à la place' % (consigne_, nouveau_)})
            if n(nouveau_) not in tb and all(x['texte'] != nouveau_ for x in bapp):
                bapp.append({'texte': nouveau_, 'consigne': consigne_})
    # nombres de factures du forfait public d'avant la carte (490 en plus, 510 par mois) : chaque passage de la bande qui les nomme
    for li in bande:
        for m_ in re.finditer(r"[^,;()«»]*(?<!\d)(?<!\d )(?<!\d,)(?:490|510)(?![\d,])(?! \d{3})[^,;()«»]*", li):
            t_ = m_.group(0).strip()
            if t_ and all(x['texte'] != t_ for x in bdisp):
                bdisp.append({'texte': t_, 'consigne': "nombre de factures d'avant la carte : écrire 480 factures en plus et 500 par mois, "
                              "dans cette ligne (abonnements-formules.md l. 33 ; questions.md Q72)"})
    paires_sans_objet = []
    if cc and not cc['perime']:
        for a, b in carte_vague_b.paires(cc['texte']):
            if PERIMES_CARTE.search(b):
                continue
            if a.endswith('…'):
                # « Quatre formules… » : la phrase de la page, du début donné jusqu'au prix par mois (ou à la fin de la proposition)
                m_ = re.search(re.escape(n(a[:-1])) + r"[^;.]*?€ HT par mois", v) or re.search(re.escape(n(a[:-1])) + r"[^;.]*", v)
                if m_:
                    a = m_.group(0).strip()
            trouve = False
            if present(a, v):
                trouve = True
                if a not in disp:
                    disp.append(a)
                if b not in apparaitre:
                    apparaitre.append(b)
            if n(a) in tb:
                trouve = True
                if all(x['texte'] != a for x in bdisp):
                    bdisp.append({'texte': a, 'consigne': 'consigne de la carte : « %s » à la place' % b})
                if n(b) not in tb and all(x['texte'] != b for x in bapp):
                    bapp.append({'texte': b, 'consigne': 'consigne de la carte'})
            if not trouve:
                paires_sans_objet.append((a, b))
    html_req_spec = list(spec.get('html', []))
    if 'Votre abonnement' in v and re.search(r'Formule (Complète|Étendue|Essentielle|Simple)', v) and not html_req_spec:
        html_req_spec.append(BULLE)
        change.append("La page « Abonnement » (ou son fond) nomme « Paiement par lien » dans le forfait, sans prix ni case, avec sa bulle « i » : "
                      "« %s » (%s)." % (BULLE, R_PPL))
        if R_PPL not in regles:
            regles.append(R_PPL)
    # Fenêtre ou étape qui faisait choisir une formule (cartes « Simple 13 € HT »…) : elle fait choisir les fonctions, avec le forfait,
    # « Paiement par lien » nommé dedans et sa bulle « i » (abonnements-formules.md l. 19 et l. 26, commission-paiement-en-ligne.md l. 28).
    if sorte != 'index' and re.search(r'\bSimple (?:· )?13 € HT', v):
        bulle_ = BULLE_ZERO if 'Logistique Rivage' in v else BULLE
        if not any(n(x).startswith('Chaque paiement réussi') or n(x).startswith('Aucune commission') for x in html_req_spec):
            html_req_spec.append(bulle_)
            change.append("Les cartes des formules (Simple, Essentielle, Étendue, Complète, leurs prix et leurs comptes compris) disparaissent : "
                          "le forfait d'office, « Paiement par lien » nommé dedans, sans prix ni case, avec sa bulle « i » : « %s » (%s, %s), "
                          "puis les huit fonctions à cocher avec leurs prix (%s)." % (bulle_, R_PPL, R_COM_ANNONCE, R_FORFAIT))
        for t_ in (FORFAIT, PPL):
            if t_ not in apparaitre:
                apparaitre.append(t_)
        for r_ in (R_FORFAIT, R_PPL, R_COM_ANNONCE):
            if r_ not in regles:
                regles.append(r_)
    # le bouton ou la fenêtre « Changer votre formule » prend son nom (abonnements-formules.md l. 43)
    if any(n(x).lower().startswith('changer votre formule') for x in disp) and CHANGER not in apparaitre:
        apparaitre.append(CHANGER)
        change.append("« Changer votre formule » (et « Changer votre formule et vos options ») devient « %s » (%s)." % (CHANGER, R_CHANGER))
        if R_CHANGER not in regles:
            regles.append(R_CHANGER)
    if any(x in t for t in apparaitre + html_req_spec for x in ('0,24 €', '0,22 €')) and 'COMMISSION' not in calcul:
        calcul.append('COMMISSION')
    # facture de l'année, ligne par ligne (abonnements.md l. 45)
    if chemin.endswith('N24.6-facture-de-l-annee.html') and 'HT-ANNEE-LIGNES' not in calcul:
        calcul.append('HT-ANNEE-LIGNES')
    deja = [t for t in apparaitre if present(t, v)]
    apparaitre = [t for t in apparaitre if not present(t, v)]
    html_e = n(html.unescape(s))
    html_req = [t for t in html_req_spec if n(t) not in html_e]
    cible_txt = ' '.join(n(t) for t in apparaitre + html_req + (menu_cible or []))
    contradictoires = [t for t in disp if n(t) in cible_txt]
    disp = [t for t in disp if n(t) not in cible_txt]
    bcible = ' '.join(n(x['texte']) for x in bapp)
    bdisp = [x for x in bdisp if n(x['texte']) not in bcible]
    for t in disp:
        if not any(t in c_ for c_ in montants_changes):
            change.append("Ôter « %s »." % t)
    # la ligne « Changé » cite la première règle de la famille, ou les n premières (« changee_cite ») quand la page change pour plusieurs
    ligne = "Changé · %s (%s)." % (spec['famille'], ' ; '.join(regles[:spec.get('changee_cite', 1)]))
    e = {
        'id': '%s-C%d' % (lot, idx), 'page': os.path.basename(chemin)[:-5], 'chemin': chemin, 'sorte': sorte, 'variante_de': variante_de,
        'who': compte, 'famille': spec['famille'], 'societes': socs, 'ce_qui_change': change,
        'consigne_de_la_carte': ({'source': 'travail/carte/consignes-ecrans.md l. %d' % cc['ligne'], 'texte': cc['texte'],
                                  'texte_de_la_carte': cc['texte_de_la_carte'],
                                  'corrigee_pour_la_vague_b': cc['corrections']}
                                 # une famille dont la page contredit la consigne de la carte (« sans_consigne_de_la_carte ») suit
                                 # la seule consigne de la vague B, comme une consigne périmée
                                 if cc and not cc['perime'] and not spec.get('sans_consigne_de_la_carte') else None),
        'raison': ' ; '.join(regles) + ((' — ' + rec['raison']) if rec and rec.get('raison') else ''),
        'figees': figees, 'calcul': calcul,
        'doit_disparaitre': [{'texte': t} for t in disp],
        'doit_apparaitre': [{'texte': t} for t in apparaitre],
        'deja_sur_la_page': deja,
        'bande_doit_disparaitre': bdisp, 'bande_doit_apparaitre': bapp,
        'html_doit_contenir': [{'texte': t} for t in html_req],
        'attributs_a_corriger': [],
        'ligne_changee_proposee': [] if sorte == 'index' else [ligne],
        'bande_a_creer': sorte != 'index' and not bool(vb_scan.BANDE.search(s)),
        'menu_avant': menu_avant, 'menu_cible': menu_cible,
    }
    if paires_sans_objet:
        e['paires_de_la_carte_sans_objet'] = [{'ancien': a, 'nouveau': b} for a, b in paires_sans_objet]
    return e, contradictoires


def documents_qui_nomment(c):
    """Documents de la maquette (md, json, html hors la page et ses images) qui nomment la page retirée, avec ce qu'il faut y faire."""
    nom = os.path.basename(c)[:-5]
    motif = re.compile(r'(?<![\w-])%s(?![\w-])' % re.escape(nom))
    out = []
    for racine, _, fichiers in os.walk(EC):
        for f in sorted(fichiers):
            if not f.endswith(('.md', '.json', '.html')) or f.startswith('depart-'):
                continue
            chemin = os.path.relpath(os.path.join(racine, f), EC)
            if chemin == c:
                continue
            t = lire(chemin)
            lignes = [i + 1 for i, l in enumerate(t.split('\n')) if motif.search(l)]
            if lignes:
                consigne = ("ôter le lien et la vignette de la page retirée" if f.endswith('.html')
                            else "écrire « (retirée en vague B) » sur chaque ligne qui la nomme ; rien d'autre ne change")
                out.append({'document': chemin, 'lignes': lignes, 'consigne': consigne})
    return out


def variantes(vivante):
    sc_v = visible(lire(vivante))
    g = GROUPES_PAR_VIVANTE.get(vivante, {'variantes': []})
    cor, fig = [], []
    for x in g['variantes']:
        if os.path.basename(x).startswith('depart-'):
            continue
        (cor if visible(lire(x)) == sc_v else fig).append(x)
    return cor, fig


pages = []
for racine, _, fichiers in os.walk(EC):
    for f in fichiers:
        if f.endswith('.html') and not f.startswith('depart-'):
            pages.append(os.path.relpath(os.path.join(racine, f), EC))
GROUPES_PAR_VIVANTE = {g['vivante']: g for g in vb_groupes.groupes(pages).values()}

table, ecarts, lots, retraits, sorties, problemes, sans_verif = [], [], {k: [] for k in LOTS}, [], [], [], []
figees_par_lot = {k: [] for k in LOTS}
vivantes_b = [(r['page_vivante'], r) for r in B]
for c, raison in NON_RETENUES.items():
    ecarts.append(('non retenue', c, raison))
for c, raison in AJOUTS.items():
    vg = VAGUE.get(c, '-')
    if vg == 'C':
        ecarts.append(('ajout refusé', c, 'vague C dans recouvrements.tsv : ' + raison))
        continue
    vivantes_b.append((c, {'page_vivante': c, 'raison': raison, 'compte_qui_regarde': '', 'lots': 'reste',
                           'variantes_a_corriger': '', 'variantes_figees': ''}))
    ecarts.append(('ajoutée', c, '%s (vague %s dans recouvrements.tsv)' % (raison, vg)))

# Vignettes des écrans nouveaux dans l'index de leur module (images-module-1d n'a pas d'index : ses écrans vont au LISEZMOI du lot).
VIGNETTES = {}
for x_ in ECRANS:
    dossier_ = x_['chemin'].split('/')[0]
    if dossier_ != 'images-module-1d' and os.path.isfile(EC + dossier_ + '/index.html'):
        VIGNETTES.setdefault(dossier_ + '/index.html', []).append(x_)

compteur = {k: 0 for k in LOTS}
for c, rec in vivantes_b:
    spec = spec_de(c)
    if spec is not None and c in VIGNETTES:
        spec = dict(spec)
        noms_ = [os.path.basename(x_['chemin']) for x_ in VIGNETTES[c]]
        spec['html'] = list(spec.get('html', [])) + noms_ + [m_[:-5] + '-clair-1280.webp' for m_ in noms_]
        spec['change'] = list(spec.get('change', [])) + [
            "Ajouter la vignette de chaque écran nouveau de ce module (%s), comme les autres vignettes de l'index : lien vers la page, "
            "image claire 1280, image sombre 1280 si les autres en ont, légende et attribut alt." % ', '.join(
                '%s %s' % (x_['lot'], x_['id']) for x_ in VIGNETTES[c])]
    if spec is None:
        problemes.append('aucune famille pour ' + c)
        continue
    cor, fig = variantes(c)
    attendu_cor = sorted(x.strip() for x in rec.get('variantes_a_corriger', '').split(';') if x.strip())
    attendu_fig = sorted(x.strip() for x in rec.get('variantes_figees', '').split(';') if x.strip())
    if rec.get('lots') != 'reste' and (sorted(cor) != attendu_cor or sorted(fig) != attendu_fig):
        ecarts.append(('variantes', c, 'à corriger %s, figées %s ; recouvrements : %s / %s' % (cor, fig, attendu_cor, attendu_fig)))
    if 'sortie' in spec:
        sc = vb_scan.analyse(c)
        fort = [k for k in ('formule', 'neuf', 'ppl20', 'moimeme', 'rien', 'trois_mois') if k in sc['marques']]
        # une page qui sort de la vague B ne se redessine pas : ses citations ne se lisent pas ici (même lecture qu'avant)
        bande_f = a_oter_bande(lignes_bande(lire(c)), mortes=False)[0]
        if fort or bande_f or (sc['proprietaire'] and sc['menu_sans_caisse']):
            problemes.append('sortie refusée, la page a encore à changer : %s %s %s' % (c, fort, [x['texte'] for x in bande_f]))
            continue
        sorties.append((c, spec['sortie'], cor, fig))
        table.append([c, '', 'sortie de la vague B', ';'.join(cor), ';'.join(fig), rec.get('lots', ''), spec['sortie'], rec.get('compte_qui_regarde', ''), ''])
        ecarts.append(('sortie', c, spec['sortie']))
        continue
    if 'retirer' in spec:
        retraits.append({'lot': spec['lot'], 'chemin': c, 'raison': spec['retirer'], 'qui': rec.get('compte_qui_regarde', ''),
                         'images': [c[:-5] + '-%s-%d.webp' % (t, w) for t in ('clair', 'sombre') for w in (1280, 390)],
                         'variantes': cor + fig,
                         'documents_qui_la_nomment': documents_qui_nomment(c)})
        table.append([c, spec['lot'], 'page à retirer', ';'.join(cor), ';'.join(fig), rec.get('lots', ''), spec['retirer'], rec.get('compte_qui_regarde', ''), ''])
        continue
    lot = spec['lot']
    compteur[lot] += 1
    e, contra = entree(lot, compteur[lot], c, 'index' if c.endswith('/index.html') else 'page vivante', None, spec, rec, fig)
    if contra:
        ecarts.append(('contradiction ôtée', c, 'textes à ôter qui sont dans le texte cible : %s' % contra))
    lots[lot].append(e)
    figees_par_lot[lot] += [{'chemin': x, 'raison': 'variante figée de %s : son texte visible diffère de la page vivante' % c} for x in fig]
    for x in cor:
        compteur[lot] += 1
        ev, _ = entree(lot, compteur[lot], x, 'variante à corriger', c, spec, rec, [])
        lots[lot].append(ev)
    for x in [e] + [y for y in lots[lot] if y.get('variante_de') == c]:
        if not (x['doit_disparaitre'] or x['doit_apparaitre'] or x['html_doit_contenir'] or x['menu_cible'] or x['bande_doit_disparaitre']
                or x['bande_doit_apparaitre']):
            sans_verif.append(x['chemin'])
    nb_disp = len(e['doit_disparaitre']) + len(e['bande_doit_disparaitre'])
    nb_app = len(e['doit_apparaitre']) + len(e['html_doit_contenir']) + (1 if e['menu_cible'] else 0)
    table.append([c, lot, e['sorte'], ';'.join(cor), ';'.join(fig), rec.get('lots', ''), e['raison'], e['who'],
                  'famille : %s ; à ôter %d, à faire apparaître %d%s' % (spec['famille'], nb_disp, nb_app,
                                                                          ' ; aucun texte vérifiable : la ligne « Changé » de la bande et la copie « avant » le prouvent'
                                                                          if nb_disp + nb_app == 0 else '')])

# écrans nouveaux
ecrans_par_lot = {k: [] for k in LOTS}
for x in ECRANS:
    if os.path.exists(EC + x['chemin']):
        problemes.append('écran nouveau déjà dans la maquette : ' + x['chemin'])
    ecrans_par_lot[x['lot']].append(x)

# liens
liens = [{'page': 'N5.13-proposer-depuis-le-stock-bas', 'libelle': 'Proposer depuis le stock bas', 'cible': '05:N5.13-proposer-depuis-le-stock-bas',
          'partie': '05', 'index_avant_dessin': 34, 'ancienne_cible': '05:N5.13-proposer-depuis-le-stock-bas-formule-legere',
          'decision_a_changer': 'parties/05/decisions.json, élément (page N5.13-proposer-depuis-le-stock-bas, index 34)',
          'raison': "la page du refus se retire : le stock bas est dans le forfait (abonnements-formules.md l. 20) ; le bouton montre la proposition, fenêtre ouverte",
          'note': "l'index se relit après le dessin ; le moteur est en cours d'intégration : relire la décision avant de l'écrire"}]
MOTEUR_PARTIES = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
CLE_MOTEUR = {}
for p_ in sorted(os.listdir(MOTEUR_PARTIES)):
    f_ = MOTEUR_PARTIES + p_ + '/sources.json'
    if os.path.isfile(f_):
        for k_, v_ in json.load(open(f_, encoding='utf-8')).items():
            CLE_MOTEUR[v_[len(EC):] if v_.startswith(EC) else v_] = (p_, k_)


def cle_nouvelle(chemin):
    """Clé « partie:page » qu'un écran nouveau prendra dans la maquette cliquable, sur le modèle des pages déjà intégrées : une
    page images-module-1d/images-module-XX-NOM.html devient XX:NOM, une page images-module-XX/NOM.html devient XX:NOM."""
    m_ = re.fullmatch(r'images-module-1d/images-module-([0-9a-z]+)-(.+)\.html', chemin) or re.fullmatch(r'images-module-([0-9a-z]+)/(.+)\.html', chemin)
    return (m_.group(1), m_.group(2)) if m_ else None


def vivante(c):
    """Page vivante d'un chemin : sa copie 1d, sinon sa copie 1c, sinon lui-même."""
    m_ = re.fullmatch(r'images-module-([0-9a-z]+)/(.+\.html)', c)
    if m_:
        for d_ in ('1d', '1c'):
            alt = 'images-module-%s/images-module-%s-%s' % (d_, m_.group(1), m_.group(2))
            if os.path.isfile(EC + alt):
                return alt
    return c


sans_lien = []
for x in ECRANS:
    m_dep = re.match(r'\s*(?:C\d+\w* \()?((?:images-module|site-public)[\w./-]*?\.html)', x['depart'])
    dep = vivante(m_dep.group(1)) if m_dep else ''
    x['page_de_depart'] = dep or None
    if not dep:
        sans_lien.append((x['lot'], x['id'], "page de départ décrite sans fichier (%s) : l'écran s'ouvre par une adresse ou un état, "
                          "relié après le dessin" % x['depart']))
        x['lien_maquette_cliquable'] = sans_lien[-1][2]
        continue
    if dep not in CLE_MOTEUR:
        sans_lien.append((x['lot'], x['id'], "page de départ %s hors de la maquette cliquable (retirée de sa partie dans le moteur) : "
                          "l'écran est un état de cette fenêtre, sans bouton qui l'ouvre" % dep))
        x['lien_maquette_cliquable'] = sans_lien[-1][2]
        continue
    partie, page = CLE_MOTEUR[dep]
    cible = cle_nouvelle(x['chemin'])
    x['lien_maquette_cliquable'] = 'lots/WB-liens.json : %s:%s → %s:%s' % (partie, page, cible[0], cible[1])
    liens.append({'page': page, 'libelle': x['nom'], 'cible': '%s:%s' % cible,
                  'partie': partie, 'index_avant_dessin': None, 'ancienne_cible': None,
                  'decision_a_changer': 'parties/%s/decisions.json, élément nouveau (le bouton de la page de départ qui ouvre l’écran)' % partie,
                  'raison': '%s : écran nouveau de %s (%s)' % (x['id'], x['lot'], x['regle']),
                  'note': "index et libellé exact du bouton à relire sur la page dessinée ; le moteur est en cours d'intégration"})

# un document qui nomme une page retirée et qui est lui-même une page d'un lot (index) : le lot ôte le lien en la dessinant
par_chemin = {e['chemin']: e for entrees_ in lots.values() for e in entrees_}
for r in retraits:
    for dn in r['documents_qui_la_nomment']:
        e = par_chemin.get(dn['document'])
        if e is not None:
            nom_r = os.path.basename(r['chemin'])[:-5]
            e['ce_qui_change'].append(
                "Ôter le lien et la vignette de la page retirée %s (l. %s de la page avant le dessin), avec ses images ; aucun href ni src "
                "ne la nomme plus." % (nom_r, ', '.join(str(x) for x in dn['lignes'])))
            dn['consigne'] = dn['consigne'] + ' : fait par le lot %s en dessinant cette page (%s)' % (r['lot'] if e['id'].startswith(r['lot']) else e['id'].split('-')[0], e['id'])

# écriture des lots
os.makedirs(LOTS_DIR, exist_ok=True)
resume = {}
for lot, entrees in lots.items():
    nv = len([e for e in entrees if e['sorte'] in ('page vivante', 'index')])
    nvar = len([e for e in entrees if e['sorte'] == 'variante à corriger'])
    d = {
        'lot': lot, 'objet': LOTS[lot], 'vague': 'B', 'apres_le_lot': APRES[lot],
        'copies_avant': 'travail/vague-b-dessin/avant/%s/' % lot, 'regle_des_pages_vivantes': REGLE_VIVANTES,
        'consignes_communes': CONSIGNES_COMMUNES,
        'nombres': {'pages_vivantes': nv, 'variantes_a_corriger': nvar, 'entrees': len(entrees), 'variantes_figees': len(figees_par_lot[lot]),
                    'ecrans_nouveaux': len(ecrans_par_lot[lot]), 'pages_a_retirer': len([r for r in retraits if r['lot'] == lot])},
        'calculs': 'travail/ecrans-vagues/vague-b-outils/calculs-vague-b.json',
        'ecrans': [], 'pages_a_corriger': entrees,
        'pages_a_retirer': [{k: v for k, v in r.items() if k != 'lot'} for r in retraits if r['lot'] == lot],
        'boutons_otes': [], 'exclus': figees_par_lot[lot],
        'ecrans_nouveaux': ecrans_par_lot[lot],
    }
    if not 10 <= nv <= 25:
        problemes.append('%s : %d pages vivantes (de 10 à 25 attendues)' % (lot, nv))
    json.dump(d, open(LOTS_DIR + lot + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    resume[lot] = d['nombres']
json.dump(liens, open(LOTS_DIR + 'WB-liens.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

with open(V + 'vague-b-table.tsv', 'w', encoding='utf-8', newline='') as h:
    w = csv.writer(h, delimiter='\t', lineterminator='\n')
    w.writerow(['page_vivante', 'lot', 'sorte', 'variantes_a_corriger', 'variantes_figees', 'changements_du_releve', 'raison', 'compte_qui_regarde', 'notes'])
    for row in table:
        w.writerow(row)
json.dump({'sans_changement_verifiable': sans_verif, 'lots': resume, 'sorties': [(c, r) for c, r, _, _ in sorties], 'retraits': retraits, 'ecarts': ecarts, 'problemes': problemes,
           'non_dessines': NON_DESSINES, 'ecrans': [(x['lot'], x['id'], x['chemin']) for x in ECRANS], 'ecrans_sans_lien': sans_lien},
          open(os.path.join(ICI, 'generation.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in resume.items():
    print(k, v)
print('sorties', len(sorties), 'retraits', len(retraits), 'écarts', len(ecarts), 'liens', len(liens), 'écrans sans lien', len(sans_lien))
for p in problemes:
    print('PROBLÈME', p)
for p in sans_verif:
    print('SANS CHANGEMENT VÉRIFIABLE', p)
