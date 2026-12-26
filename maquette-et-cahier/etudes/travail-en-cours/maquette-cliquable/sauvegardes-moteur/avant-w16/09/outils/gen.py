"""Génère parties/09/decisions.json à partir de inventaire.json (clés et libellés recopiés de l'inventaire)."""
import json, re, fnmatch, sys, os
RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/09'
inv = json.load(open(RACINE + '/inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}
CLES = {}
for p in inv['pages']:
    for e in p['elements']:
        CLES.setdefault(e['cle'], []).append((p['page'], e))

regles, elements = [], []


def cle_de(debut):
    """Clé exacte de l'inventaire commençant par `debut` (ou `debut` tel quel s'il contient « * »)."""
    if '*' in debut or debut in CLES:
        return debut
    c = [k for k in CLES if k.startswith(debut)]
    if len(c) != 1:
        raise SystemExit('clé ambiguë ou inconnue : %r -> %r' % (debut, c[:5]))
    return c[0]


def R(debut, decision, raison, pages=None, **kw):
    r = {'cle': cle_de(debut), 'decision': decision, 'raison': raison}
    if pages:
        r['pages'] = pages
    r.update(kw)
    regles.append(r)


def P(debut, cible, raison, pages=None, **kw):
    R(debut, 'page', raison, pages, cible=cible, **kw)


def H(debut, cible_hors, raison, pages=None):
    R(debut, 'hors', raison, pages, cible_hors=cible_hors)


def D(debut, ecran, raison, pages=None):
    R(debut, 'a_dessiner', raison, pages, ecran=ecran)


def A(debut, raison, pages=None):
    R(debut, 'affichage', raison, pages)


def el(page, i, decision, raison, **kw):
    e = [x for x in PAGES[page]['elements'] if x['i'] == i][0]
    d = {'page': page, 'index': i, 'libelle': e['libelle'], 'decision': decision, 'raison': raison}
    d.update(kw)
    elements.append(d)


def els(page, motif, decision, raison, **kw):
    """Tous les éléments à décider de la page dont le libellé correspond au motif (regex)."""
    n = 0
    for e in PAGES[page]['elements']:
        if e['decision']['etat'] != 'decide' and re.search(motif, e['libelle']) and not e['cle'].startswith('menu|'):
            el(page, e['i'], decision, raison, **kw)
            n += 1
    if not n:
        raise SystemExit('aucun élément %r sur %s' % (motif, page))
    return n


def el_nth(page, motif, rang, decision, raison, **kw):
    c = [e for e in PAGES[page]['elements'] if e['decision']['etat'] != 'decide' and re.search(motif, e['libelle']) and not e['cle'].startswith('menu|')]
    el(page, c[rang]['i'], decision, raison, **kw)


# ---------------------------------------------------------------- ensembles de pages
NC = ['N9.1-plateforme-non-connectee', 'N9.1-connecter', 'N9.1-connecter-mot-de-passe-incorrect', 'N9.1-plateforme-deconnectee',
      'N9.1-plateforme-en-attente-de-l-accord', 'N9.1-plateforme-societe-non-validee', 'N9.1-declarer-la-taille', 'N9.8-a-rattraper-non-connectee']
SH_ETAB = ['N9.4-facture-recue-a-traiter', 'N9.4-facture-recue-charge', 'N9.4-facture-recue-importee', 'N9.4-facture-recue-achat-valide',
           'N9.4-facture-recue-refusee', 'N9.4-facture-recue-en-litige', 'N9.4-refuser-la-facture', 'N9.4-refuser-sans-motif', 'N9.4-contester-la-facture']

# ================================================================ MENUS (règle 7 : même compte)
# SH, espace de la société
P('menu|SH*|tableau de bord', 'E9.8-a-faire-de-la-societe-non-connectee', 'société non connectée : l’accueil avec la ligne « Connecter » de l’« À faire » (même compte, même état)', NC)
P('menu|SH*|tableau de bord', 'E9.8-a-faire-de-la-societe', 'accueil de la société, « À faire » de la facture électronique (même compte, société connectée)')
P('menu|SH*|mo mobile express siren', 'E9.8-a-faire-de-la-societe-non-connectee', 'nom de la société : l’accueil de la société non connectée (même compte, même état)', NC)
P('menu|SH*|mo mobile express siren', 'E9.8-a-faire-de-la-societe', 'nom de la société : l’accueil de la société connectée (même compte)')
# SH, espace d'un établissement (Montreuil) : aucune page de ce compte dans la partie, sauf « La société » (autre espace du même compte, route « societe » de l’établissement : écran « La société » dessiné en partie 3)
HE = SH_ETAB
H('menu|SH*|mt montreuil*', '11:E11.1-tableau-de-bord-du-proprietaire', 'tableau de bord de Montreuil vu par le propriétaire, partie 11 (même compte)', HE)
H('menu|SH*|avoirs', '06:E6.10-avoir-apercu-de-l-imputation', 'écran « Avoirs » du menu d’un établissement, partie 6 (même route que les autres pages de ce compte)', HE)
H('menu|SH*|caisse sécurisée', '06:E6.8-registre-attestation-et-archives', 'écran « Caisse sécurisée », partie 6', HE)
H('menu|SH*|clôtures de caisse', '06:E6.7-clotures-onglets-et-archives', 'écran « Clôtures de caisse », partie 6', HE)
H('menu|SH*|e-reporting', '09:E9.1-e-reporting-montreuil', 'écran « E-reporting » de Montreuil, dessiné dans cette partie pour le responsable (autre compte : un lien de menu ne change pas de compte)', HE)
H('menu|SH*|factures', '06:F6.10-fiche-ticket-sans-bouton-avoir', 'écran « Factures » de Montreuil vu par le propriétaire, partie 6', HE)
H('menu|SH*|factures et devis', '07:E7.4-factures-et-devis-validite-et-conditions', 'écran « Factures et devis » (réglages), partie 7', HE)
H('menu|SH*|la société', '03:E3.3-la-societe-depuis-debits-type-et-activite', 'écran « La société » du menu d’un établissement, partie 3 (comme les autres pages de ce compte)', HE)
H('menu|SH*|les caisses', '06:E6.6-releves-aucune-caisse', 'écran « Les caisses », partie 6', HE)
H('menu|SH*|paiements', '06:E6.11-paiement-aucun-document-du', 'écran « Paiements », partie 6', HE)
H('menu|SH*|prix de vente', '05:E5.9-essai-arrondi-au-dessus', 'écran « Prix de vente », partie 5', HE)
H('menu|SH*|télécharger les documents', '11:E11.3-telecharger-les-documents-montreuil', 'écran « Télécharger les documents » d’un établissement, partie 11', HE)
# HP, responsable de Montreuil
P('menu|HP*|e-reporting', 'E9.1-e-reporting-montreuil', 'écran « E-reporting » de Montreuil (même compte ; la page de Lyon est celle d’un autre compte)')
P('menu|HP*|factures', 'E9.3-liste-des-factures-transmission', 'liste des factures de Montreuil avec sa colonne « Transmission » (même compte)')
P('menu|HP*|factures d’achat', 'E9.6-factures-d-achat-origine', 'liste des factures d’achat de Montreuil avec sa colonne « Origine » (même compte)')
# LF, administrateur
for cle, c, rs in [
    ('menu|LF*|mo mobile express siren', '24:E24.6-a-faire-vue-de-l-administrateur', 'accueil de la société vu par un administrateur, partie 24'),
    ('menu|LF*|tableau de bord', '24:E24.6-a-faire-vue-de-l-administrateur', 'accueil de la société vu par un administrateur, partie 24'),
    ('menu|LF*|comptes', '09:E9.10-comptes-autorisations-facture-electronique', 'écran « Comptes » dessiné dans cette partie pour le propriétaire (autre compte)'),
    ('menu|LF*|vérification', '09:E9.15-verification-connexion-a-la-plateforme', 'écran « Vérification » dessiné dans cette partie pour le propriétaire (autre compte)'),
    ('menu|LF*|identité', '09:E9.9-identite-taille-de-l-entreprise', 'écran « Identité » dessiné dans cette partie pour le propriétaire (autre compte)'),
    ('menu|LF*|établissements', '09:E9.12-etablissements-adresse-de-reception', 'écran « Établissements » dessiné dans cette partie pour le propriétaire (autre compte)'),
    ('menu|LF*|paramètres fiscaux', '09:E9.9-parametres-fiscaux-rythme-de-l-e-reporting', 'écran « Paramètres fiscaux » dessiné dans cette partie pour le propriétaire (autre compte)'),
    ('menu|LF*|charges', '10:E10.1-charges-entete-et-tva-du-mois', 'écran « Charges » de la société, partie 10'),
    ('menu|LF*|télécharger les documents', '09:E9.13-telecharger-les-documents-societe', 'écran « Télécharger les documents » de la société dessiné dans cette partie pour le propriétaire (autre compte)'),
    ('menu|LF*|liaison et partage', '09:E9.14-liaison-et-partage-facture-electronique', 'écran « Liaison et partage » dessiné dans cette partie pour le propriétaire (autre compte)'),
]:
    H(cle, c, rs, ['N9.1-plateforme-lecture-seule'])
# CD, espace du cabinet
for cle, c, rs in [
    ('menu|CD*|assistance de piliqi', '25:R25.2-menu-du-cabinet-assistance-de-piliqi', 'menu du cabinet « Assistance de PILIQI », partie 25'),
    ('menu|CD*|ca cabinet exemple siren', '13:R13.5-identite-du-cabinet', 'nom du cabinet : identité du cabinet, partie 13'),
    ('menu|CD*|nouveau dossier', '13:R13.3-nouveau-dossier', 'fenêtre « Nouveau dossier », partie 13'),
    ('menu|CD*|portefeuille', '16:R16.7-journal-des-dossiers-proprietaire', 'portefeuille du cabinet, partie 16 (même route que les autres pages du cabinet)'),
    ('menu|CD*|règles fiscales*', '03:E3.4-veille-du-cabinet-versions', 'veille et mises à jour du cabinet, partie 3'),
]:
    H(cle, c, rs, ['F9.4-*'])

# ================================================================ CONNEXION À LA PLATEFORME (N9.1, N9.2)
P('contenu|ajouter un code de routage|', 'N9.1-ajouter-un-code-de-routage', 'fenêtre « Ajouter un code de routage » (même compte)')
P('contenu|déconnecter|', 'N9.2-deconnecter-la-plateforme', 'fenêtre « Déconnecter la plateforme » (même compte)')
P('contenu|connecter|', 'N9.1-connecter', 'fenêtre « Connecter » (même compte)')
# fenêtres
P('fenetre|fermer|', 'N9.1-plateforme-non-connectee', 'la page sous la fenêtre « Connecter » (société obligée, non connectée)', ['N9.1-connecter', 'N9.1-connecter-mot-de-passe-incorrect'], au_plus_proche=True)
P('fenetre|fermer|', 'N9.1-plateforme-societe-non-validee', 'la page d’où s’ouvre « Déclarer la taille » (« Connecter » possible avant la validation) ; la page sous la fenêtre n’est pas dessinée (date du 07/06/2027)', ['N9.1-declarer-la-taille'], au_plus_proche=True)
P('fenetre|fermer|', 'N9.5-a-attribuer', 'la page sous la fenêtre « Attribuer à »', ['N9.5-attribuer'], au_plus_proche=True)
P('fenetre|annuler|', 'N9.1-plateforme-non-connectee', 'la page sous la fenêtre « Connecter » (société obligée, non connectée)', ['N9.1-connecter', 'N9.1-connecter-mot-de-passe-incorrect'], au_plus_proche=True)
P('fenetre|annuler|', 'N9.1-plateforme-societe-non-validee', 'la page d’où s’ouvre « Déclarer la taille » ; la page sous la fenêtre n’est pas dessinée (date du 07/06/2027)', ['N9.1-declarer-la-taille'], au_plus_proche=True)
P('fenetre|annuler|', 'N9.5-a-attribuer', 'la page sous la fenêtre « Attribuer à »', ['N9.5-attribuer'], au_plus_proche=True)
A('fenetre|afficher le mot de passe|', 'afficher ou masquer le mot de passe tapé : geste d’affichage, aucun appel au serveur')
P('fenetre|aller chez super pdp|', 'N9.1-plateforme-en-attente-de-l-accord', 'après le départ chez SUPER PDP : la connexion est commencée, l’accord formel pas encore signé')
P('contenu|reprendre l’accord formel|', 'N9.1-plateforme-connectee', 'après la reprise de l’accord formel chez SUPER PDP : la société connectée (« Connectée depuis le 30/09/2027 », accord signé le 29/09/2027)')
P('contenu|déclarer la taille|', 'N9.1-declarer-la-taille', 'fenêtre « Déclarer la taille » (même compte)')
P('fenetre|déclarer|', 'N9.1-plateforme-non-connectee', 'la taille déclarée : la société reste à connecter, carte « Obligation » remplie ; la page connectée porte une autre date de déclaration (14/06/2027) que la fenêtre (07/06/2027)')
P('fenetre|ajouter le code|', 'N9.1-plateforme-connectee', 'adresse inscrite : une ligne d’adresse par établissement, puce « Inscrite »')
P('fenetre|déconnecter|', 'N9.1-plateforme-deconnectee', 'la société déconnectée : « Déconnectée le 02/12/2027 »')

# ================================================================ FACTURES REÇUES (N9.3, N9.4)
P('contenu|télécharger les fichiers|', 'E9.13-telecharger-les-documents-etablissement', 'lot « Facture électronique » de « Télécharger les documents » de l’établissement (les factures reçues, fichiers), même compte')
P('contenu|à traiter à importer', 'N9.3-factures-recues-a-traiter', 'filtre « À traiter » de la liste (page dessinée) ; sur les pages à zéro, l’état reste le même', ['N9.3-factures-recues'])
P('contenu|à traiter à importer', 'N9.3-factures-recues-vide', 'aucune facture : le filtre ne change rien', ['N9.3-factures-recues-vide'])
P('contenu|à traiter à importer', 'N9.3-factures-recues-non-connectee', 'société non connectée : le filtre ne change rien', ['N9.3-factures-recues-non-connectee'])
A('contenu|importées brouillon', 'filtre « Importées » : seul l’affichage change (l’état n’est pas dessiné), aucun appel au serveur')
A('contenu|refusées ou en litige', 'filtre « Refusées ou en litige » : seul l’affichage change (l’état n’est pas dessiné), aucun appel au serveur')
for t in ['numéro ↕', 'fournisseur ↕', 'statut ↕', 'ce qui en est né ↕', 'net à payer ↕', 'reçue le ↕', 'transmission ↕']:
    A('contenu|' + t + '|', 'tri d’une colonne : geste d’affichage, aucun appel au serveur')
# fiche d'une facture reçue : navigation et gestes
P('contenu|factures d’achat|', 'E9.6-factures-d-achat-origine', 'liste des factures d’achat de Montreuil avec sa colonne « Origine » (écran du responsable : « Autre exemple » pour les pages du propriétaire)', pages=['N9.4-*'])
P('contenu|reçues|', 'N9.3-factures-recues', 'onglet « Reçues » : la liste des factures reçues (écran du responsable : « Autre exemple » pour les pages du propriétaire)', pages=['N9.4-*'])
P('contenu|importer en brouillon d’achat|', 'N9.4-facture-recue-importee', 'facture de marchandises importée : le brouillon d’achat qui en est né (même compte ; sur la page du responsable, l’autre exemple)')
P('contenu|importer en charge|', 'E9.7-charges-a-valider-d-une-facture-recue', 'la facture de frais devient une charge « à valider » : l’écran « Charges » de la société avec la charge née d’une facture reçue (même compte)')
P('contenu|refuser|', 'N9.4-refuser-la-facture', 'fenêtre « Refuser » (même compte)')
P('contenu|contester|', 'N9.4-contester-la-facture', 'fenêtre « Contester » (même compte)')
H('contenu|télécharger|', '12:F12.9-facture-pdf', 'aperçu du fichier PDF d’une facture, dessiné en partie 12 (le fichier reçu se télécharge toujours en pièce jointe)')
P('contenu|distrimobile france · dm--|', 'E9.6-factures-d-achat-origine', 'le brouillon d’achat né de la facture : sa ligne « Importée » dans la liste des factures d’achat (même écran que la page du responsable : « Autre exemple »)')
H('contenu|distrimobile france · ach-mtr--|', '05:E5.6-fiche-achat', 'fiche de la facture d’achat validée, partie 5')
P('fenetre|refuser la facture|', 'N9.4-facture-recue-refusee', 'refus envoyé : la facture refusée (statut 210), lecture seule', ['N9.4-refuser-la-facture'])
P('fenetre|refuser la facture|', 'N9.4-refuser-sans-motif', 'aucun motif choisi : le refus est refusé en alerte claire (même page)', ['N9.4-refuser-sans-motif'])
P('fenetre|contester la facture|', 'N9.4-facture-recue-en-litige', 'contestation envoyée : la facture « En litige » (statut 207)')
# rangées de la liste des factures reçues (même écran : fiche dessinée pour un autre objet)
LISTE_RECUES = ['N9.3-factures-recues', 'N9.3-factures-recues-a-traiter']
ligne = {
    'DM-2027-118452': ('N9.4-facture-recue-a-traiter', 'la fiche de cette facture de marchandises à traiter (autre exemple : propriétaire de la même société)'),
    'APD-27-009731': ('N9.4-facture-recue-sans-autorisation', 'la fiche de cette facture, vue du responsable sans l’autorisation de refuser (même compte, même facture)'),
    'CMA-2027-0611': ('N9.4-facture-recue-charge', 'la fiche de cette facture de frais (honoraires) à importer en charge (autre exemple : propriétaire)'),
    'TVE-2027-55871': ('N9.4-facture-recue-charge', 'facture de frais de transport : la fiche « frais à importer en charge », même écran dessiné pour un autre objet'),
    'EL-2027-0461177': ('N9.4-facture-recue-en-litige', 'la fiche de cette facture en litige (autre exemple : propriétaire)'),
    'ACO-2027-2290': ('N9.4-facture-recue-charge', 'facture de frais (cadeaux) : la fiche « frais à importer en charge », même écran dessiné pour un autre objet'),
    'HLC-2027-03391': ('N9.4-facture-recue-charge', 'facture de frais (hôtel) : la fiche « frais à importer en charge », même écran dessiné pour un autre objet'),
    'RCP-27-115508': ('N9.4-facture-recue-charge', 'facture de frais (carburant) : la fiche « frais à importer en charge », même écran dessiné pour un autre objet'),
    'EL-2027-0458812': ('N9.4-facture-recue-charge', 'facture de frais (électricité) : la fiche « frais à importer en charge », même écran dessiné pour un autre objet'),
    'TRO-1127-884213': ('N9.4-facture-recue-charge', 'facture de frais (télécom) : la fiche « frais à importer en charge », même écran dessiné pour un autre objet'),
    'LOY-2027-11-MTR': ('N9.4-facture-recue-charge', 'facture de frais (loyer) : la fiche « frais à importer en charge », même écran dessiné pour un autre objet'),
    'DM-2027-117980': ('N9.4-facture-recue-importee', 'la fiche de cette facture importée en brouillon d’achat (autre exemple : propriétaire)'),
}
for pg in LISTE_RECUES:
    for e in PAGES[pg]['elements']:
        if e['decision']['etat'] == 'decide' or not e['libelle'].startswith('Voir '):
            continue
        num = e['libelle'][5:]
        if num == 'FLA-2027-77120':
            continue
        c, rs = ligne[num]
        el(pg, e['i'], 'page', rs, cible=c)
el('N9.3-factures-recues-a-traiter', [e for e in PAGES['N9.3-factures-recues-a-traiter']['elements'] if e['decision']['etat'] != 'decide' and e['libelle'] == 'Voir FLA-2027-77120'][0]['i'], 'page', 'la facture de marchandises à traiter (12/11/2027) : la fiche « marchandises à traiter », même écran dessiné pour un autre objet (autre exemple : propriétaire)', cible='N9.4-facture-recue-a-traiter')
for pg in LISTE_RECUES[:1]:
    fla = [e for e in PAGES[pg]['elements'] if e['decision']['etat'] != 'decide' and e['libelle'] == 'Voir FLA-2027-77120']
    el(pg, fla[0]['i'], 'page', 'la facture refusée (13/11/2027) : sa fiche « Refusée », lecture seule (autre exemple : propriétaire)', cible='N9.4-facture-recue-refusee')
    el(pg, fla[1]['i'], 'page', 'la facture de marchandises à traiter (12/11/2027) : la fiche « marchandises à traiter », même écran dessiné pour un autre objet (autre exemple : propriétaire)', cible='N9.4-facture-recue-a-traiter')

# ================================================================ ATTRIBUER (N9.5), E-REPORTING DE LA SOCIÉTÉ (N9.6), RATTRAPER (N9.8)
P('contenu|attribuer à|', 'N9.5-attribuer', 'fenêtre « Attribuer à » (même compte)')
P('contenu|ouvrir|', 'N9.4-facture-recue-a-traiter', 'ouvrir la facture reçue à attribuer : sa fiche (même compte, même écran dessiné pour un autre objet)', ['N9.5-*'])
P('contenu|ouvrir|', 'E9.3-liste-des-factures-transmission', 'chaque ligne mène à la liste des factures de son établissement (écran de Montreuil dessiné pour le responsable : « Autre exemple »)', ['E9.3-ventes-*'])
P('fenetre|attribuer|', 'N9.5-a-attribuer', 'facture attribuée : la liste « À attribuer » (état suivant non dessiné : la plus proche)', au_plus_proche=True)
P('contenu|voir|', 'N9.6-e-reporting-detail-de-la-periode', 'la période ouverte sur ses jours et ses établissements (même compte ; même écran pour une autre période)', ['N9.6-*'])
D('contenu|télécharger l’accusé|', 'Accusé de réception d’une période d’e-reporting (fichier)', 'fichier reçu de la plateforme : aucun aperçu de fichier dessiné pour ce document')
P('fenetre|transmettre la rectification|', 'N9.6-e-reporting-transactions', 'période rectifiée : la liste des périodes, la période garde son numéro suivi de sa rectification (état « Rectifiée » de la liste)')
P('contenu|tout transmettre|', 'N9.8-tout-transmettre', 'fenêtre « Tout transmettre » (même compte)')
P('contenu|tout rattraper|', 'C9.3-tout-rattraper', 'fenêtre « Tout rattraper » avec les périodes dues (recommandation C3 appliquée)')
D('contenu|transmettre|', 'Une facture ou une période rattrapée : la ligne passe à « Transmise »', 'aucune page ne montre l’état suivant d’une seule ligne')
P('fenetre|transmettre factures|', 'N9.8-a-rattraper-vide', 'tout est transmis : « Rien à rattraper »')
P('fenetre|tout rattrapre ()|', 'N9.8-a-rattraper-vide', 'tout est rattrapé : « Rien à rattraper » (le libellé du bouton dessiné, « Tout rattrapre (9) », porte une faute)')

# ================================================================ FACTURE REJETÉE / REFUSÉE (N9.7, E9.3, C9.1) : le responsable (même compte)
P('contenu|factures|go', 'E9.3-liste-des-factures-transmission', 'liste des factures de Montreuil avec sa colonne « Transmission » (même compte)')
P('contenu|redéposer|', 'N9.7-redeposer-la-facture-rejetee', 'fenêtre « Redéposer » (même compte)')
P('contenu|retransmettre|', 'N9.7-retransmettre-la-facture-refusee', 'fenêtre « Retransmettre » (même compte)')
P('contenu|annuler et refaire|', 'C9.1-annuler-et-refaire-fenetre', 'fenêtre « Annuler et refaire » (même compte ; l’avoir et la facture qu’elle montre sont ceux de la facture 000394)')
H('contenu|encaisser|fenc', '06:E6.3-encaisser-titres-restaurant-et-date', 'fenêtre « Encaisser » d’une facture, partie 6')
H('contenu|télécharger le pdf|pdf', '12:F12.9-facture-pdf', 'aperçu du PDF, dessiné en partie 12 pour une facture')
H('contenu|envoyer par e-mail|fenv', '07:E7.6-facture-envoyer-par-e-mail-premier-envoi', 'fenêtre « Envoyer par e-mail » d’une facture, partie 7')
H('contenu|avoir|go', '06:E6.10-avoir-apercu-de-l-imputation', 'écran « Nouvel avoir » depuis une facture, partie 6')
H('contenu|contre-passer|pacp', '06:E6.3-contre-passer-motif', 'fenêtre « Contre-passer » un paiement, partie 6')
H('contenu|relancer|frel', '23:E23.3-facture-relancer-lien', 'fenêtre « Relancer » une facture, partie 23')
P('fenetre|redéposer sous le même numéro|', 'E9.3-fiche-facture-deposee', 'la facture est déposée : la fiche « Déposée » (autre numéro dessiné : 000393)', au_plus_proche=True)
P('fenetre|retransmettre|', 'E9.3-fiche-facture-deposee', 'la facture repart : la fiche « Déposée » (autre numéro dessiné : 000393)', au_plus_proche=True)
P('fenetre|annuler et refaire|', 'C9.1-avoir-interne-non-transmis', 'l’avoir interne né de « Annuler et refaire » (même facture 000394)')
P('contenu|relancer la transmission|', 'E9.3-fiche-facture-deposee', 'la transmission relancée : la fiche « Déposée » (autre numéro dessiné : 000393)', au_plus_proche=True)
P('contenu|nouvelle facture n|go', 'E9.5-creer-facture-plateforme-agreee', 'écran « Créer Facture » de Montreuil (même compte)')
for t in ['tout|lxf', 'factures|lxf', 'tickets|lxf']:
    A('contenu|' + t, 'filtre de la liste : geste d’affichage, aucun appel au serveur')
P('contenu|facture à un professionnel|newinv', 'E9.5-creer-facture-plateforme-agreee', 'écran « Créer Facture » dessiné pour le responsable de Montreuil (« Autre exemple »)')
# lignes de la liste des factures (E9.3-liste) : « Voir FAC-… »
LF = {'000396': ('E9.3-fiche-facture-non-transmise-incident', 'la fiche de cette facture non transmise (incident technique), même facture'),
      '000395': ('E9.3-fiche-facture-refusee-par-le-client', 'la fiche de cette facture refusée par le client, même facture'),
      '000394': ('E9.3-fiche-facture-rejetee', 'la fiche de cette facture rejetée par la plateforme, même facture'),
      '000393': ('E9.3-fiche-facture-deposee', 'la fiche de cette facture déposée, même facture'),
      '000391': ('E9.3-fiche-facture-refusee-erreur-de-routage', 'la fiche de cette facture refusée pour erreur de routage, même facture')}
for e in PAGES['E9.3-liste-des-factures-transmission']['elements']:
    if e['decision']['etat'] != 'decide' and e['libelle'].startswith('Voir FAC-MTR-2027-'):
        n = e['libelle'][-6:]
        if n in LF:
            el('E9.3-liste-des-factures-transmission', e['i'], 'page', LF[n][1], cible=LF[n][0])
        else:
            el('E9.3-liste-des-factures-transmission', e['i'], 'page', 'facture « Approuvée » : la fiche d’une facture transmise la plus proche (« Déposée »), même écran dessiné pour un autre état', cible='E9.3-fiche-facture-deposee', au_plus_proche=True)
for e in PAGES['E9.3-liste-des-factures-transmission']['elements']:
    if e['decision']['etat'] != 'decide' and e['libelle'] == 'Voir le brouillon':
        el('E9.3-liste-des-factures-transmission', e['i'], 'hors', 'brouillon de facture : le formulaire « Créer Facture », partie 4', cible_hors='04:E4.10-creer-facture-adresse-et-reference')
P('contenu|fac-mtr--|go', 'E9.3-fiche-facture-rejetee', 'la facture crédite par cet avoir interne : sa fiche « rejetée par la plateforme » (même facture 000394)', ['C9.1-avoir-*'])
# E9.4 clôture
H('contenu|er-mtr--|', '09:E9.1-e-reporting-montreuil', 'lien vers la ligne de l’écran « E-reporting » (même compte, page de cette partie)') if False else None
P('contenu|er-mtr--|', 'E9.1-e-reporting-montreuil', 'lien vers sa ligne de l’écran « E-reporting » de Montreuil (même compte)')
P('contenu|e-reporting|go', 'E9.1-e-reporting-montreuil', 'écran « E-reporting » de Montreuil (même compte)')
P('contenu|voir l’aperçu du|go', 'E9.2-fiche-d-une-journee', 'la fiche d’une journée d’e-reporting (même écran dessiné pour le 02/12/2027 ; une autre date : même écran)', ['E9.1-e-reporting-montreuil*'])
P('contenu|voir l’aperçu du|go', 'E9.2-fiche-d-une-journee', 'la fiche d’une journée d’e-reporting dessinée pour le responsable de Montreuil (« Autre exemple »)', ['E9.1-e-reporting-lyon'])

# ================================================================ CRÉER FACTURE (E9.5) : le responsable
for pg in ['E9.5-creer-facture-plateforme-agreee', 'E9.5-creer-facture-e-reporting', 'E9.5-creer-facture-entite-publique',
           'E9.5-creer-facture-entite-publique-par-la-plateforme', 'E9.5-creer-facture-societe-non-connectee']:
    pass
A('contenu|sas nettoyage pro est|pvclpick', 'ouvre la liste de choix du client sous le champ : geste d’affichage')
A('contenu|association les amis du quartier|pvclpick', 'ouvre la liste de choix du client sous le champ : geste d’affichage')
A('contenu|mairie de montreuil|pvclpick', 'ouvre la liste de choix du client sous le champ : geste d’affichage')
H('contenu|créer|pvclnew', '04:E4.4-creation-rapide-d-un-client', 'fenêtre « Création rapide d’un client », partie 4')
A('contenu|chercher un client|pvclcherche', 'ouvre la recherche de client sous le champ : geste d’affichage')
A('contenu|ajouter un produit|pvprod', 'ajoute une ligne de produit au formulaire : geste d’affichage du formulaire, rien n’est enregistré')
A('contenu|ajouter un service|pvserv', 'ajoute une ligne de service au formulaire : geste d’affichage du formulaire, rien n’est enregistré')
for pg, c, rs in [
    ('E9.5-creer-facture-plateforme-agreee', 'E9.3-fiche-facture-deposee', 'la facture créée part par la plateforme : fiche « Déposée » (même écran, autre numéro dessiné)'),
    ('E9.5-creer-facture-e-reporting', 'F9.1-circuit-reglementaire-de-la-facture', 'la facture créée pour un non-assujetti : sa fiche avec son « Circuit réglementaire » (e-reporting)'),
    ('E9.5-creer-facture-entite-publique', 'F9.1-circuit-reglementaire-de-la-facture', 'la facture créée pour une entité publique, hors plateforme : la fiche avec son « Circuit réglementaire »'),
    ('E9.5-creer-facture-entite-publique-par-la-plateforme', 'E9.3-fiche-facture-deposee', 'la facture part par SUPER PDP : fiche « Déposée » (même écran, autre numéro dessiné)'),
    ('E9.5-creer-facture-societe-non-connectee', 'F9.1-circuit-reglementaire-de-la-facture', 'la facture créée sans plateforme : la fiche avec son « Circuit réglementaire »'),
]:
    el_nth(pg, r'^Créer$', 1, 'page', rs, cible=c, au_plus_proche=True)
    el_nth(pg, r'^Créer & Ajouter un autre$', 0, 'page', 'facture créée, nouveau formulaire vide : la même page', cible=pg)
    el_nth(pg, r'^Annuler$', 0, 'page', 'la page d’où l’on vient : la liste des factures de Montreuil', cible='E9.3-liste-des-factures-transmission', au_plus_proche=True)

# ================================================================ FACTURES D'ACHAT ET CHARGES (E9.6, E9.7)
H('contenu|nouvelle facture d’achat n|go', '04:E4.11-nouvelle-facture-d-achat-fournisseur', 'écran « Nouvelle facture d’achat », partie 4')
G6 = 'E9.6-factures-d-achat-origine'
el(G6, 45, 'hors', 'brouillon d’achat : le formulaire « Nouvelle facture d’achat », partie 4', cible_hors='04:E4.11-nouvelle-facture-d-achat-fournisseur')
el(G6, 46, 'page', 'brouillon né de la facture DM-2027-117980 : sa fiche reçue « importée »', cible='N9.4-facture-recue-importee')
el(G6, 47, 'page', 'la facture reçue DM-2027-117980 : sa fiche « importée en brouillon d’achat »', cible='N9.4-facture-recue-importee')
el(G6, 48, 'page', 'achat validé né d’une facture reçue : la fiche « achat déjà validé » (autre numéro dessiné)', cible='N9.4-facture-recue-achat-valide')
el(G6, 49, 'hors', 'fiche de la facture d’achat validée, partie 5', cible_hors='05:E5.6-fiche-achat')
el(G6, 50, 'page', 'brouillon dont la facture reçue est refusée : sa fiche « refusée »', cible='N9.4-facture-recue-refusee')
el(G6, 51, 'page', 'la facture reçue refusée : sa fiche « refusée »', cible='N9.4-facture-recue-refusee')
el(G6, 52, 'page', 'brouillon dont la facture reçue est en litige : sa fiche « en litige »', cible='N9.4-facture-recue-en-litige')
el(G6, 53, 'page', 'la facture reçue en litige : sa fiche « en litige »', cible='N9.4-facture-recue-en-litige')
el(G6, 54, 'hors', 'facture d’achat validée avec pièce manquante : sa fiche, partie 20', cible_hors='20:F20.8-E5.6-fiche-achat-bandeau-comptable')
el(G6, 55, 'hors', 'fiche de la facture d’achat validée, partie 5', cible_hors='05:E5.6-fiche-achat')
el(G6, 56, 'hors', 'fiche de la facture d’achat validée, partie 5', cible_hors='05:E5.6-fiche-achat')
# page « Achats et dépenses » (société)
GA = 'E9.7-achats-et-depenses-origine'
for e in PAGES[GA]['elements']:
    if e['decision']['etat'] != 'decide' and e['libelle'] == 'Voir':
        pass
# E9.7 achats et dépenses : lignes
cands = [e for e in PAGES[GA]['elements'] if e['decision']['etat'] != 'decide' and e['libelle'] in ('Voir', 'Ajouter une charge')]
for e in cands:
    if e['libelle'] == 'Ajouter une charge':
        el(GA, e['i'], 'hors', 'fenêtre « Ajouter une charge » de la société, partie 4', cible_hors='04:E4.12-charges-fournisseur-de-la-societe')
vo = [e for e in cands if e['libelle'] == 'Voir']
cibles_voir = ['N9.4-facture-recue-achat-valide', 'N9.4-facture-recue-charge', 'N9.4-facture-recue-achat-valide', 'N9.4-facture-recue-charge']
for e, c in zip(vo, cibles_voir):
    el(GA, e['i'], 'page', 'lien « Voir » vers la facture reçue (facture d’achat validée, ou charge née d’une facture de frais) : sa fiche (même compte)', cible=c)
# E9.7 charges
GC = ['E9.7-charges-a-valider-d-une-facture-recue']
H('contenu|télécharger|chetat', '11:E11.4-telecharger-les-documents-de-la-societe', 'état des charges à télécharger : l’écran « Télécharger les documents » de la société, partie 11', GC)
H('contenu|ajouter une charge|chadd', '04:E4.12-charges-fournisseur-de-la-societe', 'fenêtre « Ajouter une charge » de la société, partie 4', GC)
H('contenu|types de charge|chtypes', '14:F14.9-types-de-charge-montres-au-comptable', 'types de charge de la société, partie 14', GC)
D('contenu|ajouter un type|chtyadd', 'Fenêtre « Ajouter un type de charge »', 'aucune page ne montre cette fenêtre', GC)
D('contenu|supprimer un type|chtydel', 'Confirmation « Supprimer un type de charge »', 'aucune page ne montre cette confirmation', GC)
H('contenu|✓|chcase', '10:E10.1-charges-entete-et-tva-du-mois', 'case validée : « un clic ouvre ses charges, une par ligne » : l’écran « Charges » de la société, partie 10', GC)
H('contenu|·|chadd', '04:E4.12-charges-fournisseur-de-la-societe', 'case vide : « un clic ajoute une charge de ce type et de ce mois » : fenêtre « Ajouter une charge », partie 4', GC)
H('contenu|!|chcase', '10:E10.1-charges-entete-et-tva-du-mois', 'case « à valider » : ses charges, une par ligne : l’écran « Charges » de la société, partie 10', GC)
H('contenu|↩|chcase', '10:E10.1-charges-entete-et-tva-du-mois', 'case « renvoyée » : ses charges, une par ligne : l’écran « Charges » de la société, partie 10', GC)
H('contenu|◦|chcase', '10:E10.1-charges-entete-et-tva-du-mois', 'case « pièce sans chiffres » : ses charges, une par ligne : l’écran « Charges » de la société, partie 10', GC)
P('contenu|voir la facture reçue|', 'N9.4-facture-recue-charge', 'la fiche de la facture de frais reçue d’où vient la charge (même compte)', GC)
H('contenu|!|', '10:E10.1-charges-entete-et-tva-du-mois', 'case « à valider » (sans geste dessiné) : « un clic ouvre ses charges, une par ligne » : l’écran « Charges » de la société, partie 10', GC)
D('contenu|voir la pièce : ', 'Lecture de la pièce d’une charge (écran de lecture des pièces)', 'aucune page ne montre l’écran de lecture d’une pièce', GC) if False else None
for e in PAGES['E9.7-charges-a-valider-d-une-facture-recue']['elements']:
    if e['decision']['etat'] != 'decide' and e['cle'].endswith('|chview'):
        el('E9.7-charges-a-valider-d-une-facture-recue', e['i'], 'a_dessiner', 'aucune page ne montre l’écran de lecture des pièces', ecran='Lecture de la pièce d’une charge (écran de lecture des pièces)')
H('contenu|écrire les chiffres|chsc', '04:E4.12-charges-fournisseur-de-la-societe', 'écrire les chiffres d’une pièce : la fenêtre de la charge, partie 4', GC)
D('contenu|supprimer|chdel', 'Confirmation « Supprimer » une charge à valider', 'aucune page ne montre cette confirmation', GC)

# ================================================================ « À FAIRE » (E9.8)
H('contenu|déconnexion|umout', '2:C1-connexion', 'retour à la page de connexion, partie 2')
P('contenu|attribuer|', 'N9.5-attribuer', 'fenêtre « Attribuer à » de la première facture reçue à attribuer (même compte)', ['E9.8-a-faire-de-la-societe'])
EA = 'E9.8-a-faire-de-la-societe'
voirs = [e for e in PAGES[EA]['elements'] if e['decision']['etat'] != 'decide' and e['libelle'] == 'Voir']
el(EA, voirs[0]['i'], 'page', 'les 5 factures à traiter dans la transmission : « Ventes et caisses », par établissement (même compte)', cible='E9.3-ventes-de-la-societe-transmission')
el(EA, voirs[1]['i'], 'page', 'la période d’e-reporting à transmettre : l’onglet « E-reporting » avec son état « Ouverte » (même compte)', cible='N9.6-e-reporting-transactions')
D('contenu|annuler la nomination|m1nomannuler', 'Annulation de la nomination d’un administrateur', 'aucune page ne montre ce résultat (même écran qu’en parties 23 et 24)')
D('contenu|garder|m1nomgarder', 'Nomination d’un administrateur gardée', 'aucune page ne montre ce résultat (même écran qu’en parties 23 et 24)')
D('contenu|créer ma démonstration|demcree', 'Création de la démonstration de la société', 'aucune page ne montre ce résultat (même écran qu’en parties 23 et 24)')
H('contenu|modifier|chcredgo', '', 'crédit de TVA à modifier : écran dessiné en partie 10 (remboursement du crédit de TVA), sans page sûre') if False else None
R('contenu|modifier|chcredgo', 'hors', 'crédit de TVA : écran dessiné ailleurs (partie 10, crédit de TVA), sans page sûre', cible_hors=None)
R('contenu|indiquer ou voir le crédit de tva|chcredgo', 'hors', 'crédit de TVA : écran dessiné ailleurs (partie 10, crédit de TVA), sans page sûre', cible_hors=None)
D('contenu|voir les chiffres|grvoir', 'Chiffres détaillés d’un graphique du tableau de bord', 'aucune page ne montre ce résultat (même écran qu’en parties 23 et 24)')
H('contenu||go', '06:E6.12-ventes-de-la-societe-par-etablissement', 'chiffre d’un établissement de la carte : ventes de la société par établissement, partie 6')
P('contenu|brouillons de facture · devis qui expire*|go', 'E9.8-a-faire-de-l-etablissement', 'carte de Paris 11e · Oberkampf : son tableau de bord, même écran que celui dessiné pour Montreuil (la carte de Montreuil mène déjà là mécaniquement) ; compte du responsable : « Autre exemple »')
# tableau de bord de l'établissement (HP)
EE = 'E9.8-a-faire-de-l-etablissement'
P('contenu|nouvelle facture|go', 'E9.5-creer-facture-plateforme-agreee', 'écran « Créer Facture » de Montreuil (même compte)', [EE])
H('contenu|nouveau devis|go', '07:E7.1-devis-colonne-envoi', 'écran « Devis », partie 7')
H('contenu|facture d’achat|go', '04:E4.11-nouvelle-facture-d-achat-fournisseur', 'écran « Nouvelle facture d’achat », partie 4')
P('contenu|toutes les factures|go', 'E9.3-liste-des-factures-transmission', 'la liste des factures de Montreuil (même compte)')
H('contenu|tk-mtr--|go', '06:E6.3-fiche-ticket-transformer-et-reimprimer', 'fiche d’un ticket, partie 6')
el(EE, [e for e in PAGES[EE]['elements'] if e['libelle'].startswith('FAC-MTR-2027-000391')][0]['i'], 'page', 'la fiche de cette facture (000391, refusée pour erreur de routage), même facture', cible='E9.3-fiche-facture-refusee-erreur-de-routage')
P('contenu|voir les factures à encaisser|go', 'E9.3-liste-des-factures-transmission', 'la liste des factures de Montreuil : ses factures à encaisser (même compte)')
H('contenu|produits en stock bas|go', '05:E5.1-liste-produits', 'liste des produits, partie 5')
H('contenu|carte microsd go|go', '05:E5.2-fiche-produit-sans-valeur', 'fiche d’un produit, partie 5')
vo = [e for e in PAGES[EE]['elements'] if e['decision']['etat'] != 'decide' and e['libelle'] == 'Voir']
dest = [
    ('page', 'E9.3-fiche-facture-rejetee', 'la facture rejetée par la plateforme (une seule) : sa fiche'),
    ('page', 'E9.3-liste-des-factures-transmission', 'les deux factures refusées par le client : la liste des factures avec sa colonne « Transmission »'),
    ('page', 'E9.3-fiche-facture-non-transmise-incident', 'la facture non transmise (une seule) : sa fiche'),
    ('page', 'N9.3-factures-recues-a-traiter', 'les factures reçues à traiter : la liste filtrée « À traiter » (la liste dessinée en montre onze, la carte en annonce trois)'),
    ('page', 'E9.3-liste-des-factures-transmission', 'la facture en retard de paiement : la liste des factures'),
    ('page', 'E9.3-liste-des-factures-transmission', 'les deux brouillons de facture : la liste des factures, où se lisent les brouillons'),
    ('hors', '07:E7.1-devis-colonne-envoi', 'le devis envoyé qui expire : l’écran « Devis », partie 7'),
    ('hors', '07:E7.1-devis-colonne-envoi', 'le devis accepté à transformer en facture : l’écran « Devis », partie 7'),
    ('page', 'E9.6-factures-d-achat-origine', 'la facture d’achat à valider : la liste des factures d’achat avec ses brouillons'),
    ('page', 'E9.6-factures-d-achat-origine', 'la pièce du fournisseur manquante : la liste des factures d’achat (« Pièce manquante »)'),
    ('hors', '06:E6.6-releves-aucune-caisse', 'les caisses encore ouvertes : l’écran « Les caisses », partie 6'),
]
assert len(vo) == len(dest), (len(vo), len(dest))
for e, (d, c, rs) in zip(vo, dest):
    if d == 'page':
        el(EE, e['i'], 'page', rs, cible=c)
    else:
        el(EE, e['i'], 'hors', rs, cible_hors=c)
# connexion non connectée dans l'accueil
P('contenu|connecter|', 'N9.1-connecter', 'fenêtre « Connecter » (le propriétaire seul connecte)', ['E9.8-a-faire-de-la-societe-non-connectee'])

# ================================================================ COMPTES, ÉTABLISSEMENTS, TÉLÉCHARGEMENTS, AUDIT
P('contenu|enregistrer|', 'E9.9-identite-taille-de-l-entreprise', 'enregistré : la même page', ['E9.9-identite-*'])
P('contenu|enregistrer|', 'E9.9-parametres-fiscaux-rythme-de-l-e-reporting', 'enregistré : la même page', ['E9.9-parametres-*'])
D('contenu|créer un administrateur n|m1adminnew', 'Fenêtre « Créer un administrateur »', 'aucune page ne montre cette fenêtre')
D('contenu|fiche|go', 'Fiche d’un compte de la société (propriétaire de la société)', 'aucune page ne montre la fiche d’un compte vue du propriétaire')
A('contenu|afficher|go', 'déplier une entrée du journal d’audit : « déplier une entrée n’appelle pas le serveur » (règle du journal d’audit)')
H('contenu|créer un établissement|m1nouveau', '08:E8.8-creation-limites-connues', 'écran « Créer un établissement » de la société, partie 8 (même compte)')
D('contenu|gérer|go', 'Fiche de gestion d’un établissement (bouton « Gérer »)', 'aucune page ne montre la fiche de gestion d’un établissement vue du propriétaire')
D('contenu|changer de siret|m1siret', 'Changement de SIRET d’un établissement de la SAS Mobile Express', 'aucune page ne montre ce résultat')
H('contenu|fermer l’établissement|m1fermer', '24:E24.5-fermer-un-etablissement-fenetre', 'fenêtre « Fermer un établissement », partie 24')
P('contenu|céder l’établissement|m1ceder', 'E9.12-etablissements-ceder-adresse-retiree', 'fenêtre de cession avec sa phrase sur l’adresse retirée de l’annuaire (même compte)')
D('contenu|indiquer comme principal|m1principal', 'Établissement indiqué comme principal (siège) de la SAS Mobile Express', 'aucune page ne montre ce résultat')
H('fenetre|céder l’établissement|', '19:E19.10-carte-cession-en-cours', 'cession confirmée : la carte « Cession en cours » de l’établissement, partie 19 (même compte)')
for t in ['ce mois|dlracc', 'mois dernier|dlracc', 'trimestre en cours|dlracc', 'trimestre dernier|dlracc', 'exercice en cours|dlracc', 'exercice précédent|dlracc', 'tout sélectionner|dltout', 'page suivante|dlpage']:
    A('contenu|' + t, 'raccourci de période, sélection ou pagination : geste d’affichage, aucun appel au serveur')

# ================================================================ CABINET (F9.4) : tout est « hors »
H('contenu|dossiers|go', '13:R13.3-dossiers-proprietaire', 'liste des dossiers du cabinet, partie 13', ['F9.4-*'])
R('contenu|vérifier l’identité|onbdo', 'hors', 'étape « Vérifier l’identité » du dossier (vigilance LCB-FT) : écran du cabinet dessiné ailleurs, sans page sûre', ['F9.4-*'], cible_hors=None)
H('contenu|relire|go', '17:N17.6-lettre-de-mission-modele-et-rubriques', 'lettre de mission à relire, partie 17', ['F9.4-*'])
R('contenu|passer les écritures de création|onbdo', 'hors', 'étape « Bilan d’ouverture » du dossier : écran du cabinet dessiné ailleurs, sans page sûre', ['F9.4-*'], cible_hors=None)
H('contenu|inviter le client|onbdo', '13:R13.3-inviter-sur-piliqi', 'fenêtre « Inviter sur PILIQI », partie 13', ['F9.4-*'])

out = {'partie': '09', 'commencer': 'N9.1-plateforme-non-connectee', 'regles': regles, 'elements': elements}
json.dump(out, open(RACINE + '/decisions.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(regles), 'règles,', len(elements), 'éléments')
