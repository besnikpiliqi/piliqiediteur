# Génère parties/14/decisions.json à partir de l'inventaire (python3 -I gen.py)
import json, re, collections, os
R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/14/'
inv = json.load(open(R + 'inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}
def cpt(p): return PAGES[p]['compte'][:2]
def dos(p):
    m = PAGES[p]['menu_actif']
    return m[0][:4] if m and m[0][:1] == '0' else ''

# ---------- cabinet : tableaux de cibles ----------
DOSSIERS_LIST = {'CD': '13:R13.3-dossiers-proprietaire'}
DOSSIERS_LIST_DEF = '13:R13.3-dossiers-membre'
# onglets du dossier : (compte, dossier) -> cible exacte ; repli : page d'Inès B. (autre compte, même côté)
TAB = {
 ('IB','0633'): {'journaux':'R14.1-journal-encaissements','charges':'R14.2-charges-collaboratrice','tva':'N14.4-tva-sur-la-marge-cabinet','ventes et achats':'R14.1-mois-par-mois','suivi des pièces':'R14.1-suivi-des-pieces','mois par mois':'R14.1-mois-par-mois'},
 ('IB','0655'): {'journaux':'R14.1-journal-achats','ventes et achats':'R14.1-journal-achats','suivi des pièces':'R14.1-suivi-des-pieces'},
 ('IB','0512'): {'ventes et achats':'R14.1-avant-votre-lien','suivi des pièces':'R14.1-avant-votre-lien'},
 ('PR','0702'): {'journaux':'R14.1-journal-ventes','charges':'R14.2-charges-sans-signataire','ventes et achats':'R14.1-journal-ventes'},
 ('PR','0641'): {'charges':'R14.2-charges-sans-report-du-credit','tva':'N14.4-lien-sans-tous-les-etablissements'},
 ('SV','0427'): {'charges':'R14.2-charges-assistante','ventes et achats':'R14.1-role-assistante','suivi des pièces':'R14.1-role-assistante'},
 ('CD','0702'): {'ventes et achats':'R14.1-cabinet-non-verifie','journaux':'R14.1-cabinet-non-verifie'},
 ('CD','0655'): {'ventes et achats':'R14.1-case-close','journaux':'R14.1-case-close'},
 ('CD','0641'): {'ventes et achats':'R14.1-journal-clotures','journaux':'R14.1-journal-clotures'},
}
TAB_REPLI = {'journaux':'R14.1-journal-encaissements','charges':'R14.2-charges-collaboratrice','tva':'N14.4-tva-sur-la-marge-cabinet','ventes et achats':'R14.1-mois-par-mois','suivi des pièces':'R14.1-suivi-des-pieces','mois par mois':'R14.1-mois-par-mois'}
def tab(page, nom):
    c, d = cpt(page), dos(page)
    t = TAB.get((c, d), {}).get(nom)
    if t: return t, True
    # même compte, autre dossier : première page du compte pour cet onglet
    for (cc, dd), m in TAB.items():
        if cc == c and nom in m: return m[nom], False
    return TAB_REPLI[nom], False

# menu d'un dossier : compte -> {numéro: page}
MENU_DOSSIER = {
 'IB': {'0512':'R14.1-avant-votre-lien','0633':'R14.1-mois-par-mois','0655':'R14.1-journal-achats'},
 'CD': {'0702':'R14.1-cabinet-non-verifie','0655':'R14.1-case-close','0641':'R14.1-journal-clotures'},
 'PR': {'0702':'R14.1-journal-ventes','0641':'R14.2-charges-sans-report-du-credit'},
 'SV': {'0427':'R14.1-role-assistante'},
 'ML': {'0633':'R14.2-role-sans-acces'},
}
# dossier sans page de ce compte : écran dessiné pour un autre compte (partie 14) ou en partie 15
HORS_DOSSIER = {
 '0427': '14:R14.1-role-assistante', '0512': '14:R14.1-avant-votre-lien', '0633': '14:R14.1-mois-par-mois',
 '0641': '14:R14.1-journal-clotures', '0655': '14:R14.1-journal-achats', '0702': '14:R14.1-journal-ventes',
 '0731': None,
}
NOMS_DOSSIER = {'atelier morel':'0427','hôtel des tilleuls':'0512','lebrun mobile':'0633','mobile express':'0641','troc multimédia':'0655','maison ferrand':'0702'}
TELECH_MENU = {'CD':'R14.4-telecharger-les-documents','PR':'R14.4-clients-du-membre','SV':'R14.4-aucun-dossier'}
TELECH_HORS = {'IB':'14:R14.4-clients-du-membre','ML':'14:R14.4-aucun-dossier'}
TELECH_BTN = {'IB':'R14.4-clients-du-membre','PR':'R14.4-clients-du-membre','SV':'R14.4-aucun-dossier','CD':'R14.4-telecharger-les-documents','ML':'R14.4-aucun-dossier'}
ACCUEIL = {'CD':'13:R13.1-accueil-proprietaire','PR':'13:R13.2-accueil-chef-de-mission','SV':'13:R13.2-accueil-assistante-paie','IB':'13:R13.2-accueil-chef-de-mission','ML':'13:R13.2-accueil-membre-sans-role'}
PORTEFEUILLE = {'CD':'13:R13.3-dossiers-proprietaire'}

# ---------- société (expert-comptable déclaré JP) ----------
SOC_MENU = {
 'bonjour':'N14.3-bonjour-expert-comptable', 'tr troc multimédia siren':'N14.3-bonjour-expert-comptable',
 'ventes et achats':'N14.1-ventes-et-achats-journaux', 'charges':'E14.1-charges-expert-comptable',
 'tva':'E14.2-tva-credit-a-verifier', 'télécharger les documents':'E14.3-telecharger-etat-du-stock',
 'la société':'E14.4-identite-en-lecture-seule',
}
JM_MENU_HORS = {
 'charges':('10:E10.1-charges-entete-et-tva-du-mois','Charges de la société : dessinées en partie 10 pour le propriétaire de Mobile Express (même côté, autre société) ; en partie 14 seule la page de l’expert-comptable déclaré existe (autre compte, règle 7)'),
 'tva':('14:E14.2-tva-credit-a-verifier','TVA : la page E14.2 dit « Vous voyez le même écran que votre comptable » ; dessinée pour Jean P. (autre compte, règle 7)'),
 'télécharger les documents':('11:E11.4-telecharger-les-documents-de-la-societe','Télécharger les documents de la société : écran de la partie 11'),
}

out_rules = []   # décisions par élément (page, index) -> dict
def D(page, e, **kw):
    kw['_p'] = page; kw['_i'] = e['i']; kw['_l'] = e['libelle']; kw['_k'] = e['cle']
    out_rules.append(kw)

def page_(p, e, cible, raison, ap=False):
    D(p, e, decision='page', cible=cible, raison=raison, au_plus_proche=True if ap else None)
def hors(p, e, ch, raison): D(p, e, decision='hors', cible_hors=ch, raison=raison)
def aff(p, e, raison): D(p, e, decision='affichage', raison=raison)
def dess(p, e, ecran, raison): D(p, e, decision='a_dessiner', ecran=ecran, raison=raison)
def sans(p, e, raison): D(p, e, decision='sans_effet', raison=raison)

CAB = ('IB','CD','PR','SV','ML')
inconnus = []
for pg in inv['pages']:
    p = pg['page']; c = cpt(p); d = dos(p); cab = pg['sp'] == 'cab'
    for e in pg['elements']:
        if e['decision'].get('etat') != 'a_decider': continue
        z = e['zone']; lab = e['libelle']; l = lab.lower(); da = e['data_a'] or ''
        # ------------------ MENU ------------------
        if z == 'menu':
            m = re.sub(r'\s+', ' ', re.sub(r'\d+', '', l)).strip()
            if cab:
                if m.startswith('ca cabinet exemple'):
                    if c == 'CD': hors(p, e, ACCUEIL[c], 'tuile du cabinet : l’accueil du cabinet, partie 13 (règle 7 : pas de page du même compte en partie 14)')
                    else: hors(p, e, ACCUEIL[c], 'tuile du cabinet : l’accueil du cabinet, partie 13 (page du rôle le plus proche ; aucune page de ce compte en partie 14)')
                elif m == 'portefeuille':
                    hors(p, e, PORTEFEUILLE.get(c, DOSSIERS_LIST_DEF), '« Portefeuille » : la liste des dossiers, partie 13')
                elif m.startswith('règles fiscales'):
                    hors(p, e, '03:E3.4-veille-du-cabinet-versions', 'veille et mises à jour du cabinet : dessinée en partie 03')
                elif m == 'nouveau dossier':
                    hors(p, e, '13:R13.3-nouveau-dossier', '« Nouveau dossier » du cabinet : écran de la partie 13')
                elif m == 'télécharger les documents':
                    if c in TELECH_MENU: page_(p, e, TELECH_MENU[c], '« Télécharger les documents » : la page de la partie pour le même compte')
                    else: hors(p, e, TELECH_HORS[c], 'règle 7 : « Télécharger les documents » est dessinée en partie 14 pour un autre compte du cabinet (rien pour ce compte) ; une entrée de menu ne mène jamais à la page d’un autre compte')
                else:
                    num = None
                    for nm, n in NOMS_DOSSIER.items():
                        if m.endswith(nm): num = n
                    if num is None: inconnus.append((p, e['i'], lab)); continue
                    t = MENU_DOSSIER.get(c, {}).get(num)
                    if t: page_(p, e, t, 'entrée du dossier %s : sa première page de la partie pour le même compte' % num)
                    else:
                        ch = HORS_DOSSIER[num]
                        if num == '0427' and c == 'CD': ch = '15:R15.1-echanges-du-dossier'
                        if num == '0633' and c == 'CD': ch = '15:R15.1-echanges-sans-echange'
                        if num == '0427' and c == 'PR': ch = '15:R15.1-echanges-sans-paie'
                        hors(p, e, ch, 'règle 7 : le dossier %s n’a aucune page de ce compte en partie 14 ; écran dessiné pour un autre compte ou en partie 15 (candidat à relire)' % num)
            else:
                if c == 'JP':
                    t = SOC_MENU.get(m)
                    if t: page_(p, e, t, 'entrée « %s » : la page de la partie pour le même compte (Jean P.)' % lab)
                    elif m == 'justificatifs':
                        dess(p, e, 'Justificatifs de la société lus par l’expert-comptable déclaré (liste des justificatifs déposés hors d’une demande)', 'aucune page de aucune partie ne montre « Justificatifs » (le plus proche, « Pièces » du dossier d’un cabinet, partie 16, est la tenue comptable) ; l’entrée est dans le menu de N14.3')
                    else: inconnus.append((p, e['i'], lab))
                elif c == 'JM':
                    ch, r = JM_MENU_HORS[m]
                    hors(p, e, ch, r)
                else: inconnus.append((p, e['i'], lab))
            continue
        # ------------------ FENÊTRE / CONTENU ------------------
        if da in ('chcase',): aff(p, e, 'choisit le mois montré dans la liste du dessous (« Charges de novembre 2027 ») : change l’affichage seulement'); continue
        if da == 'chadd' or l in ('·',) or l.startswith('ajouter une charge'):
            hors(p, e, '04:E4.12-charges-fournisseur-de-la-societe', 'formulaire « Ajouter une charge » : dessiné en partie 04 (société du propriétaire, même côté)'); continue
        if da == 'chtypes' or da == 'chtyadd':
            sans(p, e, 'retiré pour l’expert-comptable déclaré (F14.9, charges-et-tva.md l. 31) : le dessin le montre comme l’écran existant, il n’agit pas pour lui'); continue
        if da == 'chview' or l == 'pièce':
            aff(p, e, 'ouvre le fichier de la pièce du fournisseur : aucun écran de PILIQI'); continue
        if da == 'chsc':
            hors(p, e, '04:E4.12-charges-fournisseur-de-la-societe', '« Écrire les chiffres » d’une pièce déposée sans chiffres : le formulaire de charge, dessiné en partie 04 (candidat à relire)'); continue
        if da == 'chdel' or l == 'supprimer':
            page_(p, e, p, 'la charge supprimée disparaît de la liste : la même page, sans la ligne (état voisin, au plus proche)', True); continue
        if da == 'chetat':
            page_(p, e, 'E14.3-telecharger-etat-du-stock', '« Télécharger » : la page « Télécharger les documents » de la société, même compte', False); continue
        if da in ('dlracc', 'dltout', 'dlpage'):
            aff(p, e, 'choix de la période, sélection ou page de la liste : change l’affichage seulement'); continue
        if l == 'télécharger' and p.startswith('R14.4'):
            aff(p, e, 'télécharge le fichier prêt : aucun écran'); continue
        if l in ('télécharger en csv','télécharger en xlsx','télécharger le pdf') or (l == 'télécharger' and p.startswith('E14.3')):
            aff(p, e, 'télécharge le fichier que la fenêtre ou la liste montre : aucun autre écran'); continue
        if l == 'télécharger':
            t = TELECH_BTN[c] if cab else 'E14.3-telecharger-etat-du-stock'
            page_(p, e, t, '« Télécharger » du dossier : la page « Télécharger les documents », même compte' if c in TELECH_MENU else '« Télécharger » du dossier : la page « Télécharger les documents » du cabinet dessinée pour un autre compte (autres données)', c not in TELECH_MENU); continue
        if l == 'dossiers':
            hors(p, e, DOSSIERS_LIST.get(c, DOSSIERS_LIST_DEF), 'fil d’Ariane « Dossiers » : la liste des dossiers du cabinet, partie 13'); continue
        if l in ('charges','tva','ventes et achats','mois par mois','suivi des pièces') or l.startswith('suivi des pièces') and cab and z == 'contenu' and da == '':
            nm = 'suivi des pièces' if l.startswith('suivi des pièces') else l
            if cab:
                t, ex = tab(p, nm)
                if t == p: aff(p, e, 'onglet déjà ouvert'); continue
                page_(p, e, t, 'onglet « %s » du dossier : %s' % (lab.strip(), 'sa page dessinée pour le même compte et le même dossier' if ex else 'la page dessinée la plus proche (même onglet, autre dossier ou autre compte du cabinet : autres données)'), not ex); continue
        # société : onglets des journaux
        if not cab and z == 'contenu' and l in ('journaux','mois par mois','suivi des pièces','ventes','achats','encaissements','clôtures de caisse'):
            T = {'journaux':'N14.1-ventes-et-achats-journaux','mois par mois':'N14.1-ventes-et-achats-mois-par-mois','suivi des pièces':'N14.1-ventes-et-achats-suivi-des-pieces','achats':'N14.1-ventes-et-achats-journaux'}
            if l in T:
                t = T[l]
                if p == 'N14.1-ventes-et-achats-case-fermee' and l == 'journaux': t = p
                if t == p: aff(p, e, 'onglet déjà ouvert'); continue
                page_(p, e, t, 'onglet « %s » de « Ventes et achats » : la page de la partie, même compte' % lab); continue
            H = {'ventes':'R14.1-journal-ventes','encaissements':'R14.1-journal-encaissements','clôtures de caisse':'R14.1-journal-clotures'}
            page_(p, e, H[l], 'journal « %s » : le même écran, dessiné pour un autre compte du côté cabinet (l’expert-comptable déclaré en est) : autres données' % lab, True); continue
        # ---- gestes de contenu et de fenêtre propres à chaque page ----
        if l == 'exporter' and z == 'contenu':
            if cab: page_(p, e, 'R14.1-export', '« Exporter » : la fenêtre d’export (CSV ou XLSX), %s' % ('même compte (Paul R.)' if c == 'PR' else 'dessinée pour Paul R. (autres données)'), c != 'PR')
            else: page_(p, e, 'R14.1-export', '« Exporter » : la fenêtre d’export, dessinée pour Paul R. (autre compte du côté cabinet : l’expert-comptable déclaré en est ; autres données)', True)
            continue
        if l == 'exporter' and z == 'fenetre':
            aff(p, e, 'télécharge le fichier CSV ou XLSX : aucun autre écran'); continue
        if l.startswith('préparer le zip du mois') and z == 'contenu':
            if cab: page_(p, e, 'R14.1-zip-du-mois', '« Préparer le ZIP du mois » : la fenêtre de préparation, %s' % ('même compte (Paul R.)' if c == 'PR' else 'dessinée pour Paul R. (autres données)'), c != 'PR')
            else: page_(p, e, 'R14.1-zip-du-mois', '« Préparer le ZIP du mois » : la fenêtre de préparation, dessinée pour Paul R. (autre compte du côté cabinet : l’expert-comptable déclaré en est ; autres données)', True)
            continue
        if l == 'préparer le zip' and z == 'fenetre':
            page_(p, e, 'R14.4-telechargement-pret-et-expire', 'le ZIP se prépare : la liste « Vos téléchargements » (prêts, en préparation, expirés), même compte (Paul R.)'); continue
        if l == 'préparer le téléchargement':
            page_(p, e, 'R14.4-telechargement-pret-et-expire', 'le téléchargement se prépare : la liste « Vos téléchargements », %s' % ('même compte (Paul R.)' if c == 'PR' else 'dessinée pour Paul R. (autres données)'), c != 'PR'); continue
        if l.startswith('afficher les') and 'lignes suivantes' in l:
            aff(p, e, 'affiche la suite des lignes de la page déjà chargée : change l’affichage seulement'); continue
        if l == 'afficher' and da == 'go':
            hors(p, e, '1b:E1.1-journal-d-audit-periode-et-export', 'détail d’une entrée du journal d’audit : écran du journal dessiné en partie 1b (candidat à relire)'); continue
        if l.startswith('ouvrir « mois par mois'):
            page_(p, e, 'R14.1-mois-par-mois', '« Ouvrir Mois par mois » : la vue du même dossier (Lebrun Mobile), même compte'); continue
        if l.startswith('voir l’état du stock'):
            if cab: page_(p, e, 'N14.2-etat-du-stock-cabinet', 'fenêtre « État du stock à une date » du cabinet : même compte (Inès B.), même dossier')
            else:
                t = 'N14.2-etat-du-stock-expert-comptable'
                if p == t: aff(p, e, 'la fenêtre est déjà ouverte')
                else: page_(p, e, t, 'fenêtre « État du stock à une date » de l’expert-comptable déclaré : même compte (Jean P.)')
            continue
        if l == 'poser une question':
            t = 'R14.1-piece-et-questions' if cab else 'N14.1-ventes-et-achats-piece-ouverte'
            if p == t: page_(p, e, p, 'la question posée se lit dans le fil de la même fenêtre', True)
            else: page_(p, e, t, 'fenêtre de la pièce avec le fil des questions : %s' % ('dessinée pour Inès B., dossier Troc Multimédia (autres données)' if cab and c != 'IB' else 'même compte, même dossier'), cab and c != 'IB')
            continue
        if l in ('remettre à traiter','marquer traitée','marquer traitées'):
            t = 'R14.1-suivi-des-pieces' if cab else 'N14.1-ventes-et-achats-suivi-des-pieces'
            page_(p, e, t, 'la pièce change d’état (À traiter / Traitée) : la liste du suivi des pièces qui montre ces états, au plus proche', True); continue
        if l == 'fermer' and z == 'fenetre':
            F = {'R14.1-export':'R14.1-journal-ventes','R14.1-zip-du-mois':'R14.1-journal-ventes','R14.1-piece-et-questions':'R14.1-suivi-des-pieces',
                 'R14.1-ticket-ouvert':'R14.1-journal-clotures','N14.2-etat-du-stock-cabinet':'R14.1-mois-par-mois',
                 'N14.2-etat-du-stock-expert-comptable':'N14.1-ventes-et-achats-mois-par-mois','N14.2-etat-du-stock-sans-produit':'N14.1-ventes-et-achats-mois-par-mois',
                 'N14.1-ventes-et-achats-piece-ouverte':'N14.1-ventes-et-achats-suivi-des-pieces'}
            page_(p, e, F[p], '« Fermer » : la page sous la fenêtre (ou l’état dessiné le plus proche)', True); continue
        if l == 'annuler' and z == 'fenetre':
            page_(p, e, 'R14.1-journal-ventes', '« Annuler » : la page sous la fenêtre : le journal d’où s’ouvre la fenêtre (même compte, même dossier)', True); continue
        if l in ('modifier','corriger') and z == 'contenu' and cab:
            if l == 'corriger':
                hors(p, e, '17:F17.12-R14.2-charges-collaboratrice', 'fenêtre « Corriger » une charge : dessinée en partie 17 (F17.12, correction de R14.2)'); continue
            hors(p, e, '04:E4.12-charges-fournisseur-de-la-societe', '« Modifier » une charge : le formulaire de charge, dessiné en partie 04 (société du propriétaire, même côté ; candidat à relire)'); continue
        if l == 'renvoyer' and z == 'contenu':
            if cab: page_(p, e, 'R14.2-renvoyer-une-charge', 'fenêtre « Renvoyer au client » : ' + ('même compte, même dossier' if c == 'IB' else 'dessinée pour Inès B. (autres données)'), c != 'IB')
            else: page_(p, e, 'R14.2-renvoyer-une-charge', 'fenêtre « Renvoyer au client » : dessinée pour Inès B. (autre compte du côté cabinet ; autres données)', True)
            continue
        if l == 'valider' and z == 'contenu':
            page_(p, e, p, 'la charge passe à « Validée par le cabinet » : la même liste, avec la ligne dans l’état voisin (au plus proche)', True); continue
        if l == 'renvoyer au client' and z == 'fenetre':
            page_(p, e, 'R14.2-charges-collaboratrice', 'la charge passe à « Renvoyée au client » (case rouge) : la liste des charges, même compte', True); continue
        if p.startswith('E14.1') and l == 'valider les 3 charges':
            page_(p, e, p, 'les trois charges passent à « Validée par le cabinet » : la même page, au plus proche', True); continue
        if p.startswith('E14.1') and l == 'voir les charges à valider':
            aff(p, e, 'filtre « À valider » de la vue : change l’affichage seulement'); continue
        if p.startswith('E14.1') and l == 'corriger':
            hors(p, e, '17:F17.12-E14.1-charges-expert-comptable', 'fenêtre « Corriger » une charge : dessinée en partie 17 (F17.12, correction de E14.1)'); continue
        if p.startswith('E14.2') and l == 'confirmer le crédit':
            dess(p, e, 'TVA après « Confirmer le crédit » : bandeau « à vérifier » retiré, crédit marqué vérifié', 'aucune page ne montre la TVA après la confirmation du crédit de départ (charges-et-tva.md l. 112)'); continue
        if p.startswith('E14.2') and l == 'corriger':
            dess(p, e, 'Fenêtre pour corriger le crédit de TVA de départ avec un motif obligatoire', 'aucune page ne montre cette fenêtre (charges-et-tva.md l. 112)'); continue
        if p.startswith('E14.2') and l == 'noter une ca3':
            page_(p, e, 'E14.2-noter-une-ca3', '« Noter une CA3 » : la fenêtre, même compte (Jean P.)'); continue
        if p.startswith('E14.2') and da == 'crmod':
            page_(p, e, 'E14.2-noter-une-ca3', '« Modifier » la CA3 notée : la fenêtre « Noter une CA3 », au plus proche', True); continue
        if p.startswith('E14.2') and l == 'noter la ca3':
            hors(p, e, '10:E10.3-tva-sans-cabinet', 'CA3 notée : la TVA de la société avec ses CA3 notées, dessinée en partie 10 (candidat à relire)'); continue
        if p.startswith('E14.4') and l == 'enregistrer':
            sans(p, e, 'page en lecture seule pour l’expert-comptable déclaré : le bouton n’agit pas'); continue
        if p == 'N14.3-bonjour-expert-comptable':
            T = {'ouvrir le suivi':'N14.1-ventes-et-achats-suivi-des-pieces','lire la réponse':'N14.1-ventes-et-achats-piece-ouverte','ouvrir les charges':'E14.1-charges-expert-comptable','ouvrir la tva':'E14.2-tva-credit-a-verifier'}
            page_(p, e, T[l], '« %s » de l’accueil : la page de la partie, même compte (Jean P.)' % lab); continue
        inconnus.append((p, e['i'], lab, z, da))

print('inconnus', len(inconnus)); 
for x in inconnus[:80]: print(x)

# ---------- compression en règles ----------
def sig(d):
    return json.dumps({k: v for k, v in d.items() if not k.startswith('_') and v is not None}, ensure_ascii=False, sort_keys=True)
byk = collections.defaultdict(list)
for d in out_rules: byk[(d['_k'], d['_p'])].append(d)
groups = collections.defaultdict(list)   # (cle, sig) -> pages
elements = []
for (k, pg), ds in byk.items():
    if len({sig(d) for d in ds}) == 1:
        groups[(k, sig(ds[0]))].append(pg)
    else:
        for d in ds:
            x = {kk: vv for kk, vv in d.items() if not kk.startswith('_') and vv is not None}
            x.update({'page': d['_p'], 'index': d['_i'], 'libelle': d['_l']})
            elements.append(x)

# ---------- 2e passe : onglets du dossier décidés « affichage » par le moteur alors qu'une page les montre ----------
CURTAB = {}
for q in ('journal-achats','journal-clotures','journal-encaissements','journal-ventes','case-close','ticket-ouvert','cabinet-non-verifie','societe-suspendue','huit-cases-fermees','export','zip-du-mois'): CURTAB['R14.1-'+q] = 'journaux'
for q in ('mois-par-mois','mois-par-mois-exercice'): CURTAB['R14.1-'+q] = 'mois par mois'
for q in ('avant-votre-lien','mois-sans-piece','piece-et-questions','role-assistante','suivi-des-pieces'): CURTAB['R14.1-'+q] = 'suivi des pièces'
CURTAB['N14.2-etat-du-stock-cabinet'] = 'mois par mois'
DOSS_HORS = {'synthèse':'16:Q16.2-tuiles-et-graphique-de-la-synthese','fiche':'16:R16.2-fiche-chef-de-mission','pièces':'16:R16.3-pieces-tenue-par-mon-cabinet','banque':'16:R16.4-banque-tenue-par-mon-cabinet','écritures':'16:N16.6-fiche-ecriture-validee','comptes':'16:N16.3-lettrage-partiel','contrôles':'17:N17.1-cloture-role-refuse','conseil et is':'17:N17.2-liasse-preparee','mission':'17:R17.4-mission-collaboratrice-son-temps','échanges':'15:R15.1-echanges-membre-retire'}
CURDOS = {}
for q in list(CURTAB): CURDOS[q] = 'ventes et achats'
CURDOS['N14.2-etat-du-stock-cabinet'] = 'ventes et achats'
ovr = []
def O(p, e, **kw):
    kw.update({'page': p, 'index': e['i'], 'libelle': e['libelle']}); ovr.append({k: v for k, v in kw.items() if v is not None})
for pg in inv['pages']:
    if pg['sp'] != 'cab': continue
    p = pg['page']
    for e in pg['elements']:
        dd = e['decision']
        if e['zone'] != 'contenu' or dd.get('etat') != 'decide': continue
        nm = re.sub(r'\s+', ' ', re.sub(r'\d+', '', e['libelle'].lower())).strip()
        motif = dd.get('motif', '')
        if nm in DOSS_HORS and dd['action'] == 'affichage' and 'aucune page' in motif:
            O(p, e, decision='hors', cible_hors=DOSS_HORS[nm], raison='onglet « %s » du dossier : écran dessiné dans une autre partie (même cible que les pages d’Inès B.) ; candidat à relire' % e['libelle'].strip())
        elif nm in ('charges', 'tva', 'ventes et achats') and dd['action'] == 'affichage' and 'aucune page' in motif:
            t, ex = tab(p, nm)
            O(p, e, decision='page', cible=t, au_plus_proche=None if ex else True, raison='onglet « %s » du dossier : %s' % (e['libelle'].strip(), 'sa page dessinée pour le même compte et le même dossier' if ex else 'la page dessinée la plus proche (même onglet, autre dossier ou autre compte du cabinet : autres données)'))
        elif nm in ('journaux', 'mois par mois', 'suivi des pièces') and p in CURTAB:
            if nm == CURTAB[p]:
                if dd['action'] != 'affichage': O(p, e, decision='affichage', raison='onglet déjà ouvert sur cette page')
            else:
                t, ex = tab(p, nm)
                if dd['action'] == 'page' and dd.get('cible') == t: continue
                O(p, e, decision='page', cible=t, au_plus_proche=None if ex else True, raison='onglet « %s » du dossier : %s' % (e['libelle'].strip(), 'sa page dessinée pour le même compte et le même dossier' if ex else 'la page dessinée la plus proche (autre dossier ou autre compte du cabinet : autres données)'))
elements.extend(ovr)

regles = []
for (k, s), pgs in sorted(groups.items()):
    r = {'cle': k}; r.update(json.loads(s)); 
    if len(pgs) < len({p['page'] for p in inv['pages'] if any(e['cle'] == k and e['decision'].get('etat') == 'a_decider' for e in p['elements'])}):
        r['pages'] = sorted(pgs)
    regles.append(r)
dec = {'partie': '14', 'commencer': 'N14.3-bonjour-expert-comptable', 'regles': regles, 'elements': elements}
json.dump(dec, open(R + 'decisions.json', 'w'), ensure_ascii=False, indent=1)
print('règles', len(regles), 'éléments', len(elements), 'décisions', len(out_rules))
