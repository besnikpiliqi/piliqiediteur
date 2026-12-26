import sys, re, os, json, copy
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils")
from meta import *
from bs4 import BeautifulSoup, Tag

OUT = "/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23"
S = sources()
G = gallery()
CURRENT = list(G.keys())  # 79 pages

# ---------------------------------------------------------------- CSS : copie des règles « button » pour a.essai-b
TOK = re.compile(r'(?<![-\w.#\[=:"\'])button(?![-\w])')
REPL = 'a:where(.essai-b)'


def split_top(sel):
    parts, depth, cur = [], 0, ''
    for ch in sel:
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    parts.append(cur)
    return parts


def blocks(css):
    """Découpe en (prélude, corps|None) au premier niveau, en respectant guillemets et accolades."""
    res, i, n = [], 0, len(css)
    while i < n:
        j = i
        q = None
        while j < n:
            c = css[j]
            if q:
                if c == '\\':
                    j += 1
                elif c == q:
                    q = None
            elif c in '"\'':
                q = c
            elif c == '{' or c == ';':
                break
            j += 1
        if j >= n:
            res.append((css[i:].strip(), None))
            break
        prelude = css[i:j]
        if css[j] == ';':
            res.append((prelude.strip(), None))
            i = j + 1
            continue
        depth, k, q = 1, j + 1, None
        while k < n and depth:
            c = css[k]
            if q:
                if c == '\\':
                    k += 1
                elif c == q:
                    q = None
            elif c in '"\'':
                q = c
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
            k += 1
        res.append((prelude.strip(), css[j + 1:k - 1]))
        i = k
    return res


def dup_css(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out = []
    for prelude, body in blocks(css):
        if body is None:
            out.append(prelude + ';')
            continue
        if prelude.startswith('@'):
            name = prelude.split()[0].lower()
            if name in ('@media', '@supports', '@layer', '@container'):
                out.append(prelude + '{' + dup_css(body) + '}')
            else:
                out.append(prelude + '{' + body + '}')
            continue
        out.append(prelude + '{' + body + '}')
        if TOK.search(prelude):
            parts = [TOK.sub(REPL, p) for p in split_top(prelude) if TOK.search(p)]
            out.append(','.join(parts) + '{' + body + '}')
    return '\n'.join(out)


BASE_CSS = """
a:where(.essai-b){display:inline-block;box-sizing:border-box;padding:1px 6px;border:2px outset buttonborder;background-color:buttonface;color:buttontext;font:400 13.3333px Arial;text-align:center;text-decoration:none;cursor:pointer;text-indent:0;text-transform:none;letter-spacing:normal;word-spacing:normal;line-height:normal}
"""

MARQUES_CSS = """
.essai-manque{outline:2px dashed #d97706 !important;outline-offset:2px}
.essai-hors{opacity:.45;cursor:not-allowed}
#essai-pied{clear:both;padding:12px 16px 24px;font:14px/1.45 system-ui,Arial,sans-serif}
.essai-retour{display:inline-block;background:#0f172a;color:#fff;font:600 13px/1 system-ui,Arial,sans-serif;padding:9px 12px;border-radius:999px;text-decoration:none;margin:0 0 10px}
.essai-retour:hover{opacity:.9}
#essai-notes{margin:0;font:14px/1.45 system-ui,Arial,sans-serif}
#essai-notes>summary{cursor:pointer;font-weight:600}
"""

HAM_JS = """(function(){var d=document;d.addEventListener('click',function(e){var t=e.target;if(!t||!t.closest)return;var h=t.closest('.ham');var s=d.getElementById('side');if(h&&s){s.classList.toggle('open');d.body.classList.toggle('nav-open');return;}if(t.closest('.scrim')&&s){s.classList.remove('open');d.body.classList.remove('nav-open');}});})();"""

# ---------------------------------------------------------------- pages (noms courts)
FH = 'E23.1-fiche-facture-paiement-en-attente'
LC = 'E23.1-fiche-facture-fenetre-lien-cree'
NL = 'E23.1-fiche-facture-fenetre-nouveau-lien'
CT = 'E23.1-fiche-facture-contestation'
RC = 'E23.1-fiche-facture-paiement-en-ligne-recu'
RB = 'E23.1-fiche-facture-remboursement-a-noter'
D7 = 'E23.1-fiche-facture-lien-devis-signe-hors-etablissement'
RNB = 'E23.1-lien-de-paiement-refus-compte-non-branche'
RDV = 'E23.1-lien-de-paiement-refus-devis'
RRP = 'E23.1-lien-de-paiement-refus-rien-a-payer'
E6 = 'E23.6-menu-etablissement-paiement-en-ligne'
EMENV = 'E23.2-modele-envoi-payer-en-ligne'
EMREL = 'E23.2-modele-relance-payer-en-ligne'
ENV = 'E23.3-facture-envoyer-par-e-mail-lien'
REL = 'E23.3-facture-relancer-lien'
BQ = 'E23.7-banque-versements-du-prestataire'
CHOIX = 'E23.7-affecter-versement-du-prestataire-choix'
ATT = 'E23.7-affecter-versement-du-prestataire-attente'
CHG = 'E23.7-affecter-versement-du-prestataire-charge'
RMB = 'E23.8-rembourser-paiement-en-ligne'
RMBP = 'E23.8-rembourser-prerempli-depuis-la-facture'
AFE_P = 'E23.9-a-faire-etablissement-proprietaire'
AFE_R = 'E23.9-a-faire-etablissement-responsable'
AFS = 'E23.9-a-faire-societe'
JRN = 'E23.11-journal-d-audit-paiement-en-ligne'
PAIE = 'F23.1-paiements-liste-filtre-paiement-en-ligne'
RV_ENC = 'R23.1-ventes-et-achats-encaissements-paiement-en-ligne'
RV_CLO = 'R23.1-ventes-et-achats-clotures-paiement-en-ligne'
RB_AFF = 'R23.2-banque-versement-du-prestataire-a-affecter'
RB_OK = 'R23.2-banque-versement-du-prestataire-affecte'
N1_BR = 'N23.1-compte-branche'
N1_RESP = 'N23.1-compte-vue-du-responsable'
N1_RECO = 'N23.1-compte-a-reconnecter'
N5_P = 'N23.5-integrations-proprietaire'
N5_A = 'N23.5-integrations-administrateur'
N8_NB = 'N23.8-compte-de-la-societe-non-branche'
N8_BR = 'N23.8-compte-de-la-societe-branche'
N8_FEN = 'N23.8-fenetre-brancher-le-compte-de-la-societe'
N8_2FA = 'N23.8-fenetre-double-authentification'
N8_CUT = 'N23.8-fenetre-couper-le-compte-de-la-societe'
N10 = 'N23.10-banque-versement-du-compte-de-la-societe'
N11_OK = 'N23.11-confirmer-le-compte-stripe'
N11_ND = 'N23.11-confirmer-le-compte-stripe-nom-different'
N12 = 'N23.12-compte-d-un-etablissement'
N13 = 'N23.13-contre-passer-un-paiement-en-ligne'
N13F = 'N23.13-contre-passer-un-paiement-en-ligne-fenetre'
P_PAY = 'N23.3-page-publique-a-payer'
P_STR = 'N23.3-page-du-prestataire'
P_REF = 'N23.3-page-publique-traceurs-refuses'
P_ACC = 'N23.3-page-publique-traceurs-acceptes'
RET_OK = 'N23.4-retour-reussi'

for x in [FH, LC, NL, CT, RC, RB, D7, RNB, RDV, RRP, E6, EMENV, EMREL, ENV, REL, BQ, CHOIX, ATT, CHG, RMB, RMBP, AFE_P, AFE_R, AFS,
          JRN, PAIE, RV_ENC, RV_CLO, RB_AFF, RB_OK, N1_BR, N1_RESP, N1_RECO, N5_P, N5_A, N8_NB, N8_BR, N8_FEN, N8_2FA, N8_CUT, N10,
          N11_OK, N11_ND, N12, N13, N13F, P_PAY, P_STR, P_REF, P_ACC, RET_OK]:
    assert x in CURRENT, x

DECISIONS = []  # un enregistrement par élément cliquable
UNCLASS = []


def label_of(el):
    t = el.get_text(' ', strip=True)
    return t or el.get('aria-label') or el.get('title') or ''


def card_text(el, extra=45):
    lab = label_of(el)
    p = el
    while p.parent is not None and p.name != 'main':
        p = p.parent
        t = p.get_text(' ', strip=True)
        if len(t) > len(lab) + extra:
            return t
    return lab


def row_text(el):
    for p in el.parents:
        if p.name == 'tr':
            return p.get_text(' ', strip=True)
    return card_text(el)


def area_of(el):
    for p in el.parents:
        c = p.get('class') or []
        if p.name == 'aside' and 'annotation' in c:
            return 'note'
        if p.name == 'nav' and 'side' in c:
            return 'side'
        if p.name == 'header' and 'top' in c:
            return 'top'
    return 'main'


def in_modal(el):
    for p in el.parents:
        c = p.get('class') or []
        if 'modal-fige' in c or 'fenetre' in c or p.get('role') == 'dialog':
            return True
    return False


def in_acts(el):
    return any('acts' in (p.get('class') or []) for p in el.parents)


def in_crumb(el):
    return any('fi-bc' in (p.get('class') or []) for p in el.parents)


def role_of(soup):
    w = soup.select_one('.who-t b')
    return w.get_text(strip=True) if w else ''


# ------------------------------------------------------------------ règles
AFF_A = {'dbfilt', 'bulle', 'lxt', 'lxcols', 'lxtri', 'lxpage', 'grdesc', 'grmonte', 'grretire', 'nav', 'navclose', 'mclose-bg'}

FERMER = {  # page -> (cible, mode) pour Fermer/Annuler d'une fenêtre
    LC: (FH, 'J', 'fiche de la facture (état « lien ouvert » approché par la fiche à bandeau)'),
    NL: (FH, 'J', 'idem'),
    RNB: (E6, 'A', 'fiche de la facture (même fond que E23.6)'),
    RRP: (RC, 'J', 'fiche de la facture soldée'),
    ENV: (E6, 'J', 'fiche de la facture'),
    EMENV: (ENV, 'A', 'fenêtre d’envoi dont l’aperçu est ouvert'),
    N13F: (N13, 'A', 'fiche'),
    N8_FEN: (N8_NB, 'A', 'page « non connecté »'),
    N8_2FA: (N8_NB, 'A', 'page « non connecté »'),
    N8_CUT: (N8_BR, 'A', 'page « connecté »'),
    CHOIX: (BQ, 'A', 'banque'), ATT: (BQ, 'A', 'banque'), CHG: (BQ, 'A', 'banque'),
}


def rule_side(page, el, lab, sp, role):
    low = lab
    if sp == 'etab':
        if lab == 'Paiement en ligne':
            if 'Perrin' in role:
                return ('LINK', N1_RESP, 'J', 'menu : vue du responsable')
            return ('LINK', N1_BR, 'J', 'menu : vue du propriétaire')
        if lab == 'Tableau de bord':
            if 'Haddad' in role:
                return ('LINK', AFE_P, 'J', 'menu')
            if 'Perrin' in role:
                return ('LINK', AFE_R, 'J', 'menu')
        if lab == 'Paiements':
            return ('LINK', PAIE, 'J', 'menu : liste filtrée « Paiement en ligne »')
        if lab == 'Relances':
            return ('LINK', EMREL, 'J', 'menu : seule page « Relances » de la partie')
        if lab == 'La société' and 'Haddad' in role:
            return ('LINK', AFS, 'J', 'menu : espace de la société')
    if sp == 'soc':
        if lab == 'Intégrations':
            return ('LINK', N5_A if 'Bernard' in role else N5_P, 'J', 'menu')
        if lab == 'Banque':
            return ('LINK', BQ, 'J', 'menu')
        if lab == 'Journal d’audit':
            return ('LINK', JRN, 'J', 'menu')
        if lab == 'Établissements' and 'Haddad' in role:
            return ('LINK', AFE_P, 'J', 'la liste des établissements n’est pas dessinée dans la partie : on entre directement dans Montreuil · Croix-de-Chavaux')
        if lab in ('Tableau de bord',) or lab.startswith('MO MOBILE EXPRESS'):
            return ('LINK', AFS, 'J', 'menu')
    return ('HORS', None, 'A', 'menu hors partie 23')


def rule_top(page, el, lab):
    a = el.get('data-a')
    if a == 'nav':
        return ('AFF', None, 'A', 'ouvre le menu à 390 px')
    return ('HORS', None, 'A', 'en-tête')


def fiche_rule(page, el, lab):
    """Gestes communs aux fiches de facture."""
    modal = in_modal(el)
    if lab == 'Envoyer par e-mail' and not modal:
        if page in (D7, REL):
            return ('LINK', ENV, 'J', 'saut de facture : la fenêtre dessinée est celle de FAC-MTR-2027-000394, cette page est FAC-MTR-2027-%s' % ('000415' if page == D7 else '000391'))
        return ('LINK', ENV if page != ENV else page, 'A', 'ouvre la fenêtre d’envoi')
    if lab == 'Lien de paiement' and not modal:
        if page == D7:
            return ('SELF', None, 'A', 'cette page est le résultat du clic : refus des sept jours')
        return ('LINK', NL, 'J', 'bouton : un lien est déjà ouvert, donc la fenêtre « Nouveau lien »')
    if lab == 'Nouveau lien':
        return ('LINK', NL, 'A', None)
    if lab == 'Retirer le lien':
        return ('MANQUE', 'Fiche de la facture avec le lien retiré (section « Paiement en ligne » sans lien, état « Retiré »)', 'J', None)
    if lab == 'Noter le remboursement' and not modal:
        return ('LINK', RMBP, 'A', 'l’écran E23.8 dit être ouvert depuis ce bouton')
    if lab == 'Relancer' and not modal:
        return ('LINK', REL, 'A', None)
    if lab == 'Contre-passer' and not modal:
        if page in (N13, N13F) and 'Paiement en ligne' in row_text(el):
            return ('LINK', N13F, 'A', 'ligne « Paiement en ligne »')
        return ('HORS', None, 'A', 'contre-passation d’un paiement : écran de la partie « Paiements »')
    if lab in ('Encaisser', 'Télécharger le PDF', 'Avoir', 'Voir le message envoyé') or in_crumb(el):
        return ('HORS', None, 'A', 'écran d’une autre partie')
    return None


def main_rule(page, el, lab, soup):
    a = el.get('data-a')
    href = el.get('href')
    modal = in_modal(el)
    ctx = card_text(el)
    # Fenêtres : Fermer / Annuler
    if lab in ('Fermer', 'Annuler') and page in FERMER and (modal or a == 'mclose' or el.name == 'button'):
        t, how, note = FERMER[page]
        return ('LINK', t, how, note)
    # ---------------- E23.1 et fiches
    if page in (FH, LC, NL, CT, RC, RB, D7, RNB, RRP, E6, ENV, REL, EMENV, N13, N13F):
        if page == LC and lab == 'Copier le lien':
            return ('AFF', None, 'A', 'copie dans le presse-papiers')
        if page == NL and lab == 'Créer un nouveau lien':
            return ('LINK', LC, 'A', 'le nouveau lien s’affiche une seule fois')
        if page in (D7, RNB, RRP, RDV) and lab == 'Créer le lien':
            return ('SELF', None, 'J', 'le serveur refuse : la même fenêtre avec le même refus')
        if page == D7 and lab == 'Fermer':
            return ('MANQUE', 'Fiche de la facture FAC-MTR-2027-000415 sans fenêtre (devis signé hors de l’établissement)', 'J', None)
        if page == ENV and lab == 'Aperçu':
            return ('LINK', EMENV, 'A', 'aperçu de l’e-mail')
        if page == ENV and lab == 'Envoyer':
            return ('LINK', FH, 'J', 'résultat non dessiné : la fiche après l’envoi est approchée par la fiche à lien ouvert')
        if page == ENV and lab == 'Fermer':
            return ('LINK', E6, 'J', 'fiche')
        if page == ENV and lab == 'Annuler':
            return ('LINK', E6, 'J', 'fiche')
        if page == REL and lab in ('Fermer', 'Annuler'):
            return ('MANQUE', 'Fiche de la facture FAC-MTR-2027-000391 (en retard) sans fenêtre', 'J', None)
        if page == REL and lab == 'Relancer' and modal:
            return ('MANQUE', 'Fiche de la facture FAC-MTR-2027-000391 après la relance (confirmation, ligne « Envois »)', 'J', None)
        if page == REL and lab == 'Relancer':
            return ('SELF', None, 'A', None)
        if page == N13F and lab == 'Contre-passer' and modal:
            return ('MANQUE', 'Fiche de la facture FAC-MTR-2027-000394 après la contre-passation faite à la main (compte débranché)', 'J', None)
        r = fiche_rule(page, el, lab)
        if r:
            return r
    if page == RDV:
        if lab == 'Fermer':
            return ('HORS', None, 'A', 'fiche d’un devis : écran de la partie « Devis »')
        return ('HORS', None, 'A', 'écran de la partie « Devis »') if lab != 'Créer le lien' else ('SELF', None, 'J', 'refus répété')
    # ---------------- E23.2 relances (page de la partie 7 + aperçu)
    if page == EMREL:
        if lab.startswith('Payer '):
            return ('LINK', P_PAY, 'J', 'lien de l’e-mail : page publique du lien')
        return ('HORS', None, 'A', 'écran « Relances » de la partie 7')
    if page == EMENV and lab.startswith('Payer '):
        return ('LINK', P_PAY, 'J', 'lien de l’e-mail : page publique du lien')
    # ---------------- Banque de la société
    if page in (BQ, CHOIX, ATT, CHG, N10):
        if page in (CHOIX, ATT, CHG) and modal:
            if lab == 'Affecter':
                if page == CHOIX:
                    return ('AFF', None, 'J', 'refusé tant que « Reste » n’est pas nul : choisir d’abord la proposition')
                return ('MANQUE', 'Banque de la société après l’affectation du versement de Stripe (ligne affectée, « Contre-passer l’affectation »)', 'J', None)
            if lab in ('Ajouter une part', 'Mettre en attente'):
                return ('AFF', None, 'A', 'ajoute ou change une ligne du formulaire')
        if lab == 'Affecter' and 'Stripe' in row_text(el) and not modal:
            if page == N10:
                return ('MANQUE', 'Affecter une opération : versement du compte Stripe de la société (fenêtre, comme E23.7 mais pour le compte de la société)', 'J', None)
            return ('LINK', CHOIX, 'A', 'ouvre la fenêtre « Affecter une opération » sur le versement de Stripe')
        return ('HORS', None, 'A', 'écran « Banque » de la partie 13')
    # ---------------- E23.8 rembourser
    if page in (RMB, RMBP):
        return ('HORS', None, 'A', 'fiche d’un avoir : écran de la partie « Avoirs »')
    # ---------------- E23.9 À faire
    if page in (AFE_P, AFE_R):
        if a in AFF_A:
            return ('AFF', None, 'A', None)
        if el.name == 'button' and a == 'go' and not el.get('data-r'):
            pass
        if lab in ('Voir', 'Noter', 'Reconnecter') and not el.get('data-r'):
            if 'contesté' in ctx:
                return ('LINK', CT, 'J', 'la carte « contesté » mène à la fiche contestée (compte de H. Perrin)')
            if 'Remboursement' in ctx:
                return ('LINK', RB, 'J', 'la carte « Noter » mène à la fiche « remboursement à noter » (compte de H. Perrin)')
            if 'Trop-perçu' in ctx:
                return ('MANQUE', 'Fiche de la facture FAC-MTR-2027-000388 avec trop-perçu (à rembourser chez Stripe ou garder en crédit)', 'J', None)
            if 'reconnecter' in ctx:
                return ('LINK', N1_RECO, 'J', 'carte « à reconnecter » : page « Paiement en ligne » à reconnecter')
        return ('HORS', None, 'A', 'écran d’une autre partie')
    if page in (AFS, 'E23.10-menu-societe-integrations'):
        if a in AFF_A:
            return ('AFF', None, 'A', None)
        if lab == 'Affecter' and 'Stripe' in ctx:
            return ('LINK', BQ, 'J', 'carte « versements de Stripe à affecter »')
        if lab == 'Ouvrir' and 'Paiement en ligne' in ctx:
            return ('LINK', N5_P, 'A', 'la page avait déjà ce lien')
        return ('HORS', None, 'A', 'écran d’une autre partie')
    # ---------------- journal / liste des paiements / clôture
    if page in (JRN, PAIE, 'F23.1-cloture-du-jour-paiement-en-ligne'):
        if a in AFF_A:
            return ('AFF', None, 'A', None)
        return ('HORS', None, 'A', 'écran d’une autre partie')
    # ---------------- cabinet
    if page in (RV_ENC, RV_CLO, RB_AFF, RB_OK):
        if a in AFF_A or lab in ('À traiter 11', 'Affectées 24', 'Toutes 35', 'À traiter 10', 'Toutes 34') or lab.startswith('Afficher les'):
            return ('AFF', None, 'A', None)
        if lab == 'Ventes et achats' and page not in (RV_ENC, RV_CLO):
            return ('LINK', RV_ENC, 'J', 'onglet du dossier')
        if lab == 'Banque' and page not in (RB_AFF, RB_OK):
            return ('LINK', RB_AFF, 'J', 'onglet du dossier')
        if lab in ('Ventes et achats', 'Banque'):
            return ('SELF', None, 'A', 'onglet courant')
        if page == RB_AFF and lab == 'Affecter' and 'Stripe' in row_text(el):
            return ('LINK', RB_OK, 'J', 'résultat de l’affectation (la fenêtre du cabinet n’est pas dessinée)')
        if page == RB_OK and lab == 'Contre-passer l’affectation':
            return ('LINK', RB_AFF, 'J', 'retour à l’état « à affecter »')
        return ('HORS', None, 'A', 'écran du cabinet, autre partie')
    # ---------------- N23.1 pages d’un établissement
    if page.startswith('N23.1-') or page == 'N23.9-paiement-en-ligne-compte-de-la-societe' or page.startswith('N23.7-'):
        if lab == 'Ouvrir Intégrations':
            return ('LINK', N5_P, 'A', 'la page avait déjà ce lien')
        return None
    # ---------------- N23.5
    if page in (N5_P, N5_A):
        if lab == 'Ouvrir':
            rt = row_text(el)
            if 'Compte Stripe de la société' in rt:
                return ('LINK', N8_BR, 'A', 'la page avait déjà ce lien')
            if 'Montreuil' in rt:
                return ('LINK', N12, 'A', 'la page avait déjà ce lien')
            if 'Vincennes' in rt:
                return ('MANQUE', 'Compte Stripe de Mobile Express · Vincennes (compte propre, état « En erreur »), comme N23.12', 'J', None)
            if 'Créteil' in rt:
                return ('MANQUE', 'Compte Stripe de Mobile Express · Créteil · Soleil (compte propre, état « Coupé »), comme N23.12', 'J', None)
            return ('HORS', None, 'A', 'Plateforme agréée / Banque : autres parties')
        return None
    # ---------------- N23.8, N23.11, N23.12 : compte de la société
    if page.startswith('N23.8-') or page.startswith('N23.11-') or page == N12:
        if page in (N11_OK, N11_ND):
            if lab == 'Confirmer':
                return ('LINK', N8_BR, 'A', 'compte confirmé')
            if lab.startswith('Ce n’est pas'):
                return ('LINK', N8_NB, 'J', 'connexion abandonnée : retour à « non connecté » (résultat non dessiné avec message)')
        if lab == 'Compte':
            return ('SELF', None, 'A', 'onglet courant')
        if lab in ('Notifications', 'Versements'):
            return ('MANQUE', 'Onglet « %s » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société' % lab, 'J', None)
        if lab == 'Connecter votre compte Stripe':
            return ('SELF' if page == N8_FEN else 'LINK', N8_FEN, 'A', None)
        if lab == 'Connecter un autre compte':
            return ('LINK', N8_FEN, 'J', 'même fenêtre de connexion')
        if lab == 'Couper le compte':
            if page == N12:
                return ('MANQUE', 'Fenêtre « Couper le compte » du compte propre d’un établissement (celle de N23.8 est celle de la société)', 'J', None)
            return ('LINK', N8_CUT, 'A', None)
        if lab == 'Ouvrir':
            rt = row_text(el)
            if 'Montreuil' in rt:
                return ('LINK', N12, 'A', 'la page avait déjà ce lien')
            if 'Vincennes' in rt:
                return ('MANQUE', 'Compte Stripe de Mobile Express · Vincennes (compte propre), comme N23.12', 'J', None)
            if 'Créteil' in rt:
                return ('MANQUE', 'Compte Stripe de Mobile Express · Créteil · Soleil (compte propre, état « Coupé »), comme N23.12', 'J', None)
        if page == N8_FEN and lab == 'Continuer vers Stripe':
            return ('LINK', N8_2FA, 'J', 'la double authentification est redemandée avant d’aller chez Stripe ; la page de Stripe elle-même n’est pas un écran de PILIQI')
        if page == N8_2FA and lab == 'Confirmer':
            return ('LINK', N11_OK, 'J', 'après Stripe, retour sur la page de confirmation (la page d’autorisation de Stripe n’est pas dessinée)')
        if page == N8_CUT and lab == 'Couper':
            return ('MANQUE', 'Compte Stripe de la société : état « Coupé » (page N23.8 après « Couper »)', 'J', None)
        return None
    # ---------------- N23.13 : traité plus haut
    # ---------------- pages publiques
    if page.startswith('N23.3-page-') or page.startswith('N23.4-'):
        if lab == 'Accepter':
            return ('LINK', P_ACC, 'A', 'écran dédié')
        if lab == 'Refuser':
            return ('LINK', P_REF, 'A', 'écran dédié')
        if lab.startswith('En savoir plus'):
            return ('MANQUE', 'Notice « En savoir plus sur ces traceurs » de Stripe (texte ou page)', 'J', None)
        if lab.startswith('Payer ') and page != P_STR:
            return ('LINK', P_STR, 'A', None)
        if lab.startswith('Payer ') and page == P_STR:
            return ('LINK', RET_OK, 'J', 'retour de Stripe, cas « réussi » (les cas « en attente » et « refusé » sont dans l’index)')
        if lab in ('Mentions légales', 'Politique de confidentialité', 'Conditions générales d’utilisation', 'Aide'):
            return ('HORS', None, 'A', 'pages légales : hors partie 23')
        return None
    # ---------------- e-mails
    if page.startswith('EM23.'):
        if page == 'EM23.1-email-paiement-en-ligne-conteste':
            return ('LINK', CT, 'A', 'ouvre la facture')
        return ('LINK', N5_P, 'J', 'ouvre « Intégrations »')
    return None


def decide(page, el, soup, role, sp):
    area = area_of(el)
    lab = label_of(el)
    if area == 'side':
        return area, lab, rule_side(page, el, lab, sp, role)
    if area == 'top':
        return area, lab, rule_top(page, el, lab)
    if area == 'main':
        if el.name == 'div':
            return area, lab, ('SKIP', None, 'A', None)
        a = el.get('data-a')
        r = main_rule(page, el, lab, soup)
        off = el.has_attr('disabled') or el.get('aria-disabled') == 'true'
        if off and not (page in (N11_OK, N11_ND) and lab == 'Confirmer'):
            r = ('AFF', None, 'A', 'bouton désactivé dans le dessin')
        if r is None:
            if a in AFF_A:
                r = ('AFF', None, 'A', None)
            elif el.get('data-r') or a in ('go', 'afgo', 'umout', 'fenc', 'pdf', 'fenv', 'pacp', 'chcredgo', 'demcree', 'm1nomannuler', 'm1nomgarder', 'grvoir', 'dvenv', 'dvacc', 'dvref', 'dvlien'):
                r = ('HORS', None, 'A', 'écran d’une autre partie')
        return area, lab, r
    return area, lab, ('SKIP', None, 'A', None)


def class_of(el, add):
    c = el.get('class') or []
    if isinstance(c, str):
        c = c.split()
    for x in add:
        if x not in c:
            c.append(x)
    el['class'] = c


def to_anchor(soup, el, href):
    if el.name == 'a':
        el['href'] = href
        return el
    el.name = 'a'
    for k in ('type', 'disabled', 'formaction', 'name', 'value'):
        if k in el.attrs:
            del el.attrs[k]
    el['href'] = href
    class_of(el, ['essai-b'])
    return el


def title_of(soup):
    t = soup.find('title')
    return t.get_text(strip=True) if t else ''


def build_page(name):
    kind, path = S[name]
    raw = open(path, encoding='utf8').read()
    soup = BeautifulSoup(raw, 'html.parser')
    sp = soup.body.get('data-sp')
    role = role_of(soup)
    # CSS
    head = soup.head
    for st in head.find_all('style'):
        txt = st.string or ''
        if '@font-face' in txt and len(txt) > 20000:
            continue
        st.string = dup_css(txt)
    base = soup.new_tag('style', id='essai-base')
    base.string = BASE_CSS
    head.insert(0, base)
    # éléments cliquables
    for el in soup.find_all(lambda e: e.name in ('button', 'a') or (e.name == 'div' and e.has_attr('data-a'))):
        area, lab, res = decide(name, el, soup, role, sp)
        if area == 'note' or res is None and area == 'note':
            continue
        if res is None:
            UNCLASS.append((name, area, el.name, el.get('data-a'), el.get('href'), lab))
            continue
        k, target, how, note = res
        if k == 'SKIP':
            continue
        rec = dict(page=name, area=area, label=lab, kind=k, how=how, route=bool(el.get('data-r')), data_a=el.get('data-a'), target=target if k in ('LINK', 'MANQUE') else None, note=note)
        if k == 'LINK':
            to_anchor(soup, el, target + '.html')
            el['data-essai'] = 'lien'
        elif k == 'SELF':
            to_anchor(soup, el, name + '.html')
            el['data-essai'] = 'lien'
            rec['target'] = name
        elif k == 'HORS':
            if el.name == 'a':
                el['href'] = '#sans-effet'
            class_of(el, ['essai-hors'])
            el['title'] = 'Hors de l’essai'
            el['data-essai'] = 'hors'
        elif k == 'MANQUE':
            if el.name == 'a':
                el['href'] = '#sans-effet'
            class_of(el, ['essai-manque'])
            el['title'] = 'Écran à dessiner'
            el['data-essai'] = 'manque'
        elif k == 'AFF':
            if el.name == 'a':
                el['href'] = '#sans-effet'
            el['title'] = 'Bouton désactivé dans le dessin' if note == 'bouton désactivé dans le dessin' else 'Geste d’affichage : pas d’écran propre dans l’essai'
            el['data-essai'] = 'affichage'
        DECISIONS.append(rec)
    # un formulaire pourrait s'envoyer (touche Entrée) : il devient un bloc, rien ne part
    for fo in soup.find_all('form'):
        fo.name = 'div'
        fo['role'] = 'form'
        if 'novalidate' in fo.attrs:
            del fo.attrs['novalidate']
    # notes du dessin -> <details> fermé, en fin de page
    asides = soup.find_all('aside', class_='annotation')
    det = soup.new_tag('details', id='essai-notes')
    sm = soup.new_tag('summary')
    sm.string = 'Notes du dessin'
    det.append(sm)
    for a in asides:
        det.append(a.extract())
    pied = soup.new_tag('div', id='essai-pied')
    back = soup.new_tag('a', href='index.html')
    back['class'] = ['essai-retour']
    back.string = '← Index de l’essai'
    pied.append(back)
    pied.append(det)
    soup.body.append(pied)
    mq = soup.new_tag('style', id='essai-marques')
    mq.string = MARQUES_CSS
    head.append(mq)
    sc = soup.new_tag('script', id='essai-menu')
    sc.string = HAM_JS
    soup.body.append(sc)
    old_title = title_of(soup)
    if soup.title is not None:
        soup.title.string = G[name]['title']
    html = str(soup)
    # rien ne doit pointer hors du dossier
    html = html.replace('../images-module-23/', '')
    open(os.path.join(OUT, name + '.html'), 'w', encoding='utf8').write(html)
    return dict(title=G[name]['title'], old_title=old_title, kind=kind, desc=G[name]['desc'])


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    info = {}
    only = sys.argv[1:]
    for n in CURRENT:
        if only and n not in only:
            continue
        info[n] = build_page(n)
    json.dump(dict(info=info, decisions=DECISIONS, unclass=UNCLASS),
              open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils/build.json', 'w'), ensure_ascii=False, indent=1)
    print('pages', len(info), 'décisions', len(DECISIONS), 'non classés', len(UNCLASS))
    for u in UNCLASS[:80]:
        print('  ?', u)
