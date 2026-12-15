"""Écrit etude-u/plan.md depuis plan.json, questions.txt, les données fixes, le LISEZMOI et les résultats des contrôles.

Lancer : python3 -I etude-u/scripts/ecrire_plan_md.py (depuis le dossier scratchpad).
"""
import collections
import json
import os
import re

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
P = json.load(open(R + 'etude-u/plan.json', encoding='utf-8'))
DF = open(EC + 'donnees-fixes-des-images.md', encoding='utf-8').read().split('\n')
QTXT = open(R + 'etude-u/questions.txt', encoding='utf-8').read().strip()
LZ = open(R + 'controles/LISEZMOI.md', encoding='utf-8').read()
CONF = open(R + 'controles/conflits.md', encoding='utf-8').read()

W = P['changements']
WPT = collections.defaultdict(list)
for w in W:
    WPT[w['point']].append(w['id'])
PAGES_PT = collections.defaultdict(set)
for L, xs in P['lots'].items():
    for x in xs:
        for pt in x['points']:
            PAGES_PT[pt].add(x['page'])


def resume_table(chemin):
    t = open(chemin, encoding='utf-8').read()
    lignes = []
    for l in t.split('\n'):
        m = re.match(r'^\| (\w+) \| (\d+) \| (\d+) \| (\d+) \|', l)
        if m:
            lignes.append((m.group(1), int(m.group(2)), int(m.group(3))))
        if l.startswith('| **en tout**'):
            break
    return lignes


AV = dict((s, (n, p)) for s, n, p in resume_table(R + 'controles/resultats/2026-12-14-T/resume.md'))
AP = dict((s, (n, p)) for s, n, p in resume_table(R + 'controles/resultats/2026-12-14-U0/resume.md'))
SORTES = ['documents', 'personnes', 'dossiers', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants', 'dates']


def ws(pt):
    return ', '.join(WPT[pt])


def npages(pt):
    return len(PAGES_PT[pt])


o = []
a = o.append

# ------------------------------------------------------------------ résumé
nf = collections.Counter(x['facon'] for xs in P['lots'].values() for x in xs)
a('# Plan U de la maquette de PILIQI')
a('')
a('## Résumé')
a('')
a('État lu : maquette au commit `f521a7a1` (pages du commit `0d41c96e`, plan T, plus `EC/site-public/`), avec le dossier de travail de l’étude U : '
  'données fixes l. 151 à 172 et contrôles corrigés. L’étude n’a changé aucune page HTML (les pages du site public, dans le dossier de travail, sont changées par un autre travail). Les décisions de l’éditeur du 15/12/2026 '
  '(API refusée, Stripe accepté, site public à part, règles partagées) et les règles au commit `7fa07931` sont prises en compte.')
a('')
a('- Avant l’étude (commit `0d41c96e`, `controles/resultats/2026-12-14-T/`) : 623 erreurs et 17 conflits du registre.')
a('- Après les phases A et B (`controles/resultats/2026-12-14-U0/`) : 841 erreurs et 0 conflit. Le compte monte parce que les contrôles '
  'lisent maintenant une source (règle ou ligne des données fixes) au lieu de la valeur la plus fréquente, et parce qu’ils lisent mieux les pages '
  '(voir « Phase B »). Aucun contrôle n’a été affaibli.')
a('- Le plan U : %d pages en %d lots (U1 à U31, 35 pages au plus chacun), %d changements (W01 à W%d), 17 points (U01 à U17). '
  'Façons : %s.' % (P['nombre_de_pages'], len(P['lots']), len(W), len(W),
                    ', '.join('%s %d' % (k, v) for k, v in sorted(nf.items(), key=lambda kv: -kv[1]))))
a('- Sur les 841 erreurs : 825 sont corrigées par un changement, 16 restent sous la question QM96 (plan à part pour les caisses), 0 sans issue. '
  'Après les lots U1 à U31, chaque contrôle est à 0, sauf `compteurs`, à 16 jusqu’au plan à part de QM96.')
a('- Ajout du 15/12/2026 (J20, QM100) : un dixième contrôle, « établissements », relie chaque établissement nommé avec sa société, et chaque code, '
  'à sa société. Sur les mêmes pages qu’à U0, il compte 144 erreurs sur 50 pages (0 sur le site public), toutes dans des lots U et toutes corrigées '
  'par W273 à W277 (55 pages avec les copies) : « Mobile Express · Lyon LYO » et « Mobile Express · Fort-de-France · Centre FDF » (établissements de '
  'SAS Maison Ferrand) deviennent « Créteil · Soleil » (CRS) et « Saint-Denis · Centre » (SDE), même sans le nom de la société (journal d’audit, e-mail), et les pages de l’abonnement d’Atelier Morel ne montrent '
  'plus que son établissement. Son compte de départ est dans `controles/resultats/2026-12-14-U0/etablissements.json` ; attendu après les lots : 0.')
a('- 22 lignes ajoutées aux données fixes (l. 151 à 172), 8 questions (QM92 à QM99), chacune avec son option a, que le plan suit déjà ; puis, le 15/12/2026, les l. 173 (numéros de ligne des règles) et 174 (QM100), et la question QM100. '
  'QP1 à QP3 (Stripe) sont déjà tranchées dans les règles et ne se reposent pas.')
a('- Décisions du 15/12/2026 : 86 pages retirées (5 du transfert entre établissements, 81 de l’API), 117 pages à corriger pour Stripe, '
  '6 écrans nouveaux du compte Stripe de la société. Les 13 pages du site public n’entrent dans aucun lot : leurs 13 erreurs de U0 sont dans '
  '`etude-u/site-public-erreurs.md` ; à la seconde porte hors lot, il n’en reste qu’une (SP1), l’autre travail ayant corrigé les douze autres.')
def porte(L):
    l1 = open(R + 'etude-u/o-porte-%s.txt' % L, encoding='utf-8').readline()
    return re.search(r'; (\d+) problèmes', l1).group(1)


a('- La porte de chaque lot est `etude-u/verif/porte-lot.py`. Essayée sur le dossier de travail : elle passe hors lot (0 problème, comptes égaux à U0, '
  'avec un vrai passage de `controles/tout.py`), et elle échoue, comme il faut, pour un lot pas encore dessiné (U1 : %s problèmes ; U23 : %s ; U30 : %s ; '
  'sorties dans `etude-u/o-porte-U1.txt`, `o-porte-U23.txt`, `o-porte-U30.txt`).' % (porte('U1'), porte('U23'), porte('U30')))
a('')

# ------------------------------------------------------------------ méthode
a('## Méthode')
a('')
a('- Tous les scripts sont lancés avec `python3 -I`. Les contrôles sont dans `controles/` ; le plan se fait par `etude-u/scripts/faire_plan.py`, '
  'qui lit les résultats U0 (`controles/resultats/2026-12-14-U0/`) et la liste des pages suivies figée à U0 (`etude-u/pages-suivies-U0.json`).')
a('- Phase A : chaque conflit du registre est réglé par une ligne des données fixes (l. 151 et suivantes), écrite à la fin du fichier, ou par une '
  'question dont l’option a est écrite tout de suite en ligne de données fixes. Aucune valeur n’est prise parce qu’elle est la plus fréquente.')
a('- Phase B : pour chaque sorte et chaque genre d’erreur, au moins cinq pages signalées ont été ouvertes (bande exclue). Quand un contrôle lisait mal une '
  'page, il a été corrigé, et le journal du LISEZMOI des contrôles dit pourquoi (J01 à J19).')
a('- Phase C : chaque erreur reçoit un changement (règle citée, relue à sa ligne), « conforme » (alors le contrôle se corrige en phase B), ou une question. '
  'Chaque changement porte les identifiants des erreurs qu’il corrige (`erreurs` dans `plan.json`), pour que la porte les retrouve.')
a('- Chaque texte cité avant « → » a été retrouvé par script à l’écran de la page qui se corrige (bande, scripts et styles exclus ; pour une page à créer, '
  'à l’écran de sa page de départ) : 0 problème. Un texte qui n’est pas à l’écran (le titre de la page) est dit sans guillemets avant la flèche.')
a('- Façons : « part » (page à part de `images-module-1d/` d’un écran de la maquette unique, à créer ou déjà là), « claude » (page de Claude, à sa place), '
  '« cabinet » (écran de l’espace du cabinet, à sa place), « copie » (copie identique, dans le même lot, juste après sa source, avec le même changement '
  'd’écran), « galerie » (un `index.html`), « retiree » (page retirée, voir plus bas), « nouveau » (écran nouveau, à créer depuis sa page de départ).')
a('- Une ligne de bande ne se réécrit jamais : quand elle ne vaut plus, une ligne ajoutée à la fin de la bande dit ce qui vaut.')
a('- La porte d’un lot refuse tout compte d’un contrôle plus haut qu’avant le lot. Pour le site public, hors des lots et changé par un autre travail, '
  'un compte plus haut n’est qu’un avertissement « à relire » : un lot U ne peut pas échouer pour une page qu’il ne touche pas.')
a('- Aucune page n’est dans deux lots. Les changements des décisions du 15/12/2026 (U16, U17) sur une page déjà dans U1 à U22 sont mis dans son entrée '
  'de ce lot ; les pages que seules ces décisions touchent vont dans U23 à U31. Une page retirée et ses copies sont dans le même lot.')
a('')

# ------------------------------------------------------------------ phase A
a('## Phase A : une seule vérité')
a('')
a('Les 17 conflits du registre sont réglés. `controles/conflits.md` dit « Aucun conflit ouvert » et range chacun sous « Réglés par les données fixes » :')
a('')
for l in CONF.split('\n'):
    m = re.match(r'^- (R\d+) · ([^:]+) : (donnees-fixes-des-images\.md l\. \d+)', l)
    if m:
        a('- %s · %s : %s.' % (m.group(1), m.group(2).strip(), m.group(3)))
a('')
a('Trois sujets ont demandé plus qu’une ligne :')
a('')
a('- **Couleurs des états** (142 erreurs « couleur (mot partagé) » au départ) : `etude-u/etats-et-couleurs.md` donne à chacun des 145 mots d’état '
  'ce qu’il veut dire, sa couleur unique, ses parties, et le mot nouveau là où le sens diffère (« À valider » pour une note de frais déposée et pas encore '
  'validée ; « Expirée » pour « Échue » dans la partie 25). Le registre et `c-etats.py` lisent ce tableau (QM94 ; données fixes l. 160).')
a('- **Lettres de l’avatar du sélecteur** (conflit C15) : la règle de formation et les lettres de chaque société et établissement d’exemple sont à la l. 156 '
  '(QM92), d’après le code de la maquette unique et l’image acceptée 001 (« MT » pour Montreuil).')
a('- **Documents de 2026 de Rennes · Rénovation** (C16, et FAC-RRN-2026-000188) : une retenue de garantie échoit un an après la réception '
  '(`hebergement-chantiers-location.md` l. 97). Une facture postérieure à la validation du 08/01/2027 ne peut donc pas avoir sa retenue échue au '
  '03/12/2027. Les quatre chantiers passent en 2027 (l. 157) ; les écrans qui existent pour montrer une retenue échue montrent l’état illustratif du '
  '16/05/2028 (l. 158) (QM93).')
a('')

# ------------------------------------------------------------------ phase B
a('## Phase B : contrôles corrigés')
a('')
a('Chaque changement est écrit dans le journal de `controles/LISEZMOI.md` (« Étude U »). Aucun ne baisse un compte en affaiblissant un contrôle : '
  'chacun corrige une page mal lue, ou donne au contrôle une source au lieu de la majorité.')
a('')
m = re.search(r'### Étude U[^\n]*\n\n(\| N° \|.*?)\n\n', LZ, flags=re.S)
a(m.group(1))
a('')
a('Contrôles et site public : `dates`, `identifiants`, `documents`, `compteurs`, `calculs`, `ordre` et `etats` contrôlent aussi `EC/site-public/`, à part ; '
  '`personnes` et `dossiers` ne s’y appliquent pas (le site public n’a ni en-tête de compte, ni dossier, ni équipe). Le LISEZMOI le dit (« Site public »).')
a('')
a('**Les 44 pages « -v2 »** (`candidats_sans_preuve`). La preuve trouvée : le LISEZMOI de `images-module-2b/` présente chaque « -v2 » comme l’écran '
  'accepté de `images-module-2/` complété (« Ajout ») ou corrigé (« Correction proposée »), et `ecrans.md` l. 17 dit que tout écran passé à l’éditeur est '
  'accepté, sauf ceux qu’il refuse. Ligne proposée (point P-V2), pas encore écrite, que `pages.py` lit déjà : dans `images-module-2b/LISEZMOI.md`, '
  '« - Chaque écran « -v2 » de ce dossier remplace l’écran du même nom de `images-module-2/` (`ecrans.md` l. 17 : écrans passés à l’éditeur acceptés, '
  'sauf refus). » Tant qu’elle n’est pas écrite, les deux versions restent suivies et le plan corrige les deux. Elle ne s’écrit que si l’éditeur n’a '
  'refusé aucun de ces écrans ; sinon, l’écran refusé s’ôte de la ligne.')
a('')

# ------------------------------------------------------------------ comptes
a('## Comptes par contrôle')
a('')
a('| Contrôle | Avant (commit `0d41c96e`) | Après les phases A et B (U0) | Attendu après les lots U1 à U31 |')
a('|---|---:|---:|---:|')
for s in SORTES:
    apres_lots = 16 if s == 'compteurs' else 0
    a('| %s | %d | %d | %d |' % (s, AV[s][0], AP[s][0], apres_lots))
a('| **en tout** | **%d** (+ 17 conflits) | **%d** (0 conflit) | **16** (QM96) |' % (sum(AV[s][0] for s in SORTES), sum(AP[s][0] for s in SORTES)))
a('')
a('Raisons des écarts entre avant et U0 : `identifiants` 78 → 318, l’avatar se comparant à la règle de la l. 156 et non plus à la majorité (J03) ; '
  '`documents` 18 → 62, les conflits réglés par les l. 151 à 168 faisant compter les pages qui montrent une autre valeur, et les anciens numéros de Rennes '
  'devenant des « numéros remplacés » (J01, J02) ; `personnes` 5 → 14 (J17) ; `dates` 54 → 16, les écrans illustratifs nommés par les l. 158 et 161 à 165 '
  'étant lus à leur jour (J08) et les champs de saisie n’étant plus lus (J07) ; `etats` 355 → 337 (J04 à J06, J18) ; `compteurs` 43 → 38 (J10) ; '
  '`dossiers` 24 → 14 (J12, J16) ; `ordre` 46 → 42 (l. 167).')
a('')
a('Porte hors lot du 15/12/2026, avec un vrai passage de `controles/tout.py` (`controles/resultats/porte-hors-lot/`) : 0 problème, 0 avertissement, '
  'mêmes comptes qu’à U0 (première porte, puis seconde après les l. 171 et 172 et la dernière version de `plan.json`, puis une troisième sur les '
  'mêmes résultats après le changement de la porte pour le site public : `etude-u/o-porte-hors-lot-sp.txt`). Site public, à part : 13 erreurs à U0 et '
  'à la première porte, toutes « jour de référence » ; 1 à la seconde (SP1), l’autre travail ayant corrigé le pied commun (`etude-u/site-public-erreurs.md`).')
a('')

# ------------------------------------------------------------------ points
POINTS = {
    'U01': ('Lettres de l’avatar du sélecteur',
            'Le même sélecteur s’écrit « MF » ou « MA » (Maison Ferrand), « ME » ou « MO » (Mobile Express), « AM » (Atelier Morel), « VH », « LL », « LP »… '
            '→ les deux premières lettres de la raison sociale sans sa forme, ou du code de l’établissement. Règle : donnees-fixes-des-images.md l. 156 (QM92).'),
    'U02': ('Couleur des pastilles d’état',
            'Un même mot en plusieurs couleurs (« En retard » orange ou rouge, « Ouvert » vert ou bleu…) → la couleur du tableau des états. '
            'Règle : ecrans.md l. 65 ; `etude-u/etats-et-couleurs.md` ; donnees-fixes-des-images.md l. 160 (QM94).'),
    'U03': ('Mots d’état écrits sans pastille',
            'Une colonne « État » ou « Statut » écrit le mot sans pastille → le même mot dans sa pastille, de la couleur du tableau. Règle : ecrans.md l. 65 (QM94).'),
    'U04': ('Mot nouveau là où le sens diffère',
            'Note de frais « Déposée » pas encore validée → « À valider » (orange) ; « Échue » de la partie 25 → « Expirée » (neutre). '
            'Règle : ecrans.md l. 65 ; donnees-fixes-des-images.md l. 160 (QM94).'),
    'U05': ('SIRET, SIREN et n° de TVA du registre',
            'SIRET de Montreuil, SIREN de Cabinet Exemple et de SAS Atelier Morel, n° de TVA de Cabinet Exemple autres que ceux du registre (`m01.js`, '
            '`numeros-fictifs.json`) → ceux du registre.'),
    'U06': ('SIREN fictifs, graphies et écriture du sélecteur',
            'SIREN de Garage Lemoine et d’Atelier du Port réels possibles → SIREN fictifs à clé juste (donnees-fixes-des-images.md l. 167 ; catalogue.md l. 20 ; '
            'demonstration.md l. 33 et l. 35) ; « SIREN 009900119 » → « SIREN 009 900 119 » ; « Fort-de-France Martinique » → « Fort-de-France · Martinique ».'),
    'U07': ('Chantiers de Rennes en 2027',
            'Devis, factures, réceptions et retenues de 2026, retenues « Échue » au 03/12/2027 → numéros et dates de 2027, retenues « Pas encore due » ; '
            'écrans d’une retenue échue au 16/05/2028. Règle : donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; inscription-et-verification.md l. 48 ; '
            'hebergement-chantiers-location.md l. 97 et l. 98 ; tableau-de-bord.md l. 39.'),
    'U08': ('Documents : numéros, dates, montants et clients',
            'Tickets de Vannes du 01/11/2027, export à Sunrise Trading Ltd, FAC-RRN-2027-000124, FAC-MTR-2027-000391, avoir AVF-MTR-2027-000008 sur la '
            'fiche d’un produit qu’il ne touche pas → valeurs des l. 124, 154 et 167 ; documents-de-vente.md l. 27 ; territoires-et-ventes-hors-de-france.md l. 85.'),
    'U09': ('Faits datés après le jour des images',
            'DSN « Déposée le 10/12/2027 », dividende payé le 15/12/2027, e-mails du 05/12 ou du 11/12/2027, jour sans caisse du 05/12/2027 → dates du '
            '03/12/2027 ou d’avant (l. 163 à 165). Les écrans qui existent pour montrer un état plus tardif sont nommés par les l. 158 et 161 à 163, chacun '
            'avec sa raison, et se lisent à leur jour (J08).'),
    'U10': ('Compteurs des listes',
            'Un compteur ou un onglet qui ne compte pas les lignes de sa liste → le nombre des lignes, recompté par script sur la page corrigée. Règle : '
            'ecrans.md l. 65 ; pour une page à part de la maquette unique, QM95 a. Les 16 compteurs des caisses vont à QM96.'),
    'U11': ('Ordre des listes',
            'Journaux d’audit dont les lignes ajoutées ne suivent pas l’ordre des dates annoncé ; liste des paiements de F23.1 → lignes remises dans l’ordre '
            'annoncé (QM95 a pour les pages à part).'),
    'U12': ('Rôles des personnes',
            'Dossier 0641 : Claire D. « signataire », Paul R. « chef de mission » → Paul R. signataire, Claire D. cheffe de mission (l. 66 et l. 139 ; R13.4) ; '
            'Claire D. « Expert-comptable associée » dans l’en-tête → « Propriétaire du cabinet » (`m01.js` l. 143 ; l. 47).'),
    'U13': ('Paie et honoraires des dossiers',
            'Paie de 0641 et 0655 dite « confiée à un prestataire » → tenue par le cabinet (l. 81, 137, 139), avec Sarah V. dans l’équipe ; honoraires '
            'du dossier 0388 → 220,00 € HT par mois (l. 168, QM98).'),
    'U14': ('Transferts entre établissements retirés',
            'PILIQI ne fait aucun transfert de marchandises entre établissements (achats-et-stock.md l. 119, Q19.2 bis ; societe-et-etablissements.md l. 96) : '
            '5 pages retirées, le choix « Transfert » ôté des filtres et des listes « Nature », la ligne TRF-MTR-2027-0001 ôtée, une ligne de bande sur 8 pages.'),
    'U15': ('Points laissés par le plan T',
            'Voir « Restes du plan T » plus bas.'),
    'U16': ('API, jetons et webhooks retirés',
            'L’éditeur ne retient pas l’API publique ni ses webhooks (api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40) : 81 pages '
            'retirées ; l’entrée « API et webhooks » ôtée du menu de 178 pages ; « Récupérée par API » → « Reçue par la plateforme agréée » '
            '(facture-electronique.md l. 39 ; l. 169) ; jetons et webhooks ôtés du téléchargement des données d’un compte (connexion-et-securite.md l. 62) ; '
            'une ligne de bande sur 65 pages ; galeries mises à jour. Les connecteurs vers d’autres outils (boutique, outil d’automatisation, logiciel '
            'comptable : QL12) et la lecture automatique des pièces (QL14), refusés le même jour (outillage.md l. 30 ; nouveau-piliqi.md l. 40), ne '
            'paraissent sur aucun écran : la recherche par script ne trouve que « connecteur de charge » et « Réparation d’un connecteur », deux '
            'réparations de téléphone. L’agrégateur bancaire (« Partage du compte bancaire (DSP2) » de F9.4, banque « synchronisée chaque jour » de '
            'pages « Banque » du cabinet) est un autre service de outillage.md l. 28, que la décision du 15/12/2026 ne refuse pas : il reste simulé '
            'dans la maquette (integrations-et-paiement-en-ligne.md l. 59) et ne change pas.'),
    'U17': ('Paiement en ligne avec Stripe',
            'Le prestataire fictif devient Stripe, avatar « ST », page checkout.stripe.com ; la page de Stripe ne propose que la carte bancaire, Apple Pay et '
            'Google Pay compris (QP2) ; le compte Stripe de la société s’ajoute à « Intégrations » (QP1), avec six écrans nouveaux ; une ligne de bande sur '
            '70 pages. Règle : integrations-et-paiement-en-ligne.md l. 17 à l. 22 et l. 73 ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170 (QM99).'),
}
TITRES_U = dict()
a('## Par point')
a('')
for pt in sorted(POINTS):
    titre, txt = POINTS[pt]
    a('- **%s · %s** (%d pages ; %s) : %s' % (pt, titre, npages(pt), ws(pt), txt))
a('')

# ------------------------------------------------------------------ restes T
a('## Restes du plan T : issue de chacun')
a('')
a('| Reste (`etude-t/restes-apres-t.md`, douteux de `etude-t/plan.md`) | Issue |')
a('|---|---|')
RESTES = [
    ('QM88 : contenu du Z du 02/12, listes des clôtures, fiche de l’exercice et fin anticipée de N6.5, e-reporting, avoirs aux professionnels dans les Z',
     'question QM96 (plan à part) ; données fixes l. 171'),
    ('QM91 : six charges de novembre et lignes des grands livres', 'question QM96 (plan à part) ; données fixes l. 171'),
    ('T5 : total du jour de F23.1-cloture-du-jour-paiement-en-ligne (paiement en ligne de 177,06 €)', 'question QM96 ; données fixes l. 171'),
    ('T5 : bouton « Aucun FEC remis à ce jour… » avec icône et lien (N13.4, F17.12)', 'changement W186'),
    ('T2 : F15.7-088 et ses copies (0641) sans Sarah V., paie « confiée à un prestataire »', 'changements W171, W172'),
    ('T2 : « Fiscal 36 » de E3.13 et F3.15 non recompté ; hauteurs à 390 px', 'douteux (aucune balise ne marque les lignes fiscales) ; hauteurs : réglage du dessin, conforme'),
    ('T3 : N18.1 (Jean P.) « la paie se fait dans le logiciel du cabinet »', 'changement W189 (QM85 a)'),
    ('T3 : contraste de la pastille « Rétracté » sur E7.1 (4,41 sous 4,5)', 'douteux (CSS, aucun contrôle)'),
    ('T3 : bandes de V21 et V22 qui citent `consignes-dessin-s.md`', 'changements W187, W190 ; et W188 pour V26'),
    ('T4 : V47 cite caisse-et-clotures.md l. 65', 'changement W50 (l. 59 et l. 67)'),
    ('T4 : F6.16, F6.9, E6.7 : grands totaux sans avoir, contenu avec avoir', 'question QM96'),
    ('Douteux T : DSN de Montreuil « Déposée le 10/12/2027 » (R18.2)', 'changement W137 (l. 163)'),
    ('Douteux T : N18.5-expert-comptable-dsn-notee « Déposée le 13/12/2027 »', 'conforme : exception X02 (donnees-fixes-des-images.md l. 86)'),
    ('Douteux T : date du bordereau PABLO-2027-1182', 'question QM97 (l. 168 ; rien ne change)'),
    ('Douteux T : série TK-PAR-2027', 'douteux (non revu)'),
    ('Douteux T : TK-NTE-2027-008041', 'douteux (date non montrée)'),
    ('Douteux T : montant de AV-MTR-2027-000037', 'question QM96 ; données fixes l. 171'),
    ('Douteux T : bloc « 00029 Place de la Croix-de-Chavaux » des factures reçues (24 pages)', 'douteux ; QM89 a (la mention est celle du fournisseur)'),
    ('Douteux T : montants des cotisations', 'douteux (non comparés aux taux de la loi)'),
    ('Douteux T : bande de la page à part de E5.13 (« Créée par le livre de police »)', 'douteux (non changé)'),
    ('Douteux T : « Clôtures 54 » de E8.9 (Vannes, Lorient, Lyon · Presqu’île)', 'question QM96 ; données fixes l. 171'),
]
for r_, i_ in RESTES:
    a('| %s | %s |' % (r_, i_))
a('')

# ------------------------------------------------------------------ 15/12
a('## Décisions de l’éditeur du 15/12/2026')
a('')
a('### Pages retirées (transferts et API)')
a('')
a('Une page qui n’existait que pour un transfert entre établissements ou pour l’API se dit « page retirée ». Elle ne se supprime pas : elle reste dans '
  'son dossier, ne se suit plus et ne se code pas. Le lot qui la retire écrit, dans le LISEZMOI de son dossier (dans `images-module-1d/`, le '
  '`LISEZMOI-ECH-<lot>.md` du lot), la ligne ci-dessous ; `controles/pages.py` lit toute ligne qui commence par « - Pages retirées » et écarte chaque page '
  'nommée entre accents graves. La copie d’une page retirée se nomme dans le LISEZMOI de son propre dossier. %d pages retirées en tout.' % len(P['pages_retirees']))
a('')
for L, d in P['lignes_lisezmoi_pages_retirees'].items():
    for f, ligne in d.items():
        a('- Lot %s, `%s` :' % (L, f))
        a('')
        a('  ```')
        a('  ' + ligne)
        a('  ```')
        a('')
a('### Stripe : pages à corriger')
a('')
a('QP1 à QP3 sont tranchées dans les règles (commit `7fa07931`) : un compte Stripe pour la société, branché une fois par le propriétaire dans '
  '« Intégrations », sauf un autre compte pour un établissement (QP1, integrations-et-paiement-en-ligne.md l. 19) ; carte seule, Apple Pay et Google Pay '
  'compris (QP2, l. 18) ; paiement Stripe dans la Complète seule (QP3, abonnements.md l. 35). Aucune page de la maquette hors du site public ne nomme '
  'une formule de l’abonnement (aucun « Complète », cherché par script) : QP3 ne change aucun écran. Qui se sert du compte de la société est la '
  'question QM99 (l. 170).')
a('')
a('%d pages portent un changement U17. Le « texte avant » de chacun est dans le catalogue (W88 à W90, W104, W167, W191, W206 à W%d) et dans '
  '`plan.json`. Pages, par lot :' % (npages('U17'), len(W)))
a('')
par_lot = collections.defaultdict(list)
for L, xs in P['lots'].items():
    for x in xs:
        if 'U17' in x['points'] and x['facon'] != 'nouveau':
            par_lot[L].append('`%s`' % x['page'])
for L in sorted(par_lot, key=lambda k: int(k[1:])):
    a('- %s (%d) : %s' % (L, len(par_lot[L]), ', '.join(par_lot[L])))
a('')
a('### Stripe : écrans nouveaux')
a('')
a('| Écran nouveau | Lot | Page de départ | Ce qui se montre | Changements depuis la page de départ |')
a('|---|---|---|---|---|')
lot_de = {x['page']: L for L, xs in P['lots'].items() for x in xs}
ids_de = {x['page']: x['ids'] for L, xs in P['lots'].items() for x in xs}
for n in P['nouveaux_ecrans']:
    a('| `%s` | %s | `%s` | %s | %s |' % (n['page'], lot_de.get(n['page'], '?'), n['depart'], n['ce_qui_se_montre'], ', '.join(ids_de.get(n['page'], []))))
a('')
a('Une porte vérifie qu’un écran nouveau existe, que sa page de départ n’a pas changé, que sa bande commence par « Nouvel écran » et qu’aucune erreur ne '
  'reste sur lui.')
a('')
a('### Règles partagées')
a('')
a('`paiements-et-avoirs.md`, `cabinets.md` et `societe-et-etablissements.md` ont chacun une suite (`demandes-repetees.md`, `cabinet-hors-des-etablissements.md`, '
  '`activites-et-limites.md`). De ces trois fichiers, `plan.json`, `questions.txt` et les l. 151 à 172 des données fixes ne citent que '
  '`societe-et-etablissements.md` l. 96, qui ne change pas (cherché par script). Des lignes des données fixes d’avant la l. 151 citent les anciens '
  'numéros ; elles ne se réécrivent pas. La l. 172 dit où ils sont maintenant (chaque ligne retrouvée mot pour mot dans le nouveau fichier) :')
a('')
a('| Ligne des données fixes | Renvoi d’avant | Renvoi d’aujourd’hui |')
a('|---|---|---|')
for l_, av_, ap_ in [('l. 33', 'societe-et-etablissements.md l. 111 et l. 119', 'activites-et-limites.md l. 21 et l. 29'),
                     ('l. 47', 'cabinets.md l. 53', 'cabinets.md l. 25'),
                     ('l. 83 et l. 85', 'cabinets.md l. 68', 'cabinets.md l. 40'),
                     ('l. 86', 'cabinets.md l. 111 et l. 118', 'cabinets.md l. 83 et l. 90'),
                     ('l. 114', 'cabinets.md l. 48', 'cabinets.md l. 20'),
                     ('l. 128', 'paiements-et-avoirs.md l. 26', 'paiements-et-avoirs.md l. 26 (inchangé)')]:
    a('| %s | %s | %s |' % (l_, av_, ap_))
a('')

# ------------------------------------------------------------------ lots
a('## Lots')
a('')
a('| Lot | Pages | Façons | Points |')
a('|---|---:|---|---|')
for L, xs in P['lots'].items():
    fa = collections.Counter(x['facon'] for x in xs)
    pts = sorted({p for x in xs for p in x['points']})
    a('| %s | %d | %s | %s |' % (L, len(xs), ', '.join('%s %d' % kv for kv in sorted(fa.items(), key=lambda kv: -kv[1])), ' '.join(pts)))
a('')

# ------------------------------------------------------------------ données fixes
a('## Lignes ajoutées aux données fixes')
a('')
a('Écrites à la fin de `EC/donnees-fixes-des-images.md` ; les lignes 1 à 150 n’ont pas changé (vérifié par script contre `etude-u/donnees-fixes.avant-U.md`). '
  'Texte exact :')
a('')
for n in range(151, len(DF) + 1):
    l = DF[n - 1]
    if not l.strip():
        continue
    a('- l. %d : %s' % (n, l[2:] if l.startswith('- ') else l))
a('')

# ------------------------------------------------------------------ questions
a('## Questions à l’éditeur')
a('')
a('Chaque question porte son option a, décision de Claude, que les lots appliquent sans attendre de réponse (le plan suit déjà l’option a). '
  'Même texte que `etude-u/questions.txt`.')
a('')
a(QTXT)
a('')

# ------------------------------------------------------------------ site public
a('## Site public')
a('')
a('Les 13 pages de `EC/site-public/` n’entrent dans aucun lot. Leurs 13 erreurs de U0 (toutes « jour de référence » : « Texte à jour au … » au lieu du '
  '03/12/2027) sont listées, page par page, avec leur identifiant et ce qu’il faut corriger, dans `etude-u/site-public-erreurs.md`. L’autre travail '
  'du site public a déjà corrigé le pied commun : à la seconde porte, il ne reste que « Texte à jour au 15/12/2026. » du haut de SP1 (DAT-64ed63). '
  'Le même fichier dit le point QL9 (SP15 proposé « à jour au 14/12/2026 », contre J09).')
a('')

# ------------------------------------------------------------------ douteux
a('## Douteux, non vérifié')
a('')
DOUTEUX = [
    'Fait faux connu, qu’aucun contrôle ne voit : « Fort-de-France · Centre » montré comme établissement de SAS Mobile Express sur une quarantaine de pages (N24.x, N25.4, E25.1, F25.7, EM25.9, '
    'copie 1c de N24.1). Il n’est ni dans `m01.js` ni aux l. 21 à 29 ; le code FDF est à SAS Maison Ferrand. Aucun contrôle ne le voit.',
    'N6.8 : « Reçu le 28/02/2028 » est la valeur tapée dans un champ ; le contrôle ne la lit plus (J07). Non changé.',
    'E8.4 montre DEV-RRN-2027-000058 (M. et Mme Le Bihan, accepté le 12/07/2027, l. 126), autre devis que l’ancien DEV-RRN-2026-000058, devenu '
    'DEV-RRN-2027-000053 : un remplacement « à chaque mention » ne doit pas le toucher. Non vérifié ligne par ligne.',
    'Pages N8 : les dates de Rennes changent « à chaque mention » sur la page ; une même date d’un autre fait sur la même page n’a pas été cherchée ligne par ligne.',
    'Sens de la tuile « Retenues à encaisser » de N8.3 (5 140,00 € : retenues pas encore dues comprises) ; bouton « Encaisser la retenue » montré '
    'avant l’échéance (tableau-de-bord.md l. 39 dit « jamais avant son échéance » pour la carte « À faire »).',
    'E19.2 : la liste des mouvements commence au don (quantité 33 avant) ; les mouvements plus anciens ne sont pas montrés.',
    'R16.1 dit « lettre de mission à signer après la liaison » alors que R17.4 montre la lettre de 0388 signée hors de PILIQI le 14/03/2027.',
    '« Comptable au quotidien » et « Collaboratrice comptable » : deux libellés pour un même rôle ? Non tranché.',
    'Série TK-PAR-2027, TK-NTE-2027-008041, montants des cotisations, bande de la page à part de E5.13, « Fiscal 36 » de E3.13, contraste de « Rétracté » '
    'sur E7.1 : restes du plan T, non revus.',
    'Bloc « 00029 Place de la Croix-de-Chavaux » des factures reçues (24 pages), sans « 4 » : non changé (QM89 a).',
    'Règles : les fichiers nommés par la consigne et ceux que touche un point ont été lus ; les autres ne l’ont été qu’en partie.',
    'Stripe : N23.3-page-du-prestataire dessine la page de paiement de Stripe ; elle doit rester une illustration sobre de la maquette.',
    'integrations-et-paiement-en-ligne.md l. 25 dit encore que PILIQI reçoit « la famille du moyen (carte, banque, PayPal) », quand QP2 (l. 18) ne garde '
    'que la carte. Ligne de règle à mettre à jour par Claude, hors de l’étude.',
    'N23.4-retour-en-attente est gardé : un paiement par carte peut rester « en attente » tant que Stripe ne l’a pas confirmé (l. 44).',
    'N23.10 montre un versement du 06/12/2027 (état illustratif, l. 170) ; le reste de l’écran garde les chiffres du 03/12/2027.',
    'N23.9 : les onglets « Compte Notifications Versements » s’ôtent pour un établissement qui se sert du compte de la société ; ses propres paiements '
    'versés se lisent alors à « Banque » de l’espace de la société. À confirmer au dessin.',
    'QM95 a lit `ecrans.md` l. 17 (compteurs jamais changés) avec `nouveau-piliqi.md` l. 20 et l. 35 (zéro erreur, image corrigée à part) : le nombre '
    'change, pas l’élément. Si l’éditeur lit l. 17 au mot près, c’est l’option b.',
    'Les l. 124 et l. 153 disent encore l’API (000412 émise par l’API, brouillon « Saisi par l’API ») : la l. 169 dit ce qui vaut.',
    'Un autre travail propose une ligne de données fixes pour l’aide publique (QL9, commit `ad7536a5`, `etudes/logiciels-comparables/regles/donnees-fixes.md`) : '
    '« texte à jour au 14/12/2026, comme SP10 ». Le contrôle J09 attend le jour des images (03/12/2027). À trancher avec le site public. Ses lignes ne sont pas '
    'numérotées et se mettent après celles du plan U : elles commencent donc à la l. 173.',
    'La porte hors lot du 15/12/2026 a lu le site public du dossier de travail, que l’autre travail change : ses identifiants d’erreur ont changé avec la date '
    '(voir `etude-u/site-public-erreurs.md`).',
]
for d in DOUTEUX:
    a('- ' + d)
a('')

# ------------------------------------------------------------------ pages par lot
a('## Pages par lot')
a('')
for L, xs in P['lots'].items():
    a('### Lot %s (%d pages)' % (L, len(xs)))
    a('')
    a('| Page | Compte | Façon | Changements | Points |')
    a('|---|---|---|---|---|')
    for x in xs:
        a('| `%s` | %s | %s | %s | %s |' % (x['page'], (x.get('compte') or '').replace('|', '/'), x['facon'], ', '.join(x['ids']), ' '.join(x['points'])))
    a('')

# ------------------------------------------------------------------ catalogue
a('## Catalogue des changements')
a('')
a('| Id | Point | Étiquette | Changement | Règles | Pages | Erreurs |')
a('|---|---|---|---|---|---:|---:|')
for w in W:
    a('| %s | %s | %s | %s | %s | %d | %d |' % (w['id'], w['point'], w['etiquette'], w['texte'].replace('|', '/'), w['regles'].replace('|', '/'),
                                              w['pages'], len(w['erreurs'])))
a('')

open(R + 'etude-u/plan.md', 'w', encoding='utf-8').write('\n'.join(o))
print('plan.md :', len('\n'.join(o)), 'caractères,', len(o), 'lignes')
