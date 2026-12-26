"""Vague B : liens posés à la main (écrans nouveaux et boutons nouveaux ou changés des pages d'avant), marqués « vagueB » dans
w20.json et decisions.json. Idempotent. Usage : python3 -I liens_wb.py [--ecrire]"""
import json
import os
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
MOT = R + 'maquette-cliquable/moteur/'
I = R + 'etude-w20/travail/vague-b-dessin/integration/'
sys.path.insert(0, MOT)
sys.path.insert(0, I)
import decisions  # noqa: E402
from commun import autre_exemple, meme_compte, norm  # noqa: E402
from galeries_wb import ecrans_nouveaux  # noqa: E402

AFF = 'affichage'


def A(texte):
    return ('a_dessiner', texte)


def X(cible):
    """lien « au plus proche » : l'état dessiné le plus proche."""
    return ('proche', cible)


FEN = '24:N24.10-changer-votre-formule-fenetre'
BAISSE = '24:N24.1-abonnement-baisse-a-venir'
ACTIF = '24:N24.1-abonnement-actif'
FORFAIT = '24:N24.1-abonnement-forfait-seul'
AV80 = '24:N24.1-abonnement-place-a-80'
PLEINE = '24:N24.1-abonnement-place-au-dela'
PIECE = A('Fenêtre « La pièce » d’une charge (pièce jointe affichée)')

# (page « partie:page », index, libellé attendu (début), décision, raison)
T = []


def t(page, index, libelle, cible, raison):
    T.append((page, index, libelle, cible, raison))


# --- les liens de lots/WB-liens.json qui ont un geste juste sur leur page de départ
P = '24:N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du'
t(P, 27, 'Télécharger le PDF', '24:N24.6-avoir-d-une-commission-remboursee', 'PDF de la ligne « Avoir d’une commission remboursée »')
t(P, 28, 'Télécharger le PDF', '24:N24.6-facture-des-commissions', 'PDF de la ligne « Commissions de novembre 2027 »')
t('25:N25.16-vue-du-mois', 22, 'Commissions', '25:N25.16-commissions-totaux-du-mois', 'onglet « Commissions »')
t('25:N25.16-vue-du-mois', 24, 'Ouvrir', X('25:N25.16-facture-de-piliqi'), 'facture des commissions, comme les autres lignes')
t('25:N25.16-avoir-de-piliqi', 19, 'Avoir d’une commission', '25:N25.16-avoir-d-une-commission-remboursee', 'motif « Avoir d’une commission remboursée »')
# --- autres boutons nouveaux ou renommés des pages d'avant
for p in ('24:N24.1-abonnement-a-l-annee', '24:N24.1-abonnement-annee-qui-se-renouvelle'):
    t(p, 23, 'Prendre plus de factures', '24:N24.10-prendre-plus-de-factures-a-l-annee', 'la fenêtre des factures en plus, à l’année')
t('24:N24.10-changer-votre-formule-sous-la-complete', 31, 'Retirer « Devis en ligne »', BAISSE, 'le retrait confirmé prend effet plus tard : « baisse à venir »')
t('11:N11.1-tenue-sortie-du-micro', 19, 'Ajouter cette fonction', X(FEN), 'la fenêtre « Changer vos fonctions et vos options »')
for p, i in (('24:N24.14-a-faire-cabinet-attend-votre-lien', 17), ('24:N24.14-refuser-l-invitation-fenetre', 17),
             ('24:N24.14-changer-votre-formule-prendre-la-complete', 17)):
    t(p, i, 'Abonnement', ('menu', None), 'entrée de menu : reliée par relier.py')

# --- écrans nouveaux
for p in ('24:N24.1-abonnement-fonction-ajoutee', '24:N24.1-abonnement-place-au-dela'):
    t(p, 23, 'Ajouter « Stockage »', X(FEN), '« Stockage » s’ajoute dans la fenêtre des fonctions et options')
t('24:N24.1-abonnement-place-a-80', 22, 'Ajouter « Stockage »', X(FEN), '« Stockage » s’ajoute dans la fenêtre des fonctions et options')
p = '24:N24.1-abonnement-place-a-80'
t(p, 24, 'Changer vos fonctions', FEN, 'société payée chaque mois : comme la page « Abonnement » active')
t(p, 25, 'Passer à l’année', '24:N24.13-passer-a-l-annee-fenetre', 'comme la page « Abonnement » active')
t(p, 26, 'Changer', '24:N24.3-fenetre-prelevement-sepa', 'comme la page « Abonnement » active')
t(p, 28, 'Résilier l’abonnement', '24:N24.4-resilier-fenetre', 'comme la page « Abonnement » active')
p = '24:N24.10-changer-vos-fonctions-plafond-atteint'
t(p, 25, 'Fermer', X(ACTIF), 'fermer la fenêtre : la page « Abonnement »')
t(p, 27, 'Annuler', X(ACTIF), 'fermer la fenêtre : la page « Abonnement »')
p = '24:N24.10-changer-vos-fonctions-charges-ajoutee'
t(p, 22, 'Fermer', X(ACTIF), 'fermer la fenêtre : la page « Abonnement »')
t(p, 24, 'Annuler', X(ACTIF), 'fermer la fenêtre : la page « Abonnement »')
t(p, 25, 'Enregistrer le changement', '24:N24.1-abonnement-fonction-ajoutee', 'la page « Abonnement » après l’ajout')
p = '24:N24.10-changer-vos-fonctions-comptabilite-grisee'
t(p, 24, 'Fermer', FORFAIT, 'fermer la fenêtre : la page « Abonnement » de la même société')
t(p, 26, 'Annuler', FORFAIT, 'fermer la fenêtre : la page « Abonnement » de la même société')
p = '24:N24.10-ajouter-une-fonction-fenetre'
t(p, 24, 'Fermer', '24:N24.14-demande-de-rattachement-sans-votre-comptable', 'fermer la fenêtre : la demande de rattachement')
t(p, 25, 'Annuler', '24:N24.14-demande-de-rattachement-sans-votre-comptable', 'fermer la fenêtre : la demande de rattachement')
t(p, 26, 'Ajouter « Votre comptable »', '24:N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne', 'la fonction ajoutée, le lien naît')
for nom in ('stockage-place-au-dela', 'votre-comptable'):
    p = '24:N24.10-retirer-' + nom
    t(p, 29, 'Fermer', FEN, 'fermer la confirmation : la fenêtre des fonctions')
    t(p, 30, 'Annuler', FEN, 'fermer la confirmation : la fenêtre des fonctions')
    t(p, 31, 'Retirer «', BAISSE, 'le retrait confirmé prend effet plus tard : « baisse à venir »')
t('24:N24.14-designer-un-cabinet-sans-votre-comptable', 20, 'Ajouter cette fonction', '24:N24.10-ajouter-une-fonction-fenetre', 'la fenêtre « Ajouter « Votre comptable » »')
t('24:N24.14-demande-de-rattachement-sans-votre-comptable', 23, 'Refuser la demande', X('24:N24.14-refuser-l-invitation-fenetre'), 'la fenêtre du refus')
for nom in ('facture-des-commissions', 'facture-complementaire-des-commissions', 'avoir-d-une-commission-remboursee'):
    p = '24:N24.6-' + nom
    t(p, 27, 'Télécharger le PDF', '24:N24.6-avoir-d-une-commission-remboursee', 'comme la liste des factures sous la fenêtre')
    t(p, 28, 'Télécharger le PDF', '24:N24.6-facture-des-commissions', 'comme la liste des factures sous la fenêtre')
t('24:N24.6-facture-des-commissions', 35, 'Télécharger le PDF', AFF, 'téléchargement du PDF affiché')
# « Ajouter « Stockage » » d'un e-mail ou d'une alerte de la place : la page « Abonnement » dans cet état
t('24:EM24.17-email-place-des-documents-a-80', 0, 'Ajouter « Stockage »', AV80, 'le lien de l’e-mail ouvre la page « Abonnement » à 80 %')
t('24:EM24.18-email-place-des-documents-pleine', 0, 'Ajouter « Stockage »', PLEINE, 'le lien de l’e-mail ouvre la page « Abonnement », place pleine')
t('24:C24-a-faire-place-a-80', 21, 'Ajouter « Stockage »', AV80, 'la page « Abonnement » à 80 %')
t('24:W30-alerte-place-pleine-envoi-du-comptable', 21, 'Ajouter « Stockage »', PLEINE, 'la page « Abonnement », place pleine')
t('24:W30-alerte-fin-de-stockage', 30, 'Ajouter « Stockage »', X(PLEINE), 'la page « Abonnement », place au-delà de la place comprise')
t('24:C23b-depot-refuse-place-pleine-espace-de-la-societe', 21, 'Ajouter « Stockage »', PLEINE, 'la page « Abonnement », place pleine')
t('24:C08-fonction-non-prise-proprietaire', 20, 'Ajouter cette fonction', X('24:N24.10-changer-vos-fonctions-charges-ajoutee'), 'la fenêtre où « Charges » s’ajoute')
t('24:C20-charges-apres-retrait', 20, 'Ajouter cette fonction', '24:N24.10-changer-vos-fonctions-charges-ajoutee', 'la fenêtre où « Charges » s’ajoute')
for p, i in (('24:C21-tva-apres-retrait', 20), ('24:C22-comptabilite-apres-retrait', 25)):
    t(p, i, 'Ajouter cette fonction', X(FEN), 'la fenêtre « Changer vos fonctions et vos options »')
p = '24:C10-devis-sans-devis-en-ligne'
t(p, 35, 'Imprimer', AFF, 'impression')
t(p, 37, 'Noter l’acceptation', '07:F7.4-devis-noter-l-acceptation', 'la fenêtre de l’accord noté')
t(p, 38, 'Noter le refus', '07:E7.2-devis-noter-le-refus', 'la fenêtre du refus noté')
t('24:C11-societe-au-forfait-seul', 21, 'Voir la page « Abonnement »', FORFAIT, 'la page « Abonnement » de la même société')
p = '24:C11b-etablissement-au-forfait-seul'
t(p, 33, 'Ouvrir la caisse', A('Caisse de R. Lemoine, Atelier Lemoine'), 'aucune caisse d’un propriétaire n’est dessinée')
t(p, 34, 'Voir le stock bas', A('Atelier Lemoine : « Produits » en stock bas'), 'aucune page ne la montre')
t(p, 35, 'Voir les commandes', A('Atelier Lemoine : liste des commandes'), 'aucune page ne la montre')
t(p, 36, 'Reprendre l’inventaire', A('Atelier Lemoine : inventaire en cours'), 'aucune page ne la montre')
p = '24:C12-autorisations-hors-abonnement'
t(p, 34, 'Créer un compte', X('1:N1-creer-compte-dans-etablissement-role-identifiant'), 'la création d’un compte')
for i in (36, 41):
    t(p, i, 'Suspendre', X('1:N1-suspendre-compte-etablissement-confirmation'), 'la confirmation de la suspension')
for i in (37, 42):
    t(p, i, 'Retirer de l’établissement', A('Retirer un compte de l’établissement : confirmation'), 'aucune page ne la montre')
t(p, 39, 'Nommer responsable', X('1:N1-nommer-responsable-vendeur-ou-observateur-confir'), 'la confirmation de la nomination')
for i, lib in ((46, 'Tout cocher'), (48, 'Voir'), (49, 'Créer'), (50, 'Modifier'), (51, 'Archiver')):
    t(p, i, lib, AFF, 'cases de la grille des autorisations : geste d’affichage')
t('24:C20-charges-apres-retrait', 140, 'Voir la pièce', PIECE, 'comme les autres pièces de la page')
for i in (141, 142, 143, 144, 145):
    t('24:C20-charges-apres-retrait', i, 'Voir la pièce', PIECE, 'aucune page ne la montre')
for i in (21, 22, 23):
    t('24:C21-tva-apres-retrait', i, 'Télécharger', AFF, 'téléchargement')
for i, lib in ((27, 'Grand livre'), (28, 'Balance'), (29, 'Écritures')):
    t('24:C22-comptabilite-apres-retrait', i, lib, AFF, 'téléchargement d’un fichier de l’exercice tenu')
t('24:C27-charge-en-attente-de-sa-piece', 20, 'Déposer la pièce', '24:C23b-depot-refuse-place-pleine-espace-de-la-societe', 'le dépôt, refusé tant que la place est pleine')
t('23:N23.6-fenetre-brancher-case-cochee', 39, 'Continuer vers Stripe', X('23:N23.1-compte-en-attente-de-verification'), 'au retour de Stripe : le compte en attente de vérification')
for i in (20, 21, 22):
    t('25:N25.16-commissions-totaux-du-mois', i, 'Voir la liste', '25:N25.16-commissions-liste-du-mois' if i == 21 else X('25:N25.16-commissions-liste-du-mois'), 'la liste des commissions du mois')
for p in ('25:N25.16-commissions-totaux-du-mois', '25:N25.16-commissions-liste-du-mois'):
    t(p, 18, 'Factures et avoirs', X('25:N25.16-vue-du-mois'), 'onglet « Factures et avoirs »')
    # « À traiter » des pages des commissions (Opérateur B) : la file, onglet « Commissions », que la page des gestes à
    # approuver ne montre pas (décision de Claude, option recommandée)
    t(p, 8, 'À traiter', '25:N25.7-a-traiter-commissions', 'la file à l’onglet « Commissions »')
t('25:N25.16-commissions-liste-du-mois', 20, 'Page suivante', AFF, 'pagination')
t('25:N25.7-a-traiter-commissions', 16, 'Gestes à approuver', '25:N25.7-a-traiter-gestes-a-approuver', 'onglet « Gestes à approuver »')
for i in (22, 23, 24, 25):
    t('25:N25.7-a-traiter-commissions', i, 'Marquer traitée', A('« À traiter », Commissions : après « Marquer traitée »'), 'aucune page ne la montre')

NEUVES = {'%s:%s' % (e['partie'], e['page']) for e in ecrans_nouveaux()}
GARDES_MENU = {(a, b) for a, b, _, _, _ in T}
C = {}


def partie(nn):
    if nn not in C:
        inv, dec = decisions.charger(nn)
        C[nn] = ({p['page']: p for p in inv['pages']}, decisions.fusionner(inv, dec)[0], dec)
    return C[nn]


def entree(page, i, libelle, cible, raison):
    nn, pg = page.split(':', 1)
    pages = partie(nn)[0]
    e = pages[pg]['elements'][i]
    assert norm(e['libelle']).lower().startswith(norm(libelle).lower()), (page, i, libelle, e['libelle'])
    d = {}
    proche = False
    if isinstance(cible, tuple):
        if cible[0] == 'menu':
            d = {'decision': 'hors', 'cible_hors': None}
        elif cible[0] == 'a_dessiner':
            d = {'decision': 'a_dessiner', 'ecran': cible[1]}
        else:
            proche, cible = True, cible[1]
    if not d:
        if cible == AFF:
            d = {'decision': 'affichage'}
        else:
            cn, cp = cible.split(':', 1)
            q = partie(cn)[0][cp]
            if e['zone'] in ('menu', 'entete'):
                assert meme_compte(q['compte'], pages[pg]['compte']), ('menu vers un autre compte', page, i, cible)
            elif q['compte'] and pages[pg]['compte']:
                assert autre_exemple(pages[pg]['compte'], q['compte']) is not None, ('autre côté', page, i, cible)
            d = {'decision': 'page', 'cible': cp} if cn == nn else {'decision': 'hors', 'cible_hors': cible}
            if proche:
                d['au_plus_proche'] = True
    d.update(raison='Vague B : ' + raison, w20='vagueB', page=pg, index=i, libelle=e['libelle'], w16='nouveau')
    return nn, d


def lire(f):
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def reecrire(f, d):
    brut = open(f, encoding='utf-8').read()
    for ind in (1, 2, None, 0, 4):
        for fin in ('', '\n'):
            if json.dumps(json.loads(brut), ensure_ascii=False, indent=ind) + fin == brut:
                open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + fin)
                return
    open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))


def main():
    par = {}
    for page, i, libelle, cible, raison in T:
        nn, d = entree(page, i, libelle, cible, raison)
        par.setdefault(nn, {})[(d['page'], d['index'])] = d
    # menus des écrans nouveaux : reliés par relier.py (même compte), jamais à l'état particulier qu'une page proche proposait
    menus = 0
    for page in sorted(NEUVES):
        nn, pg = page.split(':', 1)
        pages, fin, _ = partie(nn)
        for e in pages[pg]['elements']:
            if e['zone'] == 'menu' and (page, e['i']) not in GARDES_MENU and fin[pg][e['i']]['action'] == 'page':
                par.setdefault(nn, {})[(pg, e['i'])] = {
                    'decision': 'hors', 'cible_hors': None, 'raison': 'Vague B : entrée de menu d’un écran nouveau, reliée par relier.py',
                    'w20': 'vagueB', 'page': pg, 'index': e['i'], 'libelle': e['libelle'], 'w16': 'nouveau'}
                menus += 1
    print('liens posés :', len(T), '; menus des écrans nouveaux remis à relier.py :', menus)
    if '--ecrire' in sys.argv:
        for nn, neuves in par.items():
            fd = MOT + 'parties/%s/decisions.json' % nn
            d = lire(fd)
            d['elements'] = [x for x in d.get('elements', []) if (x.get('page'), x.get('index')) not in neuves] + list(neuves.values())
            reecrire(fd, d)
            fw = MOT + 'parties/%s/w20.json' % nn
            w = lire(fw)
            w['entrees'] = [x for x in w['entrees'] if (x['page'], x['index']) not in neuves] + list(neuves.values())
            reecrire(fw, w)
            inv, dec = decisions.charger(nn)
            err = decisions.fusionner(inv, dec)[1]
            assert not err, (nn, err[:5])
        print('écrit :', sorted(par))


if __name__ == '__main__':
    main()
