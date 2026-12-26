"""ecrire_lots.py : écrit parts/W16a.md … parts/W16h.md depuis o-carte.json et les textes ci-dessous, puis
consignes-w16.md (00-general.md, les lots, 99-fin.md). Ne lit et n'écrit que dans etude-w16 (la maquette se lit seulement)."""
import html as H_STD
import json
import os
import re as R_STD
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facon as F  # noqa: E402

W16 = '/tmp/claude-0/s/776445562285/scratchpad/etude-w16/'
CARTE = json.load(open(W16 + 'o-carte.json', encoding='utf-8'))
MULTI = {'images-module-09/C9.1-annuler-et-refaire-fenetre.html',
         'images-module-09/N9.7-redeposer-code-de-routage-vide.html',
         'images-module-09/N9.7-redeposer-la-facture-rejetee.html'}
EXCLUS_P2 = {'images-module-26/F26.17-tableau-de-bord-societe-ma-demonstration.html', 'images-module-26/index.html'}
GRILLES = {'images-module-14/F14.10-tva-du-mois-votre-tableau-de-bord.html',
           'images-module-14/F14.9-types-de-charge-montres-au-comptable.html',
           'images-module-17/F17.12-E14.1-charges-expert-comptable.html',
           'images-module-17/F17.12-F14.10-tva-du-mois-votre-tableau-de-bord.html',
           'images-module-17/F17.12-F14.9-types-de-charge-montres-au-comptable.html',
           'images-module-1d/images-module-14-E14.1-charges-expert-comptable.html',
           'images-module-1d/images-module-14-F14.10-tva-du-mois-votre-tableau-de-bord.html',
           'images-module-1d/images-module-14-F14.9-types-de-charge-montres-au-comptable.html',
           'images-module-1d/images-module-17-F17.12-E14.1-charges-expert-comptable.html',
           'images-module-1d/images-module-17-F17.12-F14.10-tva-du-mois-votre-tableau-de-bord.html',
           'images-module-1d/images-module-17-F17.12-F14.9-types-de-charge-montres-au-comptable.html'}


# Choisir un régime sans TVA : réglage fiscal commun, dont la confirmation demande « le mot de passe à un compte qui ne l'a pas »
# (tva-exigible-et-regimes.md l. 74) : la phrase y suit une règle ; la page reste, et l'appelant tranche.
EXCLUS_P4A = {'images-module-1d/images-module-10-E10.3-regime-sans-tva-fenetre.html'}


def cibles(k, sauf=()):
    sauf = set(sauf) | (EXCLUS_P4A if k == 'P4a' else set())
    return [x['page'] for x in CARTE[k] if 'exclue' not in x and x['page'] not in sauf]


def ligne_page(p, extra=''):
    cible, fac = F.facon(p)
    if cible != p:
        raise SystemExit('page qui n’est pas sa propre cible : %s → %s' % (p, cible))
    if fac.startswith('copie de '):
        s = '(copie de `%s`%s)' % (fac[len('copie de '):], extra)
    elif fac in ('claude', 'cabinet', 'part'):
        s = '(%s%s)' % (fac, extra)
    else:
        raise SystemExit('façon inattendue pour %s : %s' % (p, fac))
    return '  - `%s` %s' % (p, s)


def pages_bloc(pages, extra=''):
    out = ['- Pages :']
    for p in sorted(pages):
        out.append(ligne_page(p, extra))
    return out


def bande_bloc(lignes, titre='- Bande, à la fin de la bande de chaque page de la section, dans cet ordre :'):
    out = [titre]
    for i, l in enumerate(lignes, 1):
        out.append('  %d. `%s`' % (i, l))
    return out


def ecran_bloc(lignes, titre='- Écran, sur chaque page qui porte le texte d’avant :'):
    return [titre] + ['  - ' + l for l in lignes]


# ---------------------------------------------------------------- textes communs
P4A_ECRAN = [
    '« Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez l’enregistrement avec le code à 6 chiffres. »',
    '« Confirmez avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. » → « Confirmez avec le code à 6 chiffres. »',
    'Retiré : « Sans double authentification, PILIQI demande votre mot de passe. »',
]
P4A_BANDE = ['<li><b>Retiré</b> · « Sans double authentification, PILIQI demande votre mot de passe. » : aucune règle ne remplace le code par le mot de passe ; la double authentification est obligatoire pour le propriétaire, l’administrateur et tout compte d’un cabinet, et un geste qui l’exige se refuse sans elle avec « Ce geste demande la double authentification : activez-la. » (connexion-et-securite.md l. 33 et l. 45).</li>']


def _visible(rel):
    H = H_STD
    R = R_STD
    t = open(F.EC + rel, encoding='utf-8').read()
    t = R.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=R.S)
    t = R.sub(r'<head\b.*?</head>', ' ', t, flags=R.S)
    t = R.sub(r'<(script|style|svg|template|title)\b.*?</\1>', ' ', t, flags=R.S)
    t = R.sub(r'<[^>]+>', ' ', t)
    t = H.unescape(t).replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’')
    return R.sub(r'\s+', ' ', t)


def section_p4a(lot, n, pages, titre='Aide du code à 6 chiffres'):
    out = ['### %s-%d · %s' % (lot, n, titre), '']
    out += pages_bloc(pages)
    vis = [_visible(p) for p in pages]
    lignes = [x for x in P4A_ECRAN if not x.startswith('«') or any(x.split(' » → « ')[0][2:] in v for v in vis)]
    out += ecran_bloc(lignes)
    out += bande_bloc(P4A_BANDE)
    return out + ['']


def intro(lot, titre, texte):
    return ['## Lot %s · %s' % (lot, titre), '', texte, '']


def ecrire(lot, lignes):
    open(W16 + 'parts/%s.md' % lot, 'w', encoding='utf-8').write('\n'.join(lignes).rstrip('\n') + '\n\n---\n\n')


def captures(lot, pages):
    par = {}
    for p in sorted(pages):
        d, b = p.split('/', 1)
        par.setdefault(d, []).append(b[:-5])
    out = ['- Captures, depuis EC, 12 noms au plus par appel :']
    for d, noms in sorted(par.items()):
        for i in range(0, len(noms), 12):
            out.append('  - `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-%s %s %s`' % (lot, d, ' '.join(noms[i:i + 12])))
    return out


def main():
    tous = {}

    # ------------------------------------------------------------ W16a : reçus
    lot = 'W16a'
    p1 = cibles('P1')
    L = intro(lot, 'Numéros des reçus de paiement et d’acompte',
              'Les reçus de paiement « REC-… » prennent la série RP de leur établissement, au format des numéros de PILIQI, comme '
              '`images-module-06/F6.16-fiche-facture-numero-du-recu.html` ; le reçu d’acompte d’un particulier prend la série RAC. '
              'Les écrans de la maquette unique gardent leur numéro : leur page à part se corrige. Sur trois pages, l’aide du code à 6 chiffres se corrige aussi (W16a-3), comme dans W16c à W16e. '
              'Le lot corrige aussi, dans l’espace du cabinet, le décompte de l’échéance de la CA3 de R17.1 et la relance du client (W16a-4 à W16a-7, et W16a-9 pour la page de W15 où l’accord est relancé) et la phrase du temps passé de N17.4 (W16a-8, dont une page de W15).')
    L += ['### W16a-1 · Numéro du reçu de paiement', '']
    L += pages_bloc(p1)
    L += ecran_bloc(['« REC-MTR-00665 » → « RP-MTR-2027-000001 »',
                     '« REC-MTR-00671 » → « RP-MTR-2027-000002 »',
                     '« REC-RRN-00118 » → « RP-RRN-2027-000118 »',
                     '« REC-RRN-00051 » → « RP-RRN-2027-000051 »'])
    L += bande_bloc(['<li><b>Changé</b> · le numéro du reçu de paiement « REC-… » devient celui de la série RP de l’établissement, au format préfixe, code de l’établissement, année et numéro sur six chiffres (documents-de-vente.md l. 32 et l. 34).</li>'])
    L += ['', '### W16a-2 · Reçu de l’acompte d’un particulier', '']
    L += pages_bloc(['images-module-1d/images-module-08-E8.4-fiche-facture-chantier.html'])
    L += ecran_bloc(['« Reçu ACC-RRN-2027-000019 » → « Reçu RAC-RRN-2027-000019 »',
                     'Consigne : la référence de l’acompte, « ACC-RRN-2027-000019 » dans la colonne « Référence », ne change pas.'],
                    titre='- Écran :')
    L += bande_bloc(['<li><b>Changé</b> · « Reçu ACC-RRN-2027-000019 » → « Reçu RAC-RRN-2027-000019 » : M. et Mme Le Bihan, particuliers, reçoivent un reçu d’acompte, de la série RAC ; « ACC » est la série des acceptations en ligne (documents-de-vente.md l. 32, l. 110 et l. 111).</li>'],
                    titre='- Bande, à la fin, après la ligne de W16a-1 :')
    L += ['']
    L += section_p4a(lot, 3, sorted(MULTI))
    # W16a-4 à W16a-7 : décompte de l'échéance de la CA3 (R17.1), relance, temps passé (N17.4), renvois de R13.3
    r17 = 'images-module-17/R17.1-tva-%s.html'
    jours = [('11', '10/12/2027', ['collaboratrice-prepare-sans-valider', 'preparee', 'sans-chef-de-mission', 'sans-signataire']),
             ('8', '13/12/2027', ['envoyee-pour-accord']),
             ('7', '14/12/2027', ['accord-donne', 'lettre-de-mission-non-signee', 'rejetee']),
             ('4', '17/12/2027', ['noter-le-depot'])]
    pr17 = []
    n = 4
    for nb, jour, noms in jours:
        pages = [r17 % x for x in noms]
        for p in list(pages):
            pages += [c for c in F.COPIES.get(p, []) if not c.startswith('source : ')]
        pr17 += pages
        L += ['### W16a-%d · Échéance de la CA3 : dans %s jours' % (n, nb), '']
        L += pages_bloc(pages)
        L += ecran_bloc(['« dans 18 jours » → « dans %s jours »' % nb])
        bl = ['<li><b>Changé</b> · « dans 18 jours » → « dans %s jours » : cet état est du %s, jour de son dernier geste daté, et l’échéance vers le 21/12/2027 se compte depuis lui ; « dans 18 jours » ne vaut que pour l’état du 03/12/2027 (nouveau-piliqi.md l. 36).</li>' % (nb, jour)]
        if 'envoyee-pour-accord' in noms:
            bl.append('<li><b>Changé</b> · « Relancer le client » n’envoie pas un message du dossier : le chef de mission relance à la main, une fois par jour au plus pour cette CA3, ce qui renvoie au propriétaire le même avis, par la cloche et par un e-mail sans contenu ; aucune relance ne part d’elle-même (declaration-de-tva.md l. 36).</li>')
        L += bande_bloc(bl)
        L += ['']
        n += 1
    pn174 = ['images-module-17/N17.4-mon-temps-corrigee-retiree-facturee.html', 'images-module-17/N17.4-mon-temps-saisie-et-semaine.html']
    L += ['### W16a-%d · Qui lit le temps passé' % n, '']
    L += pages_bloc(pn174)
    L += ecran_bloc(['« Chacun saisit son temps passé et ne voit que le sien (equipe-du-cabinet.md l. 41). » → « Chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier (equipe-du-cabinet.md l. 43). »',
                     'HTML : `<p class="petit13">Chacun saisit son temps passé et ne voit que le sien (equipe-du-cabinet.md l. 41).</p>` → `<p class="petit13">Chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier (equipe-du-cabinet.md l. 43).</p>`'],
                    titre='- Écran :')
    L += bande_bloc(['<li><b>Changé</b> · « Chacun saisit son temps passé et ne voit que le sien » → « Chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier » : la règle ouvre le temps de chacun au signataire et au chef de mission de son dossier ; la page, faite pour Inès B., collaboratrice comptable, ne montre que le sien (equipe-du-cabinet.md l. 43).</li>'])
    L += ['']
    n += 1
    prel = ['images-module-17/R17.1-tva-relance-envoyee.html']
    for p in list(prel):
        prel += [c for c in F.COPIES.get(p, []) if not c.startswith('source : ')]
    L += ['### W16a-%d · Échéance de la CA3 : dans 8 jours, accord relancé' % n, '']
    L += pages_bloc(prel)
    L += ecran_bloc(['« dans 18 jours » → « dans 8 jours »'])
    L += bande_bloc(['<li><b>Changé</b> · « dans 18 jours » → « dans 8 jours » : cet état est du 13/12/2027, jour de son dernier geste daté, et l’échéance vers le 21/12/2027 se compte depuis lui ; « dans 18 jours » ne vaut que pour l’état du 03/12/2027 (nouveau-piliqi.md l. 36).</li>'])
    L += ['']
    L += captures(lot, p1 + pr17 + pn174 + prel)
    tous[lot] = p1 + pr17 + pn174 + prel
    ecrire(lot, L)

    # ------------------------------------------------------------ W16b : Ma démonstration
    lot = 'W16b'
    p2 = cibles('P2', EXCLUS_P2)
    L = intro(lot, 'La carte « Ma démonstration » se retire',
              'La démonstration propre à une société ou à un cabinet n’existe plus : la démonstration de PILIQI est sa maquette publique (demonstration.md l. 17 et l. 18). '
              'La carte « Ma démonstration » et son geste « Créer ma démonstration » se retirent de chaque page qui les montre, comme W15g-1 l’a fait sur sa page. '
              '`images-module-26/F26.17-tableau-de-bord-societe-ma-demonstration.html`, qui montre déjà la carte retirée, ne change pas ; la partie 22 (API refusée) non plus.')
    L += ['### W16b-1 · Carte « Ma démonstration »', '']
    L += pages_bloc(p2)
    L += ecran_bloc(['HTML retiré : `id="ma-demonstration"`',
                     'Retiré : « Créer ma démonstration »',
                     'Retiré : « Ma démonstration »',
                     'Consigne : retire l’élément `<div id="ma-demonstration" …>` en entier, de sa balise ouvrante à sa balise fermante, sans rien laisser à sa place ; les cartes voisines se suivent.'],
                    titre='- Écran, sur chaque page :')
    L += bande_bloc(['<li><b>Retiré</b> · la carte « Ma démonstration » et son geste « Créer ma démonstration » : la démonstration propre à une société ou à un cabinet n’existe plus, celle de PILIQI est sa maquette publique (demonstration.md l. 17 et l. 18).</li>'])
    L += ['', '### W16b-2 · Étape « Ouvrir ma démonstration » du cabinet', '']
    L += pages_bloc(['images-module-03/E3.5-menu-du-cabinet-version-des-regles.html'])
    L += ecran_bloc(['Retiré : « Ouvrir ma démonstration » ; « Essayez un cabinet fictif, sans rien de votre vrai cabinet. »',
                     'Consigne : retire l’étape entière (son `<li>`), sans toucher aux autres étapes.'], titre='- Écran :')
    L += bande_bloc(['<li><b>Retiré</b> · l’étape « Ouvrir ma démonstration » : elle n’est pas dans la liste des étapes du cabinet, et la démonstration propre à un cabinet n’existe plus (cabinets.md l. 30 ; demonstration.md l. 18).</li>'],
                    titre='- Bande, à la fin, après la ligne de W16b-1 :')
    L += ['']
    L += captures(lot, p2)
    tous[lot] = p2
    ecrire(lot, L)

    # ------------------------------------------------------------ W16c, W16d : aide du code
    p4 = [p for p in cibles('P4a') if p not in MULTI]
    grp_c = ('images-module-25', 'images-module-10', 'images-module-09-exemples', 'images-module-11')
    grp_d = ('images-module-24', 'images-module-17', 'images-module-09', 'images-module-21')

    def dossier_source(p):
        cible, fac = F.facon(p)
        s = fac[len('copie de '):] if fac.startswith('copie de ') else p
        return s.split('/')[0]
    pc = [p for p in p4 if dossier_source(p) in grp_c]
    pd = [p for p in p4 if dossier_source(p) in grp_d]
    pe = [p for p in p4 if p not in pc and p not in pd]
    lot = 'W16c'
    L = intro(lot, 'Aide du code à 6 chiffres (parties 9 exemples, 10, 11 et 25)',
              'L’aide « Sans double authentification, PILIQI demande votre mot de passe. » se retire : la double authentification est obligatoire pour le propriétaire, l’administrateur et tout compte d’un cabinet, et un geste qui l’exige ne se fait pas sans elle (connexion-et-securite.md l. 33, l. 34 et l. 45). La première phrase de l’aide reste. La partie 22 (API refusée) ne change pas.')
    L += section_p4a(lot, 1, pc)
    L += captures(lot, pc)
    tous[lot] = pc
    ecrire(lot, L)

    lot = 'W16d'
    n178 = ['images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots.html',
            'images-module-17/N17.8-ajouter-un-compte-de-paiement-des-impots.html']
    L = intro(lot, 'Aide du code à 6 chiffres (parties 9, 17, 21 et 24) et comptes de paiement des impôts',
              'Comme W16c. En plus, sur les deux pages N17.8 qui le montrent, « Modifier » se retire de chaque compte de paiement des impôts : un compte ne se modifie jamais, un changement crée un nouveau compte (isolation-cabinets.md l. 75), comme W15e-3 et W15e-4 l’ont fait sur leurs pages.')
    L += section_p4a(lot, 1, pd)
    L += ['### W16d-2 · « Modifier » d’un compte de paiement des impôts', '']
    L += pages_bloc(n178)
    L += ecran_bloc(['HTML : `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 7305</small></span><span><button class="b q s" type="button">Modifier</button><button class="b q s" type="button">Retirer</button></span>` → `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 7305</small></span><span><button class="b q s" type="button">Retirer</button></span>`',
                     'HTML : `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></span><span><button class="b q s" type="button">Modifier</button><button class="b q s" type="button">Retirer</button></span>` → `<small class="muted">Titulaire : SARL Troc Multimédia · •••• 1190</small></span><span><button class="b q s" type="button">Retirer</button></span>`',
                     'HTML retiré : `<button class="b q s" type="button">Modifier</button>`'],
                    titre='- Écran, sur chaque page :')
    L += bande_bloc(['<li><b>Retiré</b> · « Modifier » de chaque compte de paiement des impôts : un compte ne se modifie jamais ; un changement crée un nouveau compte, l’ancien restant, marqué « Retiré le JJ/MM/AAAA » ; « Retirer » reste (isolation-cabinets.md l. 75).</li>'],
                    titre='- Bande, à la fin, après la ligne de W16d-1 sur la page qui l’a :')
    L += ['']
    pdx = sorted(set(pd) | set(n178))
    L += captures(lot, pdx)
    tous[lot] = pdx
    ecrire(lot, L)

    # ------------------------------------------------------------ W16e : 4684, dépôts, aide du code (1d)
    lot = 'W16e'
    p8 = cibles('P8')
    p14 = ['images-module-15/N15.2-nouvelle-demande-plusieurs-pieces.html', 'images-module-15/N15.2-nouvelle-demande-refus.html',
           'images-module-15/N15.2-nouvelle-demande.html', 'images-module-15/R15.1-annuler-une-demande.html',
           'images-module-15/R15.1-echanges-du-dossier.html', 'images-module-15/R15.1-echanges-gestionnaire-de-paie.html',
           'images-module-15/R15.1-echanges-sans-paie.html', 'images-module-15/R15.1-joindre-des-fichiers.html',
           'images-module-15/R15.1-nouveau-fil.html', 'images-module-15/R15.1-passer-en-paie.html',
           'images-module-15/R15.1-redemander.html', 'images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd.html']
    L = intro(lot, 'Compte 4684, dépôts du client et aide du code à 6 chiffres (pages à part)',
              'Trois corrections, chacune sur ses pages : le compte des remboursements aux clients à rapprocher est 4684 (comptabilite.md l. 62 et l. 68) ; dans l’espace du cabinet, la pastille « Nouveau » d’un dépôt prend l’orange d’un état à traiter et le dépôt retiré quitte la liste du comptable (W16e-2, W16e-3, et W16e-5 pour la page de W15 qui le montre) ; l’aide du code à 6 chiffres des pages à part, comme W16c.')
    L += ['### W16e-1 · Compte des remboursements aux clients à rapprocher', '']
    L += pages_bloc(p8)
    L += ecran_bloc(['« 638,00 € au total, sur le compte 4674. » → « 638,00 € au total, sur le compte 4684. »',
                     '« 4674 Remboursements aux clients à rapprocher » → « 4684 Remboursements aux clients à rapprocher »',
                     'Retiré : « 4674 »'])
    L += bande_bloc(['<li><b>Changé</b> · « 4674 » → « 4684 » : un remboursement par chèque ou par virement crédite le compte 4684 « Remboursements aux clients à rapprocher » (comptabilite.md l. 62 et l. 68).</li>'])
    L += ['', '### W16e-2 · Pastille « Nouveau » d’un dépôt du client', '']
    L += pages_bloc(p14)
    L += ecran_bloc(['HTML : `<span class="pastille pastille--accent"><span class="pastille__point"></span>Nouveau</span>` → `<span class="pastille pastille--attention"><span class="pastille__point"></span>Nouveau</span>`'],
                    titre='- Écran, sur chaque page :')
    L += bande_bloc(['<li><b>Changé</b> · la pastille « Nouveau » d’un dépôt que le comptable n’a pas encore utilisé passe de la couleur d’accent à l’orange : un mot d’état a la couleur de son état, ici à traiter, comme « Non lu » ; « Utilisé » est vert (ecrans.md l. 65 ; etude-u/etats-et-couleurs.md).</li>'])
    L += ['', '### W16e-3 · Le dépôt retiré quitte la liste du comptable', '']
    L += pages_bloc(p14)
    L += ecran_bloc(['Retiré : « Facture Brico du Parc » ; « Retiré par J. Morel le 30/11/2027 : il ne compte plus parmi les dépôts à traiter »',
                     'Consigne : dans « Dépôts du client », retire la ligne entière (son `<li>`) du dépôt « Facture Brico du Parc », pastille « Retiré » comprise ; les autres dépôts restent.'],
                    titre='- Écran, sur chaque page :')
    L += bande_bloc(['<li><b>Retiré</b> · le dépôt retiré « Facture Brico du Parc » de la liste « Dépôts du client » : un dépôt retiré quitte les listes et les nombres du comptable et ne reste que dans « Vos dépôts » de la société (echanges-cabinet-client.md l. 28).</li>'],
                    titre='- Bande, à la fin, après la ligne de W16e-2 :')
    L += ['']
    L += section_p4a(lot, 4, pe, 'Aide du code à 6 chiffres des pages à part')
    p14b = ['images-module-15/R15.1-echanges-question-close-et-fil-clos.html']
    L += ['### W16e-5 · Le dépôt retiré quitte la liste du comptable (page de W15)', '']
    L += pages_bloc(p14b)
    L += ecran_bloc(['Retiré : « Facture Brico du Parc » ; « Retiré par J. Morel le 30/11/2027 : il ne compte plus parmi les dépôts à traiter »',
                     'Consigne : dans « Dépôts du client », retire la ligne entière (son `<li>`) du dépôt « Facture Brico du Parc », pastille « Retiré » comprise ; les autres dépôts, et la question sur le ticket de Brico du Parc, restent.'],
                    titre='- Écran :')
    L += bande_bloc(['<li><b>Retiré</b> · le dépôt retiré « Facture Brico du Parc » de la liste « Dépôts du client » : un dépôt retiré quitte les listes et les nombres du comptable et ne reste que dans « Vos dépôts » de la société (echanges-cabinet-client.md l. 28).</li>'])
    L += ['']
    pex = sorted(set(p8) | set(p14) | set(pe) | set(p14b))
    L += captures(lot, pex)
    tous[lot] = pex
    ecrire(lot, L)

    # ------------------------------------------------------------ W16f : type du véhicule (listes)
    lot = 'W16f'
    p13 = [p for p in cibles('P13') if p not in GRILLES]
    L = intro(lot, 'Types de charge : location et entretien d’un véhicule de tourisme (listes)',
              'La liste de PILIQI n’a plus de type « Véhicule de tourisme (achat, location, entretien) » : il devient « Location d’un véhicule de tourisme » (6135) et « Entretien d’un véhicule de tourisme » (6155) ; l’achat d’un véhicule utilisé au-delà de l’exercice se saisit sur une ligne cochée « Immobilisation » (charges-et-tva.md l. 32). Sur chaque fenêtre « Ajouter une charge », la liste des types change. Les grilles des charges (parties 14 et 17) sont dans W16g.')
    L += ['### W16f-1 · Liste des types de la fenêtre « Ajouter une charge »', '']
    L += pages_bloc(p13)
    L += ecran_bloc(['HTML : `<option value="vehicule_tourisme">Véhicule de tourisme (achat, location, entretien)</option>` → `<option value="location_vehicule_tourisme">Location d’un véhicule de tourisme</option><option value="entretien_vehicule_tourisme">Entretien d’un véhicule de tourisme</option>`',
                     'Retiré : « Véhicule de tourisme (achat, location, entretien) »'],
                    titre='- Écran, sur chaque page :')
    L += bande_bloc(['<li><b>Changé</b> · le type « Véhicule de tourisme (achat, location, entretien) » de la liste de PILIQI → deux types, « Location d’un véhicule de tourisme » (6135) et « Entretien d’un véhicule de tourisme » (6155) ; l’achat d’un véhicule se saisit sur une ligne cochée « Immobilisation » (charges-et-tva.md l. 32).</li>'])
    L += ['']
    L += captures(lot, p13)
    tous[lot] = p13
    ecrire(lot, L)

    # ------------------------------------------------------------ W16g : travaux d'inventaire, état du stock, grilles des charges
    lot = 'W16g'
    PA = json.load(open(W16 + 'o-n119-paires.json', encoding='utf-8'))
    GR = json.load(open(W16 + 'o-grille.json', encoding='utf-8'))
    BULLE = ['HTML : `<div class="bulle-i__texte" role="note">Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant.</div>` → `<div class="bulle-i__texte" role="note">Chaque écriture d’inventaire est datée du dernier jour de l’exercice.</div>`',
             '« Chaque écriture d’inventaire est datée du dernier jour de l’exercice et, hors l’écriture du stock, s’extourne d’elle-même au premier jour de l’exercice suivant. » → « Chaque écriture d’inventaire est datée du dernier jour de l’exercice. »']
    B_BULLE = '<li><b>Changé</b> · la bulle des écritures d’inventaire ne dit plus qu’elles s’extournent d’elles-mêmes au premier jour de l’exercice suivant : aucune règle ne le prévoit, et l’écriture du stock ne s’extourne jamais (comptabilite-cloture-banque-et-tresorerie.md l. 31).</li>'
    CCA_TXT = ['« Charge constatée d’avance · logiciel de sauvegarde » → « Charges constatées d’avance »',
               '« Comptes 486 · Facture du 06/12/2027 · 12 mois » → « Comptes 486 · Se saisissent à la main : PILIQI n’en calcule aucune. »',
               'Retiré : « 1 336,00 € »']
    L = intro(lot, 'Travaux d’inventaire, état du stock à une date et grilles des charges',
              'Trois corrections redessinées sur place : les travaux d’inventaire de la partie 11 (N11.9), comme W15d-2 et W15d-3 les ont dessinés sur leurs pages nouvelles ; la fenêtre « État du stock à une date » de la page à part E5.12 ; la ligne du véhicule de tourisme des grilles des charges (parties 14 et 17), qui devient deux lignes. '
              'La page `images-module-11/N11.9-valider-une-charge-constatee-d-avance.html` ne change pas : l’appelant la tranche (voir la fin des consignes). '
              'Le lot donne aussi, en bande seule, les renvois aux règles de la bande de R13.3 (W16g-6), et corrige le compte 4684 et la ligne des charges constatées d’avance dans la galerie de la partie 11 (W16g-7).')
    pg1 = ['images-module-11/N11.9-ajouter-un-travail.html', 'images-module-11/N11.9-travaux-d-inventaire.html', 'images-module-11/N11.9-valider-le-stock.html']
    L += ['### W16g-1 · Travaux d’inventaire, avec leurs gestes', '']
    L += pages_bloc(pg1)
    L += ecran_bloc(BULLE + ['HTML : `%s` → `%s`' % tuple(PA['stock']), 'HTML : `%s` → `%s`' % tuple(PA['cca']), 'HTML : `%s` → `%s`' % tuple(PA['dot'])] + CCA_TXT,
                    titre='- Écran, sur chaque page (la ligne du stock de Vincennes · Château, celle de la charge constatée d’avance et celle des dotations se remplacent chacune en entier) :')
    L += bande_bloc([B_BULLE,
                     '<li><b>Retiré</b> · « Sans objet » sur l’écriture du stock de Vincennes · Château et sur les dotations aux amortissements : elles se valident ou se corrigent, jamais « Sans objet » (comptabilite-cloture-banque-et-tresorerie.md l. 30).</li>',
                     '<li><b>Changé</b> · la ligne « Charge constatée d’avance · logiciel de sauvegarde », 1 336,00 € proposés, avec « Valider » → « Charges constatées d’avance », sans montant : PILIQI n’en calcule aucune, elles se saisissent à la main en écritures d’inventaire ; « Sans objet », avec son motif, leur reste (comptabilite-cloture-banque-et-tresorerie.md l. 30 et l. 33).</li>'])
    L += ['']
    pg2 = ['images-module-11/N11.9-lecture-seule.html'] + [c for c in F.COPIES['images-module-11/N11.9-lecture-seule.html'] if not c.startswith('source : ')]
    L += ['### W16g-2 · Travaux d’inventaire, en lecture seule', '']
    L += pages_bloc(pg2)
    L += ecran_bloc(BULLE + ['HTML : `<b>Charge constatée d’avance · logiciel de sauvegarde</b><span class="apercu__raison">Comptes 486 · Facture du 06/12/2027 · 12 mois</span></span></td><td class="num" data-l="Montant proposé">1 336,00 €</td>` → `<b>Charges constatées d’avance</b><span class="apercu__raison">Comptes 486 · Se saisissent à la main : PILIQI n’en calcule aucune.</span></span></td><td class="num" data-l="Montant proposé"><span class="gris">–</span></td>`'] + CCA_TXT,
                    titre='- Écran, sur chaque page :')
    L += bande_bloc([B_BULLE,
                     '<li><b>Changé</b> · la ligne « Charge constatée d’avance · logiciel de sauvegarde », 1 336,00 € proposés → « Charges constatées d’avance », sans montant : PILIQI n’en calcule aucune, elles se saisissent à la main en écritures d’inventaire (comptabilite-cloture-banque-et-tresorerie.md l. 30 et l. 33).</li>'])
    L += ['']
    pg3 = ['images-module-11/N11.9-tout-valide.html']
    L += ['### W16g-3 · Travaux d’inventaire, tous validés', '']
    L += pages_bloc(pg3)
    L += ecran_bloc(BULLE + ['Consigne : la ligne « Charge constatée d’avance · logiciel de sauvegarde », « Validé », reste : une écriture saisie à la main et validée.'],
                    titre='- Écran :')
    L += bande_bloc([B_BULLE])
    L += ['']
    pg4 = ['images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock.html']
    L += ['### W16g-4 · Fenêtre « État du stock à une date »', '']
    L += pages_bloc(pg4)
    L += ecran_bloc(['HTML : `<option selected="">PDF</option><option>CSV</option>` → `<option selected="">PDF</option><option>Excel</option>`',
                     'HTML : `<input aria-describedby="e-date-aide" class="champ__saisie" id="e-date" name="e-date" type="text" value="03/12/2027"/>` → `<input aria-describedby="e-date-aide" class="champ__saisie" id="e-date" name="e-date" type="text" value="31/12/2026"/>`',
                     'HTML : `<p class="champ__aide" id="e-date-aide">Un jour passé ou aujourd’hui ; pas une date à venir.</p>` → `<p class="champ__aide" id="e-date-aide">PILIQI propose la fin du dernier exercice, le 31/12/2026. Un jour passé ou aujourd’hui ; jamais une date à venir.</p>`',
                     '« Un jour passé ou aujourd’hui ; pas une date à venir. » → « PILIQI propose la fin du dernier exercice, le 31/12/2026. Un jour passé ou aujourd’hui ; jamais une date à venir. »',
                     'Ajout : « Excel »'],
                    titre='- Écran :')
    L += bande_bloc(['<li><b>Changé</b> · la fenêtre « État du stock à une date » donne le PDF ou l’Excel, et non le CSV, et propose la fin du dernier exercice, le 31/12/2026 (exercice 2026 de SAS Mobile Express, dont le FEC est importé), au lieu du jour même ; jamais une date à venir (achats-et-stock.md l. 83).</li>'])
    L += ['']
    pg5 = sorted(GRILLES)
    L += ['### W16g-5 · Grilles des charges : location et entretien d’un véhicule de tourisme', '']
    L += pages_bloc(pg5)
    L += ecran_bloc(['HTML : `%s` → `%s`' % (GR['old'], GR['new']),
                     'HTML : `<b>Véhicule de tourisme (achat, location, entretien)</b><small>Pièce du 25/11/2027</small>` → `<b>Entretien d’un véhicule de tourisme</b><small>Pièce du 25/11/2027</small>`',
                     'HTML retiré : `data-ty="vehicule_tourisme"`',
                     'Retiré : « Véhicule de tourisme (achat, location, entretien) »',
                     'Ajout : « Location d’un véhicule de tourisme »',
                     'Ajout : « Entretien d’un véhicule de tourisme »'],
                    titre='- Écran, sur chaque page (la ligne `<tr data-type-de-charge="vehicule_tourisme">` se remplace en entier par les deux lignes données, et la ligne de la charge à valider de novembre change de type) :')
    L += bande_bloc(['<li><b>Changé</b> · la ligne « Véhicule de tourisme (achat, location, entretien) » de la grille → deux lignes, « Location d’un véhicule de tourisme » (6135), sans rien de saisi, et « Entretien d’un véhicule de tourisme » (6155), qui garde la charge à valider de novembre, pièce du 25/11/2027 ; l’achat d’un véhicule se saisit sur une ligne cochée « Immobilisation » (charges-et-tva.md l. 32).</li>'])
    L += ['']
    pr133 = ['images-module-13/R13.3-dossiers-proprietaire.html', 'images-module-26b/F26.22-R13.3-dossiers-proprietaire.html']
    L += ['### W16g-6 · Renvois aux règles de la bande de R13.3', '']
    L += ['- Pages :',
          '  - `images-module-13/R13.3-dossiers-proprietaire.html` (cabinet, bande seule)',
          '  - `images-module-26b/F26.22-R13.3-dossiers-proprietaire.html` (copie de `images-module-13/R13.3-dossiers-proprietaire.html`, bande seule)',
          '- Écran :',
          '  - Consigne : rien ne change à l’écran ; seule la bande reçoit sa ligne ; la copie se fait par `copies_w16.py`.']
    L += bande_bloc(['<li><b>Changé</b> · renvois aux règles de cette bande, relus le 20/12/2026 : « equipe-du-cabinet.md l. 57 » se lit l. 61 ; « cabinets.md l. 70 et equipe-du-cabinet.md l. 56 » se lit cabinets.md l. 44 et equipe-du-cabinet.md l. 60 ; « cabinets.md l. 24 » (ni chiffres clés ni graphiques) se lit cabinet-hors-des-etablissements.md l. 22 ; « cabinets.md l. 70 à 72 » se lit cabinets.md l. 43 à 46 et l. 96 ; « cabinets.md l. 72 » (Close) se lit cabinets.md l. 46 ; « equipe-du-cabinet.md l. 59 » se lit l. 63 ; « tableau-de-bord.md l. 31 » se lit cabinets.md l. 40 ; « nouveau-piliqi.md l. 34 » se lit l. 35 ; « comptabilite.md l. 16 » se lit l. 17 ; rien ne change à l’écran.</li>'])
    L += ['']
    gal11 = 'images-module-11/index.html'
    L += ['### W16g-7 · Galerie de la partie 11 : compte 4684 et travaux d’inventaire', '',
          '- Galerie : `%s`' % gal11,
          '- Écran :',
          '  - « (compte 4674) » → « (compte 4684) »',
          '  - « la charge constatée d’avance, les dotations aux amortissements » → « les charges constatées d’avance, saisies à la main, les dotations aux amortissements »',
          '  - Consigne : seules les phrases des cartes `N11.7-remboursements-a-rapprocher` et `N11.9-travaux-d-inventaire` changent ; ni image, ni bande ; aucune autre galerie ne change.',
          '']
    pg = pg1 + pg2 + pg3 + pg4 + pg5
    L += captures(lot, pg)
    tous[lot] = pg + pr133 + [gal11]
    ecrire(lot, L)

    json.dump(tous, open(W16 + 'o-lots-mecaniques.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in tous.items():
        print(k, len(v))
    tout = open(W16 + 'parts/00-general.md', encoding='utf-8').read()
    for k in ['W16a', 'W16b', 'W16c', 'W16d', 'W16e', 'W16f', 'W16g', 'W16h']:
        tout += open(W16 + 'parts/%s.md' % k, encoding='utf-8').read()
    tout += open(W16 + 'parts/99-fin.md', encoding='utf-8').read()
    open(W16 + 'consignes-w16.md', 'w', encoding='utf-8').write(tout)
    print('consignes-w16.md', len(tout))


if __name__ == '__main__':
    main()
