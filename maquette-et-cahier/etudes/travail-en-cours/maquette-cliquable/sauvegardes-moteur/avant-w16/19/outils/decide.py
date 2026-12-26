# Écrit parties/19/decisions.json à partir de inventaire.json (idempotent).
# Lancer depuis moteur/ : python3 -I parties/19/outils/decide.py
import json, re, sys, collections

INV = 'parties/19/inventaire.json'
OUT = 'parties/19/decisions.json'
inv = json.load(open(INV, encoding='utf-8'))
PAGES = {p['page']: p for p in inv['pages']}

def kind(p):
    c = p['compte']
    if c.startswith('RD '): return 'rd'
    if c.startswith('SH '): return 'sh'
    if c.startswith('IB '): return 'ib'
    if c.startswith('JP '): return 'jp'
    if 'Nantes' in c: return 'nantes'
    return 'hp'

def pg(cible, raison, proche=False):
    assert cible in PAGES, cible
    d = {'decision': 'page', 'cible': cible, 'raison': raison}
    if proche: d['au_plus_proche'] = True
    return d
def hors(cible, raison): return {'decision': 'hors', 'cible_hors': cible, 'raison': raison}
def drw(ecran, classe, raison):
    assert classe in 'CM'
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': '[%s] %s' % ('manque pour le code' if classe == 'C' else 'manque pour la maquette seulement', raison)}
def aff(raison): return {'decision': 'affichage', 'raison': raison}
def sans(raison): return {'decision': 'sans_effet', 'raison': raison}

LECTURE = {'E19.1-produits-lecture-seule', 'N19.1-comptages-et-casses-lecture-seule'}
AVANT = {'E19.1-produits-aucun-inventaire', 'N19.1-comptages-et-casses-sans-stock', 'F19.4-liste-inventaires-raison-du-bouton'}

AVANT_PAGES = {'E19.4-liste-inventaires-avant-vente', 'E19.4-inventaire-saisie', 'E19.1-produits-aucun-inventaire', 'N19.1-comptages-et-casses-sans-stock'}

def avant_flow(name):
    # « avant la première vente » seulement là où rien ne montre une vente : import et saisie d'inventaire, aucun inventaire, avant la première entrée en stock
    return name in AVANT_PAGES or (name.startswith('N19.7') and name != 'N19.7-import-inventaire-deja-vendu')

# ---------- produits : lignes ----------
PRODUITS = {'batterie externe', 'câble usb-c', 'carte microsd', 'chargeur usb-c', 'coque silicone', 'écouteurs bluetooth', 'smartphone galaxy', 'smartphone redmi', 'support voiture', 'verre trempé'}
CLIENTS = {
 'alex martin': ('E4.3-fiche-client-particulier-menu', 'particulier'),
 'atelier mobile bruxelles srl': ('E4.3-fiche-client-verifications-vies', 'exact'),
 'camille roux': ('E4.3-fiche-client-particulier-menu', 'exact'),
 'éco-organisme (bonus réparation)': ('E4.3-fiche-client-professionnel', 'pro'),
 'eden faure': ('E4.3-fiche-client-particulier-menu', 'particulier'),
 'lou garnier': ('E4.3-fiche-client-particulier-menu', 'particulier'),
 'noa petit': ('E4.3-fiche-client-particulier-menu', 'particulier'),
 'opérateur mobile exemple': ('E4.3-fiche-client-professionnel', 'pro'),
 'place de marché en ligne': ('E4.3-fiche-client-professionnel', 'pro'),
 'sacha bernard': ('E4.3-fiche-client-particulier-menu', 'particulier'),
 'sas nettoyage pro est': ('E4.3-fiche-client-professionnel', 'exact'),
}
SERVICES = {'diagnostic', 'frais de port', 'pose de verre trempé', 'remplacement d’écran', 'remplacement de batterie', 'transfert de données'}

def produit_nom(lib):
    l = lib.lower()
    for n in PRODUITS:
        if n in l: return n
    return None

def decide(p, e):
    name = p['page']; k = kind(p)
    lib = e['libelle']; l = lib.lower().strip(); cle = e['cle']; zone = e['zone']; da = e['data_a'] or ''
    # ---------------- MENU ----------------
    if zone == 'menu':
        m = cle.split('|')[2]
        if k == 'hp':
            if m.startswith('mt montreuil') or m == 'tableau de bord':
                return pg('E19.5-a-faire', 'tableau de bord de Montreuil vu par H. Perrin : l’« À faire » du stock, la seule page de la partie qui le montre pour ce compte (trois états ; celui du jour est le premier)')
            if m == 'produits':
                return pg('E19.1-produits-lecture-seule' if name in LECTURE else 'E19.1-produits', 'liste des produits de Montreuil, même compte (état de base ; lecture seule pour une page de lecture seule)')
            if m == 'inventaire d’ouverture':
                if avant_flow(name):
                    return pg('E19.4-liste-inventaires-avant-vente', 'liste des inventaires d’ouverture, état « avant la première vente » : cette page ne montre aucune vente (import ou saisie d’inventaire, aucun inventaire complet, avant la première entrée en stock) ; même compte')
                return pg('E19.4-liste-inventaires-apres-vente', 'cette page montre des ventes ou des comptages de Montreuil : la liste des inventaires dans son état « après la première vente » ; même compte')
        if k == 'nantes':
            return hors(None, 'compte H. Perrin de Nantes : aucune autre page de ce compte dans la partie 19 (seule la saisie d’inventaire) ; règle 7 : jamais la page d’un autre compte')
        if k == 'rd':
            return hors(None, 'compte vendeur R. Diallo (Montreuil) : aucune page de ce compte pour « %s » dans les parties vues ; règle 7 : jamais la page d’un autre compte' % lib)
        if k == 'ib':
            if m.startswith('ca cabinet'): return hors('13:R13.3-dossiers-membre', 'accueil du cabinet vu par I. B., membre du cabinet : liste des dossiers, partie 13 (même compte)')
            if m == 'portefeuille': return hors('13:R13.3-dossiers-membre', 'portefeuille du cabinet vu par I. B. : liste des dossiers, partie 13 (même compte)')
            return hors(None, 'entrée du menu du cabinet (I. B.) : écran du cabinet dessiné ailleurs sans page sûre ; règle 7 : même compte seulement')
        if k == 'jp':
            if m.startswith('tr troc'): return hors('14:N14.3-bonjour-expert-comptable', 'accueil de l’expert-comptable déclaré (J. P.), partie 14 (même compte)')
            if m == 'justificatifs': return hors('16:N16.1-pieces-expert-comptable-declare', 'pièces justificatives vues par l’expert-comptable déclaré, partie 16 (même compte)')
            if m == 'télécharger les documents': return hors('14:E14.3-telecharger-etat-du-stock', '« Télécharger les documents » de l’expert-comptable déclaré, partie 14 (même compte)')
        if k == 'sh':
            if m == 'établissements':
                return hors('09:E9.12-etablissements-adresse-de-reception', 'liste des établissements de la SAS Mobile Express vue par S. Haddad, partie 9 (même compte) ; les cartes de la partie 19 sont des états de cette liste')
        return None
    # ---------------- FENÊTRES ----------------
    if zone == 'fenetre':
        return fenetre(p, e, k, name, l, da)
    # ---------------- CONTENU ----------------
    return contenu(p, e, k, name, l, da, cle)

def fenetre(p, e, k, name, l, da):
    if l in ('fermer', 'annuler', 'revenir à la fiche'):
        if name.startswith(('E19.9', 'F19.1')):
            return hors('09:E9.12-etablissements-adresse-de-reception', 'abandonner la cession : la liste des établissements de la SAS Mobile Express sans fenêtre, dessinée en partie 9 (exacte, même compte) ; aucune page de la partie 19 ne la montre sans carte de cession')
        if name.startswith('N19.10'):
            c = 'E19.10-carte-cession-en-cours' if name.endswith('en-cours') else 'E19.10-carte-cedee'
            return pg(c, 'fermer les documents de la cession : la liste des établissements avec la carte de cette cession (état dessiné le plus proche)', True)
        if name.startswith('C19.12'):
            return pg('E19.10-carte-cedee', 'fermer la fenêtre des deux documents : la liste des établissements avec la carte cédée (état dessiné le plus proche)', True)
        if name.startswith('N19.3') or l == 'revenir à la fiche':
            if name.endswith('sans-valeur'): c = 'N19.2-fiche-comptage-compteur'
            elif name.endswith('inventaire-complet'): c = 'N19.2-fiche-inventaire-complet'
            else: c = 'N19.2-fiche-comptage-brouillon'
            return pg(c, 'revenir à la fiche de comptage sous la fenêtre de validation (même compte ; état de la fiche le plus proche)', True)
        if name.startswith('N19.7'):
            c = 'E19.4-liste-inventaires-apres-vente' if name.endswith('deja-vendu') else 'E19.4-liste-inventaires-avant-vente'
            return pg(c, 'fermer la fenêtre d’import : la liste des inventaires d’ouverture sous la fenêtre (même compte)', name.endswith('deja-vendu') is False)
        if name.startswith('E19.11-articles'):
            return pg('E19.7-services', 'fermer l’aperçu d’import : la liste des services sous la fenêtre (état le plus proche : page « Services · catégorie »)', True)
        if name.startswith('E19.11'):
            return hors('04:E4.1-clients-exporter-importer-et-statut', 'fermer l’import des clients : la liste des clients sous la fenêtre, dessinée en partie 4 (même compte, même fond) ; la partie 19 ne montre cette liste que sous la fenêtre')
        if name.startswith('E19.12-etat-du-stock-societe'):
            return pg('E19.8-stock-et-occasions-societe', 'fermer l’état du stock de la société : la page « Stock et occasions » sous la fenêtre (même compte)')
        if name.startswith('E19.12'):
            c = 'E19.1-produits-aucun-inventaire' if name.endswith('aucun-inventaire') else 'E19.1-produits'
            return pg(c, 'fermer l’état du stock : la liste des produits sous la fenêtre (même compte ; état le plus proche)', True)
        if name == 'E19.13-etat-du-stock-cabinet':
            return hors('14:R14.1-huit-cases-fermees', 'fermer l’état du stock lu par le cabinet : la page « Ventes et achats » du dossier 0633 Lebrun Mobile sous la fenêtre, partie 14 (même compte)')
        if name == 'E19.13-etat-du-stock-expert-comptable':
            return hors('14:N14.1-ventes-et-achats-journaux', 'fermer l’état du stock lu par l’expert-comptable : la page « Ventes et achats » sous la fenêtre, partie 14 (même compte)')
        if name == 'N19.1-comptages-et-casses-cabinet':
            return hors('14:R14.1-huit-cases-fermees', 'fermer la liste des fiches lue par le cabinet : la page « Ventes et achats » du dossier sous la fenêtre, partie 14 (même compte)')
        if name == 'N19.6-categorie-nom-en-double':
            return None
    # actions
    if l == 'céder l’établissement':
        return pg('E19.10-carte-cession-en-cours', 'cession confirmée : la carte « Cession en cours » de l’établissement (même compte)')
    if l.startswith('télécharger') or l.startswith('voir les fiches') :
        if l.startswith('voir les fiches'):
            c = 'N19.1-comptages-et-casses-cabinet' if k == 'ib' else 'N19.1-comptages-et-casses-expert-comptable'
            return pg(c, 'voir les fiches de comptage et de casse validées de l’exercice : la liste lue par le même compte')
        return aff('télécharge un fichier (état du stock, modèle, rapport, document) : un fichier, aucun autre écran')
    if l == 'choisir un fichier':
        if name.startswith('E19.11'):
            return hors('04:N4.7-importer-des-clients-apercu', 'fichier choisi : l’aperçu de l’étape 2, dessiné en partie 4 (même compte ; la partie 19 ne montre que les refus et l’avancement)')
        return pg('N19.7-import-inventaire-apercu', 'fichier choisi : l’aperçu de l’import de l’inventaire d’ouverture (même compte)')
    if l == 'créer le brouillon d’inventaire':
        return pg('N19.7-import-inventaire-resultat-partiel', 'brouillon créé : le résultat partiel (4 lignes créées, 2 refusées, 2 non choisies), même compte')
    if l == 'ouvrir le brouillon':
        return pg('E19.4-inventaire-saisie', 'ouvrir le brouillon d’inventaire créé : la saisie de l’inventaire d’ouverture (autre établissement du même nom de compte : H. Perrin, Nantes)')
    if l == 'importer 2 articles fabriqués':
        return hors('05:N5.1-article-fabrique', 'articles fabriqués importés : l’écran « Nouvel article fabriqué » de la partie 5 est le plus proche ; la liste après import n’est dessinée nulle part (candidat)')
    if l == 'valider le comptage':
        if k == 'rd':
            return drw('Fiche validée de comptage ou de casse vue par un compte sans la valeur du stock', 'M',
                       'comptage validé par un compte sans la valeur : la fiche validée n’est dessinée qu’avec les valeurs et la TVA du responsable ; le code sait la montrer en quantités seulement')
        return pg('N19.2-fiche-comptage-validee', 'comptage validé : la fiche validée, en lecture seule, avec son numéro (même écran pour un autre compte d’exemple si le compte diffère)')
    if l == 'créer la catégorie':
        return pg('N19.6-categories-et-unites', 'catégorie créée : la liste des catégories et unités (état le plus proche : la liste dessinée, sans la nouvelle catégorie)', True)
    if l.startswith('cas-mtr') or l.startswith('cmp-mtr'):
        return fiche_numero(p, e, k, name, lib=e['libelle'])
    return None

def fiche_numero(p, e, k, name, lib):
    num = re.search(r'(CAS|CMP)-MTR-2027-(\d+)', lib)
    # numéros affichés sans chiffres dans la clé : relire le libellé
    n = num.group(0) if num else lib
    if k in ('ib', 'jp'):
        qui = 'le cabinet lié' if k == 'ib' else 'l’expert-comptable déclaré'
        return drw('Fiche de comptage ou de casse validée, lue en lecture seule par ' + qui, 'M',
                   'lien vers la fiche %s : aucune page ne la montre pour ce compte ; un lien vers la fiche du responsable d’établissement est refusé (cabinet ↔ société, politique du 20/12/2026) ; le code sait la montrer sans bouton qui écrit (achats-et-stock.md, fiches validées lisibles par le cabinet)' % n)
    if k == 'rd':
        return drw('Fiche validée de comptage ou de casse vue par un compte sans la valeur du stock', 'M',
                   'lien vers la fiche %s : aucune page ne la montre sans la valeur pour le vendeur R. Diallo ; la fiche du responsable montre valeurs et TVA, donc pas un « Autre exemple » fidèle' % n)
    if n == 'CMP-MTR-2027-0002' or n == 'CMP-MTR-2027-0001':
        return pg('N19.2-fiche-comptage-validee', ('fiche %s : la fiche de comptage validée dessinée est CMP-MTR-2027-0002' % n) + ('' if n.endswith('0002') else ' ; même écran, autre comptage (inventaire complet du 14/01/2027) : le nombre de lignes diffère, à reprendre à la maquette'), not n.endswith('0002'))
    if n == 'CAS-MTR-2027-0003' or n == 'CAS-MTR-2027-0001':
        return pg('N19.4-don-valide-attestation-attendue', ('fiche %s : le don validé qui attend son attestation est dessiné pour CAS-MTR-2027-0003' % n) + ('' if n.endswith('0003') else ' ; même écran, autre don (Association différente, à reprendre à la maquette)'), not n.endswith('0003'))
    return drw('Fiche de casse validée (perte, vol ou destruction accidentelle), en lecture seule', 'M',
               'lien vers la fiche %s : seules les fiches de casse en brouillon et le don validé sont dessinés ; le code sait la montrer (achats-et-stock.md l. 80 : une fiche validée ne se change plus)' % n)

def contenu(p, e, k, name, l, da, cle):
    # --- numéros de fiches (clé : libellé sans chiffres)
    if re.match(r'(cas|cmp)-mtr-', l) or re.match(r'(comptage n°|casse n°|don n°)', l):
        return fiche_numero(p, e, k, name, e['libelle'] if re.search(r'(CAS|CMP)-MTR', e['libelle']) else e['libelle'])
    # --- affichage
    if da in ('clmenu',): return aff('menu « ⋯ » de la ligne de la liste des clients : s’ouvre sans appel au serveur')
    if da in ('clf',): return aff('filtre de la liste des clients : ne change que l’affichage, n’appelle pas le serveur')
    if da == 'cltri': return aff('tri de la liste des clients : ne change que l’affichage, n’appelle pas le serveur')
    if da == 'clcols': return aff('choix des colonnes de la liste des clients : ne change que l’affichage')
    if da in ('dlracc', 'dltout', 'dlpage'): return aff('raccourci de période, sélection ou pagination de la liste de documents : geste d’affichage, aucun appel au serveur')
    if l in ('imprimer', 'imprimer la feuille de comptage'):
        if l == 'imprimer la feuille de comptage':
            return pg('N19.5-feuille-de-comptage', 'imprimer la feuille de comptage : la feuille à l’aveugle (même compte ; la case « Masquer les quantités du livre » est cochée sur la fiche)')
        return aff('impression dans le navigateur, sans appel au serveur (N19.5 : « Feuille imprimée dans le navigateur »)')
    if l == 'colonnes': return aff('choix des colonnes : ne change que l’affichage')
    if l in ('dernière vente ↕',): return aff('tri de la liste : ne change que l’affichage, n’appelle pas le serveur')
    if l in ('exporter (csv ou excel)', 'exporter'): return aff('télécharge un export : un fichier, aucun autre écran dessiné')
    if l == 'le modèle à télécharger': return aff('télécharge le modèle CSV : un fichier, aucun autre écran')
    # --- navigation produits / comptages
    if l == 'produits':
        if k == 'rd': c = 'E19.1-produits-sans-valeur'
        elif name in LECTURE: c = 'E19.1-produits-lecture-seule'
        elif name == 'N19.1-comptages-et-casses-sans-stock': c = 'E19.1-produits'
        else: c = 'E19.1-produits'
        if k in ('ib', 'jp'): return None
        return pg(c, 'fil d’Ariane « Produits » : la liste des produits du même compte')
    if l == 'comptages et casses':
        if k == 'ib': return pg('N19.1-comptages-et-casses-cabinet', 'liste des fiches lue par le cabinet')
        if k == 'jp': return pg('N19.1-comptages-et-casses-expert-comptable', 'liste des fiches lue par l’expert-comptable déclaré')
        if k == 'rd': c = 'N19.1-comptages-et-casses-sans-valeur'
        elif name in LECTURE: c = 'N19.1-comptages-et-casses-lecture-seule'
        else: c = 'N19.1-comptages-et-casses'
        return pg(c, 'liste « Comptages et casses » du même compte')
    if k == 'rd' and l == 'nouveau comptage':
        return pg('N19.2-fiche-comptage-compteur', 'nouveau comptage par R. Diallo : sa fiche de comptage vue du compteur, sans livre ni écart (même compte)')
    if k == 'rd' and l == 'nouvelle fiche de casse':
        return pg('N19.4-casse-sans-valeur', 'nouvelle fiche de casse par R. Diallo : la fiche de casse sans la valeur (même compte)')
    if l == 'nouvelle catégorie':
        return pg('N19.6-categorie-nom-en-double', 'nouvelle catégorie : la seule fenêtre de création dessinée (état « nom déjà pris »), état le plus proche', True)
    if name.startswith('N19.6') and name != 'N19.6-unite-utilisee' and e['i'] == 53 and l == 'archiver':
        return pg('N19.6-unite-utilisee', 'archiver l’unité « boîte » (trois produits déjà vendus la portent) : la page qui dit que les documents déjà émis gardent leur unité (même compte)')
    if l == 'état du stock à une date' and name == 'E19.1-produits-aucun-inventaire':
        return pg('E19.12-etat-du-stock-aucun-inventaire', 'état du stock à une date sans inventaire complet : la fenêtre dessinée pour ce cas (même compte)')
    if l == 'nouveau comptage':
        return pg('N19.2-fiche-comptage-brouillon', 'nouveau comptage : la fiche de comptage en brouillon (vue du responsable ; même compte)')
    if l == 'nouvelle fiche de casse':
        return pg('N19.4-casse-motif-vide', 'nouvelle fiche de casse : la fiche avec le motif à choisir (même compte)')
    if l == 'catégories et unités':
        return pg('N19.6-categories-et-unites', 'page « Catégories et unités » de l’établissement')
    if l == 'imprimer des étiquettes':
        return pg('N19.8-etiquettes-de-prix', 'imprimer des étiquettes de prix : la planche de 21 (état de départ)')
    if l == 'état du stock à une date':
        if k == 'sh': return pg('E19.12-etat-du-stock-societe', 'état du stock à une date de la société : la fenêtre dessinée pour S. Haddad')
        return pg('E19.12-etat-du-stock', 'état du stock à une date : la fenêtre avec comptage (état de base)')
    if l == 'voir l’état du stock à une date':
        return pg('E19.13-etat-du-stock-expert-comptable', 'état du stock à une date lu par l’expert-comptable : sa fenêtre')
    if l == 'dossiers' and k == 'ib':
        return hors('13:R13.3-dossiers-membre', 'fil d’Ariane « Dossiers » : liste des dossiers du cabinet vue par I. B., partie 13 (même compte)')
    if l in ('journaux', 'mois par mois', 'suivi des pièces') and k == 'jp':
        c = {'journaux': '14:N14.1-ventes-et-achats-journaux', 'mois par mois': '14:N14.1-ventes-et-achats-mois-par-mois', 'suivi des pièces': '14:N14.1-ventes-et-achats-suivi-des-pieces'}[l]
        return hors(c, 'onglet « Ventes et achats » de l’expert-comptable déclaré : page dessinée en partie 14 (même compte)')
    if l == 'nouvel article fabriqué':
        return hors('05:N5.1-article-fabrique', 'nouvel article fabriqué : le formulaire dessiné en partie 5 (même compte)')
    if l == 'nouveau modèle':
        return hors(None, 'nouveau modèle de produit (« Grouper par modèle ») : écran dessiné en partie 20 ou ailleurs sans page sûre (à relier à la passe sur toute la maquette)')
    # --- lignes de produits
    if da == 'go' and (l.startswith('voir ') or l.startswith('modifier ')) and produit_nom(l):
        n = produit_nom(l); exact = n == 'carte microsd'
        if l.startswith('voir '):
            c = 'E19.2-fiche-produit-sans-valeur' if k == 'rd' else 'E19.2-fiche-produit-mouvements'
            return pg(c, ('fiche de la Carte microSD 128 Go, dessinée' if exact else 'fiche d’un produit : seule la Carte microSD 128 Go est dessinée ; même écran avec un autre produit (comme la partie 4 pour les clients), à reprendre à la maquette'), not exact)
        return pg('E19.3-modification-produit', ('modification de la Carte microSD 128 Go, dessinée' if exact else 'modification d’un produit : seule la Carte microSD 128 Go est dessinée ; même écran avec un autre produit, à reprendre à la maquette'), not exact)
    if da == 'go' and l == 'modifier' and name.startswith('E19.2'):
        return pg('E19.3-modification-produit', 'modifier la Carte microSD 128 Go : sa fiche de modification (même produit, même compte)')
    if da == 'go' and l == 'annuler' and name.startswith(('E19.3','F19.2')):
        return pg('E19.2-fiche-produit-mouvements', 'annuler la modification de la Carte microSD : retour à sa fiche (même produit, même compte)')
    if l == 'sauvegarder les modifications':
        return pg('E19.2-fiche-produit-mouvements', 'produit sauvegardé : sa fiche avec ses mouvements (même produit ; la modification de l’unité et du stock ne change rien d’autre à l’écran)', True)
    if da == 'go' and l.startswith('nouveau produit'):
        return hors('03:E3.6-taux-a-une-date', 'nouveau produit : formulaire « Nouveau produit », dessiné en partie 3 (candidat, comme la partie 23)')
    if da == 'go' and l.startswith('nouveau service'):
        return hors('04:E4.6-nouveau-service-ou-taxe', 'nouveau service : le formulaire « Nouveau service », partie 4 (même compte)')
    if da == 'go' and l.startswith('modifier ') and l[9:] in {s for s in SERVICES}:
        return hors('04:E4.6-nouveau-service-ou-taxe', 'modifier un service : le formulaire de service de la partie 4 (candidat ; la modification d’un service n’est pas dessinée à part)')
    if l == 'importer des services': return hors('04:N4.7-importer-des-services-apercu', 'importer des services : fenêtre d’import des services, partie 4 (même compte)')
    if l == 'produits en stock bas' and name.startswith('E19.5'):
        return hors('05:E5.1-liste-produits', 'produits en stock bas : la liste des produits, partie 5 (filtre « À réapprovisionner »)')
    if l == 'carte microsd 128 go' and da == 'go':
        return pg('E19.2-fiche-produit-mouvements', 'ligne du stock bas : la fiche de la Carte microSD 128 Go, dessinée (même compte)')
    # --- clients (fenêtre d'import sous la liste)
    if l == 'nouveau client n' or da == 'clnew':
        return hors('04:E4.2-creer-client-particulier', 'nouveau client : le formulaire « Créer Client », partie 4 (même compte)')
    cl = l
    for pref in ('voir ', 'modifier '):
        if l.startswith(pref): cl = l[len(pref):]
    if da == 'go' and cl in CLIENTS:
        fiche, ex = CLIENTS[cl]
        if l.startswith('modifier '):
            return hors('04:E4.2-creer-client-particulier' if ex in ('particulier', 'exact') and fiche.endswith('menu') else '04:E4.2-creer-client-entite-publique',
                        'modifier un client : le formulaire de client de la partie 4 (candidat ; la modification n’est pas dessinée à part)')
        return hors('04:' + fiche, 'fiche du client « %s » : %s, partie 4 (même compte)' % (e['libelle'], 'fiche dessinée de ce client' if ex == 'exact' else 'même écran avec un client du même type (comme la partie 4)'))
    # --- inventaires
    if l == 'nouvel inventaire d’ouverture':
        return pg('E19.4-inventaire-saisie', 'nouvel inventaire d’ouverture : la saisie (dessinée pour H. Perrin à Nantes : même rôle, autre établissement ; même écran avec d’autres données)')
    if l == 'importer un fichier':
        return pg('N19.7-import-inventaire-fichier', 'importer un fichier d’inventaire : l’étape « Fichier » (même compte)')
    if l == 'afficher' and da == 'go':
        return hors('05:E5.8-fiche-inventaire', 'afficher un inventaire de la liste : sa fiche, dessinée en partie 5 (même compte)')
    if l in ('enregistrer le brouillon', 'supprimer le brouillon', 'ajouter un produit', 'valider l’inventaire', 'valider la fiche', 'joindre une pièce', 'valider le comptage', 'joindre l’attestation', 'inventaire d’ouverture', 'retour à l’inventaire', 'voir les factures d’achat'):
        return action_fiche(p, e, k, name, l)
    # --- catégories et unités
    if name.startswith('N19.6') and l in ('nouvelle catégorie', 'nouvelle unité', 'renommer', 'archiver', 'restaurer'):
        return pg('N19.6-categories-et-unites', 'geste de la page « Catégories et unités » : la page elle-même avec le résultat du geste (état dessiné le plus proche : la liste ; la fenêtre de saisie n’est dessinée que pour un nom déjà pris)', True)
    # --- tableau de bord (À faire)
    if name.startswith('E19.5'):
        return dashboard(p, e, k, name, l, da)
    # --- cession
    if da.startswith('m1') or l == 'gérer' or l == 'documents de la cession':
        return cession(p, e, k, name, l, da)
    # --- télécharger les documents
    if l == 'fichier des écritures': return hors('11:E11.3-telecharger-les-documents-montreuil', 'fichier des écritures : le téléchargement par période, partie 11 (candidat)')
    if l == 'description de la comptabilité (pdf)': return aff('télécharge le PDF de description de la comptabilité : un fichier, aucun autre écran')
    return None

def action_fiche(p, e, k, name, l):
    if l == 'enregistrer le brouillon':
        return pg(name, 'brouillon enregistré : la même fiche, mêmes champs (le geste réécrit la même page)')
    if l == 'supprimer le brouillon':
        if name.startswith('E19.4'): return pg('E19.4-liste-inventaires-avant-vente', 'brouillon d’inventaire supprimé : la liste des inventaires d’ouverture (état « avant la première vente »)')
        if k == 'rd': return pg('N19.1-comptages-et-casses-sans-valeur', 'brouillon supprimé par R. Diallo : sa liste des fiches sans la valeur (même compte)', True)
        if name.startswith('N19.4'): return pg('N19.1-comptages-et-casses', 'brouillon de casse supprimé : la liste des fiches (mêmes écrans, état le plus proche)', True)
        return pg('N19.1-comptages-et-casses', 'brouillon de comptage supprimé : la liste des fiches (même compte ; état le plus proche)', True)
    if l == 'ajouter un produit':
        return pg(name, 'ajouter une ligne : la même fiche avec une ligne de plus (le geste n’a pas d’écran à part)', False)
    if l == 'valider l’inventaire':
        return hors('05:N5.2-inventaire-validation', 'valider l’inventaire d’ouverture : la fenêtre de validation, partie 5 (même compte, Nantes)')
    if l == 'valider la fiche':
        c = {'N19.4-casse-motif-vide': None}
        if name == 'N19.4-casse-motif-vide':
            return pg('N19.4-casse-motif-vide', 'valider sans motif : refus, la fiche reste (« Choisissez le motif de la fiche »)')
        if name == 'N19.4-casse-destruction-accident-sans-piece':
            return pg(name, 'valider sans pièce : refus, la fiche reste (« Joignez le constat… »)')
        if name == 'N19.4-casse-quantite-trop-grande':
            return pg(name, 'valider avec une quantité trop grande : refus, la fiche reste (« Il n’en reste que 1 en stock »)')
        if name == 'N19.4-casse-don':
            return pg('N19.4-don-valide-attestation-attendue', 'don validé : la fiche du don qui attend son attestation (même compte)')
        return drw('Fiche de casse validée (perte, vol ou destruction accidentelle), en lecture seule', 'M',
                   'valider la fiche de casse « %s » : seule la fiche d’un don validé est dessinée ; le code sait l’afficher (achats-et-stock.md l. 80)' % PAGES[name]['titre'])
    if l == 'joindre une pièce':
        if name == 'N19.4-casse-destruction-accident-sans-piece':
            return pg('N19.4-casse-destruction-avec-piece', 'pièce jointe : la destruction justifiée, aucune TVA à reverser (même compte)')
        return pg(name, 'joindre une pièce : sélecteur de fichier du navigateur, la fiche reste', True)
    if l == 'joindre l’attestation':
        return drw('Don validé dont l’attestation du bénéficiaire est jointe', 'M',
                   'joindre l’attestation : la fiche du don sans la puce « Attestation attendue » n’est dessinée nulle part ; le code le sait (achats-et-stock.md l. 80 : le don attend son attestation)')
    if l == 'valider le comptage':
        c = 'N19.3-valider-comptage-sans-valeur' if k == 'rd' else 'N19.3-valider-comptage-partiel'
        if name.endswith('inventaire-complet'): c = 'N19.3-valider-inventaire-complet'
        return pg(c, 'valider le comptage : la fenêtre de validation (écarts, TVA à reverser) du même compte')
    if l == 'inventaire d’ouverture':
        if name == 'E19.4-inventaire-saisie': return pg('E19.4-liste-inventaires-avant-vente', 'fil d’Ariane « Inventaire d’ouverture » : la liste des inventaires, même compte de rôle (Montreuil), état avant la première vente', True)
        return pg('E19.4-liste-inventaires-apres-vente', 'fil d’Ariane « Inventaire d’ouverture » : la liste, état après la première vente (même compte)')
    if l == 'retour à l’inventaire':
        return pg('E19.4-liste-inventaires-apres-vente', 'retour à l’inventaire : la liste des inventaires après la première vente (même compte)')
    if l == 'voir les factures d’achat':
        return hors('05:E5.4-liste-achats', 'voir les factures d’achat : la liste des factures d’achat, partie 5 (même compte)')
    return None

def dashboard(p, e, k, name, l, da):
    L = l
    if k == 'sh':
        if l == 'déconnexion': return hors('2b:C1-connexion-session-terminee', 'Déconnexion : la page de connexion (session terminée), partie 2b')
        if l == 'annuler la nomination': return drw('Annulation de la nomination d’un administrateur', 'M', 'même écran à dessiner qu’aux parties 11, 23 et 24 : aucune page ne montre l’état après l’annulation ; le code le sait (comptes-et-equipe.md l. 43)')
        if l == 'garder': return drw('Nomination d’un administrateur gardée', 'M', 'même écran à dessiner qu’aux parties 11, 23 et 24 ; le code le sait (comptes-et-equipe.md l. 43)')
        if l == 'créer ma démonstration': return pg('F26.17-tableau-de-bord-societe-ma-demonstration', 'la carte « Ma démonstration » se retire du tableau de bord après création (partie 26) ; page d’un autre compte du même côté') if 'F26.17-tableau-de-bord-societe-ma-demonstration' in PAGES else hors('26:F26.17-tableau-de-bord-societe-ma-demonstration', 'la carte « Ma démonstration » se retire du tableau de bord après création : page dessinée en partie 26')
        if l == 'indiquer': return hors(None, 'carte de l’« À faire » : indiquer le crédit de TVA ou le régime, écran dessiné en partie 10 ou 3 sans page sûre')
        if l == 'voir': return hors(None, 'bouton « Voir » d’une carte de l’« À faire » de la société : l’écran visé dépend de la carte (partie 9, 10 ou 11), sans page sûre')
        if da == 'chcredgo': return hors('10:N10.2-aucune-demande', 'crédit de TVA : écran « Crédit de TVA », partie 10 (candidat)')
        if da == 'grvoir': return drw('Chiffres détaillés d’un graphique du tableau de bord', 'M', 'même écran à dessiner qu’aux parties 24 et 11 : le code le sait (tableau-de-bord.md l. 79)')
        if da == 'go' and l in ('10', '6') : return hors('11:E11.1-tableau-de-bord-du-proprietaire', 'chiffre de ventes d’un établissement : le tableau de bord ou les ventes de la société, partie 11 ou 10 (candidat)')
        if da == 'go': return hors('11:E11.1-tableau-de-bord-du-proprietaire', 'carte d’un établissement : son tableau de bord, partie 11 (même compte)')
    # HP
    if l == 'déconnexion': return hors('2b:C1-connexion-session-terminee', 'Déconnexion : la page de connexion (session terminée), partie 2b')
    if l == 'nouvelle facture': return hors('04:E4.10-creer-facture-adresse-et-reference', 'nouvelle facture : l’écran « Créer Facture », partie 4 (même compte)')
    if l == 'nouveau devis': return hors('07:E7.3-creer-devis-particulier-execution-et-validite', 'nouveau devis : l’écran « Créer un devis », partie 7 (même compte)')
    if l == 'facture d’achat': return hors('04:E4.11-nouvelle-facture-d-achat-fournisseur', 'nouvelle facture d’achat : écran de la partie 4 (même compte)')
    if l == 'voir les factures à encaisser': return hors('04:E4.10-creer-facture-adresse-et-reference', 'factures à encaisser : la liste des factures, partie 4 (candidat)')
    if l.startswith('tk-mtr'): return hors('06:E6.3-fiche-ticket-transformer-et-reimprimer', 'fiche d’un ticket de caisse, partie 6 (même compte)')
    if l.startswith('fac-mtr'): return hors('07:E7.6-fiche-facture-envois', 'fiche d’une facture, partie 7 (même compte)')
    if l == 'voir': return hors(None, 'bouton « Voir » d’une carte de l’« À faire » : l’écran visé dépend de la carte (factures, devis, achats, avoirs…), sans page sûre')
    if l == 'compter':
        return pg('N19.2-fiche-inventaire-complet', 'rappel d’inventaire annuel : « Compter » ouvre la fiche d’un inventaire complet (même compte)')
    return None

def cession(p, e, k, name, l, da):
    if da == 'm1nouveau': return hors('08:E8.8-creation-limites-connues', 'écran « Créer un établissement » de la société, partie 8 (même compte, comme la partie 9)')
    if da == 'm1fermer': return hors('24:E24.5-fermer-un-etablissement-fenetre', 'fenêtre « Fermer un établissement », partie 24 (même compte côté société)')
    if da == 'm1ceder':
        c = 'E19.9-ceder-etablissement' if name != 'E19.9-ceder-dernier-etablissement' else name
        return pg(c, 'céder l’établissement : la fenêtre de cession (stock qui sortira et obligations), même compte ; mêmes états à partir des autres cartes')
    if da == 'm1siret': return drw('Changement de SIRET d’un établissement de la SAS Mobile Express', 'M', 'aucune page ne montre ce résultat ; le code le sait (societe-et-etablissements.md l. 105) ; même description qu’en partie 9')
    if da == 'm1principal': return drw('Établissement indiqué comme principal (siège) de la SAS Mobile Express', 'C', 'aucune règle ni aucun écran ne dit comment le principal change ni ce qu’il change (même constat qu’en parties 9 et 24)')
    if l == 'gérer': return hors('1:A-modification', 'fiche d’un établissement vue par le propriétaire, partie 1 (même choix qu’en partie 24)')
    if l == 'documents de la cession':
        c = 'N19.10-documents-de-la-cession-en-cours' if name == 'E19.10-carte-cession-en-cours' else 'N19.10-documents-de-la-cession'
        return pg(c, 'documents de la cession : la fenêtre des documents (même compte)')
    return None

def main():
    elements = []; manque = []
    for p in inv['pages']:
        for e in p['elements']:
            if e['decision']['etat'] == 'decide': continue
            d = decide(p, e)
            if d is None:
                manque.append((p['page'], e['i'], e['zone'], e['libelle'][:50], e['cle'])); continue
            d.update({'page': p['page'], 'index': e['i'], 'libelle': e['libelle']})
            elements.append(d)
    # la liste avec son menu « ⋯ » ouvert est l'état de départ du parcours des comptages ; l'entrée « Produits » (active)
    # la ramène à la liste sans menu ouvert (un <summary> ne peut pas devenir lien : il cacherait tout le <details>)
    for e in PAGES['E19.1-produits-menu-ouvert']['elements']:
        if e['zone'] == 'menu' and e['libelle'] == 'Produits':
            elements.append({'page': 'E19.1-produits-menu-ouvert', 'index': e['i'], 'libelle': 'Produits', 'decision': 'page', 'cible': 'E19.1-produits',
                             'raison': 'entrée « Produits » du menu, déjà active : la liste des produits avec le menu « ⋯ » refermé (même compte, même liste)', 'au_plus_proche': True})
    for nom in ('E19.4-liste-inventaires-avant-vente', 'E19.4-liste-inventaires-apres-vente'):
        for e in PAGES[nom]['elements']:
            if e['zone'] == 'contenu' and e['libelle'] == 'Comptages et casses' and e['decision'].get('action') == 'affichage':
                elements.append({'page': nom, 'index': e['i'], 'libelle': e['libelle'], 'decision': 'page', 'cible': 'N19.1-comptages-et-casses',
                                 'raison': 'onglet « Comptages et casses » : la liste des fiches de stock du même compte, qui dessine cet onglet'})
    out = {'partie': '19', 'commencer': 'E19.1-produits-menu-ouvert', 'regles': [], 'elements': elements}
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(elements), 'décisions ;', len(manque), 'sans décision')
    c = collections.Counter(x[4] for x in manque)
    for kk, n in c.most_common(80): print(n, kk)

main()
