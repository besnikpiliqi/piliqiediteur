"""Reliure des entrées de menu entre les parties : surcouche `_reliure.json`, sans toucher aux decisions.json.

Usage :  python3 -I relier.py            (parties de ../parties-finies.txt)
Écrit :  _reliure.json  {"liens": {NN: {page: {i: "MM:cible"}}}, "compte": {...}}

Une entrée de menu laissée « hors de cette partie » (action finale `hors`, zone `menu`) devient un lien
vers une page d'une AUTRE partie quand il existe une page :
  - du même côté (`sp` : société, établissement, cabinet…) où cette entrée de menu est l'entrée active ;
  - du MÊME compte (même libellé de compte, ou même personne et même rôle) ;
  - sans fenêtre ouverte, ni menu, palette ou carte ouverts par-dessus, et dont le nom n'est pas celui d'une page d'erreur ou de refus.
Parmi elles, la page la plus « de base » (voir `rang`) : dans la partie où l'entrée est le plus souvent active,
écran de la maquette unique (E…), pas une vue du téléphone, page originale, plus petit numéro d'écran, ordre de la galerie.
Les sélecteurs de compte restent hors. Depuis le 20/12/2026 (W20, boutons « hors ») :
  - « Veille et mises à jour » (entrée du menu ou bloc « Règles fiscales … ») mène à la page de la veille du même côté ;
  - « Déconnexion » mène à la page de connexion : celle de l'opérateur pour un compte de l'éditeur, sinon celle de PILIQI ;
  - la carte de la société ou de l'établissement en haut du menu mène où mène l'entrée d'accueil qui la suit (« Bonjour »,
    « Tableau de bord »), sinon (W25) à la cible proposée par sa partie, avec les mêmes règles de côté ;
  - une entrée de menu sans page du même côté mène à la cible proposée par sa partie (`cible_hors`, `candidats_hors`),
    avec les mêmes règles de côté que les liens du contenu (jamais entre cabinet et société).

Repli (20/12/2026, maquette entrée par rôle) : sans page du même compte, l'entrée mène à la page du même côté (`sp`)
d'un compte de la même sorte (propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable,
membre du cabinet…), puis, à défaut, d'un autre compte connu du même côté ; jamais d'un compte de l'éditeur vers un
autre compte ni l'inverse, jamais d'un compte d'un cabinet vers un compte d'une société ni l'inverse. Ces liens portent
« |x » dans `_reliure.json` : construire.py les marque « Autre exemple » (pointillés bleus). Les pages de la partie
virtuelle `roles` (menus de référence) ne sont jamais une page d'arrivée.

Finitions W26 (22/12/2026) : une entrée de dossier « NNNN Nom » du menu du cabinet mène à l'accueil du dossier (onglet
« Synthèse ») du même compte, pris dans ACCUEILS_DES_DOSSIERS, sinon à celui d'un autre membre du cabinet pour le même
dossier, marqué « |x » ; une page dont le nom dit un état d'après un geste (« -apres », « -depot-note- »…) est un état
particulier ;
un lien de contenu « au plus proche » vers une autre partie porte « |x ».

Une entrée de menu nommée dans ENTREES_DU_MENU_FIXEES (personne, libellé) mène à sa page fixée, du même compte et servie
par une autre partie, avant la règle générale ; la table est vide."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *  # noqa: E402,F403
import decisions  # noqa: E402
from assembler import cle_tri, lire_index  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
EXCLUS = re.compile(r'SIREN|^[A-Z]{2} .+ · [A-Z]{3}$', re.I)
# carte de la société ou de l'établissement en haut du menu, et l'entrée d'accueil qui la suit
CARTE = EXCLUS
ACCUEIL = re.compile(r'^(Bonjour|Tableau de bord|Accueil)$')
VEILLE = 'Veille et mises à jour'
DECONNEXION = re.compile(r'^D[ée]connexion$')
# page de connexion après « Déconnexion » : (partie, page) de l'opérateur de l'éditeur, puis de tout autre compte
CONNEXION_EDITEUR = [('25', 'N25.1-connexion-formulaire')]
CONNEXION = [('2b', 'C1-connexion-v2'), ('2', 'C1-connexion')]
ERREUR = re.compile(r'introuvable|non-ouverte|non-autorise|erreur-|refus')
# états où un menu, la palette ou une carte s'ouvre par-dessus la page : pas une page d'arrivée
SUPERPOSE = re.compile(r'menu-du-compte|palette|carte-de-notification|notification-ouverte')


def sorte(compte):
    """Sorte de compte d'un libellé (`.who`) : voir commun.sorte_du_compte."""
    return sorte_du_compte(compte)


def cote(compte):
    """« cabinet » pour un compte qui travaille au cabinet (propriétaire du cabinet, membre du cabinet, expert-comptable),
    sinon « societe » : le propriétaire d'un cabinet dans l'espace ou le panneau de sa propre société (« Claire D.
    Propriétaire · Cabinet Exemple ») y voit les écrans de toute société."""
    return 'cabinet' if famille_du_compte(compte) == 'cabinet' else 'societe'


def repli_permis(source, cible, meme_sorte):
    """Lien de repli d'une entrée de menu du compte `source` vers une page du compte `cible` (même `sp` déjà vérifié)."""
    s, c = sorte(source), sorte(cible)
    if not s or not c or 'editeur' in (s, c) and s != c:
        return False
    if meme_sorte:
        return s == c
    return cote(source) == cote(cible)


def numero(ecran):
    m = re.match(r'\D*(\d+)\D*(\d*)', ecran or '')
    return (int(m.group(1)), int(m.group(2) or 0)) if m else (999, 0)


# état particulier d'une page (liste vide, fiche archivée, société suspendue…) : pas la page d'arrivée d'une entrée de menu
ETAT_PARTICULIER = re.compile(r'\b(aucun|aucune|archiv|suspend|cédé|cession|refus|retir|vide|résili|impay|fermé|clos|sans|non|'
                              r'éditeur|espace du cabinet|téléphone|erreur|échou|écart|bloqu|correction|pas)', re.I)
# finitions W26 (22/12/2026, M3) : page d'un état d'après un geste, reconnue à son nom (« …-apres », « …-depot-note-… »,
# « …-notee-… », « …-validee »…) : un état particulier pour une entrée de menu. Le nom, et non le titre : un titre dit
# aussi l'état de départ d'un écran (« CA3 notée », page de départ de la TVA de Jean P. ; « validée par l'invitation
# d'un cabinet »), et deux pages qui sont toutes deux des états d'après un geste restent dans l'ordre d'avant.
APRES_UN_GESTE = re.compile(r'-(?:apres|note|notee|validee|ajoutee|corrige|corrigee|supprimee)(?:-|$)')


# Finitions W26 (22/12/2026) : accueil d'un dossier du cabinet (onglet « Synthèse »), par compte et par dossier, pour les
# entrées « NNNN Nom » du menu « Mes dossiers » (relecture finale W26, M1 et M6 ; table de constats.md, section 3.2).
# Sans accueil du compte pour ce dossier : l'accueil du même dossier d'un autre membre du cabinet, marqué « Autre exemple »
# (même sorte, puis même côté) ; sans aucun accueil du dossier (0633, 0719) : la règle générale ci-dessous (reste à dessiner).
ACCUEILS_DES_DOSSIERS = [
    ('cd claire d.', '0702', '13:N13.2-dossier-sans-signataire-proprietaire'),
    ('cd claire d.', '0731', '18:R18.1-onglets-lien-termine-paie-0731-claire-d'),
    ('cd claire d.', '0388', '16:R16.4-recettes-et-depenses'),
    ('cd claire d.', '0512', '16:R16.1-synthese-lien-insuffisant'),
    ('ib inès b.', '0641', '16:N16.1-dossier-mobile-express-vu-ib-ines-b'),
    ('ib inès b.', '0702', '16:N16.1-dossier-maison-ferrand-vu-ib-ines-b'),
    ('ib inès b.', '0731', '16:N16.1-dossier-cafe-rivoli-vu-ib-ines-b'),
    ('ib inès b.', '0655', '16:R16.1-synthese-tenue-dans-piliqi'),
    ('pr paul r.', '0427', '16:R16.1-synthese-tenue-par-mon-cabinet'),
    ('pr paul r.', '0641', '16:R16.1-synthese-tenue-hors-de-piliqi'),
    ('pr paul r.', '0655', '16:N16.1-dossier-troc-multimedia-vu-pr-paul-r'),
    ('pr paul r.', '0702', '16:R16.1-synthese-sans-signataire'),
]
DOSSIER = re.compile(r'^(\d{4}) ')
# Finitions W26, tour 2 (22/12/2026) : entrée de menu dont la page est fixée par personne et libellé, quand la règle générale
# (partie « maison » de l'entrée, rang) mène ailleurs (relecture finale W26, vérification, point 5). La page fixée doit être
# du même compte et servie ; sinon la règle générale reste.
ENTREES_DU_MENU_FIXEES = [
]


def entree_du_menu_fixee(compte, libelle, compte_de):
    """Page fixée (« NN:page ») de l'entrée de menu `libelle` pour le compte `compte`, ou None. `compte_de(cle)` donne le
    libellé de compte de la page « NN:page » si elle est servie, sinon None."""
    personne, lab = role_et_personne(compte)[1], norm(libelle)
    for p, l, cible in ENTREES_DU_MENU_FIXEES:
        if p == personne and l == lab:
            c = compte_de(cible)
            if c is not None and meme_compte(compte, c):
                return cible
    return None


def accueil_du_dossier(compte, libelle, compte_de):
    """Accueil (« NN:page », marque) de l'entrée de dossier `libelle` pour le compte `compte`, ou None.
    `compte_de(cle)` donne le libellé de compte de la page « NN:page ». Marque '' : page du même compte ; '|x' : accueil du
    même dossier pour un autre membre du cabinet (même sorte d'abord, puis même côté), marqué « Autre exemple »."""
    m = DOSSIER.match(norm(libelle))
    if not m or famille_du_compte(compte) != 'cabinet':
        return None
    personne = role_et_personne(compte)[1]
    autres = []
    for j, (p, d, cible) in enumerate(ACCUEILS_DES_DOSSIERS):
        if d != m.group(1):
            continue
        c = compte_de(cible)
        if c is None:
            continue
        if p == personne and meme_compte(compte, c):
            return cible, ''
        if repli_permis(compte, c, True):
            autres.append((1, j, cible))
        elif repli_permis(compte, c, False):
            autres.append((2, j, cible))
    if not autres:
        return None
    return min(autres)[2], '|x'


# Vague B (24/12/2026) : écrans d'un état particulier (fonction non prise, première connexion), jamais choisis comme cible
# d'une entrée de menu : les entrées « Devis » et « Tableau de bord » (avec la carte de la société) gardent leur page d'avant.
# Un lien posé par une partie (`cible_hors`) les atteint toujours.
JAMAIS_CIBLE_DE_MENU = {'24:C10-devis-sans-devis-en-ligne', '24:N24.11-premieres-etapes-micro-entrepreneur'}

# page qui montre un morceau d'écran (un menu, un bouton, un bandeau, une fenêtre) plutôt que l'écran de l'entrée
COMPOSANT = re.compile(r'(menu|bouton|bandeau|fenêtre|carte|nouveau|nouvelle|f\d+\.\d+-)', re.I)


def titre_simple(s):
    return re.sub(r'[«»“”"’\']', ' ', norm(s).lower())


def rang(k, pg, maison, position, libelle=''):
    """Page la plus « de base » pour une entrée de menu : titre qui commence par l'entrée, pas un morceau d'écran, sans état
    particulier, titre qui contient l'entrée, dans la
    partie maison de l'entrée, écran déjà dans la maquette unique (E), pas la vue du téléphone, page originale, plus petit
    numéro d'écran, puis ordre de la galerie."""
    t, lab = titre_simple(pg.get('titre')), titre_simple(libelle)
    return (bool(lab) and not t.startswith(lab), bool(COMPOSANT.match(t)),
            bool(ETAT_PARTICULIER.search(t)) or bool(APRES_UN_GESTE.search(k[1])),
            bool(lab) and lab not in t, k[0] != maison, not (pg['ecran'] or '').startswith('E'), 'telephone' in k[1], pg['origine'] != 'originale',
            numero(pg['ecran']), position[k])


def main():
    parts = sorted(open(os.path.join(ICI, '..', 'parties-finies.txt')).read().split(), key=cle_tri)
    pages, ordre, servies = {}, [], {}
    finals = {}
    for nn in parts:
        inv, dec = decisions.charger(nn)
        final, erreurs, _ = decisions.fusionner(inv, dec)
        if erreurs:
            raise SystemExit('Partie %s : decisions.json en erreur, lancer verifier.py' % nn)
        finals[nn] = final
        idx, _ = lire_index(nn)
        servies[nn] = {p[0] for p in idx}
        pp = {p['page']: p for p in inv['pages']}
        for p in idx:  # ordre de la galerie
            pages[(nn, p[0])] = pp[p[0]]
            ordre.append((nn, p[0]))
    par_entree = {}
    for k in ordre:
        pg = pages[k]
        if k[0] == PARTIE_ROLES or pg['a_fenetre'] or ERREUR.search(k[1]) or SUPERPOSE.search(k[1]) or '%s:%s' % k in JAMAIS_CIBLE_DE_MENU:
            continue
        for lab in pg['menu_actif']:
            par_entree.setdefault((pg['sp'], lab), []).append(k)
    # partie « maison » d'une entrée : celle où elle est le plus souvent l'entrée active
    maison = {}
    for cle, ks in par_entree.items():
        n_par = {}
        for k in ks:
            n_par[k[0]] = n_par.get(k[0], 0) + 1
        maison[cle] = max(sorted(n_par, key=cle_tri), key=lambda q: n_par[q])
    position = {k: j for j, k in enumerate(ordre)}
    liens, compte = {}, {'relies': 0, 'relies_meme_sorte': 0, 'relies_meme_cote': 0, 'hors_menu': 0, 'sans_page_du_meme_compte': 0,
                         'exclus': 0, 'seulement_dans_la_partie': 0, 'contenu_hors': 0, 'contenu_relies': 0,
                         'contenu_meme_sorte': 0, 'contenu_meme_cote': 0, 'contenu_sans_cible': 0, 'contenu_refuses': 0,
                         'deconnexion': 0, 'deconnexion_dans_la_partie': 0, 'menu_cible_proposee': 0, 'cartes': 0,
                         'cartes_sans_accueil_relie': 0, 'cartes_cible_proposee': 0, 'accueils_des_dossiers': 0,
                         'entrees_du_menu_fixees': 0}

    def cible_proposee(nn, pg, x):
        """Cible proposée par la partie (`cible_hors`, puis `candidats_hors`) : page construite d'une autre partie, du même
        compte, puis de la même sorte, puis du même côté (jamais entre cabinet et société), une page d'erreur en dernier."""
        cands = []
        for c in [x.get('cible_hors')] + list(x.get('candidats_hors') or []):
            if not c or ':' not in c or c in cands:
                continue
            cn, cp = c.split(':', 1)
            if cn != nn and (cn, cp) in pages and cp in servies.get(cn, ()) and cn != PARTIE_ROLES:
                cands.append(c)
        notes = []
        for j, c in enumerate(cands):
            a, b = pg['compte'], pages[tuple(c.split(':', 1))]['compte']
            if not norm(a) or not norm(b) or meme_compte(a, b) or passage_entre_espaces(a, b):
                niv = 0
            elif repli_permis(a, b, True):
                niv = 1
            elif repli_permis(a, b, False):
                niv = 2
            else:
                continue
            notes.append((niv, bool(ERREUR.search(c.split(':', 1)[1])), j, c))
        if not notes:
            return None
        niv, _, _, cible = min(notes)
        return cible + ('|x' if niv else '')
    for nn in parts:
        for (pn, n), pg in [(k, v) for k, v in pages.items() if k[0] == nn]:
            for e in pg['elements']:
                x = finals[nn][n][e['i']]
                if x['action'] != 'hors' or e['zone'] != 'menu':
                    continue
                compte['hors_menu'] += 1
                if EXCLUS.search(e['libelle']):
                    compte['exclus'] += 1
                    continue
                if DECONNEXION.match(norm(e['libelle'])):
                    liste = CONNEXION_EDITEUR if sorte(pg['compte']) == 'editeur' else CONNEXION
                    dispo = [k for k in liste if k[0] != nn and k[1] in servies.get(k[0], ())]
                    if dispo:
                        liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = '%s:%s' % dispo[0]
                        compte['deconnexion'] += 1
                    else:
                        compte['deconnexion_dans_la_partie'] += 1
                    continue
                acc = accueil_du_dossier(pg['compte'], e['libelle'],
                                         lambda c: pages[tuple(c.split(':', 1))]['compte'] if tuple(c.split(':', 1)) in pages
                                         and c.split(':', 1)[1] in servies.get(c.split(':', 1)[0], ()) else None)
                if acc and acc[0].split(':', 1)[0] != nn:
                    liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = acc[0] + acc[1]
                    compte['accueils_des_dossiers'] += 1
                    continue
                fixee = entree_du_menu_fixee(pg['compte'], e['libelle'],
                                             lambda c: pages[tuple(c.split(':', 1))]['compte'] if tuple(c.split(':', 1)) in pages
                                             and c.split(':', 1)[1] in servies.get(c.split(':', 1)[0], ()) else None)
                if fixee and fixee.split(':', 1)[0] != nn:
                    liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = fixee
                    compte['entrees_du_menu_fixees'] += 1
                    continue
                cands = par_entree.get((pg['sp'], e['libelle']), [])
                if not cands and VEILLE in e['libelle']:
                    alias = sorted(c for c in par_entree if c[0] == pg['sp'] and VEILLE in c[1])
                    for c in alias:
                        cands = par_entree[c]
                        if cands:
                            break
                ailleurs = [k for k in cands if k[0] != nn]
                autres = [k for k in ailleurs if meme_compte(pages[k]['compte'], pg['compte'])]
                marque, cle_compte = '', 'relies'
                # « Caisse » d'un propriétaire : l'écran de caisse choisi à la main pour son établissement, pas celui d'un autre métier
                if not autres and norm(e['libelle']) == 'Caisse' and x.get('source') == 'element' and x.get('cible_hors'):
                    repli = cible_proposee(nn, pg, x)
                    if repli:
                        liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = repli
                        compte['menu_cible_proposee'] += 1
                        continue
                if not autres:
                    autres = [k for k in ailleurs if repli_permis(pg['compte'], pages[k]['compte'], True)]
                    marque, cle_compte = '|x', 'relies_meme_sorte'
                if not autres:
                    autres = [k for k in ailleurs if repli_permis(pg['compte'], pages[k]['compte'], False)]
                    marque, cle_compte = '|x', 'relies_meme_cote'
                if not autres:
                    repli = cible_proposee(nn, pg, x)
                    if repli:
                        liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = repli
                        compte['menu_cible_proposee'] += 1
                        continue
                    if any(k[0] == nn for k in cands) and not ailleurs:
                        compte['seulement_dans_la_partie'] += 1
                    else:
                        compte['sans_page_du_meme_compte'] += 1
                    continue
                cible = min(autres, key=lambda k: rang(k, pages[k], maison.get((pg['sp'], e['libelle'])), position, e['libelle']))
                assert cible[1] in servies[cible[0]], cible
                liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = '%s:%s%s' % (cible[0], cible[1], marque)
                compte[cle_compte] += 1
    # carte de la société ou de l'établissement en haut du menu : où mène l'entrée d'accueil qui la suit
    for nn in parts:
        for (pn, n), pg in [(k, v) for k, v in pages.items() if k[0] == nn]:
            els = pg['elements']
            for e in els:
                x = finals[nn][n][e['i']]
                if x['action'] != 'hors' or e['zone'] != 'menu' or not CARTE.search(e['libelle']):
                    continue
                suite = [s for s in els[e['i'] + 1:e['i'] + 3] if s['zone'] == 'menu' and ACCUEIL.match(norm(s['libelle']))]
                r = liens.get(nn, {}).get(n, {}).get(str(suite[0]['i'])) if suite else None
                if r:
                    liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = r
                    compte['cartes'] += 1
                    continue
                # W25 (21/12/2026) : sans entrée d'accueil reliée, la cible proposée par la partie (mêmes règles de côté)
                repli = cible_proposee(nn, pg, x)
                if repli:
                    liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = repli
                    compte['cartes_cible_proposee'] += 1
                else:
                    compte['cartes_sans_accueil_relie'] += 1
    # boutons et liens du contenu, de l'en-tête et des fenêtres « hors de cette partie » : la cible proposée par la partie
    # (`cible_hors`, puis `candidats_hors`), d'abord une page du même compte (ou d'une page sans compte), puis du même rôle,
    # puis du même côté ; jamais entre un compte du cabinet et un compte de société ; une page d'erreur ou de refus en dernier
    for nn in parts:
        for (pn, n), pg in [(k, v) for k, v in pages.items() if k[0] == nn]:
            for e in pg['elements']:
                x = finals[nn][n][e['i']]
                if x['action'] != 'hors' or e['zone'] not in ('contenu', 'entete', 'fenetre'):
                    continue
                compte['contenu_hors'] += 1
                cands = []
                for c in [x.get('cible_hors')] + list(x.get('candidats_hors') or []):
                    if not c or ':' not in c or c in cands:
                        continue
                    cn, cp = c.split(':', 1)
                    if cn != nn and (cn, cp) in pages and cp in servies.get(cn, ()) and cn != PARTIE_ROLES:
                        cands.append(c)
                if not cands:
                    compte['contenu_sans_cible'] += 1
                    continue
                refus_voulu = bool(ERREUR.search(norm(e['libelle']).lower()))

                def niveau(c):
                    a, b = pg['compte'], pages[tuple(c.split(':', 1))]['compte']
                    if not norm(a) or not norm(b) or meme_compte(a, b) or passage_entre_espaces(a, b):
                        return 0
                    if repli_permis(a, b, True):
                        return 1
                    if repli_permis(a, b, False):
                        return 2
                    return 3
                notes = [(niveau(c), bool(ERREUR.search(c.split(':', 1)[1])) and not refus_voulu, j, c) for j, c in enumerate(cands)]
                notes = [q for q in notes if q[0] < 3]
                if not notes:
                    compte['contenu_refuses'] += 1
                    continue
                niv, _, _, cible = min(notes)
                # finitions W26 (B11) : un lien « au plus proche » (autres données du même compte) est marqué « Autre exemple »
                liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = cible + ('|x' if niv or x.get('au_plus_proche') else '')
                compte[('contenu_relies', 'contenu_meme_sorte', 'contenu_meme_cote')[niv]] += 1
    with open(os.path.join(ICI, '_reliure.json'), 'w', encoding='utf8') as o:
        json.dump({'liens': liens, 'compte': compte}, o, ensure_ascii=False, indent=0)
    print(compte)


if __name__ == '__main__':
    main()
