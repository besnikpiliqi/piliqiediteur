"""Génère parties/24/decisions.json à partir de l'inventaire et des décisions de l'agent (table ci-dessous).

Lancer :  python3 -I parties/24/outils/generer.py        (depuis moteur/)
Écrit seulement parties/24/decisions.json et parties/24/outils/_non_decides.txt.
"""
import json
import os
import sys
import collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ctx import contexte, inv, src  # noqa: E402

RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/24'
PAGES = {p['page']: p for p in inv['pages']}
DEJA = set(json.load(open(RACINE + '/outils/pages-avant-vague-b.json', encoding='utf-8')))
NOMS = set(PAGES)

# ---------------------------------------------------------------- comptes
EMAIL_COMPTE = {
    'EM24.1-email-votre-facture-carte': 'SH', 'EM24.1-email-votre-facture-prelevement': 'SH',
    'EM24.2-email-paiement-refuse': 'SH', 'EM24.3-email-facture-en-retard': 'SH',
    'EM24.4-email-rappel-facture': 'SH', 'EM24.4-email-rappel-facture-carte': 'SH',
    'EM24.5-email-mise-en-demeure': 'SH', 'EM24.5-email-mise-en-demeure-resolution': 'JM',
    'EM24.6-email-societe-suspendue-pour-impaye': 'JM', 'EM24.7-email-societe-de-nouveau-active': 'JM',
    'EM24.8-email-carte-expire-bientot': 'SH', 'EM24.9-email-mandat-n-est-plus-valable': 'SH',
    'EM24.10-email-rappel-designer-plateforme': 'JM', 'EM24.10-email-resiliation-de-votre-abonnement': 'JM',
    'EM24.11-email-le-prix-change': 'SH', 'EM24.12-email-alerte-moyen-de-paiement-change': 'SH',
    'EM24.13-email-nombre-de-factures-proche': 'SR', 'EM24.14-email-premiere-facture-au-dela': 'SR',
    'EM24.15-email-formule-ou-options-changees': 'SH', 'EM24.16-email-annee-qui-se-renouvelle': 'SR',
    'N24.9-moyen-enregistre': 'SH', 'N24.9-moyen-refuse': 'SH', 'N24.9-rien-enregistre': 'SH',
    'N24.9-paiement-en-cours-de-confirmation': 'SH', 'N24.9-enregistrement-en-cours': 'SH',
}


def acct(page):
    if page in EMAIL_COMPTE:
        return EMAIL_COMPTE[page]
    c = PAGES[page]['compte'] or ''
    t = {
        'SH S. Haddad': 'SH', 'JM J. Morel': 'JM', 'SR S. Renaud': 'SR', 'CF C. Ferrand': 'CF',
        'CD Claire D.': 'CAB', 'EG É. Garnier': 'EG', 'CL C. Lemoine': 'CL', 'CD C. Delmas': 'DEL',
        'MB M. Bailly': 'MB', 'NB N. Bernard': 'NB', 'LF L. Fontaine': 'LF', 'JM J. Masson': 'MAS',
        'PR Propriétaire SAS Boulangerie': 'BQ',
    }
    for k, v in t.items():
        if c.startswith(k):
            return v
    return ''


# ---------------------------------------------------------------- état d'une page (pour choisir la page « même état »)
BASE_ABO = {  # page -> page N24.1 qui la porte ou d'où elle s'ouvre (même compte, même état)
    'N24.3-fenetre-carte': 'N24.1-abonnement-actif',
    'N24.3-fenetre-code-incorrect': 'N24.1-abonnement-actif',
    'N24.3-fenetre-prelevement-sepa': 'N24.1-abonnement-actif',
    'N24.3-regler-maintenant-choix': 'N24.1-abonnement-en-retard',
    'N24.3-regler-maintenant-rien-a-payer': 'N24.1-abonnement-en-retard',
    'N24.3-regler-maintenant-virement': 'N24.1-abonnement-en-retard',
    'N24.4-resilier-date-future': 'N24.1-abonnement-actif',
    'N24.4-resilier-fenetre': 'N24.1-abonnement-actif',
    'N24.4-resilier-refus-code': 'N24.1-abonnement-actif',
    'N24.4-resilier-refus-nom': 'N24.1-abonnement-actif',
    'N24.4-resilier-refus-poste-reconnu': 'N24.1-abonnement-poste-reconnu',
    'N24.4-resilier-a-l-annee': 'N24.1-abonnement-a-l-annee',
    'N24.10-changer-votre-formule-fenetre': 'N24.1-abonnement-actif',
    'N24.10-changer-votre-formule-sous-la-complete': 'N24.1-abonnement-actif',
    'N24.10-changer-votre-formule-refus-poste-reconnu': 'N24.1-abonnement-poste-reconnu',
    'N24.10-prendre-plus-de-factures-a-l-annee': 'N24.1-abonnement-nombre-de-factures-proche',
    'N24.10-changer-votre-formule-formule-propre': 'N24.1-abonnement-formule-propre',
    'N24.13-passer-a-l-annee-fenetre': 'N24.1-abonnement-actif',
    'N24.13-revenir-au-mois-fenetre': 'N24.1-abonnement-annee-qui-se-renouvelle',
    'N24.5-reactiver-fenetre': 'N24.1-abonnement-resiliee',
    'N24.5-reactiver-refus-societe-effacee': 'N24.1-abonnement-resiliee',
    'N24.5-reactiver-refus-societe-revoquee': 'N24.1-abonnement-resiliee',
    'N24.6-avoir-de-piliqi': 'N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du',
    'N24.6-facture-de-piliqi-deux-territoires': 'N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du',
    'N24.6-facture-de-l-annee': 'N24.1-abonnement-a-l-annee',
    'N24.6-facture-factures-au-dela': 'N24.1-abonnement-a-l-annee',
    'N24.6-facture-hausse-en-cours-d-annee': 'N24.1-abonnement-a-l-annee',
}
ABO_DE_DASH = {  # tableau de bord SH -> page « Abonnement » du même état
    'E24.4-menu-societe-abonnement': 'N24.1-abonnement-actif',
    'N24.8-changement-de-prix': 'N24.1-abonnement-prix-annonce',
    'N24.8-prelevement-rejete': 'N24.1-abonnement-paiement-echoue',
    'N24.8-sans-moyen': 'N24.1-abonnement-mandat-revoque',
    'N24.8-suspension-annoncee': 'N24.1-abonnement-suspension-annoncee',
    'E24.6-a-faire-changement-de-prix': 'N24.1-abonnement-prix-annonce',
    'E24.6-a-faire-moyen-de-paiement': 'N24.1-abonnement-mandat-revoque',
    'E24.6-a-faire-retard-et-suspension': 'N24.1-abonnement-suspension-annoncee',
    'E24.6-a-faire-vue-de-l-administrateur': 'N24.1-abonnement-vue-de-l-administrateur',
    'N24.8-plateforme-a-designer': 'N24.1-abonnement-resiliee',
    'E24.6-a-faire-plateforme-a-designer': 'N24.1-abonnement-resiliee',
    'N24.12-a-faire-nombre-de-factures': 'N24.1-abonnement-nombre-de-factures-proche',
}

# tableau de bord SH selon l'état de la page (menu « Tableau de bord » et carte de la société)
DASH_SH = {
    'N24.1-abonnement-en-retard': 'E24.6-a-faire-retard-et-suspension',
    'N24.1-abonnement-suspension-annoncee': 'N24.8-suspension-annoncee',
    'N24.1-abonnement-paiement-echoue': 'N24.8-prelevement-rejete',
    'N24.1-abonnement-prix-annonce': 'N24.8-changement-de-prix',
    'N24.1-abonnement-carte-expire': 'E24.6-a-faire-moyen-de-paiement',
    'N24.1-abonnement-mandat-revoque': 'N24.8-sans-moyen',
}
DASH_SH_DEFAUT = 'E24.4-menu-societe-abonnement'
DASH_JM = {  # Atelier Morel
    'N24.1-abonnement-suspendue-par-l-editeur': 'E24.2-societe-suspendue-par-l-editeur',
    'N24.1-abonnement-suspendue-pour-impaye': 'E24.2-societe-suspendue-pour-impaye-proprietaire',
    'N24.1-abonnement-resiliee': 'E24.3-societe-resiliee-factures-et-reactivation',
}

# ---------------------------------------------------------------- sorties
DEC = {}      # (page, index) -> dict
VUS = {}      # clé de règle -> ensemble de décisions (pour compresser)


def poser(p, i, dec, raison, **kw):
    d = {'decision': dec, 'raison': raison}
    d.update(kw)
    DEC[(p, i)] = d


def page(p, i, cible, raison, proche=False):
    assert cible in NOMS, cible
    kw = {'cible': cible}
    if proche:
        kw['au_plus_proche'] = True
    poser(p, i, 'page', raison, **kw)


def hors(p, i, cible_hors, raison):
    poser(p, i, 'hors', raison, cible_hors=cible_hors)


def dessiner(p, i, ecran, raison):
    poser(p, i, 'a_dessiner', raison, ecran=ecran)


def affichage(p, i, raison):
    poser(p, i, 'affichage', raison)


def sans_effet(p, i, raison):
    poser(p, i, 'sans_effet', raison)


NOM_SOC = {
    'SH': 'SAS Mobile Express', 'JM': 'SAS Atelier Morel', 'SR': 'SARL Hôtel des Tilleuls', 'CF': 'SAS Maison Ferrand',
    'EG': 'SAS Brasserie du Quai', 'CAB': 'Cabinet Exemple', 'DEL': 'SAS Logistique Rivage', 'MAS': 'SARL Troc Multimédia',
    'LF': 'SAS Mobile Express (L. Fontaine)', 'CL': 'SAS Mobile Express (C. Lemoine)', 'NB': 'SAS Atelier Morel (N. Bernard)',
    'MB': 'SAS Brasserie du Quai (M. Bailly)', 'BQ': 'SARL Boulangerie des Quais',
}

SAME = "même compte : la page montre le résultat pour le même compte, au même état"


SR_AVANT_HAUSSE = {'N24.1-abonnement-nombre-de-factures-proche', 'N24.1-abonnement-au-dela-du-nombre', 'N24.10-prendre-plus-de-factures-a-l-annee',
                   'EM24.13-email-nombre-de-factures-proche', 'EM24.14-email-premiere-facture-au-dela', 'N24.12-a-faire-nombre-de-factures'}


def etat_sh(p):
    """Page « Abonnement » SH de même état que la page p."""
    if p.startswith('N24.1-abonnement-'):
        return p
    return BASE_ABO.get(p) or ABO_DE_DASH.get(p)


# ================================================================ règles par geste
def traiter(p, e):
    i, cle, lib, zone = e['i'], e['cle'], e['libelle'], e['zone']
    a = acct(p)
    base = BASE_ABO.get(p, p)
    l = lib.lower()

    # ------------------------------------------------ MENU
    if zone == 'menu':
        return menu(p, e, a)

    # ------------------------------------------------ geste d'affichage / sans effet sans ambiguïté
    # (le moteur ne les met pas « à décider » ; ce qui arrive ici demande une décision)

    # ------------------------------------------------ Fermer / Annuler d'une fenêtre
    if zone == 'fenetre' and l in ('fermer', 'annuler'):
        return fermer(p, e)

    # ------------------------------------------------ Régler maintenant
    if l == 'régler maintenant':
        return regler(p, e, a)

    # ------------------------------------------------ Changer (moyen de paiement) / Ajouter / Changer la carte
    if l in ('changer', 'ajouter un moyen de paiement', 'changer la carte'):
        return moyen(p, e, a)

    if l in ('changer votre formule et vos options', 'changer vos fonctions et vos options'):  # renommé par la vague B
        return formule(p, e, a)
    if l.startswith('passer à l’année'):
        return annee(p, e, a)
    if l == 'revenir au paiement chaque mois' or (zone == 'fenetre' and l == 'passer à l’année'):
        return annee(p, e, a)
    if l == 'résilier l’abonnement' or l in ('résilier', 'confirmer la résiliation'):
        return resilier(p, e, a)
    if l in ('voir les factures de piliqi', 'factures de piliqi', 'abonnement', 'vos factures',
             'revenir aux factures de piliqi', 'revenir à l’abonnement', 'voir mon abonnement',
             'voir votre abonnement', 'ouvrir « abonnement »', 'ouvrir piliqi', 'prendre plus de factures',
             'enregistrer le changement', 'annuler ce changement', 'annuler la résiliation', 'réactiver',
             'réactiver l’abonnement', 'demander un devis'):
        return abonnement(p, e, a)
    if l == 'télécharger le pdf' or l == 'pdf':
        return pdf(p, e, a)

    return generique(p, e, a)


# ---------------------------------------------------------------- menu
MENU_HORS = {
    # (libellé normalisé) -> (type d'espace, cible générique d'un autre compte ou de la même société)
}
JOURNAL_GEN = '1b:E1.1-journal-d-audit-periode-et-export'
ETABS_SH = '09:E9.12-etablissements-adresse-de-reception'
VERIF_SH = '09:E9.15-verification-connexion-a-la-plateforme'
VERIF_PROP = '2:V3-verification-valide'
VERIF_ADMIN = '2c:VS1-verification-administrateur-valide'
DASH_GEN = '11:E11.5-accueil-de-la-societe'
DASH_ADMIN_SEL = '11:F11.4-graphiques-et-tva-d-un-administrateur'


def menu(p, e, a):
    i, lib = e['i'], e['libelle']
    l = lib.lower()
    n = e['cle'].split('|')[2]
    if a == 'CAB' and n.endswith('siren'):
        return hors(p, i, '13:R13.5-identite-du-cabinet', "carte du cabinet (identité) : dessinée en partie 13 (candidat à relire)")
    # carte de la société et « Tableau de bord »
    if n == 'tableau de bord' or e['data_r'] == '{"v":"acc"}' or n.endswith('siren'):
        if a == 'SH':
            if PAGES[p]['menu_actif'] == ['Tableau de bord'] and p in set(DASH_SH.values()) | {DASH_SH_DEFAUT}:
                return page(p, i, p, 'tableau de bord de S. Haddad : on est déjà sur cet écran, le même état')
            cible = DASH_SH.get(etat_sh(p) or '', DASH_SH_DEFAUT)
            if PAGES[cible]['compte'] != PAGES[p]['compte']:
                raise SystemExit('compte différent ' + p)
            why = ('tableau de bord de S. Haddad dans le même état que la page (%s)' % cible) if cible != DASH_SH_DEFAUT else \
                  "tableau de bord de S. Haddad sans alerte d'abonnement : l'état de la page (abonnement, fenêtre, facture) n'y change rien"
            return page(p, i, cible, why)
        if a == 'JM':
            if p in set(DASH_JM.values()) | {'F24.1-societe-suspendue-declaration-de-tva', 'E24.6-a-faire-plateforme-a-designer', 'N24.8-plateforme-a-designer'}:
                return page(p, i, p, "tableau de bord d'Atelier Morel : on est déjà sur cet écran, le même état")
            cible = DASH_JM.get(etat_sh(p) or p)
            if cible:
                return page(p, i, cible, "tableau de bord d'Atelier Morel dans le même état que la page")
            cible = {'N24.5-reactiver-fenetre': 'E24.3-societe-resiliee-factures-et-reactivation',
                     'N24.5-reactiver-refus-societe-effacee': 'E24.3-societe-resiliee-factures-et-reactivation',
                     'N24.5-reactiver-refus-societe-revoquee': 'E24.3-societe-resiliee-factures-et-reactivation'}.get(p)
            if cible:
                return page(p, i, cible, "tableau de bord d'Atelier Morel résiliée : la page de la fenêtre « Réactiver » en est issue")
        if a == 'LF':
            if p == 'E24.6-a-faire-vue-de-l-administrateur':
                return page(p, i, p, "tableau de bord de L. Fontaine (administrateur) : on est déjà sur cet écran")
            if p == 'N24.1-abonnement-vue-de-l-administrateur':
                return hors(p, i, '15:F15.7-089-administrateur', "tableau de bord de L. Fontaine « Administrateur de tous les établissements » : dessiné en partie 15 ; la page E24.6-vue-de-l-administrateur de la partie 24 porte le libellé de compte « Administrateur · SAS Mobile Express », compte différent pour le vérificateur (contradiction de libellé)")
        if a == 'NB' and p == 'E24.2-societe-suspendue-pour-impaye-administrateur':
            return page(p, i, p, "tableau de bord de N. Bernard (administrateur) : on est déjà sur cet écran")
        if a == 'MB' and p == 'E24.1-verification-validee-abonnement-administrateur':
            pass
        # autre compte, écran dessiné dans une autre partie : hors
        if a in ('LF', 'CL', 'MB', 'NB'):
            return hors(p, i, DASH_ADMIN_SEL if a in ('CL',) else DASH_ADMIN_SEL,
                        "tableau de bord d'un administrateur : écran dessiné en partie 11 (administrateur d'une sélection) ; aucune page de la partie 24 ne le montre pour ce compte")
        if a == 'EG':
            return hors(p, i, '2:V1-premieres-etapes',
                        "tableau de bord de la société de É. Garnier : ses premières étapes avant validation sont dessinées en partie 2 ; la partie 24 en montre une version (N24.11) mais d'un autre état (société non validée) : voir raison dans le rapport")
        if a in ('CF', 'DEL', 'SR', 'MAS', 'BQ', 'JM'):
            return hors(p, i, DASH_GEN, "tableau de bord d'une société : écran dessiné en partie 11 (autre société) ; aucune page de la partie 24 ne le montre pour ce compte")
        return None

    if n == 'vérification':
        if a == 'SH':
            return hors(p, i, VERIF_SH, 'écran « Vérification » de S. Haddad (SAS Mobile Express) dessiné en partie 09')
        if a in ('LF', 'CL', 'NB'):
            return hors(p, i, VERIF_ADMIN, "écran « Vérification » d'un administrateur, validée : dessiné en partie 2c (autre société) ; rien en partie 24 pour ce compte")
        return hors(p, i, VERIF_PROP, "écran « Vérification » d'une société validée : dessiné en partie 2 (autre société) ; rien en partie 24 pour ce compte")
    if n == 'établissements':
        if a in ('SH',):
            return hors(p, i, ETABS_SH, 'liste des établissements de S. Haddad : dessinée en partie 09')
        if p.startswith('E24.5') or a == 'CF':
            return hors(p, i, ETABS_SH, "liste des établissements d'une société : dessinée en partie 09 (S. Haddad) ; la page E24.5 de la partie 24 est celle de C. Ferrand mais déjà ouverte ici")
        return hors(p, i, ETABS_SH, "liste des établissements d'une société : dessinée en partie 09 (autre société) ; aucune page de la partie 24 ne la montre pour ce compte")
    if n == 'journal d’audit':
        return hors(p, i, JOURNAL_GEN, "journal d'audit de la société : dessiné en partie 1b (S. Haddad) ; en partie 24 seul celui de S. Haddad (E24.11) existe, autre compte")
    if n == 'abonnement':
        if a == 'SH':
            c = ABO_DE_DASH.get(p)
            return page(p, i, c, "page « Abonnement » de S. Haddad dans le même état que le tableau de bord (%s)" % c)
        if a == 'JM':
            return page(p, i, 'N24.1-abonnement-resiliee', "page « Abonnement » d'Atelier Morel résiliée, comme le tableau de bord")
        if a == 'CAB':
            c = 'N24.1-abonnement-cabinet-espace-du-cabinet' if p.endswith('espace-du-cabinet') else 'N24.1-abonnement-cabinet'
            return page(p, i, c, "page « Abonnement » du cabinet : la note de R24.2 dit « il ouvre les écrans N24.1 et N24.2 pour le cabinet » ; état « Espace du cabinet » ou établissements ouverts selon la page")
    if a == 'CAB':
        if n == 'accueil':
            c = 'R24.2-accueil-du-cabinet-espace-du-cabinet' if p.endswith('cabinet-espace-du-cabinet') else 'R24.2-accueil-du-cabinet-menu-et-a-faire'
            return page(p, i, c, "accueil du cabinet (Claire D.) : état « Espace du cabinet » si la page l'est, sinon l'accueil qui porte le lien « Abonnement »")
        if n == 'portefeuille':
            return hors(p, i, '16:R16.7-journal-des-dossiers-proprietaire', "« Portefeuille » du cabinet : écran dessiné dans une autre partie (candidat à relire)")
        if n == 'nouveau dossier':
            return hors(p, i, '13:R13.3-dossier-equipe-proposee', "« Nouveau dossier » du cabinet : écran dessiné dans une autre partie (candidat à relire)")
        if n.startswith('règles fiscales'):
            return hors(p, i, '03:E3.4-veille-du-cabinet-versions', 'veille et mises à jour du cabinet : dessinée en partie 03')
        if n.endswith('siren'):
            return hors(p, i, '13:R13.5-identite-du-cabinet', "carte du cabinet (identité) : dessinée en partie 13 (candidat à relire)")
    return None


# ---------------------------------------------------------------- fermer / annuler
FERMER_PROP = {
    'E24.5-fermer-un-etablissement-fenetre': 'E24.5-etablissements-compte-ce-mois',
    'E24.5-rouvrir-un-etablissement-fenetre': 'E24.5-etablissements-compte-ce-mois',
    'R24.1-inviter-sur-piliqi-qui-paie': 'R24.1-dossiers-invitations-envoyees-qui-paie',
}


def fermer(p, e):
    i = e['i']
    if p in FERMER_PROP:
        return page(p, i, FERMER_PROP[p], "page sous la fenêtre (même fond) ; « au plus proche » : la page sans fenêtre est dessinée avec un fond presque identique", proche=True)
    if p.startswith('N24.3-fenetre'):
        return page(p, i, 'N24.1-abonnement-actif', "page « Abonnement » de S. Haddad sous la fenêtre (SEPA enregistré, mêmes chiffres) ; état fermé non dessiné", proche=True)
    if p.startswith('N24.3-regler'):
        return page(p, i, 'N24.1-abonnement-en-retard', "page « Abonnement » de S. Haddad en retard (reste dû 270 €, facture …000010) sous la fenêtre", proche=True)
    if p.startswith('N24.4-resilier-refus-poste'):
        return page(p, i, 'N24.1-abonnement-poste-reconnu', "après le refus d'un poste reconnu, la page « Abonnement » montre l'alerte sans boutons (poste-reconnu) ; l'état « boutons visibles » est presque identique mais n'est pas la suite du refus", proche=True)
    if p.startswith('N24.4-resilier-a-l-annee'):
        return page(p, i, 'N24.1-abonnement-a-l-annee', "page « Abonnement » de l'Hôtel des Tilleuls payée à l'année sous la fenêtre", proche=True)
    if p.startswith('N24.4-resilier'):
        return page(p, i, 'N24.1-abonnement-actif', "page « Abonnement » de S. Haddad sous la fenêtre (mêmes chiffres, 245 € HT)", proche=True)
    if p.startswith('N24.10-changer-votre-formule-refus'):
        return page(p, i, 'N24.1-abonnement-poste-reconnu', "après le refus d'un poste reconnu : page « Abonnement » avec l'alerte, sans boutons", proche=True)
    if p == 'N24.10-prendre-plus-de-factures-a-l-annee':
        return page(p, i, 'N24.1-abonnement-nombre-de-factures-proche', "la note de N24.1-nombre-de-factures-proche dit que « Prendre plus de factures » ouvre cette fenêtre ; page de l'Hôtel des Tilleuls payée à l'année, 20 factures comprises", proche=True)
    if p.startswith('N24.6-'):
        if p in ('N24.6-avoir-de-piliqi', 'N24.6-facture-de-piliqi-deux-territoires'):
            return page(p, i, 'N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du', "onglet « Factures de PILIQI » de S. Haddad sous l'aperçu du PDF : mêmes lignes", proche=True)
        return page(p, i, 'N24.1-abonnement-a-l-annee', "la liste « Factures de PILIQI » de l'Hôtel des Tilleuls sans fenêtre n'est dessinée nulle part ; page « Abonnement » du même compte, d'où l'on y accède (au plus proche)", proche=True)
    return None


# ---------------------------------------------------------------- Régler maintenant
def regler(p, e, a):
    i = e['i']
    if a == 'SH':
        return page(p, i, 'N24.3-regler-maintenant-choix', "fenêtre « Régler maintenant » de S. Haddad : facture K7Q2XD9M4PTH8WRC-000010, reste dû 270 € (les e-mails de 294 € précèdent l'avoir du 22/11 : la fenêtre ouverte aujourd'hui montre 270 €)")
    nom = NOM_SOC.get(a, a)
    return dessiner(p, i, "Fenêtre « Régler maintenant » de %s (reste dû, société suspendue ou facture due)" % nom,
                    "la seule fenêtre dessinée est celle de S. Haddad (SAS Mobile Express) ; règle du même compte : pas de lien vers l'écran d'un autre compte")


# ---------------------------------------------------------------- moyen de paiement
def moyen(p, e, a):
    i, l = e['i'], e['libelle'].lower()
    et = etat_sh(p) or p
    if a == 'SH':
        if l == 'changer la carte' or et == 'N24.1-abonnement-carte-expire' or p == 'EM24.8-email-carte-expire-bientot':
            return page(p, i, 'N24.3-fenetre-carte', "SH : carte •••• 4242 qui expire : la fenêtre « Changer le moyen de paiement » avec la carte cochée")
        return page(p, i, 'N24.3-fenetre-prelevement-sepa', "SH : prélèvement SEPA ••••1234 (ou aucun moyen) : la fenêtre « Changer le moyen de paiement » avec le prélèvement coché")
    nom = NOM_SOC.get(a, a)
    return dessiner(p, i, "Fenêtre « Changer le moyen de paiement » de %s" % nom,
                    "les fenêtres N24.3 ne sont dessinées que pour S. Haddad (SAS Mobile Express)" + (" ; la note de la page dit qu'elle ouvre « la fenêtre de N24.3 », d'un autre compte" if a == 'EG' else ''))


# ---------------------------------------------------------------- formule / année / résiliation
def formule(p, e, a):
    i = e['i']
    base = p if p.startswith('N24.1-') else BASE_ABO.get(p, p)
    if a == 'SH':
        return page(p, i, 'N24.10-changer-votre-formule-fenetre', "fenêtre « Changer votre formule et vos options » de S. Haddad (note de N24.1-actif : « ouvre N24.10 »)")
    if a == 'SR':
        if p in SR_AVANT_HAUSSE:
            return page(p, i, 'N24.10-prendre-plus-de-factures-a-l-annee',
                        "seule fenêtre « Changer votre formule et vos options » de l'Hôtel des Tilleuls : 20 factures comprises, payé à l'année, sans option ; la page est dans le même état (avant la hausse à 40) ; la fenêtre est datée du 03/12/2027 (4 sur 20), la page d'un autre jour",
                        proche=(p != 'N24.10-prendre-plus-de-factures-a-l-annee'))
        return dessiner(p, i, "Fenêtre « Changer votre formule et vos options » de l'Hôtel des Tilleuls après la hausse à 40 factures (payé à l'année, 20 factures en plus)",
                        "la seule fenêtre dessinée pour ce compte montre l'état avant la hausse (20 factures, aucune option)")
    if a == 'DEL':
        return page(p, i, 'N24.10-changer-votre-formule-formule-propre', "note de N24.1-formule-propre : « ouvre N24.10-changer-votre-formule-formule-propre »")
    nom = NOM_SOC.get(a, a)
    return dessiner(p, i, "Fenêtre « Changer votre formule et vos options » de %s" % nom,
                    "les fenêtres N24.10 ne sont dessinées que pour S. Haddad, l'Hôtel des Tilleuls et Logistique Rivage")


def annee(p, e, a):
    i, l = e['i'], e['libelle'].lower()
    if l.startswith('passer à l’année') or (e['zone'] == 'fenetre' and l == 'passer à l’année'):
        if e['zone'] == 'fenetre':
            return dessiner(p, i, "Page « Abonnement » de S. Haddad payée à l'année, après « Passer à l'année » (prend effet le 01/01/2028)",
                         "la seule page « payé à l'année » (N24.1-a-l-annee) est celle de l'Hôtel des Tilleuls, autre compte")
        if a == 'SH':
            return page(p, i, 'N24.13-passer-a-l-annee-fenetre', "fenêtre « Passer à l'année » de S. Haddad (note de N24.1-actif : « ouvre N24.13 »)")
        nom = NOM_SOC.get(a, a)
        return dessiner(p, i, "Fenêtre « Passer à l’année » de %s" % nom, "la fenêtre N24.13 n'est dessinée que pour S. Haddad")
    # revenir au paiement chaque mois
    if a == 'SR':
        if e['zone'] == 'fenetre':
            return dessiner(p, i, "Page « Abonnement » de l'Hôtel des Tilleuls après « Revenir au paiement chaque mois » (dès le 06/02/2028)",
                            "aucune page ne montre ce résultat")
        return page(p, i, 'N24.13-revenir-au-mois-fenetre', "fenêtre « Revenir au paiement chaque mois » de l'Hôtel des Tilleuls (note de N24.1-a-l-annee)")
    return None


def resilier(p, e, a):
    i, l, z = e['i'], e['libelle'].lower(), e['zone']
    if z == 'fenetre' or l in ('résilier', 'confirmer la résiliation'):
        if a == 'SH':
            return page(p, i, 'N24.1-abonnement-resiliation-a-venir', "« Résilier » validé : page « Abonnement » de S. Haddad avec la résiliation à venir")
        return dessiner(p, i, "Page « Abonnement » de l'Hôtel des Tilleuls après la résiliation (effet à la fin de l'année payée, 05/02/2028)", "aucune page ne montre ce résultat pour ce compte")
    # bouton « Résilier l'abonnement » d'une page
    if p == 'E24.9-conditions-changent-prix':
        return dessiner(p, i, "Fenêtre « Résilier l’abonnement » de SAS Maison Ferrand (depuis « Les conditions changent »)",
                        "les fenêtres N24.4 ne sont dessinées que pour S. Haddad et l'Hôtel des Tilleuls ; la note de N24.4 dit qu'elle s'ouvre aussi depuis E24.9 (compte de Ferrand)")
    if a == 'SH':
        return page(p, i, 'N24.4-resilier-refus-poste-reconnu' if p == 'N24.1-abonnement-poste-reconnu' else 'N24.4-resilier-fenetre',
                    "fenêtre « Résilier l'abonnement » de S. Haddad")
    if a == 'SR':
        return page(p, i, 'N24.4-resilier-a-l-annee', "fenêtre « Résilier l'abonnement » de l'Hôtel des Tilleuls payé à l'année : fin le 05/02/2028, la même quel que soit l'état de la page (seule fenêtre de ce compte)")
    nom = NOM_SOC.get(a, a)
    return dessiner(p, i, "Fenêtre « Résilier l’abonnement » de %s" % nom, "les fenêtres N24.4 ne sont dessinées que pour S. Haddad et l'Hôtel des Tilleuls")


# ---------------------------------------------------------------- factures, abonnement, retours
FACT_SH = 'N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du'


def abonnement(p, e, a):
    i, l, z = e['i'], e['libelle'].lower(), e['zone']
    if l in ('voir les factures de piliqi', 'factures de piliqi', 'vos factures', 'revenir aux factures de piliqi'):
        if a == 'SH':
            return page(p, i, FACT_SH, "onglet « Factures de PILIQI » de S. Haddad (seule page de ce compte)")
        if a == 'EG':
            return page(p, i, 'N24.2-factures-de-piliqi-vide', "onglet « Factures de PILIQI » de la Brasserie du Quai : aucune facture (société nouvellement validée)")
        nom = NOM_SOC.get(a, a)
        if a == 'MAS' or p == 'E24.10-apres-votre-depart-factures-de-piliqi':
            return dessiner(p, i, "Onglet « Factures de PILIQI » de SARL Troc Multimédia (société résiliée, reste dû 50,40 €)", "aucune page dessinée pour ce compte")
        return dessiner(p, i, "Onglet « Factures de PILIQI » de %s" % nom, "l'onglet sans fenêtre n'est dessiné que pour S. Haddad et la Brasserie du Quai (vide) ; les pages N24.6 de l'Hôtel des Tilleuls ont un PDF ouvert")
    if l == 'abonnement' and z == 'contenu':   # onglet « Abonnement » d'une page « Factures de PILIQI »
        if a == 'SH':
            return page(p, i, 'N24.1-abonnement-en-retard' if p in (FACT_SH, 'N24.6-avoir-de-piliqi', 'N24.6-facture-de-piliqi-deux-territoires') else 'N24.1-abonnement-actif',
                        "onglet « Abonnement » de S. Haddad ; la liste des factures montre un reste dû de 270 € (facture …000010 en retard) : même état que N24.1-en-retard")
        if a == 'SR':
            return page(p, i, 'N24.1-abonnement-a-l-annee', "onglet « Abonnement » de l'Hôtel des Tilleuls : la liste montre la hausse du 03/12/2027 (…000004) : même état que N24.1-a-l-annee")
        if a == 'EG':
            return dessiner(p, i, "Page « Abonnement » de la Brasserie du Quai juste après la validation (aucune facture, formule choisie, moyen de paiement à ajouter)", "aucune page de la partie 24 ne montre l'onglet « Abonnement » de la Brasserie du Quai")
    if l in ('voir mon abonnement', 'voir votre abonnement', 'ouvrir « abonnement »'):
        if a == 'SH':
            c = {'E24.6-a-faire-changement-de-prix': 'N24.1-abonnement-prix-annonce', 'EM24.11-email-le-prix-change': 'N24.1-abonnement-prix-annonce',
                 'EM24.15-email-formule-ou-options-changees': 'N24.1-abonnement-baisse-a-venir', 'EM24.12-email-alerte-moyen-de-paiement-change': 'N24.1-abonnement-actif'}.get(p, 'N24.1-abonnement-actif')
            return page(p, i, c, "page « Abonnement » de S. Haddad dans l'état que décrit la page (%s)" % c)
        if a == 'SR':
            c = {'EM24.13-email-nombre-de-factures-proche': 'N24.1-abonnement-nombre-de-factures-proche', 'EM24.14-email-premiere-facture-au-dela': 'N24.1-abonnement-au-dela-du-nombre',
                 'EM24.16-email-annee-qui-se-renouvelle': 'N24.1-abonnement-annee-qui-se-renouvelle', 'N24.12-a-faire-nombre-de-factures': 'N24.1-abonnement-nombre-de-factures-proche'}[p]
            return page(p, i, c, "page « Abonnement » de l'Hôtel des Tilleuls dans l'état que décrit la page (%s)" % c)
        if a == 'MB':
            return dessiner(p, i, "Page « Abonnement » de la Brasserie du Quai vue par M. Bailly, administrateur (lecture seule, sans bouton)",
                            "aucune page de la partie 24 ne montre cette page pour ce compte")
        if a == 'EG':
            return dessiner(p, i, "Page « Abonnement » de la Brasserie du Quai juste après la validation (aucune facture, formule choisie, moyen de paiement à ajouter)",
                            "la note de E24.1 dit « Voir votre abonnement » ; aucune page de la partie 24 ne montre la page « Abonnement » de ce compte (seul l'onglet « Factures de PILIQI » vide existe)")
    if l == 'ouvrir piliqi':
        return dessiner(p, i, "Tableau de bord d'Atelier Morel, société de nouveau active après paiement", "aucune page ne montre le tableau de bord d'Atelier Morel sans suspension")
    if l == 'revenir à l’abonnement':
        if p == 'N24.9-moyen-refuse':
            return page(p, i, 'N24.1-abonnement-actif', "retour à la page « Abonnement » de S. Haddad : le moyen est refusé, rien n'est changé, SEPA …1234 reste enregistré", proche=True)
        return page(p, i, 'N24.1-abonnement-actif', "retour à la page « Abonnement » de S. Haddad (moyen de paiement SEPA …1234, mêmes références que le retour du prestataire)")
    if l == 'prendre plus de factures':
        if a == 'SR':
            return page(p, i, 'N24.10-prendre-plus-de-factures-a-l-annee', "note de N24.1-nombre-de-factures-proche : « Prendre plus de factures » ouvre N24.10-prendre-plus-de-factures-a-l-annee ; la fenêtre est datée du 03/12 (4 sur 20) alors que la page est du 24/11 (16 sur 20) ou du 30/11 (27 sur 20)",
                        proche=p in ('N24.1-abonnement-au-dela-du-nombre', 'EM24.14-email-premiere-facture-au-dela'))
        if a == 'SH':
            return page(p, i, 'N24.10-changer-votre-formule-fenetre', "S. Haddad : « Prendre plus de factures » ouvre la fenêtre « Changer votre formule et vos options » (nombre de factures), la seule de ce compte")
    if l == 'enregistrer le changement':
        if p == 'N24.10-changer-votre-formule-fenetre':
            return page(p, i, 'N24.1-abonnement-baisse-a-venir', "la fenêtre annonce une baisse de 200 à 150 factures au 1er du mois suivant : c'est exactement la page « baisse à venir » (EM24.15 le confirme)")
        if p == 'N24.10-prendre-plus-de-factures-a-l-annee':
            return page(p, i, 'N24.1-abonnement-a-l-annee', "la hausse de 20 à 40 factures prise le jour même : page payée à l'année « après la hausse à 40 factures du jour »")
        if p == 'N24.10-changer-votre-formule-sous-la-complete':
            return dessiner(p, i, "Page « Abonnement » de S. Haddad après le passage à l'Étendue (perte des fonctions de la Complète, fin du lien avec le cabinet)", "aucune page ne montre ce résultat")
        return None
    if l == 'annuler ce changement':
        return page(p, i, 'N24.1-abonnement-actif', "annuler la baisse enregistrée : retour à l'abonnement actif de S. Haddad, mêmes chiffres (245 € HT)")
    if l == 'annuler la résiliation':
        return page(p, i, 'N24.1-abonnement-actif', "annuler la résiliation de S. Haddad : retour à l'abonnement actif, mêmes chiffres")
    if l in ('réactiver', 'réactiver l’abonnement'):
        if z == 'fenetre':
            return dessiner(p, i, "Page « Abonnement » d'Atelier Morel réactivée (société de nouveau active)", "aucune page ne montre ce résultat")
        if p == 'N24.5-reactiver-fenetre':
            return page(p, i, p, "le bouton est sous la fenêtre « Réactiver l'abonnement » déjà ouverte : la page elle-même")
        return page(p, i, 'N24.5-reactiver-fenetre', "fenêtre « Réactiver l'abonnement » d'Atelier Morel")
    if l == 'demander un devis':
        return hors(p, i, None, "« Écrire à l'éditeur » avec le sujet « Devis pour plus de 510 factures par mois » (note de la page) : écran de contact dessiné ailleurs, page non retrouvée")
    return None


def ids_factures(p):
    """Numéros de facture dans l'ordre d'apparition du texte de la page (hors fenêtre)."""
    import re
    from bs4 import BeautifulSoup
    f = src[p]
    f = f if isinstance(f, str) else f[1]
    s = BeautifulSoup(open(f).read(), 'html.parser')
    for x in s.select('[role=dialog]'):
        x.decompose()
    for x in s.select('aside'):
        x.decompose()
    t = ' '.join(s.get_text(' ', strip=True).split())
    vu = []
    for m in re.finditer(r'\b([A-Z0-9]{16}-\d{6})\b', t):
        if m.group(1) not in vu:
            vu.append(m.group(1))
    return vu


PDF_CIBLE = {
    'K7Q2XD9M4PTH8WRC-000012': 'N24.6-facture-de-piliqi-deux-territoires',
    'K7Q2XD9M4PTH8WRC-000011': 'N24.6-avoir-de-piliqi',
    'T4W8HN2Q6ZKD9R3V-000004': 'N24.6-facture-hausse-en-cours-d-annee',
    'T4W8HN2Q6ZKD9R3V-000003': 'N24.6-facture-factures-au-dela',
    'T4W8HN2Q6ZKD9R3V-000001': 'N24.6-facture-de-l-annee',
}


def pdf(p, e, a):
    i, z = e['i'], e['zone']
    if z == 'fenetre':
        return affichage(p, i, "« Télécharger le PDF » de la fenêtre d'aperçu : télécharge le fichier que l'aperçu montre déjà ; aucun autre écran")
    if p.startswith('E24.9-'):
        return generique(p, e, a)
    ids = ids_factures(p)
    pdfs = [x['i'] for x in PAGES[p]['elements'] if x['libelle'].lower() == 'télécharger le pdf' and x['zone'] == 'contenu']
    if i not in pdfs or len(ids) <= pdfs.index(i):  # page ajoutée après coup (W20) : ses gestes sont décidés par integrer.py
        return generique(p, e, a)
    k = pdfs.index(i)
    num = ids[k]
    c = PDF_CIBLE.get(num)
    if c:
        return page(p, i, c, "aperçu du PDF de la facture ou de l'avoir %s (la ligne de la liste porte ce numéro)" % num)
    et = {'K7Q2XD9M4PTH8WRC-000010': "Aperçu du PDF de la facture K7Q2XD9M4PTH8WRC-000010 de S. Haddad (octobre 2027, corrigée par l'avoir 000011)",
          'T4W8HN2Q6ZKD9R3V-000002': "Aperçu du PDF de la facture T4W8HN2Q6ZKD9R3V-000002 de l'Hôtel des Tilleuls (factures au-delà, octobre 2027)"}.get(
        num, "Aperçu du PDF d'une facture mensuelle payée de S. Haddad (K7Q2XD9M4PTH8WRC-000006 à -000009, même modèle)")
    return dessiner(p, i, et, "aucun aperçu dessiné pour la facture %s" % num)


# ---------------------------------------------------------------- autres gestes
CABINET_DOSSIER = {  # numéros de dossier -> cible utilisée par le moteur pour l'entrée de menu du même dossier
    '0427': '15:R15.1-echanges-cabinet-non-verifie', '0512': '16:N16.4-releves-et-continuite',
    '0388': '13:R13.3-dossier-equipe-proposee', '0633': '15:R15.1-echanges-sans-echange',
    '0641': '14:R14.1-journal-clotures', '0655': '14:R14.1-case-close',
    '0702': '03:E3.11-dossier-fiche-fiscalite-reglages-de-la-societe',
    '0719': '09:F9.4-dossier-du-cabinet-date-de-l-obligation', '0731': '13:N13.4-comptabilite-lien-termine',
}
RAISON_AUTRE = "résultat : écran d'une autre partie de la maquette"
ETAB_ORDRE = [('Lyon · Les Halles', 35), ('Fort-de-France · Martinique', 40), ('Marigot · Boutique et location de voitures', 46),
              ('Gustavia · Hôtel', 52), ('Saint-Pierre · Gîte', 56)]


def etab_de(i):
    nom = None
    for n, d in ETAB_ORDRE:
        if i >= d:
            nom = n
    return nom


def generique(p, e, a):
    i, l, z, cle = e['i'], e['libelle'].lower(), e['zone'], e['cle']
    ctx = contexte(p, [i], 260)[i][1] if p in PAGES else ''
    c = ctx.lower()
    # ---- pied de pages publiques
    pub = {'mentions légales': '2b:N9-mentions-legales', 'politique de confidentialité': '2b:N10-politique-de-confidentialite',
           'conditions générales d’utilisation': '2b:N11-conditions-generales', 'aide': '21:E21.5-n13-aide-et-contact-exercer-mes-droits'}
    if l in pub:
        return hors(p, i, pub[l], "pied de page public : page dessinée en partie 2b/21")
    if l == 'se connecter':
        return hors(p, i, '2:C1-connexion', "page publique : l'écran de connexion est dessiné en partie 2")
    if l == 'p piliqi':
        return hors(p, i, None, "logo de la page publique : page d'accueil publique, dessinée ailleurs (non retrouvée)")
    if l == 'déconnexion':
        return hors(p, i, '2:C1-connexion', "après la déconnexion, l'écran de connexion (partie 2)")
    if l == 'contacter l’éditeur':
        return hors(p, i, '25:E25.5-aide-et-contact-formulaire', "« Aide et contact » : formulaire d'une demande à l'éditeur, partie 25")
    if l == 'lire les conditions de l’abonnement':
        return page(p, i, 'E24.9-conditions-generales-abonnement', "page publique « Conditions générales : la partie Abonnement »")
    if l == 'lire la nouvelle version':
        return page(p, i, 'E24.9-conditions-generales-abonnement', "la nouvelle version des conditions : la partie « Abonnement » (même page publique)")
    if l == 'plus tard':
        return hors(p, i, DASH_GEN, "« Plus tard » : on continue vers la page demandée ; tableau de bord de la société (partie 11)")
    if l in ('télécharger (pdf)', 'version acceptée (pdf)', 'pdf'):
        return dessiner(p, i, "Aperçu du PDF des conditions générales (version du 03/12/2027)" if l == 'télécharger (pdf)' and p == 'E24.9-conditions-changent-prix' else
                        ("Aperçu du PDF de la version acceptée des conditions générales (01/09/2027)" if l == 'version acceptée (pdf)' else
                         "Aperçu du PDF d'une version des conditions générales"),
                        "aucune page ne montre l'aperçu d'un PDF des conditions générales")
    if l == 'versions précédentes':
        return affichage(p, i, "déplie la liste des versions précédentes sur la même page")
    # ---- retours du prestataire et fenêtres de paiement
    if l.startswith('continuer sur la page de prestataire'):
        if p.startswith('N24.3-regler-maintenant'):
            return page(p, i, 'N24.9-paiement-en-cours-de-confirmation', "après le paiement de 270 € (facture …000010) chez le prestataire, PILIQI montre « paiement du reste dû »")
        if p == 'N24.3-fenetre-carte':
            return dessiner(p, i, "Retour du prestataire : carte •••• 4242 enregistrée", "N24.9-moyen-enregistre montre un prélèvement SEPA, pas une carte")
        return page(p, i, 'N24.9-moyen-enregistre', "retour du prestataire : prélèvement SEPA IBAN ••••1234, RUM PLQ-ME-000417 (mêmes références que la page « Abonnement » de S. Haddad)")
    if l == 'saisir le code':
        return hors(p, i, '2:V2-verification-attente', "le code du courrier se saisit sur la page « Vérification » de la Brasserie du Quai (même compte), dessinée en partie 2 (courrier envoyé, en attente du code)")
    if l == 'enregistrer' and p == 'N24.11-premieres-etapes-votre-formule':
        return page(p, i, p, "le choix de formule s'enregistre et la page reste la même (même état « rempli »)")
    # ---- Journal d'audit
    if l == 'afficher' and p == 'E24.11-journal-d-audit-abonnement':
        if 'facture électronique' in c:
            return hors(p, i, '09:E9.11-journal-d-audit-facture-electronique', "détail d'une ligne du journal (événement de facture électronique) : écran de la partie 09")
        return hors(p, i, None, "détail d'une ligne du journal : écran d'une autre partie, page non retrouvée")
    # ---- cartes du tableau de bord (écrans d'autres parties)
    if p in ('E24.4-menu-societe-abonnement',) or p.startswith('E24.6-') or p.startswith('N24.8-'):
        if l == 'ouvrir' and 'données personnelles' in c:
            return hors(p, i, '21:N21.1-donnees-personnelles-demandes-ouvertes', "carte « Données personnelles · demandes ouvertes » : page des demandes, partie 21")
        if l == 'ouvrir' and 'paiement en ligne' in c:
            return hors(p, i, '23:N23.1-compte-en-attente-de-verification', "carte « Paiement en ligne » : page du paiement en ligne, partie 23 (candidat à relire)")
        if l == 'voir' and 'exercice 2016' in c:
            return hors(p, i, '21:N21.6-effacer-un-exercice', "carte « Exercice clos depuis dix ans » : conservation et effacement d'un exercice, partie 21 (candidat à relire)")
        if l == 'voir' and 'paiement en ligne' in c:
            return hors(p, i, '23:E23.11-journal-d-audit-paiement-en-ligne', "carte « Notification de Stripe gardée » : journal d'audit du paiement en ligne, partie 23 (candidat à relire)")
        if l == 'voir la liste':
            return hors(p, i, '05:N5.9-achats-a-verifier-liste', "carte « Achats à vérifier » : la liste des paires, partie 05")
        if l == 'confirmer':
            return hors(p, i, '20:N20.3-compte-bancaire-a-confirmer-proprietaire', "carte « Compte bancaire à confirmer » : écran du propriétaire, partie 20")
        if l == 'vérifié après appel':
            return dessiner(p, i, "Confirmation « vérifié après appel » d’une alerte", "aucune page dessinée ne montre ce résultat (même décision qu'en partie 23)")
        if l == 'lire l’avis':
            return hors(p, i, '21:N21.7-avis-de-violation-non-lu', "carte « Violation de données signalée » : l'avis non lu, partie 21")
        if l == 'lire l’annonce':
            return hors(p, i, '21:N21.1-sous-traitants-de-piliqi-nouveau-sous-traitant-annonce', "carte « Nouveau sous-traitant » : annonce, partie 21")
        if l == 'affecter':
            return hors(p, i, '23:E23.7-affecter-versement-du-prestataire-choix', "carte « Banque · versements de Stripe à affecter » : fenêtre d'affectation, partie 23")
        if 'm1nomannuler' in cle:
            return dessiner(p, i, "Annulation de la nomination d’un administrateur", "aucune page dessinée ne montre ce résultat (même décision qu'en partie 23)")
        if 'm1nomgarder' in cle:
            return dessiner(p, i, "Nomination d’un administrateur gardée", "aucune page dessinée ne montre ce résultat (même décision qu'en partie 23)")
        if 'demcree' in cle:
            return dessiner(p, i, "Création de la démonstration de la société", "aucune page dessinée ne montre ce résultat (même décision qu'en partie 23)")
        if 'chcredgo' in cle:
            return hors(p, i, None, "crédit de TVA de départ : écran de TVA d'une autre partie (10), page non retrouvée")
        if 'grvoir' in cle:
            return dessiner(p, i, "Chiffres détaillés d’un graphique du tableau de bord", "aucune page dessinée ne montre ce résultat (même décision qu'en partie 23)")
        if l == 'ouvrir' or l == 'voir' or cle.endswith('|go') or l.startswith('brouillons'):
            tt = e['data_r'] or ''
            if '"t":"dash"' in tt or l.startswith('brouillons'):
                return hors(p, i, '11:E11.1-tableau-de-bord-du-proprietaire', "carte d'un établissement : son tableau de bord, partie 11")
            if '"t":"ventes"' in tt:
                return hors(p, i, '06:E6.12-ventes-de-la-societe-par-etablissement', "carte d'un établissement : ses ventes, partie 06 (candidat à relire)")
    # ---- À attribuer (partie 09)
    if p.startswith('E24.7-'):
        if l == 'attribuer à':
            return hors(p, i, '09:N9.5-attribuer', "bouton « Attribuer à » : la fenêtre d'attribution, partie 09")
        if l == 'ouvrir':
            return hors(p, i, '09:N9.5-a-attribuer', "ouvrir la facture reçue : écran de la facture électronique, partie 09 (candidat à relire)")
        if l == 'importer en charge de toute la société':
            return hors(p, i, None, "saisie de la charge préremplie (note de E24.7) : écran des charges, partie 10, page non retrouvée")
    # ---- établissements (E24.5)
    if p.startswith('E24.5-'):
        et = etab_de(i)
        if l == 'gérer':
            return dessiner(p, i, "Gestion d'un établissement de la Maison Ferrand (bouton « Gérer »)", "aucune page ne montre ce que « Gérer » ouvre")
        if l == 'changer de siret':
            return dessiner(p, i, "Changement de SIRET d'un établissement de la Maison Ferrand", "aucune page ne montre ce résultat")
        if l == 'indiquer comme principal':
            return dessiner(p, i, "Établissement indiqué comme principal (siège) de la Maison Ferrand", "aucune page ne montre ce résultat")
        if l == 'céder l’établissement':
            return hors(p, i, '19:E19.9-ceder-etablissement', "cession d'un établissement : fenêtre dessinée en partie 19")
        if l == 'fermer l’établissement' and z == 'contenu':
            if et.startswith('Marigot'):
                return page(p, i, 'E24.5-fermer-un-etablissement-fenetre', "fenêtre de fermeture de Marigot · Boutique et location de voitures (même ligne)")
            return dessiner(p, i, "Fenêtre « Fermer l’établissement » de %s" % et, "la seule fenêtre de fermeture dessinée est celle de Marigot")
        if l == 'rouvrir l’établissement' and z == 'contenu':
            return page(p, i, 'E24.5-rouvrir-un-etablissement-fenetre', "fenêtre de réouverture de Gustavia · Hôtel (même ligne)")
        if l == 'fermer l’établissement' and z == 'fenetre':
            return dessiner(p, i, "Liste des établissements de la Maison Ferrand après la fermeture de Marigot (Fermés 2)", "aucune page ne montre ce résultat")
        if l == 'rouvrir l’établissement' and z == 'fenetre':
            return dessiner(p, i, "Liste des établissements de la Maison Ferrand après la réouverture de Gustavia (Ouverts 5)", "aucune page ne montre ce résultat")
        if l == 'créer un établissement n':
            return hors(p, i, '08:E8.8-creation-limites-connues', "début de la création d'un établissement : écrans de la partie 08 (candidat à relire)")
        if l == 'établissements':
            return page(p, i, 'E24.5-etablissements-compte-ce-mois', "fil d'Ariane : la liste des établissements de la Maison Ferrand")
        if l in ('modifier', 'retour'):
            return hors(p, i, '08:E8.8-creation-limites-connues', "retour à une étape de la création d'un établissement : écrans de la partie 08 (candidat à relire)")
        if l == 'créer l’établissement':
            return dessiner(p, i, "Liste des établissements de la Maison Ferrand avec le nouvel établissement créé" + (" (société validée : compté dès aujourd'hui)" if 'apres' in p else " (société à valider : rien n'est facturé)"), "aucune page ne montre ce résultat")
    # ---- cabinet
    if p.startswith('R24.'):
        mm = None
        for k in CABINET_DOSSIER:
            if k in ctx[:6] or ctx.startswith(k):
                mm = k
        if p.startswith('R24.1-dossiers') and l == 'ouvrir' and mm:
            return hors(p, i, CABINET_DOSSIER[mm], "ouvrir le dossier %s : écran du dossier dessiné en partie 13-16 (même cible que l'entrée de menu du dossier)" % mm)
        if l == 'ouvrir les échanges':
            return hors(p, i, '15:R15.1-echanges-du-dossier', "échanges d'un dossier : partie 15 (dossier 0427 ; les autres dossiers ont la même page)")
        if l == 'ouvrir' and mm:
            return hors(p, i, CABINET_DOSSIER[mm], "ouvrir la ligne du dossier %s : écran du dossier (parties 13 à 18), page exacte à relire" % mm)
        if l == 'ouvrir':
            return hors(p, i, None, "ligne de l'« À faire » du cabinet : écran d'une autre partie, page non retrouvée")
        if l == 'nouveau dossier':
            return hors(p, i, '13:R13.3-nouveau-dossier', "fenêtre « Nouveau dossier » du cabinet, partie 13")
        if l == 'accepter':
            return hors(p, i, '13:R13.3-dossier-equipe-proposee', "accepter la demande de lien du Dr A. K. : le dossier avec l'équipe proposée, partie 13")
        if l == 'refuser':
            return hors(p, i, None, "refuser la demande de lien : écran d'une autre partie, page non retrouvée")
        if l == 'retirer':
            return dessiner(p, i, "Retrait d'une invitation envoyée par le cabinet (confirmation)", "aucune page ne montre ce résultat")
        if l == 'composer l’équipe':
            return hors(p, i, '13:R13.3-dossier-equipe-proposee', "composer l'équipe d'un dossier : partie 13")
        if l == 'échéancier':
            return hors(p, i, '03:E3.13-echeancier-sans-jour-de-depot', "échéancier du cabinet : partie 03")
        if l in ('voir la fiche', 'noter la date', 'ouvrir l’administration de la société'):
            return hors(p, i, None, "geste de l'accueil du cabinet : écran d'une autre partie, page non retrouvée")
        if l == 'inviter sur piliqi':
            return page(p, i, 'R24.1-inviter-sur-piliqi-qui-paie', "fenêtre « Inviter sur PILIQI » du dossier 0719 : même compte")
        if l == 'envoyer l’invitation':
            return page(p, i, 'R24.1-dossiers-invitations-envoyees-qui-paie', "l'invitation part : la liste des dossiers montre « Invitation envoyée » pour 0719 (même compte)")
        if l == 'afficher le mot de passe':
            return affichage(p, i, "montre ou masque le mot de passe saisi")
    # ---- JM : documents, après votre départ
    if l == 'télécharger les documents':
        return hors(p, i, '11:E11.4-telecharger-les-documents-de-la-societe', "« Télécharger les documents » de la société : écran de la partie 11")
    if l in ('voir « après votre départ »', 'ouvrir « après votre départ »'):
        return hors(p, i, '21:N21.8-apres-votre-depart-export-pret', "« Après votre départ » : écran dessiné en partie 21 (Troc Multimédia, autre compte) ; la page E24.10 de la partie 24 est aussi celle d'un autre compte")
    if l == 'télécharger l’export complet':
        return affichage(p, i, "télécharge le fichier d'export : aucun écran")
    if l == 'enregistrer mon choix':
        return hors(p, i, '21:N21.8-apres-votre-depart-export-pret', "le choix s'enregistre sur « Après votre départ » : écran de la partie 21 (même compte, Troc Multimédia)")
    return None


def main():
    nd = []
    # vague B (cahier W30) : les écrans nouveaux sont décidés un par un dans w20.json (appliqué à la fin de refaire.sh),
    # ce générateur, écrit pour les écrans d'avant, ne les traite pas
    neuves = {x['page'] for x in json.load(open(RACINE + '/w20.json', encoding='utf-8'))['entrees'] if x.get('w20') == 'vagueB'
              and x['page'] in PAGES and x['page'] not in DEJA}
    for p in inv['pages']:
        if p['page'] in neuves:
            continue
        for e in p['elements']:
            if e['decision']['etat'] != 'a_decider':
                continue
            n = p['page']
            r = traiter(n, e)
            if (n, e['i']) not in DEC:
                nd.append((n, e['i'], e['cle']))
    return nd


def cle_decision(d):
    return json.dumps({k: v for k, v in d.items() if k != 'raison'}, sort_keys=True, ensure_ascii=False)


def ecrire():
    par_cle = collections.defaultdict(list)
    el_de = {}
    for p in inv['pages']:
        for e in p['elements']:
            if (p['page'], e['i']) in DEC:
                par_cle[e['cle']].append((p['page'], e['i'], e['libelle']))
                el_de[(p['page'], e['i'])] = e
    regles, elements = [], []
    for cle, lst in sorted(par_cle.items()):
        ds = {cle_decision(DEC[(a, b)]) for a, b, _ in lst}
        if len(ds) == 1 and len(lst) > 1:
            d = dict(DEC[(lst[0][0], lst[0][1])])
            regles.append(dict(d, cle=cle))
        else:
            for a, b, l in lst:
                elements.append(dict(DEC[(a, b)], page=a, index=b, libelle=l))
    out = {'partie': '24', 'commencer': 'N24.11-premieres-etapes-votre-formule', 'regles': regles, 'elements': elements}
    json.dump(out, open(RACINE + '/decisions.json', 'w'), ensure_ascii=False, indent=1)
    return regles, elements


def controle_compte():
    mauvais = []
    for (p, i), d in DEC.items():
        if d['decision'] != 'page':
            continue
        c = d['cible']
        if acct(p) and acct(c) and acct(p) != acct(c):
            mauvais.append((p, i, c, acct(p), acct(c)))
    return mauvais


if __name__ == '__main__':
    nd = main()
    print(len(DEC), 'décidés,', len(nd), 'restants')
    for x in nd:
        print('RESTE', x)
    mm = controle_compte()
    print('liens page d\'un autre compte :', len(mm))
    for x in mm:
        print('  MAUVAIS', x)
    r, el = ecrire()
    print('règles', len(r), 'éléments', len(el))
    cnt = collections.Counter(d['decision'] for d in DEC.values())
    print(cnt)
