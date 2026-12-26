"""Écrit les lots de dessin W29a à W29j de la vague A (W29 : le propriétaire vend d'office), à partir de
recouvrements.tsv (pages vivantes, variantes à corriger, variantes figées) et du texte réel de chaque page.

Chaque consigne se calcule sur la page elle-même : un texte « doit disparaître » doit y être, un texte « doit apparaître »
ne doit pas y être, une ligne de bande à ôter doit être dans la bande, le menu cible doit différer du menu actuel. Si un motif
attendu manque, le programme s'arrête avec un message (aucune consigne n'est devinée). Toute mention « moi-même ici »
de la page (texte, bande, attribut) doit être visée par une consigne.

Lancer : python3 -I generer_lots.py   (lit la maquette, n'écrit que dans etude-w20/lots/W29?.json)
"""
import csv
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voir import EC, BANDE, visible, nav, bande, sans_nav, n  # noqa: E402

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
V = W + 'travail/ecrans-vagues/'
LOTS = W + 'lots/'
ERREURS = []


def lire(p):
    with open(EC + p, encoding='utf-8', errors='replace') as h:
        return h.read()


def stop(msg):
    ERREURS.append(msg)


# ------------------------------------------------------------------ table des recouvrements (vague A, W29)
EN_C = {'images-module-2/A1-inscription-type-choisi.html', 'images-module-2/A1-inscription-type-refus.html'}
rows = [x for x in csv.DictReader(open(V + 'recouvrements.tsv', encoding='utf-8'), delimiter='\t')
        if x['vague'] == 'A' and 'W29' in x['lots'] and x['page_vivante'] not in EN_C]
PAR_VIV = {x['page_vivante']: x for x in rows}


def liste(champ):
    return [v.strip() for v in champ.split(';') if v.strip()]


# ------------------------------------------------------------------ lots : familles et modules
def lot_de(c):
    b = c.split('/')[-1]
    if re.match(r'A[23]-', b) or b.startswith('images-module-2b-A3-'):
        return 'W29a'
    if re.match(r'L[13]-lien', b) or c == 'images-module-2/index.html':
        return 'W29b'
    if re.search(r'A-creation|A-modification|C3-refus|C4-refus|E8\.8|F8\.2|N9\.12|E12\.6-limites|E24\.5', c) or c == 'images-module-09/index.html':
        return 'W29c'
    if re.search(r'B-equipe|B-autorisations|/N1-|N1\.3', c) or c in ('images-module-1/index.html', 'images-module-1b/index.html'):
        return 'W29d'
    if re.search(r'PR[145]-', c):
        return 'W29e'
    if re.search(r'-T\d-transmission|N4\.13|/REF-', c):
        return 'W29f'
    if re.search(r'N9\.4|E20\.8|F20\.5', c):
        return 'W29g'
    if re.search(r'X9\.|F20b\.3|N9\.8-ecran-rr', c):
        return 'W29h'
    if re.search(r'images-module-26/', c):
        return 'W29j'
    return 'W29i'


OBJETS = {
    'W29a': "Inscription (étapes 2 et 3 de la page de demande) : la frise passe de 6 à 5 étapes, sans l'étape « Votre vente ».",
    'W29b': "Page du lien d'inscription (étapes 4 et 5) : la frise passe de 6 à 5 étapes ; la confirmation n'a plus le bloc « Votre vente » ; l'index du module 2 suit (fiches L2 retirées, étapes renumérotées, légende de la transmission acceptée).",
    'W29c': "Création et fiche d'un établissement : le bloc et l'étape « Votre vente » s'ôtent, la création passe de 4 à 3 étapes et garde son mot de passe ; l'index du module 09 suit.",
    'W29d': "Équipe de l'établissement : la carte du propriétaire garde « Tous les droits », sans case, bulle, mot de passe ni « Vous ne vendez pas ici » ; « Caisse » en tête de « Ventes » ; les index des modules 1 et 1b suivent.",
    'W29e': "Postes reconnus vus par le propriétaire : « Caisse » en tête de « Ventes » (en lecture seule quand l'établissement l'est).",
    'W29f': "Transmission de la propriété et pages de référence du menu du propriétaire : tous les droits, vente comprise ; plus de case à cocher ni à décocher.",
    'W29g': "Factures reçues (N9.4, E20.8, F20.5) vues par le propriétaire : « Caisse » en tête de « Ventes » ; la ligne de bande « Retiré · « Caisse » » s'efface.",
    'W29h': "Exemples de factures reçues (X9) et tableau de bord de Rennes : « Caisse » en tête de « Ventes » ; la ligne de bande « Retiré · « Caisse » » s'efface ; raccourci « Caisse ».",
    'W29i': "Panneau du propriétaire, ventes et divers (modules 03, 06, 11, 12, 23) : « Caisse » en tête de « Ventes », raccourcis « Caisse » et « Nouvelle facture », « Nouveau paiement », « Fermer ma caisse » grisé, F6.10 vue par un vendeur ; l'index du module 06 suit.",
    'W29j': "Panneau de Montreuil vu par le propriétaire (module 26) : « Caisse » en tête de « Ventes », raccourcis, « Nouveau paiement » ; bandes qui disaient la case récrites.",
}

R_MENU = "comptes-et-equipe.md l. 33 (le propriétaire a d'office, dans chaque établissement de sa société, hors d'un établissement d'un cabinet, sans case ni geste, les autorisations de vente et une caisse personnelle) ; caisse-et-clotures.md l. 18"
R_CASE = "comptes-et-equipe.md l. 32 et l. 33 (tous les droits, vente comprise, sans case ni geste)"
R_FRISE_INS = "comptes-et-equipe.md l. 31 et l. 33 (la société naît avec les établissements choisis sur la page du lien ; le propriétaire vend d'office, sans case ni geste : plus d'étape de vente)"
R_FRISE_CRE = "comptes-et-equipe.md l. 33 (plus de case de vente à la création) ; societe-et-etablissements.md l. 45 (la création contrôle le mot de passe)"
R_TRANS = "comptes-et-equipe.md l. 33, l. 103 et l. 107 ; caisse-et-clotures.md l. 40"

LIGNE = {
    'menu': "Changé · « Caisse » en tête du groupe « Ventes » du menu : le propriétaire vend d'office dans chaque établissement de sa société (comptes-et-equipe.md l. 33 ; caisse-et-clotures.md l. 18).",
    'carte': "Changé · la carte du propriétaire garde « Tous les droits », sans interrupteur, bulle, mot de passe ni état de vente : il vend d'office, sans case ni geste (comptes-et-equipe.md l. 32 et l. 33).",
    'carte_modif': "Changé · la carte de la vente du propriétaire s'ôte de la fiche : il vend d'office dans chaque établissement, sans case ni geste (comptes-et-equipe.md l. 33).",
    'frise_ins': "Changé · la frise passe de 6 à 5 étapes : l'étape de la vente s'ôte, le propriétaire vendant d'office dans chaque établissement choisi (comptes-et-equipe.md l. 31 et l. 33).",
    'frise_cre': "Changé · la création passe de 4 à 3 étapes : l'étape de la vente s'ôte (comptes-et-equipe.md l. 33) ; le mot de passe de la création reste (societe-et-etablissements.md l. 45).",
    'bloc_cre': "Changé · le bloc de la vente s'ôte du formulaire ; le mot de passe de la création reste, demandé pour créer l'établissement (comptes-et-equipe.md l. 33 ; societe-et-etablissements.md l. 45).",
    'bloc_equipe': "Changé · le bloc de la vente au-dessus de l'équipe s'ôte : le propriétaire vend d'office dans chaque établissement, sans case ni geste (comptes-et-equipe.md l. 32 et l. 33).",
    'trans': "Changé · le nouveau propriétaire aura tous les droits, vente comprise, et la phrase sur la case de vente s'ôte (comptes-et-equipe.md l. 33 et l. 103).",
}


def entree_base(c, viv, row, ident):
    return {
        'id': ident,
        'page': c.split('/')[-1][:-5],
        'chemin': c,
        'sorte': 'index' if c.endswith('/index.html') else ('page vivante' if c == viv else 'variante à corriger'),
        'variante_de': None if c == viv else viv,
        'who': row['compte_qui_regarde'] or ('aucun (index du module)' if c.endswith('/index.html') else 'aucun compte connecté (page publique)'),
        'ce_qui_change': [],
        'raison': '',
        'figees': liste(row['variantes_figees']) if c == viv else [],
        'doit_disparaitre': [],
        'doit_apparaitre': [],
        'bande_doit_disparaitre': [],
        'bande_doit_apparaitre': [],
        'html_doit_contenir': [],
        'attributs_a_corriger': [],
        'ligne_changee_proposee': [],
    }


def dd(e, t):
    e['doit_disparaitre'].append({'texte': t})


def da(e, t):
    e['doit_apparaitre'].append({'texte': t})


def raison(e, r):
    e['raison'] = (e['raison'] + ' ; ' + r) if e['raison'] else r


# ------------------------------------------------------------------ familles
def famille_menu(e, s, row):
    m = nav(s)
    if not m or '#Ventes' not in m:
        return False
    i = m.index('#Ventes')
    if m[i + 1] == 'Caisse':
        return False
    if not row['compte_qui_regarde'].startswith('Propriétaire'):
        stop('%s : menu « Ventes » sans « Caisse » mais le compte n’est pas le propriétaire (%s)' % (e['chemin'], row['compte_qui_regarde']))
        return False
    cible = m[:i + 1] + ['Caisse'] + m[i + 1:]
    e['menu_avant'] = m
    e['menu_cible'] = cible
    e['ce_qui_change'].append("Menu : ajouter l'entrée « Caisse » en tête du groupe « Ventes », juste avant « Clients » ; les autres entrées ne bougent pas (menu cible exact dans menu_cible ; modèle : images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html pour la place et l'icône de l'entrée « Caisse »).")
    raison(e, R_MENU)
    e['ligne_changee_proposee'].append(LIGNE['menu'])
    if 'PR5-lecture-seule' in e['chemin']:
        raison(e, "societe-et-etablissements.md l. 18 et comptes-et-equipe.md l. 36 (en lecture seule, le menu garde ses entrées et la caisse ne vend plus, comme pour H. Perrin dans images-module-07/N7.4-preuves-lecture-seule.html ; questions.md Q28)")
        e['ce_qui_change'].append("L'établissement est en lecture seule : « Caisse » s'ajoute au menu comme toute autre entrée, sans autre changement de la page (questions.md Q28).")
    return True


BANDE_A_OTER = [
    (r"^Retiré · « Caisse » : S\. Haddad n'a", "la ligne entière « Retiré · « Caisse » … » s'efface : la correction n'a plus lieu, le propriétaire a « Caisse » (comptes-et-equipe.md l. 33)"),
]


def texte_bande(s):
    return ' ' + n(' '.join(bande(s))) + ' '


def famille_bande_caisse(e, s):
    for l in bande(s):
        for motif, dit in BANDE_A_OTER:
            if re.search(motif, l):
                e['bande_doit_disparaitre'].append({'texte': l, 'consigne': dit})
                e['ce_qui_change'].append('Bande : ' + dit + '.')


def carte_equipe(e, vs):
    if 'Vous ne vendez pas ici' in vs and 'Cochée, elle vous donne ici les autorisations de vente' in vs:
        for t in ['Je vends moi-même ici', 'Cochée, elle vous donne ici les autorisations de vente', 'Votre mot de passe est redemandé pour la cocher.',
                  'Elle se décoche quand votre caisse personnelle est fermée.', 'Vous ne vendez pas ici']:
            dd(e, t)
        e['ce_qui_change'].append("Carte du propriétaire (C. Ferrand ou S. Haddad, « vous ») : ôter l'interrupteur « Je vends moi-même ici », sa bulle « i » et son texte, la phrase du mot de passe et l'état « Vous ne vendez pas ici » ; la carte garde l'avatar, le nom, « vous », « Propriétaire », « Tous les droits » et l'identifiant.")
        raison(e, R_CASE)
        e['ligne_changee_proposee'].append(LIGNE['carte'])
        return True
    if 'Votre mot de passe vous est redemandé pour la cocher.' in vs:
        dd(e, 'Votre vente Je vends moi-même ici')
        dd(e, "Elle vous donne ici les autorisations de vente (tickets, factures, encaissements, bons d'avoir, vente sans stock) et une caisse personnelle.")
        dd(e, 'Votre mot de passe vous est redemandé pour la cocher.')
        e['ce_qui_change'].append("Ôter le bloc « Votre vente » au-dessus de la liste de l'équipe (case « Je vends moi-même ici », son texte et la phrase du mot de passe) ; le reste de la page ne bouge pas (questions.md Q25).")
        raison(e, R_CASE)
        e['ligne_changee_proposee'].append(LIGNE['bloc_equipe'])
        return True
    return False


def carte_modification(e, vs):
    if "Elle se coche et se décoche dans « Équipe de l'établissement », en redonnant votre mot de passe." in vs:
        dd(e, 'Votre vente Je vends moi-même ici')
        dd(e, "Elle se coche et se décoche dans « Équipe de l'établissement », en redonnant votre mot de passe.")
        dd(e, 'Vous ne vendez pas ici')
        e['ce_qui_change'].append("Fiche de l'établissement : ôter toute la carte « Votre vente » (titre, interrupteur « Je vends moi-même ici », bulle « i », état « Vous ne vendez pas ici » et son lien « Équipe ») ; les cartes voisines remontent, rien d'autre ne change.")
        raison(e, "comptes-et-equipe.md l. 33 (plus de case de vente : la case n'est plus une modification d'un établissement)")
        e['ligne_changee_proposee'].append(LIGNE['carte_modif'])
        return True
    return False


def bloc_creation(e, vs, c):
    if 'Sans elle, vous supervisez sans vendre.' not in vs:
        return False
    dd(e, 'Votre vente Je vends moi-même ici')
    dd(e, 'Sans elle, vous supervisez sans vendre.')
    if 'Redonnez votre mot de passe pour cocher « Je vends moi-même ici ».' in vs:
        dd(e, 'Redonnez votre mot de passe pour cocher « Je vends moi-même ici ».')
        e['ce_qui_change'].append("Ôter le bloc « Votre vente » (titre, case « Je vends moi-même ici » cochée et son texte) ; garder le champ « Votre mot de passe * » rempli (points), sorti du bloc et placé juste avant « Créer », avec l'aide « Redonnez votre mot de passe pour créer l'établissement. » (questions.md Q21).")
    else:
        e['ce_qui_change'].append("Ôter le bloc « Votre vente » (titre, case « Je vends moi-même ici » et son texte) ; ajouter juste avant « Créer » le champ « Votre mot de passe * », vide, avec l'aide « Redonnez votre mot de passe pour créer l'établissement. », comme sur images-module-1d/images-remises-p1-p2-A-creation-etape-4.html après ce lot (questions.md Q20).")
        da(e, 'Votre mot de passe')
    da(e, "Redonnez votre mot de passe pour créer l'établissement.")
    raison(e, R_FRISE_CRE)
    e['ligne_changee_proposee'].append(LIGNE['bloc_cre'])
    return True


def frise_creation(e, vs):
    m = re.search(r"3 Votre vente Je vends moi-même ici 4 Récapitulatif Vérifier et créer Étape ([12]) sur 4", vs)
    if m:
        k = int(m.group(1))
        dd(e, '3 Votre vente Je vends moi-même ici')
        dd(e, 'Étape %d sur 4' % k)
        da(e, '3 Récapitulatif Vérifier et créer Étape %d sur 3' % k)
        if 'Ensuite : Votre vente' in vs:
            dd(e, 'Ensuite : Votre vente')
            da(e, 'Ensuite : Récapitulatif')
        e['ce_qui_change'].append("Frise de la création : ôter l'étape « 3 Votre vente · Je vends moi-même ici » ; « Récapitulatif » devient l'étape 3 ; « Étape %d sur 4 » devient « Étape %d sur 3 » (aux deux endroits)%s." % (k, k, " ; « Ensuite : Votre vente » devient « Ensuite : Récapitulatif »" if 'Ensuite : Votre vente' in vs else ''))
        raison(e, R_FRISE_CRE)
        e['ligne_changee_proposee'].append(LIGNE['frise_cre'])
        return True
    m = re.search(r"Votre vente Vous vendez ici 4 Récapitulatif Vérifier et créer Étape 4 sur 4", vs)
    if m:
        dd(e, 'Votre vente Vous vendez ici')
        dd(e, 'Étape 4 sur 4')
        da(e, '3 Récapitulatif Vérifier et créer Étape 3 sur 3')
        bloc = re.search(r"Votre vente Modifier Je vends moi-même ici : cochée", vs)
        if not bloc:
            stop('%s : bloc « Votre vente » du récapitulatif introuvable' % e['chemin'])
        else:
            dd(e, 'Votre vente Modifier Je vends moi-même ici : cochée')
        da(e, 'Votre mot de passe')
        da(e, "Redonnez votre mot de passe pour créer l'établissement.")
        e['ce_qui_change'].append("Frise : ôter l'étape « Votre vente · Vous vendez ici » ; « Récapitulatif » devient l'étape 3 ; « Étape 4 sur 4 » devient « Étape 3 sur 3 » (aux deux endroits). Récapitulatif : ôter le bloc « Votre vente » (titre, « Modifier », « Je vends moi-même ici : cochée »). Ajouter juste avant « Créer » le champ « Votre mot de passe * » avec l'aide « Redonnez votre mot de passe pour créer l'établissement. » : le mot de passe de la création, qui n'était qu'à l'étape retirée, passe au récapitulatif (questions.md Q22).")
        raison(e, R_FRISE_CRE)
        e['ligne_changee_proposee'].append(LIGNE['frise_cre'])
        return True
    return False


FRISE_INS = re.compile(r"((?:1 )?Activité (?:2 )?Entreprise (?:3 )?Propriétaire (?:4 )?Établissements) (?:5 )?Votre vente 6 Confirmation Étape ([1-6]) sur 6")


def frise_inscription(e, vs):
    m = FRISE_INS.search(vs)
    if not m:
        return False
    k = int(m.group(2))
    k2 = 5 if k == 6 else k
    nouvelle = '%s 5 Confirmation Étape %d sur 5' % (m.group(1), k2)
    dd(e, 'Votre vente')
    dd(e, 'Étape %d sur 6' % k)
    da(e, nouvelle)
    e['ce_qui_change'].append("Frise de l'inscription : ôter l'étape « Votre vente » ; « Confirmation » devient l'étape 5 ; « Étape %d sur 6 » devient « Étape %d sur 5 ». Les étapes faites restent sans numéro, comme aujourd'hui ; la frise attendue se lit « %s »." % (k, k2, nouvelle))
    raison(e, R_FRISE_INS)
    e['ligne_changee_proposee'].append(LIGNE['frise_ins'])
    if k == 6:
        b = re.search(r"Votre vente (\S+(?: \S+){0,4}) « Je vends moi-même ici » cochée ; décochée à la (\S+(?: \S+){0,4}) Modifier", vs)
        if not b:
            stop('%s : bloc « Votre vente » de la confirmation introuvable' % e['chemin'])
        else:
            dd(e, '« Je vends moi-même ici » cochée')
            dd(e, 'décochée à la Cave du Quai')
            e['ce_qui_change'].append("Confirmation : ôter le bloc « Votre vente » du récapitulatif (titre, « « Je vends moi-même ici » cochée ; décochée à la … » et son « Modifier ») ; les autres blocs gardent leur « Modifier ».")
    return True


# ------------------------------------------------------------------ pages à la main
def a_la_main(e, c, s, vs, bt):
    b = c.split('/')[-1]
    fait = False
    if re.search(r'-T[12567]-transmission', b):
        if 'dans chacun de ses établissements, sauf celui de vendre' not in vs:
            stop('%s : « sauf celui de vendre » introuvable' % c)
        dd(e, 'sauf celui de vendre')
        dd(e, 'Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez.')
        da(e, 'dans chacun de ses établissements, vente comprise')
        e['ce_qui_change'].append("Texte : « vous aurez tous les droits dans la société et dans chacun de ses établissements, sauf celui de vendre, et votre adresse … » devient « … dans chacun de ses établissements, vente comprise, et votre adresse … » ; la phrase « Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez. » s'ôte ; la phrase sur l'ancien propriétaire (« sauf celles de vente ») reste.")
        raison(e, R_TRANS)
        e['ligne_changee_proposee'].append(LIGNE['trans'])
        if '-T7-' in b:
            t7 = 'une caisse personnelle de S. Haddad est encore ouverte'
            if t7 not in vs:
                stop('%s : phrase de la caisse ouverte introuvable' % c)
            dd(e, t7)
            da(e, 'une caisse personnelle de S. Haddad, avec des ventes du jour, est encore ouverte')
            e['ce_qui_change'].append("Message : « une caisse personnelle de S. Haddad est encore ouverte » devient « une caisse personnelle de S. Haddad, avec des ventes du jour, est encore ouverte » : une caisse vide se fermerait d'elle-même et ne retiendrait rien (questions.md Q9).")
            e['ligne_changee_proposee'].append("Changé · la caisse qui retient la propriété porte des ventes du jour : une caisse vide se ferme d'elle-même et ne retient pas le passage (caisse-et-clotures.md l. 40 ; comptes-et-equipe.md l. 103).")
        fait = True
    if '-T3-transmission' in b:
        for t in ['Cochez « Je vends moi-même ici »', 'elle se décoche à chaque transmission', 'Voir les établissements']:
            if t not in vs:
                stop('%s : « %s » introuvable' % (c, t))
            dd(e, t)
        da(e, 'À faire en tant que propriétaire Signez les attestations à la main')
        e['ce_qui_change'].append("« À faire en tant que propriétaire » : ôter l'entrée « Cochez « Je vends moi-même ici » » (son texte « Dans chaque établissement où vous vendez : elle se décoche à chaque transmission. » et son lien « Voir les établissements ») ; « Signez les attestations à la main » devient la première entrée.")
        raison(e, "comptes-et-equipe.md l. 103 (le nouveau propriétaire vend d'office dans chaque établissement, sans rien cocher)")
        e['ligne_changee_proposee'].append("Changé · « À faire » n'a plus d'entrée pour la case de vente : le nouveau propriétaire vend d'office dans chaque établissement, sans rien cocher (comptes-et-equipe.md l. 103).")
        fait = True
    if 'N4.13' in b:
        t = 'chaque « Je vends moi-même ici » se décoche alors'
        if t not in vs:
            stop('%s : phrase de la case introuvable' % c)
        dd(e, t)
        da(e, "La proposition attend que toutes vos caisses personnelles soient fermées ; une caisse vide se ferme d'elle-même.")
        e['bande_doit_disparaitre'].append({'texte': 'chaque « Je vends moi-même ici » se décochant au passage', 'consigne': "récrire la ligne « Ajout » : « la proposition attend que les caisses personnelles du propriétaire qui portent une vente, un encaissement ou un mouvement d'espèces soient fermées, une caisse vide se fermant d'elle-même avec la mention « fermée automatiquement » (comptes-et-equipe.md l. 103 ; caisse-et-clotures.md l. 40) »"})
        e['bande_doit_apparaitre'].append({'texte': 'fermée automatiquement'})
        e['ce_qui_change'].append("Fenêtre : « La proposition attend que toutes vos caisses personnelles soient fermées ; chaque « Je vends moi-même ici » se décoche alors. » devient « La proposition attend que toutes vos caisses personnelles soient fermées ; une caisse vide se ferme d'elle-même. » Bande : la ligne « Ajout » qui disait la case se récrit (voir bande_doit_disparaitre) ; la ligne sur l'ancien propriétaire (« sauf celles de vente ») reste.")
        raison(e, R_TRANS)
        e['ligne_changee_proposee'].append("Changé · la proposition n'attend que les caisses personnelles qui portent une vente, un encaissement ou un mouvement d'espèces ; le nouveau propriétaire vend d'office et garde la caisse qu'il avait ouverte (comptes-et-equipe.md l. 103 ; caisse-et-clotures.md l. 40).")
        fait = True
    if '/REF-1-' in c or '/REF-2-' in c or '/REF-6-' in c:
        e['bande_doit_disparaitre'].append({'texte': 'ne vend que dans les établissements où il a coché', 'consigne': "la ligne « Règle · comptes-et-equipe.md l. 32 » se récrit : « Règle · comptes-et-equipe.md l. 32 et l. 33 : « il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, vente comprise » ; « dans chaque établissement de sa société, hors d'un établissement d'un cabinet, il a d'office, sans case ni geste, les autorisations de vente … et une caisse personnelle » »"})
        e['bande_doit_apparaitre'].append({'texte': 'vente comprise'})
        e['ce_qui_change'].append("Bande : la citation de comptes-et-equipe.md l. 32 se récrit selon la règle actuelle (l. 32 et l. 33), sans la case.")
        raison(e, "comptes-et-equipe.md l. 32 et l. 33")
        e['ligne_changee_proposee'].append("Changé · la règle citée est celle d'aujourd'hui : le propriétaire a tous les droits, vente comprise, et vend d'office dans chaque établissement (comptes-et-equipe.md l. 32 et l. 33).")
        if '/REF-6-' in c:
            e['bande_doit_disparaitre'].append({'texte': "Règle · comptes-et-equipe.md l. 34 : « Dans un établissement où elle n'est pas cochée", 'consigne': "la ligne s'efface : cette règle n'existe plus (comptes-et-equipe.md l. 34 parle aujourd'hui de l'établissement d'un cabinet)"})
            e['bande_doit_disparaitre'].append({'texte': "S. Haddad n'a « Je vends moi-même ici » dans aucun établissement de la base.", 'consigne': "la fin de la ligne « Données fixes » s'ôte ; elle garde « Montreuil · Croix-de-Chavaux (MTR) avec les activités « Revente d'articles » et « Objets d'occasion » (donnees-fixes-des-images.md) »"})
            t = "S. Haddad n'a coché « Je vends moi-même ici » dans aucun établissement de SAS Mobile Express : le menu n'a donc jamais « Caisse »."
            if t not in vs:
                stop('%s : phrase du menu sans « Caisse » introuvable' % c)
            dd(e, t)
            da(e, "S. Haddad vend d'office dans chaque établissement de SAS Mobile Express : le menu a « Caisse » en tête de « Ventes ».")
            e['ce_qui_change'].append("Texte « À quoi sert cette page » : la phrase sur la case devient « S. Haddad vend d'office dans chaque établissement de SAS Mobile Express : le menu a « Caisse » en tête de « Ventes ». »")
        fait = True
    if re.search(r'E11\.1-tableau-de-bord-du-proprietaire|E12\.6-a-faire-depots|E23\.9-a-faire-etablissement-proprietaire|F26\.20-menu-du-compte-panneau-proprietaire', b):
        m = re.search(r"(\S+) Nouveau devis Facture d'achat Déconnexion", vs)
        if not m:
            stop('%s : raccourcis introuvables' % c)
        else:
            dd(e, '%s Nouveau devis' % m.group(1))
            da(e, "Caisse Nouvelle facture Nouveau devis Facture d'achat")
            e['ce_qui_change'].append("Raccourcis du tableau de bord : ajouter « Caisse » et « Nouvelle facture » avant « Nouveau devis » et « Facture d'achat », comme au tableau de bord d'un responsable (modèle images-module-1d/images-module-07-E7.9-a-faire-rendre-ce-qui-a-ete-recu.html).")
            raison(e, "tableau-de-bord.md l. 26 (les raccourcis que permettent les droits de la personne)")
            e['ligne_changee_proposee'].append("Changé · raccourcis « Caisse » et « Nouvelle facture » : le propriétaire vend d'office dans chaque établissement (tableau-de-bord.md l. 26 ; comptes-et-equipe.md l. 33).")
        if 'E11.1' in b:
            e['bande_doit_disparaitre'].append({'texte': 'qui y vend lui-même', 'consigne': "alléger : « vu par S. Haddad, propriétaire (001) » ; le reste de la ligne « Ajout · E11.1 » ne change pas"})
        fait = True
    if 'N9.8-ecran-rr' in b:
        if 'Rénovation Nouvelle facture Nouveau devis' not in vs:
            stop('%s : raccourcis introuvables' % c)
        dd(e, 'Rénovation Nouvelle facture')
        da(e, "Caisse Nouvelle facture Nouveau devis Facture d'achat")
        e['bande_doit_disparaitre'].append({'texte': 'le propriétaire ne voit pas « Caisse »', 'consigne': "la ligne « Ajout · le propriétaire ne voit pas « Caisse » … » s'efface"})
        e['ce_qui_change'].append("Raccourcis : ajouter « Caisse » avant « Nouvelle facture ». Bande : la ligne qui disait que le propriétaire ne voit pas « Caisse » s'efface.")
        raison(e, "tableau-de-bord.md l. 26")
        e['ligne_changee_proposee'].append("Changé · raccourci « Caisse » et entrée « Caisse » du menu : le propriétaire vend d'office dans chaque établissement (tableau-de-bord.md l. 26 ; comptes-et-equipe.md l. 33).")
        fait = True
    if 'N6.10-caisses' in b:
        dd(e, "Les caisses Fermer la caisse d'un vendeur")
        da(e, "Fermer ma caisse Fermer la caisse d'un vendeur")
        e['html_doit_contenir'].append("Aucune vente, aucun encaissement ni aucun mouvement d'espèces à fermer.")
        e['bande_doit_disparaitre'].append({'texte': 'pas de « Fermer ma caisse »', 'consigne': "la ligne « Ajout · pas de « Fermer ma caisse » … » se récrit : « Fermer ma caisse » est toujours visible ; grisé, avec sa bulle, puisqu'aucune caisse n'est ouverte au nom de S. Haddad ce jour-là ; « Fermer la caisse d'un vendeur » lui reste (caisse-et-clotures.md l. 18 et l. 40)"})
        e['ce_qui_change'].append("En-tête : ajouter le bouton « Fermer ma caisse », grisé, avant « Fermer la caisse d'un vendeur », avec la bulle « Aucune vente, aucun encaissement ni aucun mouvement d'espèces à fermer. » (modèle images-module-1d/images-module-06-E6.6-releves-aucune-caisse.html ; questions.md Q31).")
        e['modele'] = 'images-module-1d/images-module-06-E6.6-releves-aucune-caisse.html'
        raison(e, "caisse-et-clotures.md l. 18 et l. 40")
        e['ligne_changee_proposee'].append("Changé · « Fermer ma caisse » toujours visible, grisé avec sa bulle : aucune caisse n'est ouverte au nom de S. Haddad ce jour-là (caisse-et-clotures.md l. 18 et l. 40).")
        fait = True
    if re.search(r'N6\.10-paiements|N26\.20-paiements', b):
        da(e, 'Nouveau paiement')
        if 'N6.10' in b:
            e['bande_doit_disparaitre'].append({'texte': '(comptes-et-equipe.md l. 32 et l. 34)', 'consigne': "dans la ligne « Nouvel écran · Paiements de l'établissement vus par S. Haddad », la citation devient « (comptes-et-equipe.md l. 32 et l. 33) » : la l. 34 parle aujourd'hui de l'établissement d'un cabinet (questions.md Q29)"})
            e['bande_doit_disparaitre'].append({'texte': 'pas de « Nouveau paiement »', 'consigne': "la ligne « Ajout · pas de « Nouveau paiement » … » se récrit : il enregistre les encaissements et contre-passe un paiement saisi par erreur (comptes-et-equipe.md l. 33 et l. 35 ; paiements-et-avoirs.md l. 31)"})
        else:
            e['bande_doit_disparaitre'].append({'texte': '(comptes-et-equipe.md l. 34 et l. 35 ; paiements-et-avoirs.md)', 'consigne': "dans la ligne « Nouvel écran · Paiements · propriétaire », la citation devient « (comptes-et-equipe.md l. 33 et l. 35 ; paiements-et-avoirs.md l. 31) » : la l. 34 parle aujourd'hui de l'établissement d'un cabinet (questions.md Q29)"})
            e['bande_doit_disparaitre'].append({'texte': '« Nouveau paiement » n\'est pas montré', 'consigne': "la ligne « Ajout · « Nouveau paiement » n'est pas montré … » s'efface ; la contre-passation reste (comptes-et-equipe.md l. 35)"})
        e['ce_qui_change'].append("En-tête : ajouter le bouton « Nouveau paiement » (avec sa touche « N ») avant les chiffres, comme pour H. Perrin (modèle images-module-1d/images-module-06-E6.5-paiements-modes-et-cloture.html) ; la contre-passation reste.")
        e['modele'] = 'images-module-1d/images-module-06-E6.5-paiements-modes-et-cloture.html'
        raison(e, "comptes-et-equipe.md l. 33 ; paiements-et-avoirs.md l. 31")
        e['ligne_changee_proposee'].append("Changé · « Nouveau paiement » : le propriétaire enregistre les encaissements dans chaque établissement (comptes-et-equipe.md l. 33 ; paiements-et-avoirs.md l. 31).")
        fait = True
    if 'N6.10-avoirs' in b:
        e['bande_doit_disparaitre'].append({'texte': "il n'y rembourse rien", 'consigne': "la ligne « Ajout » se récrit : il lit la liste, « Nouvel avoir » lui reste et il rembourse, puisqu'il encaisse (comptes-et-equipe.md l. 33 et l. 35 ; paiements-et-avoirs.md l. 31 et l. 62)"})
        raison(e, "paiements-et-avoirs.md l. 31 et l. 62")
        e['ce_qui_change'].append("Bande : le propriétaire rembourse, puisqu'il encaisse ; la page elle-même ne change que par son menu.")
        e['ligne_changee_proposee'].append("Changé · le propriétaire rembourse un avoir, puisqu'il encaisse dans chaque établissement (paiements-et-avoirs.md l. 31 et l. 62).")
        fait = True
    if 'N6.10-clotures' in b:
        e['bande_doit_disparaitre'].append({'texte': 'sans caisse personnelle à Montreuil', 'consigne': "ôter « , sans caisse personnelle à Montreuil » de la ligne « Ajout » ; le reste de la ligne ne change pas"})
        e['ce_qui_change'].append("Bande : « sans caisse personnelle à Montreuil » s'ôte.")
        fait = True
    if 'N26.20-devis' in b:
        e['bande_doit_disparaitre'].append({'texte': 'que « Je vends moi-même ici » soit cochée ou non', 'consigne': "la ligne devient « Ajout · le propriétaire fait les devis (comptes-et-equipe.md l. 35). »"})
        e['ce_qui_change'].append("Bande : « que « Je vends moi-même ici » soit cochée ou non » s'ôte.")
        fait = True
    if 'N9.12-fiche-gestion-etablissement-bouton-gerer' in b and bande(s):
        if any('activités cochées, « Je vends moi-même ici », gestes' in l for l in bande(s)):
            e['bande_doit_disparaitre'].append({'texte': 'activités cochées, « Je vends moi-même ici », gestes', 'consigne': "la ligne « Nouvel écran » dit « … activités cochées, gestes « Changer de SIRET » … »"})
            e['bande_doit_apparaitre'].append({'texte': 'activités cochées, gestes'})
        fait = True
    return fait


def f610(e, s, vs):
    ref9 = nav(lire('images-module-1d/REF-9-menu-vendeur-panneau-de-montreuil.html'))
    e['who'] = "R. Diallo, vendeur de Montreuil · Croix-de-Chavaux (SAS Mobile Express), sans l'autorisation « Avoirs : créer » (maquette-et-cahier/en-cours/donnees-fixes-des-images.md l. 43 : modèle du vendeur seul, « Avoirs : voir »)"
    e['menu_avant'] = nav(s)
    e['menu_cible'] = ref9
    for t in ['S. Haddad Propriétaire · SAS Mobile Express', 'Contre-passer']:
        if t not in vs:
            stop('F6.10 : « %s » introuvable' % t)
        dd(e, t)
    da(e, 'R. Diallo Vendeur')
    e['bande_doit_disparaitre'].append({'texte': "Le propriétaire qui n'a pas coché « Je vends moi-même ici » ne voit pas « Avoir »", 'consigne': "la ligne « Correction proposée · F6.10 » se récrit : « Changé · F6.10 · le ticket est vu par R. Diallo, vendeur de Montreuil sans l'autorisation « Avoirs : créer » : pas de bouton « Avoir » ; le bouton suit l'autorisation de créer un avoir, jamais le rôle ; le propriétaire, qui fait les avoirs, a toujours « Avoir » (comptes-et-equipe.md l. 33 et l. 35 ; questions.md Q1) »"})
    e['ce_qui_change'] = [
        "Compte qui regarde : R. Diallo, vendeur de Montreuil, au lieu de S. Haddad : en-tête « RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Chavaux » et menu complet de R. Diallo, exactement celui de images-module-1d/REF-9-menu-vendeur-panneau-de-montreuil.html (menu_cible).",
        "Le ticket TK-MTR-2027-008192, créé par R. Diallo, reste le même ; pas de bouton « Avoir » (il n'a pas « Avoirs : créer ») ; l'action « Contre-passer » de la ligne de paiement s'ôte (le modèle du vendeur n'a pas « Paiements : contre-passer », images-module-1/B-autorisations-vendeur.html) ; « Télécharger le PDF » et « Envoyer par e-mail » restent (« Factures : envoyer et relancer »).",
        "Bande : la ligne « Correction proposée · F6.10 » se récrit (voir bande_doit_disparaitre).",
    ]
    e['raison'] = "comptes-et-equipe.md l. 33 et l. 35 (le propriétaire fait les avoirs : la page ne le vise plus) ; questions.md Q1 et Q23 (décisions de Claude, option recommandée : l'écran se redessine pour un vendeur sans « Avoirs : créer »)"
    e['modele'] = 'images-module-1d/REF-9-menu-vendeur-panneau-de-montreuil.html'
    e['ligne_changee_proposee'] = ["Changé · F6.10 · ticket vu par R. Diallo, vendeur sans l'autorisation de créer un avoir : pas de bouton « Avoir » ni « Contre-passer » ; le bouton suit l'autorisation, jamais le rôle (comptes-et-equipe.md l. 33 et l. 35)."]


INDEX = {
    'images-module-06/index.html': {
        'dd': ["Le propriétaire qui n'a pas coché « Je vends moi-même ici » ne voit pas « Avoir »", 'propriétaire, sans « Fermer ma caisse »', 'propriétaire, sans « Nouveau paiement »'],
        'da': ["vendeur sans l'autorisation de créer un avoir", "« Fermer ma caisse » grisé", 'propriétaire, avec « Nouveau paiement »'],
        'cqc': ["Légende de F6.10 : « R. Diallo, vendeur sans l'autorisation de créer un avoir, ne voit pas « Avoir » : le bouton suit l'autorisation de créer un avoir, non le rôle. »",
                "Légende de N6.10-caisses : « … ouverts par S. Haddad, propriétaire, avec « Fermer ma caisse » grisé (aucune caisse ouverte à son nom ce jour-là). »",
                "Légende de N6.10-paiements : « … ouverte par S. Haddad, propriétaire, avec « Nouveau paiement ». »"],
        'raison': "comptes-et-equipe.md l. 33 et l. 35 ; caisse-et-clotures.md l. 40 ; questions.md Q1",
    },
    'images-module-09/index.html': {
        'dd': ['activités cochées, « Je vends moi-même ici », gestes'],
        'da': ['activités cochées, gestes'],
        'cqc': ["Légende de N9.12 : ôter « « Je vends moi-même ici », » de la liste de ce que montre la fiche de gestion."],
        'raison': "comptes-et-equipe.md l. 33",
    },
    'images-module-1/index.html': {
        'dd': ['Cocher « Je vends moi-même ici »', 'Refus · décocher « Je vends moi-même ici », caisse ouverte', 'Refus · mauvais mot de passe', 'étape 3, Votre vente',
               'étape 4, Récapitulatif', 'étapes 3 et 4', 'sa carte et « Je vends moi-même ici » (décochée), puis', "et « Votre vente » en lecture, avec le lien vers l'équipe", 'ni « Votre vente »',
               'Le propriétaire coche pour lui-même « Je vends moi-même ici » dans le nouvel établissement', 'La fenêtre ouverte depuis la carte du propriétaire : ce que la case ouvre',
               'Le propriétaire vend à Lyon et sa caisse personnelle est ouverte depuis 08:30 : la case ne se décoche pas.'],
        'da': ['étape 3, Récapitulatif', 'sa carte, puis M. Joseph'],
        'cqc': ["Ôter du sommaire et de la galerie les fiches A-creation-etape-3 (« Créer un établissement · étape 3, Votre vente »), B-cocher-je-vends (« Cocher « Je vends moi-même ici » »), C1-refus-caisse-ouverte et C2-refus-mot-de-passe, avec leurs liens (#ancre et page) et leurs quatre images.",
                "« Créer un établissement · étape 4, Récapitulatif » devient « Créer un établissement · étape 3, Récapitulatif » (sommaire et fiche) ; le titre de groupe « Temps 2 · création, étapes 3 et 4, et territoires » devient « Temps 2 · création, étape 3, et territoires ».",
                "Légende de B-equipe : « Lyon · Les Halles, vue par le propriétaire : sa carte, puis M. Joseph, D. Roux et A. Vidal ; menu « ⋯ » de D. Roux ouvert. »",
                "Légende de A-modification : ôter « , et « Votre vente » en lecture, avec le lien vers l'équipe » ; légende du refus d'autorisation : « … sans « Établissement principal ». »",
                "Si le groupe « Temps 2 · refus » ne garde plus de fiche après C1 et C2, il garde les autres refus (« décocher une activité utilisée », « Objets d'occasion » sans « Revente d'articles », …) : seules les deux fiches s'ôtent."],
        'raison': "comptes-et-equipe.md l. 33 ; questions.md Q10, Q18 et Q26",
    },
    'images-module-1b/index.html': {
        'dd': ['A-creation-etape-1 A-creation-etape-3 A-creation-etape-4'],
        'da': ['A-creation-etape-1 A-creation-etape-4'],
        'cqc': ["Ôter le lien « A-creation-etape-3 » (vers ../images-remises-p1-p2/A-creation-etape-3.html, écran retiré) de la liste des pages corrigées."],
        'raison': "comptes-et-equipe.md l. 33 ; questions.md Q10",
    },
    'images-module-2/index.html': {
        'dd': ['Le lien · étape 5, « Je vends moi-même ici »', 'Le lien · étape 5, mot de passe incorrect', 'Le lien · étape 6', 'cocher « Je vends moi-même ici » là où il vend',
               'Pour chaque établissement choisi, la case « Je vends moi-même ici » (cochée au siège, décochée à la Cave)'],
        'da': ['Le lien · étape 5, la confirmation', "ce qu'il lui reste à faire : signer les attestations à la main"],
        'cqc': ["Ôter du sommaire et de la galerie les fiches L2-lien-vente et L2-lien-vente-mot-de-passe, avec leurs liens et leurs quatre images.",
                "« Le lien · étape 6, … » devient « Le lien · étape 5, … » pour les trois fiches de la confirmation (la confirmation, la case « définitif » non cochée, trop de courriers), au sommaire et dans la galerie.",
                "Légende de T3 : « … l'espace du nouveau propriétaire et ce qu'il lui reste à faire : signer les attestations à la main. »"],
        'raison': "comptes-et-equipe.md l. 31, l. 33 et l. 103 ; questions.md Q10 et Q26",
    },
}

RETIRES = {
    'W29b': ['images-module-2/L2-lien-vente.html', 'images-module-2/L2-lien-vente-mot-de-passe.html'],
    'W29c': ['images-module-1/A-creation-etape-3.html', 'images-module-1d/images-module-1-A-creation-etape-3.html', 'images-module-1d/images-remises-p1-p2-A-creation-etape-3.html', 'images-remises-p1-p2/A-creation-etape-3.html'],
    'W29d': ['images-module-1/B-cocher-je-vends.html', 'images-module-1d/images-remises-p1-p2-B-cocher-je-vends.html', 'images-remises-p1-p2/B-cocher-je-vends.html',
             'images-module-1/C1-refus-caisse-ouverte.html', 'images-module-1d/images-remises-p1-p2-C1-refus-caisse-ouverte.html', 'images-remises-p1-p2/C1-refus-caisse-ouverte.html',
             'images-module-1/C2-refus-mot-de-passe.html', 'images-module-1d/images-remises-p1-p2-C2-refus-mot-de-passe.html', 'images-remises-p1-p2/C2-refus-mot-de-passe.html'],
    'W29i': ['images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html'],
}
RAISON_RETRAIT = {
    'A-creation-etape-3': "étape « Votre vente » de la création, qui disparaît (comptes-et-equipe.md l. 33)",
    'B-cocher-je-vends': "fenêtre « Cocher « Je vends moi-même ici » », geste qui disparaît (comptes-et-equipe.md l. 33)",
    'C1-refus-caisse-ouverte': "refus du décochage de la case, qui disparaît (comptes-et-equipe.md l. 33)",
    'C2-refus-mot-de-passe': "refus du mot de passe redonné pour la case, qui disparaît (comptes-et-equipe.md l. 33)",
    'L2-lien-vente': "étape « Votre vente » de la page du lien d'inscription, qui disparaît (comptes-et-equipe.md l. 31 et l. 33)",
    'L2-lien-vente-mot-de-passe': "refus du mot de passe de l'étape « Votre vente », qui disparaît (comptes-et-equipe.md l. 31 et l. 33)",
    'N22.3-creer-un-jeton-proprietaire-sans-vente': "API publique refusée (api-et-webhooks.md l. 16) et propriétaire « sans vente » qui n'existe plus (comptes-et-equipe.md l. 33)",
}
BOUTONS_OTES = {
    'W29b': [{'partie': '2', 'page': p, 'libelle': 'Modifier', 'index_avant': 3, 'raison': "« Modifier » du bloc « Votre vente » de la confirmation, qui s'ôte avec le bloc (questions.md Q10)"} for p in ('L3-lien-case-non-cochee', 'L3-lien-confirmation', 'L3-lien-trop-de-courriers')]
    + [{'partie': '2b', 'page': 'L3-lien-adresse-introuvable', 'libelle': 'Modifier', 'index_avant': 3, 'raison': "« Modifier » du bloc « Votre vente » de la confirmation, qui s'ôte avec le bloc (questions.md Q10)"}],
    'W29c': [{'partie': '1', 'page': 'A-creation-etape-4', 'libelle': 'Modifier', 'index_avant': 29, 'raison': "« Modifier » du bloc « Votre vente » du récapitulatif, qui s'ôte avec le bloc (questions.md Q10)"}],
    'W29d': [{'partie': '1', 'page': 'B-equipe', 'libelle': '(interrupteur « Je vends moi-même ici »)', 'index_avant': 32, 'raison': "l'interrupteur de la carte du propriétaire, qui menait à B-cocher-je-vends, s'ôte (questions.md Q10)"}],
}


def depart_de(viv):
    b = viv.split('/')[-1]
    out = []
    for d in ('images-module-1c', 'images-module-1d'):
        for cand in ('depart-' + b, 'depart-' + viv.split('/')[0] + '-' + b):
            if os.path.isfile(EC + d + '/' + cand):
                out.append(d + '/' + cand)
    if viv.startswith('images-module-1d/') or viv.startswith('images-module-1c/'):
        for d in ('images-module-1c', 'images-module-1d'):
            cand = d + '/depart-' + b
            if os.path.isfile(EC + cand) and cand not in out:
                out.append(cand)
    return sorted(set(out))


# ------------------------------------------------------------------ construction
lots = {k: [] for k in OBJETS}
exclus = {k: [] for k in OBJETS}
compte = 0
for viv, row in sorted(PAR_VIV.items()):
    lot = lot_de(viv)
    for c in [viv] + liste(row['variantes_a_corriger']):
        compte += 1
        s = lire(c)
        vs = visible(sans_nav(s))
        e = entree_base(c, viv, row, '')
        e['bande_a_creer'] = (not c.endswith('/index.html')) and not bande(s)
        if c.endswith('/index.html'):
            ix = INDEX[c]
            for t in ix['dd']:
                if t not in visible(s):
                    stop('%s : « %s » introuvable' % (c, t))
                dd(e, t)
            for t in ix['da']:
                da(e, t)
            e['ce_qui_change'] = ix['cqc']
            e['raison'] = ix['raison']
            e['ligne_changee_proposee'] = []
        elif 'F6.10-fiche-ticket' in c:
            f610(e, s, vs)
        else:
            famille_menu(e, s, row)
            famille_bande_caisse(e, s)
            carte_equipe(e, vs)
            carte_modification(e, vs)
            bloc_creation(e, vs, c)
            frise_creation(e, vs)
            frise_inscription(e, vs)
            a_la_main(e, c, s, vs, texte_bande(s))
        # attributs qui disent la case
        for nom_attr, val in re.findall(r'\s([\w:-]+)="([^"]*moi-m(?:ê|&ecirc;|&#234;)me ici[^"]*)"', s):
            e['attributs_a_corriger'].append({'attribut': nom_attr, 'valeur': n(html.unescape(val))[:220], 'consigne': "l'attribut s'ôte avec l'élément qui le porte, ou se récrit sans la case"})
        if e['bande_a_creer']:
            e['ce_qui_change'].append("La page n'a pas de bande : en créer une (<aside class=\"annotation\">) avec la ligne « Changé » proposée.")
        lots[lot].append(e)

# ------------------------------------------------------------------ vérification de chaque consigne sur sa page
for lot, es in lots.items():
    for e in es:
        s = lire(e['chemin'])
        v = visible(s)
        bt = texte_bande(s)
        if not e['ce_qui_change']:
            stop('%s : aucune consigne' % e['chemin'])
        for x in e['doit_disparaitre']:
            if x['texte'] not in v:
                stop('%s : « %s » (doit disparaître) n’est pas sur la page' % (e['chemin'], x['texte']))
        for x in e['doit_apparaitre']:
            if x['texte'] in v:
                stop('%s : « %s » (doit apparaître) est déjà sur la page' % (e['chemin'], x['texte']))
        for x in e['bande_doit_disparaitre']:
            if n(x['texte']) not in bt:
                stop('%s : « %s » n’est pas dans la bande' % (e['chemin'], x['texte']))
        for x in e['bande_doit_apparaitre']:
            if n(x['texte']) in bt:
                stop('%s : « %s » est déjà dans la bande' % (e['chemin'], x['texte']))
        for t in e['html_doit_contenir']:
            if n(t) in n(html.unescape(s)).replace('\u2019', "'"):
                stop('%s : « %s » est déjà dans le HTML' % (e['chemin'], t))
        if 'menu_cible' in e and e['menu_cible'] == nav(s):
            stop('%s : menu cible égal au menu actuel' % e['chemin'])
        # toute mention de la case est visée
        nv = v.count('moi-même ici')
        vis_vises = sum(1 for x in e['doit_disparaitre'] if 'moi-même ici' in x['texte'])
        if nv and not vis_vises:
            stop('%s : la case est dans le texte visible sans consigne' % e['chemin'])
        for ligne in bande(s):
            if 'moi-même ici' in ligne and not any(n(x['texte']) in n(ligne) for x in e['bande_doit_disparaitre']):
                stop('%s : ligne de bande qui dit la case, sans consigne : %s' % (e['chemin'], ligne[:120]))
        if not e['raison'] and e['sorte'] != 'index' and e['ligne_changee_proposee']:
            stop('%s : pas de raison' % e['chemin'])
        if not re.search(r'[\w-]+\.md l\. \d+', e['raison']):
            stop('%s : la raison ne cite aucune ligne de règle' % e['chemin'])

if ERREURS:
    print('\n'.join(ERREURS))
    print('ARRÊT : %d consigne(s) impossible(s) ; aucun lot écrit.' % len(ERREURS))
    sys.exit(1)

# ------------------------------------------------------------------ figées et départs
tous = {e['chemin'] for es in lots.values() for e in es}
for lot, es in lots.items():
    for e in es:
        if e['sorte'] in ('page vivante', 'index'):
            for fg in e['figees']:
                exclus[lot].append({'chemin': fg, 'raison': "variante figée de %s (texte visible différent de la page vivante) : ne se touche pas" % e['chemin']})
            for dp in depart_de(e['chemin']):
                if dp not in tous:
                    exclus[lot].append({'chemin': dp, 'raison': 'copie « depart-… » : jamais touchée'})

# ------------------------------------------------------------------ écriture
for lot, es in lots.items():
    es.sort(key=lambda e: (e['variante_de'] or e['chemin'], e['sorte'] != 'page vivante' and e['sorte'] != 'index', e['chemin']))
    for i, e in enumerate(es, 1):
        e['id'] = '%s-C%d' % (lot, i)
    vivantes = [e for e in es if e['sorte'] in ('page vivante', 'index')]
    d = {
        'lot': lot,
        'objet': OBJETS[lot],
        'vague': 'A',
        'apres_le_lot': "W26 (commit de la maquette 9e5a6807) ; règles de W29 au commit 84734c3d. Chaque page se dessine une seule fois, avec tous les changements qui la touchent (travail/ecrans-vagues/vague-a.md).",
        'copies_avant': 'travail/W29-proprietaire-vend/avant/%s/' % lot,
        'regle_des_pages_vivantes': "Quand une page a une copie dans images-module-1d ou images-module-1c, la page vivante est la copie 1d, sinon la copie 1c ; une autre variante ne se corrige que si son texte visible est le même que celui de la page vivante (elle a alors sa propre entrée, « variante à corriger ») ; sinon elle est figée et ne se touche pas (champ « figees » et « exclus »). Une copie « depart-… » ne se touche jamais.",
        'consignes_communes': [
            "Avant de toucher une page, la copier telle quelle dans etude-w20/<copies_avant>/<chemin avec / remplacé par __>.",
            "Aucune mention « Je vends moi-même ici » ne reste sur la page, ni dans son texte, ni dans sa bande, ni dans un attribut (bulle, aria-label, title).",
            "La bande reçoit une nouvelle ligne « Changé » qui cite une des règles de la raison de l'entrée ; ligne proposée dans ligne_changee_proposee (elle ne cite jamais la case par son nom).",
            "menu_cible est le menu attendu après le dessin, entrée par entrée (« #… » : titre de groupe) ; le pied « Règles fiscales … » n'y est pas compté.",
            "Les textes de doit_disparaitre et doit_apparaitre se lisent dans le texte visible de la page (bande, scripts et styles ôtés) ; html_doit_contenir dans le HTML entier (bulle).",
            "Chaque page changée se recapture : quatre images webp (clair et sombre, 1280 et 390), plus récentes que la page ; une page index n'a ni bande ni image.",
            "Ne jamais écrire « magasin » ; aucune citation de règle ni de question hors de la bande.",
        ],
        'nombres': {'pages_vivantes': len(vivantes), 'variantes_a_corriger': len(es) - len(vivantes), 'entrees': len(es),
                    'variantes_figees': sum(len(e['figees']) for e in vivantes)},
        'ecrans': [],
        'pages_a_corriger': es,
        'pages_a_retirer': [{'chemin': p, 'images': [p[:-5] + '-' + v + '.webp' for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390')],
                             'raison': RAISON_RETRAIT[next(k for k in RAISON_RETRAIT if k in p)] + ' ; questions.md Q18 pour les variantes que le lot ne cite pas',
                             'qui': 'le coordinateur, après le dessin du lot (le dessinateur ne retire rien)'} for p in RETIRES.get(lot, [])],
        'boutons_otes': BOUTONS_OTES.get(lot, []),
        'liens': 'lots/W29-liens.json (cibles des liens qui menaient aux pages retirées)' if lot in RETIRES else None,
        'exclus': exclus[lot],
    }
    if d['liens'] is None:
        del d['liens']
    json.dump(d, open(LOTS + lot + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('%s : %d pages vivantes, %d variantes, %d figées, %d retraits, %d exclus' % (lot, d['nombres']['pages_vivantes'], d['nombres']['variantes_a_corriger'], d['nombres']['variantes_figees'], len(d['pages_a_retirer']), len(d['exclus'])))
print('entrées :', compte)
