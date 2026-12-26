"""Génère ../decisions.json de la partie 10 (lecture seule du moteur ; écrit seulement dans parties/10/)."""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import attrs

SH = 'SH S. Haddad Propriétaire · SAS Mobile Express'
WIN = 'E10.1-ajouter-une-charge-service-hors-de-france'
WIN_TYPE = {'carburant': 'E10.1-ajouter-une-charge-carburant',
            'cadeaux': 'E10.1-ajouter-une-charge-cadeau',
            'hebergement': 'E10.1-ajouter-une-charge-hotel-en-deplacement'}
WIN_HP = 'E10.2-ajouter-une-charge-etablissement'
CHARGES = 'E10.1-charges-entete-et-tva-du-mois'
A_FAIRE = 'E10.3-a-faire-ca3-non-deposee'

def page(cible, raison, proche=False):
    d = {'decision': 'page', 'cible': cible, 'raison': raison}
    if proche:
        d['au_plus_proche'] = True
    return d

def hors(cible, raison):
    return {'decision': 'hors', 'cible_hors': cible, 'raison': raison}

def dessiner(ecran, raison):
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison}

def affichage(raison):
    return {'decision': 'affichage', 'raison': raison}

R_AFF_CASE = ('ouvre les charges de la case dans la liste du mois, sans appel au serveur '
              '(« un clic sur une case ouvre ses charges », charges-et-tva.md) : geste d\'affichage')


def fermer_cible(inv_el):
    dd = inv_el['decision']
    if dd.get('proposition'):
        return dd['proposition']['page'], True
    if dd.get('suggestions'):
        return dd['suggestions'][0]['page'], False
    return None, False


def decide(pg, e, x, P):
    cle, lab, da = e['cle'], e['libelle'], e['data_a']
    hp = pg.startswith('E10.2')
    if cle.startswith('menu|'):
        _, compte, ent = cle.split('|', 2)
        if compte.startswith('SH '):
            if ent in ('mo mobile express siren', 'tableau de bord'):
                return page(A_FAIRE, "tableau de bord de S. Haddad (« À faire » de fin novembre 2027, même date que les pages Charges et TVA)")
            if ent == 'charges':
                return page(CHARGES, 'page « Charges » de la société, la page de la partie qui montre l\'entrée active pour S. Haddad')
            if ent == 'tva':
                if not any(m['libelle'].startswith('Cabinet comptable') for m in P[pg]['elements'] if m['zone'] == 'menu'):
                    return page('E10.3-tva-sans-cabinet', 'le menu de cette page n\'a pas « Cabinet comptable » : société sans cabinet lié, dont la page TVA est « sans cabinet lié »')
                return page('E10.3-tva-lignes-de-la-ca3', 'page TVA d\'une société avec cabinet lié (CA3 de novembre 2027), même société')
            if ent == 'banque':
                return page('N10.5-banque-comptes-et-operations', 'page « Banque » de la société (comptes, relevés, opérations)')
            if ent == 'ventes':
                return page('N10.6-ventes-documents', 'écran « Ventes » de la société avec ses documents')
            if ent == 'recettes':
                return page('N10.6-recettes-documents-et-banque', 'écran « Recettes » de la société (documents et banque)')
            if ent == 'trésorerie':
                return page('E10.4-tresorerie', 'page « Trésorerie » de la société')
        if compte.startswith('AM '):
            if ent in ('mo mobile express siren', 'tableau de bord'):
                return hors('11:F11.4-graphiques-et-tva-d-un-administrateur', 'tableau de bord de A. Morel (administrateur d\'une sélection) : écran dessiné en partie 11, même compte')
            if ent == 'charges':
                return dessiner('Charges de la société vues par un administrateur d\'une sélection d\'établissements (A. Morel)',
                                'règle 7 : la page « Charges » de la partie est celle d\'un autre compte (S. Haddad) ; rien n\'est dessiné pour A. Morel')
        if compte.startswith(('MB ', 'SC ')):
            nom = 'M. Brunet, Ferme du Val' if compte.startswith('MB ') else 'S. Carpentier, Domaine des Cèdres'
            if ent in ('tableau de bord',) or ent.endswith('siren'):
                return hors('11:E11.5-accueil-de-la-societe', 'tableau de bord d\'une société : écran dessiné en partie 11 (autre société du même côté, même écran) ; aucune page de la partie 10 ne le montre pour ' + nom)
            if ent == 'charges':
                return dessiner('Charges de la société · ' + nom + ' (régime agricole)',
                                'règle 7 : la page « Charges » de la partie est celle d\'un autre compte (S. Haddad) ; rien n\'est dessiné pour ce compte')
        return None
    # ------------------------------------------------------------ grille et liste des charges
    if da == 'chcase':
        return affichage(R_AFF_CASE)
    if da == 'chadd':
        if lab == '·':
            ty = x['el'].get('data-ty')
            if hp:
                return page(WIN_HP, 'case vide du tableau : la fenêtre « Ajouter une charge » de l\'établissement (même responsable), type et mois propres non préremplis dans le dessin', True)
            c = WIN_TYPE.get(ty, WIN)
            why = 'case vide « ' + ty + ' » : la fenêtre « Ajouter une charge » ' + ('dessinée pour ce type' if ty in WIN_TYPE else '(état de base, E10.1) ; le type et le mois ne sont pas préremplis dans le dessin')
            return page(c, why, True)
        return page(WIN_HP if hp else WIN, 'bouton « Ajouter une charge » : la fenêtre dessinée (état de base E10.1 ; ' + ('responsable de l\'établissement' if hp else 'société') + ')', True)
    if da == 'chsc':
        return page(WIN_HP if hp else WIN, '« Écrire les chiffres » : la fenêtre « Ajouter une charge » (même formulaire, repris pour la charge ; rien n\'est dessiné prérempli), même compte', True)
    if da == 'chdel':
        return dessiner('Confirmation « Supprimer la charge » d\'une charge à valider (la charge et sa pièce s\'effacent, au journal d\'audit)',
                        'aucune page ne montre la confirmation ni la liste sans la charge ; règle : charges-et-tva.md (suppression avant validation)')
    if da == 'chview':
        return dessiner('Fenêtre « La pièce » d\'une charge : aperçu de la pièce et détail de la charge',
                        'aucune page d\'aucune partie ne montre la pièce d\'une charge ouverte')
    if da == 'chetat':
        return affichage('« Télécharger » l\'état des charges : le geste ouvre le choix PDF ou Excel puis donne un fichier ; l\'écran ne change pas (A.chetat est un geste d\'affichage de la maquette)')
    if da == 'chtypes':
        return dessiner('Fenêtre « Types de charge » : types habituels cochés et types de la société archivés', 'aucune page ne la montre')
    if da == 'chtyadd':
        return dessiner('Fenêtre « Ajouter un type de charge » : nom et nature (biens ou services)', 'aucune page ne la montre')
    if da == 'chtydel':
        return dessiner('Fenêtre « Supprimer un type de charge » : types de la société qu\'aucune charge ne porte', 'aucune page ne la montre')
    if da == 'chgladd':
        return affichage('ajoute une ligne de taux au formulaire, sans serveur (A.chgladd est un geste d\'affichage)')
    if da == 'chgldel':
        return affichage('retire une ligne du formulaire, sans serveur (A.chgldel est un geste d\'affichage)')
    if cle == 'fenetre|enregistrer (à valider par le comptable)|':
        c, _ = fermer_cible(P[pg]['fermer'])
        return page(c, 'la charge est enregistrée « à valider » : la liste des charges sous la fenêtre ; la charge saisie n\'y figure pas dans le dessin (autres données)', True)
    if lab in ('Fermer', 'Annuler') and e['zone'] == 'fenetre':
        if pg == 'E10.3-regime-sans-tva-fenetre':
            return hors('03:N3.1-regime-de-tva', 'la page sous la fenêtre est « Paramètres fiscaux · régime de TVA », dessinée en partie 03')
        c, prop = fermer_cible(e)
        if c is None:
            return None
        return page(c, 'page sous la fenêtre : la page de la partie dont le fond est le plus proche', True)
    if da == 'chcredgo':
        return page('E10.3-tva-lignes-de-la-ca3', 'le geste mène au bloc « crédit de TVA » de la page TVA : la carte du crédit de départ de S. Haddad')
    if da == 'crmod':
        return dessiner('Fenêtre « Modifier le crédit de TVA de départ »', 'aucune page de S. Haddad ne la montre (la page 14 du comptable est d\'un autre côté)')
    if da == 'grvoir':
        return affichage('« Voir les chiffres » d\'un graphique : détail affiché sur place (ecrans.md)')
    if da == 'm1nomannuler':
        return dessiner('Annulation de la nomination d\'un administrateur', 'aucune page dessinée ne montre ce résultat (même décision qu\'en parties 23 et 24)')
    if da == 'm1nomgarder':
        return dessiner('Nomination d\'un administrateur gardée', 'aucune page dessinée ne montre ce résultat (même décision qu\'en parties 23 et 24)')
    if da == 'demcree':
        return dessiner('Création de la démonstration de la société', 'aucune page ne montre la démonstration créée (partie 26 : seulement la carte retirée)')
    if da == 'umout':
        return hors('2:C1-connexion', 'après la déconnexion, l\'écran de connexion (partie 2)')
    if da == 'afgo':
        return page(CHARGES, '« Corriger » ouvre la page « Charges » sur la vue « Renvoyées au client » : la vue filtrée n\'est pas dessinée, la page Charges (la charge ↩ y figure) est la plus proche', True)
    if da == 'go':
        r = x['el'].get('data-r') or ''
        if '"t":"ventes"' in r:
            return page('N10.6-ventes-documents', 'nombre de ventes d\'un établissement : l\'écran « Ventes » de la société dessiné (colonne Établissement) ; celui de l\'établissement n\'est pas dessiné', True)
        if '"t":"dash"' in r:
            return hors('11:E11.1-tableau-de-bord-du-proprietaire', 'carte d\'un établissement : son tableau de bord, partie 11')
        if '"t":"charges"' in r:
            return page(CHARGES, '« Ajouter une charge » de « Achats et dépenses » : mène à la page « Charges » de la société')
        if '"t":"banque"' in r:
            return affichage('« Afficher plus » : montre plus d\'opérations de la même liste, sans autre écran')
        return None
    # ------------------------------------------------------------ pages sans data-a
    k = cle
    if k == 'contenu|noter une ca|':
        if pg == 'E10.3-a-faire-ca3-sans-majoration':
            return page('N10.1-noter-une-ca3-credit', '« Noter une CA3 » de septembre 2027 (estimation en crédit) : la fenêtre dessinée pour septembre 2027, crédit de 3 906 €')
        return page('N10.1-noter-une-ca3-tva-due', '« Noter une CA3 » : la fenêtre dessinée (novembre 2027, TVA à payer), même compte')
    if k == 'fenetre|noter la ca|':
        if 'refus' in pg:
            return page(pg, 'la note est refusée : la même fenêtre, avec le même refus affiché')
        tgt = {'N10.1-noter-une-ca3-tva-due': 'E10.3-tva-ecart-avec-la-note',
               'N10.1-noter-une-ca3-credit': 'E10.3-tva-ecart-avec-la-note',
               'N10.1-noter-une-ca3-sous-le-seuil': 'E10.3-tva-ecart-avec-la-note',
               'N10.1-noter-une-ca3-nouvelle-note': 'E10.3-tva-ecart-avec-la-note'}.get(pg)
        return page(tgt, 'la CA3 notée : la page TVA de la société sans cabinet lié avec l\'écart entre l\'estimation et la note (septembre 2027, crédit 3 906 € noté) ; autres chiffres que la fenêtre', True)
    if k == 'contenu|voir|':
        if pg == 'E10.3-a-faire-janvier':
            return page('N10.2-janvier-credit-de-l-annee', '« Voir » le crédit de 2027 (4 280 €) : la page du crédit de l\'année, même crédit, dessinée au 10/01/2028 (l\'« À faire » est au 15/01/2028)')
        if pg == 'E10.3-tva-societe-suspendue':
            return page('N10.2-societe-suspendue', 'société suspendue : la fiche de la demande en lecture seule')
        return page('N10.2-remboursement-demande', '« voir » de la ligne 26 : la fiche de la demande de remboursement de septembre 2027 (1 800 €), mêmes chiffres')
    if k == 'contenu|noter la décision|':
        if pg.startswith('N10.2-fenetre'):
            return page(pg, 'la fenêtre « Noter la décision » est déjà ouverte sur cette page')
        return page('N10.2-fenetre-noter-la-decision', '« Noter la décision » : la fenêtre dessinée, même demande de 1 800 €')
    if k == 'fenetre|noter la décision|':
        if pg == 'N10.2-fenetre-noter-la-decision':
            return page('N10.2-decision-notee', 'la décision est notée : la fiche avec sa décision et ses quatre parts, mêmes chiffres')
        return page(pg, 'la décision est refusée : la même fenêtre, avec le même refus affiché')
    if k == 'contenu|tva|':
        return page('E10.3-tva-sans-cabinet', 'fil d\'Ariane « TVA » : la page TVA de la société sans cabinet lié, même compte')
    if k in ('contenu|télécharger|', 'contenu|télécharger le détail|'):
        return affichage('téléchargement d\'un fichier (pièce, relevé ou détail) : le fichier est donné, l\'écran ne change pas ; aucune page à montrer')
    if k == 'contenu|importer un relevé|':
        return page('N10.5-importer-un-releve', '« Importer un relevé » : la fenêtre dessinée, même compte')
    if k == 'fenetre|importer|':
        if pg == 'N10.5-importer-un-releve':
            return page('N10.5-banque-comptes-et-operations', 'le relevé est importé : la page « Banque » avec ses relevés et ses opérations')
        return page(pg, 'l\'import est refusé : la même fenêtre, avec le même refus affiché')
    if k == 'contenu|partager avec mon cabinet|':
        return page('N10.5-partager-avec-mon-cabinet', '« Partager avec mon cabinet » : la fenêtre dessinée')
    if k == 'fenetre|partager|':
        return page('N10.5-banque-comptes-et-operations', 'la banque est partagée : la page « Banque » avec la puce « Partagé avec le cabinet · lecture seule »', True)
    if k == 'contenu|marquer comme recette|':
        return page('N10.6-recettes-marquer-une-recette', '« Marquer comme recette » : la fenêtre du geste, dessinée')
    if k == 'fenetre|marquer|':
        return page('N10.6-recettes-recette-marquee', 'la recette est marquée : la page « Recettes » après le geste')
    if k == 'contenu|corriger avec un motif|':
        if pg.startswith('E10.1'):
            return dessiner('Fenêtre « Corriger avec un motif » d\'une charge validée (extourne et charge nouvelle)', 'aucune page ne la montre pour une charge ; celle de N10.3 est la correction du prorata, pas d\'une charge')
        return page('N10.3-fenetre-corriger-avec-un-motif', '« Corriger avec un motif » du prorata définitif : la fenêtre dessinée')
    if k == 'contenu|saisir le prévisionnel|':
        return page('N10.3-fenetre-previsionnel', '« Saisir le prévisionnel » : la fenêtre dessinée')
    if k == 'contenu|le dire non représentatif|':
        return page('N10.3-fenetre-previsionnel', '« Le dire non représentatif » mène à la saisie d\'un prévisionnel : la fenêtre « Saisir le prévisionnel » (aucune fenêtre propre n\'est dessinée)', True)
    if k == 'contenu|confirmer le prorata définitif|':
        return page('N10.3-prorata-en-cours', 'le prorata définitif est confirmé : la carte du prorata confirmé (92 %, celui de 2026) est la plus proche ; celle de 2027 confirmé n\'est pas dessinée', True)
    if k == 'fenetre|enregistrer|' and pg == 'N10.3-fenetre-previsionnel':
        return page('N10.3-prorata-en-cours', 'le prévisionnel est enregistré : la carte du prorata de l\'année en cours', True)
    if k == 'fenetre|enregistrer la correction|':
        return page('N10.3-prorata-definitif-a-confirmer', 'la correction est enregistrée : la carte du prorata définitif de 2027 (autres chiffres que ceux de la fenêtre)', True)
    if k == 'contenu|confirmer|':
        return page('N10.3-prorata-definitif-a-confirmer', '« Confirmer » le prorata définitif de 2027 : la carte du prorata où se confirme, même date (15/01/2028)')
    if k == 'contenu|prorata de déduction|':
        if pg == 'E10.1-charges-societe-mixte-sans-prorata':
            return page('N10.3-prorata-premiere-annee', 'société mixte sans prorata prévisionnel : la carte « Prorata de déduction » sans prévisionnel (N10.3)')
        return page('N10.3-prorata-en-cours', 'lien sous « La TVA du mois » : la carte « Prorata de déduction » de l\'année en cours (N10.3)')
    if k == 'contenu|déposer une note de frais|':
        if pg == 'N10.4-deposer-une-note':
            return page(pg, 'la fenêtre de dépôt est déjà ouverte sur cette page')
        return page('N10.4-deposer-une-note', '« Déposer une note de frais » : la fenêtre de dépôt dessinée, même vendeur')
    if k == 'fenetre|déposer la note|':
        if pg == 'N10.4-piece-deja-deposee':
            return page(pg, 'la pièce est refusée comme déjà déposée : la même fenêtre, avec le même refus affiché')
        return page('N10.4-mes-notes-de-frais', 'la note est déposée « à valider » : la liste des notes du vendeur (la nouvelle note n\'est pas dans le dessin)', True)
    if k == 'contenu|remplacer la pièce|':
        if pg == 'N10.4-remplacer-la-piece':
            return page(pg, 'la fenêtre de remplacement est déjà ouverte sur cette page')
        return page('N10.4-remplacer-la-piece', '« Remplacer la pièce » d\'une note renvoyée : la fenêtre dessinée')
    if k == 'fenetre|remplacer la pièce|':
        return page('N10.4-mes-notes-de-frais', 'la pièce est remplacée, la note revient « à valider » : la liste des notes (la note n\'y est pas encore « à valider » dans le dessin)', True)
    if k in ('contenu|ajouter un trajet|', 'fenetre|ajouter un trajet|'):
        return dessiner('Fenêtre « Ajouter un trajet » (déplacement avec mon véhicule, notes de frais)', 'les pages « trajets » N10.7 à N10.11 ne sont plus dans la galerie : aucun écran ne la montre')
    if k == 'contenu|noter une échéance|':
        return page('E10.5-noter-une-echeance', '« Noter une échéance » : la fenêtre dessinée')
    if k == 'fenetre|noter l’échéance|':
        return page('E10.5-impots-et-taxes', 'l\'échéance est notée : la liste des échéances (la nouvelle échéance n\'est pas dans le dessin)', True)
    if k == 'contenu|voir la demande et la décision|':
        return page('N10.2-remboursement-demande', 'ligne 26 de la CA3 de septembre 2027 : la fiche de la demande (1 800 €) et de sa décision')
    if k == 'contenu|ajouter un avoir|':
        return page(WIN, 'l\'avoir d\'un fournisseur se dépose « comme une charge » (charges-et-tva.md) : la fenêtre « Ajouter une charge » ; aucune fenêtre propre à l\'avoir n\'est dessinée', True)
    if k == 'contenu|reprendre ce mois-ci|':
        return dessiner('Choix du mois de « Reprendre ce mois-ci » : nouvelle charge « à valider » reprise de la charge validée', 'aucune page ne la montre ; seule la phrase de la règle la décrit')
    if k == 'contenu|enregistrer|' and pg == 'E10.3-regime-sans-tva-fenetre':
        return hors('03:N3.1-regime-de-tva-franchise', 'régime sans TVA enregistré : « Paramètres fiscaux · régime de TVA » (franchise en base), dessiné en partie 03')
    if k == 'fenetre|choisir ce régime|':
        return hors('03:N3.1-regime-de-tva-franchise', 'régime sans TVA choisi : « Paramètres fiscaux · régime de TVA » (franchise en base), dessiné en partie 03')
    if k.startswith(('contenu|fac-', 'contenu|tk-', 'contenu|av-')):
        pre = lab.split('-')[0].lower()
        if pre == 'tk':
            return hors('06:N6.3-ticket', 'numéro d\'un ticket : le ticket dans son établissement, partie 06')
        if pre == 'fac':
            return hors('07:E7.6-fiche-facture-envois', 'numéro d\'une facture : la fiche de la facture dans son établissement, partie 07')
        return hors('06:E6.4-fiche-avoir-d-annulation', 'numéro d\'un avoir : la fiche d\'un avoir dans son établissement, partie 06')
    return None


def main():
    inv, els = attrs.charger()
    P = {p['page']: p for p in inv['pages']}
    for p in inv['pages']:
        p['fermer'] = next((e for e in p['elements'] if e['zone'] == 'fenetre' and e['libelle'] == 'Fermer'), None)
    res = {}
    manque = collections.Counter()
    for p in inv['pages']:
        for e in p['elements']:
            if e['decision']['etat'] != 'a_decider':
                continue
            d = decide(p['page'], e, els[p['page']][e['i']], P)
            if d is None:
                manque[e['cle']] += 1
                continue
            res[(p['page'], e['i'])] = (e, d)
    sig = lambda d: json.dumps(d, sort_keys=True, ensure_ascii=False)
    par_cle = collections.defaultdict(list)
    for (pg, i), (e, d) in res.items():
        par_cle[e['cle']].append((pg, i, e['libelle'], d))
    regles, elements = [], []
    for cle, lst in par_cle.items():
        cnt = collections.Counter(sig(d) for _, _, _, d in lst)
        dom, n = cnt.most_common(1)[0]
        if n >= 2 or len(lst) == 1 and False:
            r = dict(json.loads(dom)); r['cle'] = cle
            regles.append(r)
        else:
            dom = None
        for pg, i, lab, d in lst:
            if dom is not None and sig(d) == dom:
                continue
            el = {'page': pg, 'index': i, 'libelle': lab}
            el.update(d)
            elements.append(el)
    out = {'partie': '10', 'commencer': 'E10.3-tva-sans-cabinet', 'regles': sorted(regles, key=lambda r: r['cle']), 'elements': elements}
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'decisions.json'), 'w'), ensure_ascii=False, indent=1)
    print('règles', len(regles), 'éléments', len(elements), 'décidés', len(res))
    print('SANS DÉCISION :', dict(manque))

main()
