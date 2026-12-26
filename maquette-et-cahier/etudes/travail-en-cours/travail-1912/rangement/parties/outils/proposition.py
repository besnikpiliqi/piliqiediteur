"""Écrit proposition.md à partir des trois tableaux (règles, écrans, boutons) et du texte ci-dessous."""
import os, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import donnees_parties as D

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(ICI)

ESPACES = [
    ('acces', 'Inscription et connexion', 'pages hors menu de `images-module-2`, `2b`, `1b` : inscription, lien d’inscription, connexion, double authentification, mot de passe oublié, profil', [
        ('inscription', 'Inscription'), ('connexion', 'Connexion, accès perdu, alertes'), ('profil', 'Profil')]),
    ('etablissement', 'Panneau d’un établissement', 'menu du propriétaire (REF-6) et du vendeur (REF-9 : « Ma caisse », « Mes notes de frais »)', [
        ('tableau-de-bord', 'Tableau de bord'), ('la-societe', 'La société'), ('caisse', 'Caisse, Ma caisse, Réglages de la caisse'),
        ('restauration', 'Restauration (sur place)'), ('clients', 'Clients'), ('devis', 'Devis et son lien public'),
        ('factures', 'Factures, bon de livraison'), ('avoirs', 'Avoirs'), ('paiements', 'Paiements'),
        ('caisses-et-clotures', 'Les caisses, Clôtures de caisse'), ('e-reporting', 'E-reporting'),
        ('caisse-securisee', 'Caisse sécurisée'), ('telecharger-les-documents', 'Télécharger les documents'),
        ('chantiers', 'Chantiers, Retenues, Attestations d’assurance'), ('hebergement', 'Taxe de séjour, Séjours en cours'),
        ('location', 'Contrats de location'), ('produits', 'Produits'), ('services', 'Services'),
        ('factures-d-achat', 'Factures d’achat'), ('commandes-aux-fournisseurs', 'Commandes aux fournisseurs'),
        ('avoirs-fournisseur', 'Avoirs fournisseur'), ('inventaire-d-ouverture', 'Inventaire d’ouverture'),
        ('livre-de-police', 'Livre de police, occasion, TVA sur la marge'), ('equipe', 'Équipe de l’établissement'),
        ('postes-reconnus', 'Postes reconnus'), ('reglages-factures-et-devis', 'Factures et devis (réglages)'),
        ('prix-de-vente', 'Prix de vente'), ('relances', 'Relances'), ('paiement-en-ligne', 'Paiement en ligne'),
        ('calcul-des-ventes', 'Calcul des ventes (sans entrée de menu)'),
        ('ventes-hors-de-france', 'Ventes hors de France (sans entrée de menu)')]),
    ('societe', 'Espace de la société', 'menu du propriétaire (REF-1), sous-menu « Cabinet comptable », menu de l’expert-comptable déclaré (REF-5)', [
        ('tableau-de-bord', 'Tableau de bord, Ventes, Recettes, Achats et dépenses'), ('mon-cabinet', 'Cabinet comptable (côté client)'),
        ('comptes', 'Comptes'), ('transmission-de-la-propriete', 'Transmission de la propriété'),
        ('verification', 'Vérification'), ('identite', 'Identité'), ('etablissements', 'Établissements, Coordonnées'),
        ('parametres-fiscaux', 'Paramètres fiscaux, territoires'), ('fournisseurs', 'Fournisseurs'),
        ('stock-et-occasions', 'Stock et occasions'), ('charges', 'Charges, notes de frais, véhicules'),
        ('tva', 'TVA'), ('declaration-ca3', 'Déclaration de TVA (CA3)'), ('credit-de-tva-et-prorata', 'Crédit de TVA et prorata'),
        ('guichet-unique-oss', 'Guichet unique OSS'), ('facture-electronique', 'Facture électronique'),
        ('journal-d-audit', 'Journal d’audit'), ('banque', 'Banque, Lettrage'), ('tresorerie', 'Trésorerie'),
        ('impots-et-taxes', 'Impôts et taxes'), ('remunerations', 'Rémunérations'),
        ('associes-et-dividendes', 'Associés et dividendes'), ('tenue-de-l-exercice', 'Tenue de l’exercice'),
        ('livres-du-micro-entrepreneur', 'Livre des recettes, Registre des achats'),
        ('ecritures-et-livres', 'Écritures, Grand livre, Balance'), ('immobilisations', 'Immobilisations'),
        ('controles', 'Contrôles'), ('cloture-de-l-exercice', 'Clôture de l’exercice'),
        ('fichier-des-ecritures', 'Fichier des écritures'), ('donnees-personnelles', 'Données personnelles, Après votre départ'),
        ('integrations', 'Intégrations'), ('abonnement', 'Abonnement'), ('formules-et-fonctions', 'Formules et fonctions'),
        ('assistance', 'Assistance de PILIQI, Aide et contact'), ('expert-comptable-declare', 'Vue de l’expert-comptable déclaré')]),
    ('cabinet', 'Espace du cabinet', 'menu du cabinet (REF-11, REF-12), onglets d’un dossier et de « Nouveau dossier »', [
        ('accueil', 'Accueil'), ('dossiers', 'Dossiers, Portefeuille, Nouveau dossier, onglet Fiche'),
        ('juridique', 'Juridique (menu et onglet)'), ('echeancier', 'Échéancier'),
        ('echanges', 'Échanges (Messagerie et onglet)'), ('synthese', 'Synthèse'), ('suivi-des-pieces', 'Suivi des pièces (onglet Pièces)'),
        ('ventes-et-achats', 'Ventes et achats, Stock et occasions'), ('charges-et-tva', 'Charges et TVA (onglets)'),
        ('banque', 'Banque'), ('ecritures-et-comptes', 'Écritures, Comptes, Lettrage'),
        ('controles-et-revision', 'Contrôles, feuille maîtresse'), ('cloture', 'Clôture, FEC, livrables'),
        ('paie-et-dsn', 'Paie et DSN'), ('conseil-et-is', 'Conseil et IS, 2035, foyer fiscal'), ('mission', 'Mission'),
        ('equipe', 'Équipe (Membres et équipes)'), ('identite-du-cabinet', 'Identité du cabinet'),
        ('verification-du-cabinet', 'Vérification du cabinet'), ('honoraires-et-temps', 'Honoraires (à facturer, Mon temps)'),
        ('journaux-d-audit', 'Journal d’audit, Journal des dossiers'), ('methodes-du-cabinet', 'Méthodes du cabinet')]),
    ('editeur', 'Espace de l’éditeur', 'menu des opérateurs et de l’administrateur de l’éditeur', [
        ('tableau-de-bord', 'Tableau de bord'), ('societes', 'Sociétés, suspension, révocation'), ('a-traiter', 'À traiter'),
        ('recuperations', 'Récupérations, transfert forcé'), ('ouvertures', 'Ouvertures (accès aux données)'),
        ('abonnements', 'Abonnements'), ('attestations', 'Attestations'), ('violations-et-demandes', 'Violations et demandes'),
        ('journal-de-l-editeur', 'Journal de l’éditeur'), ('operateurs', 'Opérateurs'),
        ('journaux-et-statistiques', 'Journaux du système, Statistiques'), ('maintenances', 'Maintenances')]),
    ('site-public', 'Site public', 'pages publiques sans compte', [
        ('presentation', 'Présentation et tarifs'), ('pages-legales', 'Pages légales, sous-traitants, traceurs'),
        ('demonstration', 'Démonstration publique')]),
]

COMMUNS = [
    ('isolation', 'Isolation : lectures permises hors portée, unicités voulues dans tout le logiciel, liens secrets'),
    ('isolation-cabinets', 'Isolation : lectures des cabinets et entre cabinets et sociétés'),
    ('isolation-espace-de-la-societe', 'Isolation : lectures de l’espace de la société'),
    ('developpement-et-securite', 'Repartir de zéro, semis, vérification de l’isolation, types, sécurité, API refusée'),
    ('demandes-repetees', 'Jeton unique de chaque geste de la liste, journal de ces gestes'),
    ('calculs', 'Centimes entiers, calcul unique ligne par ligne, montants enregistrés jamais recalculés'),
    ('ecrans-et-gestes', 'Écrans, gestes, pages de refus et d’erreur, menu du compte, cloche, palette, impression, langue, accessibilité ; menus de référence'),
    ('versions-des-regles-fiscales', 'Règles fiscales datées et « Veille et mises à jour » (même écran dans la société, le cabinet et chez l’expert-comptable déclaré)'),
    ('vitesse-et-tables-de-totaux', 'Lectures de chaque écran, tables de totaux, contrôle de chaque nuit, index'),
    ('emails-audit-et-fichiers', 'Mécanique des e-mails, du journal d’audit et des fichiers reçus'),
    ('conservation', 'Conservation de dix ans, liste fermée des effacements'),
    ('outillage', 'Paquets, versions, PostgreSQL, heures et fuseaux, tests, déploiement, Laravel Boost'),
    ('organisation', 'Agents, CI, commits, questions, notes, maquette et cahier, lois à relire (méthode)'),
]


def fmt(n):
    return '{:,}'.format(n).replace(',', ' ')


def main():
    d = D.tout()
    lignes_tsv = [l.rstrip('\n').split('\t') for l in open(os.path.join(OUT, 'regles-par-partie.tsv'), encoding='utf-8')]
    total_regles = sum(1 for c in lignes_tsv if len(c) >= 3 and c[1].isdigit())
    entetes = sum(1 for c in lignes_tsv if len(c) >= 3 and c[1].isdigit() and c[2] == 'en-tête')
    ecr = json.load(open(os.path.join(ICI, 'ecrans.json'), encoding='utf-8'))
    comptes = [l for l in ecr if not l['partie'].startswith('aucune')]
    retirees = len(ecr) - len(comptes)
    copies = 0
    for l in ecr:
        if l['copies']:
            copies += l['copies'].count(' ; ') + 1
    sans_orig = sum(1 for l in comptes if 'sans original' in l['etat'])
    hors_gal = sum(1 for l in comptes if 'hors galerie' in l['etat'])
    codes = len({l['code'] for l in comptes})
    groupes = len({(l['chemin'].split('/')[1], l['groupe']) for l in comptes})
    images = sum(l['images'] for l in comptes)
    nb_bout = sum(v['boutons'] for v in d.values())
    nb_autre = sum(v['autre'] for v in d.values())
    bl = [l.rstrip('\n').split('\t') for l in open(os.path.join(OUT, 'boutons-par-ecran.tsv'), encoding='utf-8')]
    nb_lignes_b = sum(1 for c in bl if len(c) >= 7 and c[0] != 'écran' and not c[0].startswith('#'))
    cadre = sum(1 for c in bl if len(c) >= 7 and c[0] != 'écran' and not c[0].startswith('#') and c[5].startswith('('))
    sortes = collections.Counter(c[2] for c in bl if len(c) >= 7 and c[0] != 'écran' and not c[0].startswith('#') and not c[5].startswith('('))
    pages_lues = int([c for c in bl if c and c[0] == '# contrôle'][0][1].split('= ')[1])
    non_communs = [p for p in d if not p.startswith('commun/')]
    ctl = json.load(open(os.path.join(ICI, 'lots-controle.json'), encoding='utf-8'))
    r229 = json.load(open(os.path.join(ICI, 'routes229.json'), encoding='utf-8'))
    ret_par = collections.Counter(l['chemin'].split('/')[1].replace('images-module-', '') for l in ecr if l['partie'].startswith('aucune'))

    o = []
    w = o.append
    w('# Règles rangées par partie : proposition')
    w('')
    w('Proposition à montrer à l’éditeur avant de ranger les règles (`organisation-du-travail.md`, « Règles rangées par partie »). Rien n’est encore déplacé. Trois tableaux l’accompagnent : `regles-par-partie.tsv` (chaque ligne de règle et sa partie), `ecrans-par-partie.tsv` (chaque écran et sa partie), `boutons-par-ecran.tsv` (chaque bouton de chaque écran et ce qu’il fait).')
    w('')
    w('## Contrôle')
    w('')
    w('- Règles : 55 fichiers (54 de `.claude/rules/` et `laravel-boost/laravel-boost.md`), %s lignes non vides lues, comptées à part avec `grep -c -v \'^\\s*$\'` ; %s lignes rangées, dont %s dans les parties et %s en-têtes de fichier (`paths`, titre, phrase d’introduction, renvois « X est dans Y »), qui se récrivent en tête de chaque nouveau fichier. Total des lignes lues = total des lignes rangées : %s = %s.' % (fmt(total_regles), fmt(total_regles), fmt(total_regles - entetes), fmt(entetes), fmt(total_regles), fmt(total_regles)))
    w('- Écrans : %s pages lues dans `en-cours/images-module-*` (sans `depart-*`, sans `index`, sans `essai-factures-recues/`) = %s écrans comptés + %s copies et versions rattachées + %s pages retirées de leur galerie (non comptées : %d de la partie 22, API refusée, %d de la partie 23, %d de la partie 19). Les écrans comptés ont %s codes (%s écrans de galerie) et %s images (clair et sombre, 390 et 1280 px), rangées avec leur page.' % (fmt(len(ecr) + copies), fmt(len(comptes)), fmt(copies), fmt(retirees), ret_par['22'], ret_par['23'], ret_par['19'], fmt(codes), fmt(groupes), fmt(images)))
    w('- Les 229 écrans acceptés de `PARTIES-ET-ECRANS.md` (numéros 001 à 229, une route chacun) sont les écrans de menu et d’onglet de la maquette unique ; la maquette en cours les détaille en %s écrans de galerie (états, fenêtres, refus). %d des 229 se retrouvent par leur route dans la maquette cliquable, 9 par leur titre (dont « Collaborateurs » et « Équipe et droits », fondus dans « Membres et équipes ») ; 078 « Stock et occasions · Dépôt-vente » n’a aucune page retrouvée (point 13).' % (fmt(groupes), len(r229['trouves'])))
    w('- Boutons : %s pages construites de la maquette cliquable lues (les %s écrans comptés, hors %s pages hors galerie) ; %s gestes distincts par écran dans le contenu et les fenêtres (%s affichent sur place, %s mènent à un écran, dont %s dans une autre partie, %s hors), et %s gestes du cadre (menu et en-tête), écrits une fois par espace.' % (fmt(pages_lues), fmt(len(comptes)), hors_gal, fmt(nb_bout), fmt(sortes['affiche']), fmt(sortes['mène à']), fmt(nb_autre), fmt(sortes['hors']), fmt(cadre)))
    w('- Parties : %d parties dans six espaces et %d fichiers communs, soit %d fichiers (avant les partages imposés par la limite de 40 000 caractères).' % (len(non_communs), len(COMMUNS), len(d)))
    w('')
    w('## 1. Les espaces')
    w('')
    w('Six espaces, pris des menus de la maquette (pages de référence REF-1 à REF-14) et des règles :')
    w('')
    for code, nom, src, parts in ESPACES:
        w('- **%s** (`%s/`, %d parties) : %s.' % (nom, code, len(parts), src))
    w('')
    w('Les fichiers se rangent sous `.claude/rules/<espace>/<partie>.md` et `.claude/rules/commun/<fichier>.md`.')
    w('')
    w('## 2. Les parties, espace par espace')
    w('')
    w('Ordre du menu. Colonnes : lots du plan qui codent ses règles (tableau 4.1 du plan, section par section, le plus fréquent d’abord) ; lignes sources (fichier actuel et lignes) ; écrans (pages / codes) ; taille des règles en caractères ; boutons distincts des écrans (contenu et fenêtres) et ceux qui mènent à une autre partie. « absent du 4.1 » : aucune section de la partie n’est dans le tableau 4.1 du plan (relevé fait au commit b5f4453d) ; une section du 4.1 court jusqu’à la suivante et donne son lot à chaque partie de ses lignes ; %d sections du 4.1 n’ont pas été retrouvées par leur texte dans les fichiers actuels (texte changé depuis le relevé).' % ctl['non_retrouvees'])
    w('')
    for code, nom, src, parts in ESPACES:
        w('### %s' % nom)
        w('')
        w('| Partie | Fichier | Lots | Lignes sources | Écrans | Taille | Boutons (autre partie) |')
        w('| --- | --- | --- | --- | --- | --- | --- |')
        for pid, pnom in parts:
            p = '%s/%s' % (code, pid)
            v = d.get(p)
            if v is None:
                v = {'lots': [], 'sources': '', 'pages': 0, 'codes': 0, 'taille': 0, 'boutons': 0, 'autre': 0}
            lots = (', '.join(v['lots'][:5]) + (' …' if len(v['lots']) > 5 else '')) or ('— (aucune règle propre)' if not v['taille'] else '— (absent du 4.1)')
            w('| %s | `%s.md` | %s | %s | %d / %d | %s | %d (%d) |' % (
                pnom, p, lots, v['sources'] or '— (renvois)', v['pages'], v['codes'], fmt(v['taille']), v['boutons'], v['autre']))
        w('')
    w('## 3. Fichiers communs')
    w('')
    w('Seules les règles qui valent pour toutes les parties : isolation, sécurité, calculs, écrans, plus l’outillage et l’organisation du travail.')
    w('')
    w('| Fichier | Ce qu’il garde | Lots | Lignes sources | Taille |')
    w('| --- | --- | --- | --- | --- |')
    for pid, garde in COMMUNS:
        p = 'commun/' + pid
        v = d[p]
        lots = ', '.join(v['lots'][:5]) + (' …' if len(v['lots']) > 5 else '')
        w('| `%s.md` | %s | %s | %s | %s |' % (p, garde, lots, v['sources'], fmt(v['taille'])))
    w('')
    w(open(os.path.join(ICI, 'proposition-texte.md'), encoding='utf-8').read().rstrip('\n'))
    texte = '\n'.join(o) + '\n'
    open(os.path.join(OUT, 'proposition.md'), 'w', encoding='utf-8').write(texte)
    print('caractères', len(texte))


if __name__ == '__main__':
    main()
