"""Porte de la vague B : lots/WBa.json à lots/WBj.json (carte, abonnement, « Paiement par lien », commission du paiement en ligne,
« Stockage » et place des documents déposés, et les pages de W29 et W27i qui les recoupent).

Lancer : flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I porte-vague-b.py
Sortie : travail/ecrans-vagues/o-porte-vague-b.txt ; code 1 s'il reste un problème, une page ou un écran à dessiner, une page à
retirer ou un lien à relier.
Les règles se lisent au commit a38cd995 (git show), jamais dans l'arbre de travail du dépôt.
Option de lecture : --lot <id> (WBa à WBj) n'affiche que les lignes de ce lot, puis, à part, celles qui ne sont d'aucun lot ; elle ne
change ni les contrôles, ni le fichier de sortie (toujours complet), ni le code de sortie.
Options d'essai (jamais pour la porte officielle) : --superpose DIR (pages lues d'abord dans DIR, puis dans la maquette),
--avant DIR (racine des copies « avant » au lieu de etude-w20/), --rapports DIR, --sortie FICHIER, --empreintes FICHIER,
--absentes FICHIER (chemins de la maquette, un par ligne, lus comme absents : essai de l'état après les retraits),
--lots DIR (lots WBa.json à WBj.json lus dans DIR) et --calculs FICHIER (calculs-vague-b.json lu ailleurs : essai d'une consigne ou
d'un cas faux).

A. Montants : chaque cas nommé (champ « calcul ») est dans travail/ecrans-vagues/vague-b-outils/calculs-vague-b.json ; chaque montant
   d'un « doit apparaître », d'un HTML exigé ou d'un écran nouveau est un montant de ses cas ou un prix des règles (abonnements,
   forfait et fonctions, commission, place) ; une fois la page dessinée, chaque montant qui n'était pas sur sa copie « avant » l'est
   aussi (pour un écran nouveau : ou un montant de sa page modèle).
B. Consignes, justes avant le dessin :
   - conservation : chaque page vivante de vague B (recouvrements.tsv) est dans un seul lot, ou sort de la vague, ou se retire, comme
     le dit vague-b-table.tsv avec sa raison ; aucune page de vague C n'entre ; chaque variante à corriger est dans le lot de sa page
     vivante, chaque variante figée est nommée (figees et exclus) ; aucune page depart-* ; de 10 à 25 pages vivantes par lot ;
   - page pas encore dessinée : chaque « doit disparaître » est sur la page, aucun « doit apparaître » n'y est, aucun « doit
     disparaître » n'est dans un « doit apparaître », un HTML exigé ou le menu cible ; le menu est menu_avant et n'est pas menu_cible ;
     chaque ligne de bande à ôter est dans la bande, aucun texte de bande à faire apparaître ni HTML exigé n'y est déjà ; « moi-même
     ici », « neuf fonctions » et « Paiement par lien » à 20 € de la page sont visés ; menu du propriétaire sans « Caisse » en tête
     de « Ventes » visé par un menu cible ;
   - raison et lignes « Changé » proposées : chaque citation « fichier.md l. n » vise une ligne non vide du commit a38cd995 ;
     la ligne proposée cite une règle de la raison ; chaque « questions.md Qn » existe ; la consigne de la carte reprise est à sa
     ligne de travail/carte/consignes-ecrans.md ;
   - textes de règle : chaque texte de la bulle, de la case, de la page « Paiement en ligne », de la place et du propriétaire est
     mot pour mot dans sa ligne de règle ;
   - écrans nouveaux : champs complets, état rempli, vide et refus, page de départ et modèle présents, règle citée, aucun écran du
     cabinet, chemin libre avant le dessin, un lien de la maquette cliquable vers chacun ;
   - liens : lots/WB-liens.json est une liste de {page, libelle, cible "<partie>:<page>"} vers une page de la maquette cliquable ou
     un écran nouveau, jamais vers la page retirée ; chaque lien du moteur vers la page retirée a sa cible ou son bouton ôté ; aucune
     page hors des lots ne lie la page retirée, hors les documents que nomme son lot ; les variantes figées ne changent pas
     (empreintes dans travail/ecrans-vagues/empreintes-vague-b-avant-dessin.json).
C. Pages corrigées (copie « avant » dans travail/vague-b-dessin/avant/<lot>/) et écrans nouveaux dessinés : page changée,
   « doit disparaître » absent, « doit apparaître » présent, HTML exigé présent dans tout le HTML, menu = menu_cible, « Caisse » en
   tête de « Ventes » pour un propriétaire, ni « moi-même ici » dans le HTML, ni « neuf fonctions », ni « Paiement par lien » vendu
   à 20 € ou avec une case, bulle au prix des règles (0,22 € TTC), aucun ancien texte de la commission (0,20 € HT, trop retenu,
   remise d'une hausse du taux), bande avec une nouvelle ligne « Changé » qui cite une règle de la
   raison, lignes de bande ôtées ou présentes, citations de la bande (lues dans son texte) vers une ligne non vide, aucun lien vers
   la page retirée ; un écran nouveau n'est pas son modèle tel quel, ne nomme aucune ancienne formule (Simple, Essentielle,
   Étendue, Complète, « votre formule », « formule propre »), et sa bande commence par « Nouvel écran » et cite sa règle.
D. Liens et documents : une fois la page retirée, chaque document qui la nommait la dit « retirée » (md, json) ou ne la lie plus
   (html) ; une fois un écran nouveau dessiné, la page de départ du lien de WB-liens.json qui le vise est encore dans la maquette.
E. Écrans et captures des pages corrigées (hors index) et des écrans nouveaux : ni marque de travail ni data-etiquette hors de la
   bande, ni « magasin », ni citation de règle ou de question hors de la bande, quatre images webp plus récentes que la page, alertes
   du rapport de cap-lot.sh (dessin-1d/ECH-<lot>/rapport-cumule.json).
F. Reste à retirer : la page que la vague B retire, encore dans la maquette.
G. Reste à relier : liens du moteur de la maquette cliquable vers la page retirée, et liens de WB-liens.json à écrire après le dessin
   (lecture seule : le moteur se relie après le dessin).
"""
import csv
import hashlib
import html
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
V = W + 'travail/ecrans-vagues/'
MOTEUR = R + 'maquette-cliquable/moteur/'
DEPOT = '/home/user/piliqiediteur'
COMMIT = 'a38cd995'
QUESTIONS = V + 'questions.md'
RECOUV = V + 'recouvrements.tsv'
TABLE = V + 'vague-b-table.tsv'
CALCULS = V + 'vague-b-outils/calculs-vague-b.json'
CARTE = W + 'travail/carte/consignes-ecrans.md'
LIENS = W + 'lots/WB-liens.json'
LOTS = ['WBa', 'WBb', 'WBc', 'WBd', 'WBe', 'WBf', 'WBg', 'WBh', 'WBi', 'WBj']
SORTIE = V + 'o-porte-vague-b.txt'
EMPREINTES = V + 'empreintes-vague-b-avant-dessin.json'
RAPPORTS = R + 'dessin-1d/'
SUPERPOSE = None
ABSENTES = set()
AVANT = W
LOT_AFFICHE = None
LOTS_DIR = W + 'lots/'
REGLES_DES_PRIX = ['abonnements-formules.md', 'abonnements.md', 'commission-paiement-en-ligne.md', 'place-des-documents.md']

args = sys.argv[1:]
while args:
    a = args.pop(0)
    if a in ('--superpose', '--avant', '--rapports', '--sortie', '--empreintes', '--absentes', '--lot', '--lots', '--calculs') and args:
        v_ = args.pop(0)
        if a == '--lots':
            LOTS_DIR = v_.rstrip('/') + '/'
        elif a == '--calculs':
            CALCULS = v_
        elif a == '--lot':
            LOT_AFFICHE = v_
        elif a == '--absentes':
            ABSENTES = {x.strip() for x in open(v_, encoding='utf-8') if x.strip()}
        elif a == '--superpose':
            SUPERPOSE = v_.rstrip('/') + '/'
        elif a == '--avant':
            AVANT = v_.rstrip('/') + '/'
        elif a == '--rapports':
            RAPPORTS = v_.rstrip('/') + '/'
        elif a == '--sortie':
            SORTIE = v_
        else:
            EMPREINTES = v_
    else:
        print('option inconnue : %s' % a)
        sys.exit(2)

probs = {k: [] for k in 'ABCDE'}
a_dessiner, a_retirer, a_relier = [], [], []
dessinees = {'C': 0, 'D': 0, 'E': 0}
EXTRAITS = {}

BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
NAV = re.compile(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>(.*?)</nav>', re.S)
MARQ = re.compile(r'class="([^"]*)"')
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
MOIMEME = 'moi-même ici'
NEUF = 'neuf fonctions'
PPL = 'Paiement par lien'
# Anciens noms de l'abonnement par formules (même expression que vague-b-outils/formule_regex.py) ; hors « formule d'arrondi »,
# « formule à prix unique », « formule de tableur » et « formule de calcul ».
ANCIENNE_FORMULE = re.compile(
    r"[Ff]ormule de base(?: de la société)? (?:Simple|Essentielle|Étendue|Complète)\b"
    r"|[Ff]ormules? (?:Simple|Essentielle|Étendue|Complète|[Pp]ropres?|de base)\b"
    r"|\b(?:Simple|Essentielle|Étendue|Complète) · (?:chaque mois|à l'année)"
    r"|(?:\b[Ll]a |\b[Ll]' ?|\b[Àà] la |\b[Dd]e la |\b[Dd]e l' ?|\bdans la |\bhors de la )(?:Simple|Essentielle|Étendue|Complète)\b"
    r"|\b(?:Simple|Essentielle|Étendue|Complète) (?:· )?\d+ € HT"
    r"|[Cc]hanger (?:votre|de|la) formule"
    r"|[Vv]otre formule\b|[Ss]a formule\b|[Cc]haque formule\b"
    r"|(?<!désamorce )\b[LlDd]es formules\b(?! d'arrondi| de tableur)|[Qq]uatre formules|\b[Tt]rois formules\b(?! d'arrondi)|formule légère"
    r"|\b(?:[Ll]a|[Uu]ne|[Nn]ouvelle|[Aa]utre|de|[Cc]ette) formule\b(?! d'arrondi| à prix unique| de tableur| de calcul)"
    r"|[Ff]ormule ou options")
# prix en euros entiers (« 45 € », « 45 € HT ») : de 1 à 3 chiffres, sans groupe de milliers (les axes et les seuils de loi n'en sont pas)
EUROS_ENTIERS = re.compile(r'(?<![\d,.])(?<!(?<!\d)\d )(?<!(?<!\d)\d\d )(?<!(?<!\d)\d\d\d )(\d{1,3}) ?€(?! ?\d)')
EUROS_HT = re.compile(r'(?<![\d,.])(?<!(?<!\d)\d )(?<!(?<!\d)\d\d )(?<!(?<!\d)\d\d\d )(\d{1,3}) ?€ HT\b')
PPL_PRIX = re.compile(r'(?<![\d,])20(?:,00)? €')
MONTANT = re.compile(r'(?<![\d,])(?<!(?<!\d)\d )(?<!(?<!\d)\d\d )(?<!(?<!\d)\d\d\d )\d{1,3}(?: \d{3})*,\d{2}(?!\d)')
# « fichier.md l. 12 », « l. 12 et l. 14 », « l. 12, l. 14 » et les nombres nus d'une suite (« l. 103, 90 ») ; un nombre nu se lit
# seulement suivi d'une fin de citation (parenthèse, virgule, point-virgule, point final, « et », tiret, point médian, fin du texte).
CITATION = re.compile(r'([\w-]+\.md),? (l\. \d+(?:(?:,| et) (?:l\. \d+|\d+(?=\)|,|;|\.(?!\d)|$| et\b| ;| —| ·)))*)')
BULLE_PRIX = re.compile(r'Chaque paiement réussi par un lien : (.{1,12}?) (HT|TTC) pour PILIQI')
# Anciens textes de la commission (règles 348f0bf0) : refusés dans tout texte à montrer et sur toute page dessinée
ANCIENNE_COMMISSION = re.compile(r"0,20 € HT pour PILIQI|0,20 € HT retenus|0,20 € HT, plus la TVA|plus la TVA du territoire de chaque "
                                 r"établissement|0,24 € retenus|\(0,20 € HT et TVA\)|[Tt]rop retenu|retenues en trop|[Ss]omme rendue"
                                 r"|[Rr]emise d'une hausse du taux|[Nn]oter le virement du trop")
RELEVE_BULLE = '0,20 € HT par paiement'

# Textes de règle repris mot pour mot : (texte, fichier, ligne, gabarit de la règle)
TEXTES_REGLE = [
    ("Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe.", 'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi par un lien : [prix] TTC pour PILIQI, en plus des frais de Stripe."),
    ("Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent.", 'commission-paiement-en-ligne.md', 28,
     "Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent."),
    ("J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,22 € TTC, en plus de ses propres frais.",
     'commission-paiement-en-ligne.md', 28,
     "J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, [prix] TTC, en plus de ses propres frais."),
    ("Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe.",
     'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi : [prix] TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe."),
    ("Chaque paiement réussi : 0,22 € retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe.",
     'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi : [prix] retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe."),
    ("Aucune commission pour PILIQI.", 'commission-paiement-en-ligne.md', 28, "Aucune commission pour PILIQI."),
    ("Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le "
     "livre de police.", 'place-des-documents.md', 22,
     "Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le "
     "livre de police."),
    ("Les documents que votre comptable dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés.",
     'place-des-documents.md', 22,
     "Les documents que votre comptable dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés."),
    ("1,4 Go utilisés · sans limite avec « Stockage »", 'place-des-documents.md', 22, "[1,4 Go] utilisés · sans limite avec « Stockage »"),
    ("Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface.",
     'place-des-documents.md', 21,
     "Vos documents déposés occupent [819,2 Mo] sur [1 Go] compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface."),
    ("La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les "
     "factures électroniques reçues continuent sans limite.", 'place-des-documents.md', 21,
     "La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les "
     "factures électroniques reçues continuent sans limite."),
    ("Seul le propriétaire change les fonctions et les options.", 'abonnements-formules.md', 41,
     "Seul le propriétaire change les fonctions et les options."),
    ("Changer vos fonctions et vos options", 'abonnements-formules.md', 30, "Changer vos fonctions et vos options"),
    ("Plafond de 79 € HT par mois", 'abonnements-formules.md', 54, "Plafond de 79 € HT par mois"),
    ("2,3 Go utilisés · sans limite avec « Stockage »", 'place-des-documents.md', 22, "[1,4 Go] utilisés · sans limite avec « Stockage »"),
    ("860,5 Mo utilisés · sans limite avec « Stockage »", 'place-des-documents.md', 22, "[1,4 Go] utilisés · sans limite avec « Stockage »"),
    ("Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface.",
     'place-des-documents.md', 18,
     "Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface."),
    ("Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface.",
     'place-des-documents.md', 18, "Ce fichier n'a pas été enregistré : …"),
    ("Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ».", 'place-des-documents.md', 18,
     "Ajoutez « Stockage » dans l'espace de la société, page « Abonnement »."),
    ("Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire.", 'place-des-documents.md', 18,
     "Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire."),
    ("Il reste 0 Mo ; cet envoi pèse 4,2 Mo.", 'place-des-documents.md', 18, "Il reste [x] Mo ; cet envoi pèse [y] Mo."),
    ("La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne "
     "s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite.", 'place-des-documents.md', 21,
     "La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne "
     "s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite."),
    ("Vos documents déposés occupent 1,4 Go pour 1 Go compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux dépôts seront "
     "refusés à partir du 01/01/2028 : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous 1 Go.",
     'place-des-documents.md', 23,
     "Vos documents déposés occupent [1,4 Go] pour [1 Go] compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux dépôts seront "
     "refusés à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]."),
    ("Vos documents déposés occupent 900 Mo sur le 1 Go compris. Sans « Stockage », vos nouveaux dépôts seront refusés dès que la place "
     "sera pleine ; rien ne s'efface.", 'place-des-documents.md', 23,
     "Vos documents déposés occupent [900 Mo] sur le [1 Go] compris. Sans « Stockage », vos nouveaux dépôts seront refusés dès que la "
     "place sera pleine ; rien ne s'efface."),
    ("« Stockage » a pris fin : vos documents déposés occupent 1,4 Go pour 1 Go compris ; vos nouveaux dépôts sont refusés. Rien ne "
     "s'efface.", 'place-des-documents.md', 23,
     "« Stockage » a pris fin : vos documents déposés occupent [1,4 Go] pour [1 Go] compris ; vos nouveaux dépôts sont refusés. Rien ne "
     "s'efface."),
    ("Le lien avec Cabinet Exemple prendra fin le 01/01/2028.", 'abonnements-formules.md', 45,
     "Le lien avec [cabinet] prendra fin le JJ/MM/AAAA."),
    # TOUR 2 DE LA VAGUE B : place restante de C23b (questions.md Q66, Q70), formes de la page « Abonnement », paiement illisible
    ("Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo.", 'place-des-documents.md', 18, "Il reste [x] Mo ; cet envoi pèse [y] Mo."),
    ("1,2 Go utilisés sur 1 Go compris", 'place-des-documents.md', 22, "[1,2 Go] utilisés sur [1 Go] compris"),
    ("37 Mo utilisés sur 1 Go compris", 'place-des-documents.md', 22, "[614,4 Mo] utilisés sur [1 Go] compris"),
    ("3,1 Go utilisés sur 5 Go compris", 'place-des-documents.md', 22, "[614,4 Mo] utilisés sur [1 Go] compris"),
    ("0 Mo restant", 'place-des-documents.md', 22, "0 Mo restant"),
    ("Commissions possibles de ce paiement, déjà nées chez PILIQI :", 'administration-de-l-editeur.md', 91,
     "Commissions possibles de ce paiement, déjà nées chez PILIQI :"),
    ("Vérifiez-les à l'onglet « Commissions » avant tout remboursement.", 'administration-de-l-editeur.md', 91,
     "Vérifiez-les à l'onglet « Commissions » avant tout remboursement."),
    ("Aucune commission possible de ce paiement chez PILIQI.", 'administration-de-l-editeur.md', 91,
     "Aucune commission possible de ce paiement chez PILIQI."),
]
# Début des textes de la place et de la fin du lien : un texte d'une consigne qui commence ainsi est un texte de TEXTES_REGLE (ou son
# début), jamais une autre phrase.
DEBUT_PLACE = re.compile(r"Vos documents déposés occupent|« Stockage » a pris fin :|Ces fichiers n'ont pas été enregistrés"
                         r"|Ce fichier n'a pas été enregistré|La place de vos documents déposés est pleine|Il reste [\d,]+ [MG]o ; cet envoi"
                         r"|Le lien avec .{1,60}? prendra fin le|[\d,]+ [MG]o utilisés · sans limite"
                         r"|[\d,]+ ?[MG]o utilisés sur|[\d,]+ ?[MG]o restant|Il reste [\d,]+ ?[MG]o")


def n(s):
    s = (s or '').replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def chemin_page(c):
    """Page lue d'abord dans le dossier superposé (essai), puis dans la maquette."""
    if SUPERPOSE and os.path.isfile(SUPERPOSE + c):
        return SUPERPOSE + c
    return EC + c


def existe(c):
    return c not in ABSENTES and os.path.isfile(chemin_page(c))


def lire(f):
    with open(f, encoding='utf-8', errors='replace') as h:
        return h.read()


def visible(s):
    t = BANDE.sub(' ', s)
    t = re.sub(r'<script\b.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<style\b.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' ' + n(html.unescape(t)) + ' '


def tx(x):
    return n(html.unescape(re.sub(r'<[^>]+>', ' ', x)))


def lignes_bande(s):
    m = BANDE.search(s)
    if not m:
        return []
    return [tx(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(0), re.S)]


def texte_bande(s):
    return ' ' + n(' '.join(lignes_bande(s))) + ' '


def html_entier(s):
    return n(html.unescape(s))


def menus(s):
    """Chaque menu principal de la page : titres de groupe « #… », entrées ; le pied « Règles fiscales … » ôté."""
    out = []
    for corps in NAV.findall(s):
        m = [('#' + tx(b)) if b else tx(a) for a, b in re.findall(r'class="nl"[^>]*>(.*?)</span>|class="ng"[^>]*>(.*?)</div>', corps, re.S)]
        out.append([x for x in m if not x.startswith('Règles fiscales')])
    return out


def empreinte(f):
    return hashlib.sha256(open(f, 'rb').read()).hexdigest()


def caisse_en_tete(m):
    return '#Ventes' not in m or (m.index('#Ventes') + 1 < len(m) and m[m.index('#Ventes') + 1] == 'Caisse')


def montants(t):
    """Montants en centimes (« 45,00 ») et en euros entiers (« 45 € », compté « 45,00 »)."""
    t = n(t)
    return set(MONTANT.findall(t)) | {'%s,00' % x for x in EUROS_ENTIERS.findall(t)}


# ---------------------------------------------------------------------------------------------- règles au commit a38cd995
REGLES_LUES = {}


def regle(fichier):
    """Lignes du fichier de règles au commit a38cd995 ; [] s'il n'y est pas."""
    if fichier not in REGLES_LUES:
        r_ = subprocess.run(['git', '-C', DEPOT, 'show', '%s:.claude/rules/%s' % (COMMIT, fichier)], capture_output=True, text=True)
        REGLES_LUES[fichier] = r_.stdout.split('\n') if r_.returncode == 0 else []
    return REGLES_LUES[fichier]


EN_COURS_MD = {'donnees-fixes-des-images.md'}


def citations(texte, ident, gr):
    for fic, suite in CITATION.findall(texte):
        if fic in ('questions.md', 'consignes-ecrans.md'):
            continue
        lignes = lire(EC + fic).split('\n') if fic in EN_COURS_MD else regle(fic)
        if not lignes:
            probs[gr].append('%s : cite %s, fichier de règles absent du commit %s' % (ident, fic, COMMIT))
            continue
        for ligne in re.findall(r'\d+', suite):
            k = int(ligne)
            if k > len(lignes):
                probs[gr].append('%s : cite %s l. %s, au-delà de sa fin (%d lignes)' % (ident, fic, ligne, len(lignes)))
            elif not lignes[k - 1].strip():
                probs[gr].append('%s : cite %s l. %s, ligne vide au commit %s' % (ident, fic, ligne, COMMIT))
            elif lignes[k - 1].lstrip().startswith('#'):
                probs[gr].append('%s : cite %s l. %s, un titre au commit %s (« %s »), pas une règle' % (
                    ident, fic, ligne, COMMIT, lignes[k - 1].strip()[:60]))
            else:
                EXTRAITS.setdefault('%s l. %d' % (fic, k), n(lignes[k - 1])[:110])


def regles_de(texte):
    out = set()
    for fic, suite in CITATION.findall(texte):
        if fic in ('questions.md', 'consignes-ecrans.md'):
            continue
        for ligne in re.findall(r'\d+', suite):
            out.add((fic, ligne))
    return out


QUESTIONS_NUM = set(re.findall(r'^## (Q\d+)\.', lire(QUESTIONS), re.M)) if os.path.isfile(QUESTIONS) else set()


def questions_citees(texte, ident):
    for bloc in re.findall(r'questions\.md ((?:Q\d+(?:, | et )?)+)', texte):
        for q in re.findall(r'Q\d+', bloc):
            if q not in QUESTIONS_NUM:
                probs['B'].append('%s : cite questions.md %s, absente de questions.md' % (ident, q))


def suit_le_gabarit(texte, gabarit):
    motif = re.escape(n(gabarit))
    motif = re.sub(r'\\\[[^\]]*?\\\]', '(.+?)', motif)
    motif = motif.replace(re.escape('JJ/MM/AAAA'), r'\d\d/\d\d/\d{4}').replace(re.escape('…'), '.+')
    return re.fullmatch(motif, n(texte)) is not None


for texte, fic, ligne, gabarit in TEXTES_REGLE:
    lignes = regle(fic)
    if len(lignes) < ligne or n(gabarit) not in n(lignes[ligne - 1]):
        probs['B'].append('texte de règle : « %s » n’est pas mot pour mot dans %s l. %d (commit %s)' % (texte[:70], fic, ligne, COMMIT))
    elif not suit_le_gabarit(texte, gabarit):
        probs['B'].append('texte de règle : « %s » ne suit pas le texte de %s l. %d (« %s »)' % (texte[:70], fic, ligne, gabarit[:70]))
TEXTES_CONNUS = {n(t) for t, _, _, _ in TEXTES_REGLE}

# ---------------------------------------------------------------------------------------------- lecture des lots
donnees = {}
for lot in LOTS:
    try:
        donnees[lot] = json.load(open(LOTS_DIR + '%s.json' % lot, encoding='utf-8'))
    except (OSError, ValueError) as e:
        probs['B'].append('lots/%s.json illisible : %s' % (lot, e))
for lot, d in donnees.items():
    if d.get('vague') != 'B':
        probs['B'].append('%s : le lot n’est pas marqué « vague B »' % lot)
    if d.get('lot') != lot:
        probs['B'].append('%s : champ « lot » différent du nom du fichier' % lot)
    for k in ('lot', 'objet', 'apres_le_lot', 'copies_avant', 'regle_des_pages_vivantes', 'ecrans', 'pages_a_corriger', 'pages_a_retirer',
              'exclus', 'ecrans_nouveaux'):
        if k not in d:
            probs['B'].append('%s : champ « %s » absent' % (lot, k))
    nv = len([e for e in d.get('pages_a_corriger', []) if e.get('sorte') in ('page vivante', 'index')])
    if not 10 <= nv <= 25:
        probs['B'].append('%s : %d pages vivantes (de 10 à 25 attendues)' % (lot, nv))

if LOT_AFFICHE is not None and LOT_AFFICHE not in LOTS:
    print('lot inconnu : %s (attendu : %s)' % (LOT_AFFICHE, ', '.join(LOTS)))
    sys.exit(2)
ENTREES = [(lot, e) for lot, d in donnees.items() for e in d.get('pages_a_corriger', [])]
ECRANS = [(lot, x) for lot, d in donnees.items() for x in d.get('ecrans_nouveaux', [])]
RETRAITS = [(lot, r_) for lot, d in donnees.items() for r_ in d.get('pages_a_retirer', [])]
RETIRES = [r_['chemin'] for _, r_ in RETRAITS]
NOMS_RETIRES = sorted({os.path.basename(c)[:-5] for c in RETIRES}, key=len, reverse=True)
RE_RETIRE = re.compile(r'(?:href|src)="[^"]*?(?<![\w.-])(' + '|'.join(map(re.escape, NOMS_RETIRES)) + r')(?:\.html|-(?:clair|sombre)-\d+\.webp)') if NOMS_RETIRES else None


def avant_de(lot, e):
    return AVANT + donnees[lot]['copies_avant'] + e['chemin'].replace('/', '__')


def dessinee(lot, e):
    return os.path.isfile(avant_de(lot, e))


# ---------------------------------------------------------------------------------------------- A. montants
try:
    calc = json.load(open(CALCULS, encoding='utf-8'))
except (OSError, ValueError) as e:
    calc = {'cas': [], 'commission': [], 'regles': None}
    probs['A'].append('calculs-vague-b.json illisible : %s' % e)
if calc.get('regles') != COMMIT:
    probs['A'].append('calculs-vague-b.json : calculé sur les règles « %s », pas sur %s' % (calc.get('regles'), COMMIT))
CAS = {c['cas']: montants(json.dumps(c, ensure_ascii=False)) for c in calc.get('cas', [])}
CAS['COMMISSION'] = montants(json.dumps(calc.get('commission', []), ensure_ascii=False))
PRIX_REGLES = set()
for fic in REGLES_DES_PRIX:
    t_ = n('\n'.join(regle(fic)))
    PRIX_REGLES |= montants(t_)
    PRIX_REGLES |= {'%s,00' % x for x in re.findall(r'(?<![\d,.])(\d{1,3}) €', t_)}


def permis(ident, cas_noms):
    p = set(PRIX_REGLES)
    for c in cas_noms or []:
        if c not in CAS:
            probs['A'].append('%s : cas « %s » absent de calculs-vague-b.json' % (ident, c))
        else:
            p |= CAS[c]
    return p


PERMIS_DE = {}
for lot, e in ENTREES:
    PERMIS_DE[e['id']] = permis(e['id'], e.get('calcul'))
    for champ in ('doit_apparaitre', 'html_doit_contenir'):
        for a in e.get(champ, []):
            for m in sorted(montants(a['texte'] if isinstance(a, dict) else a) - PERMIS_DE[e['id']]):
                probs['A'].append('%s : montant %s dans « %s », ni d’un de ses cas (%s) ni des règles' % (
                    e['id'], m, champ, ', '.join(e.get('calcul') or []) or 'aucun'))
for lot, x in ECRANS:
    ident = '%s %s' % (lot, x.get('id'))
    PERMIS_DE[ident] = permis(ident, x.get('calcul'))
    t_ = ' '.join(x.get('doit_apparaitre', [])) + ' ' + str(x.get('etats', {}).get('rempli', ''))
    for m in sorted(montants(t_) - PERMIS_DE[ident]):
        probs['A'].append('%s : montant %s de l’écran nouveau, ni d’un de ses cas (%s) ni des règles' % (
            ident, m, ', '.join(x.get('calcul') or []) or 'aucun'))

# ---------------------------------------------------------------------------------------------- A. recalcul indépendant des cas
# Les prix se lisent dans le texte des règles au commit a38cd995 (abonnements-formules.md l. 19, l. 33, l. 48 et l. 54 ;
# commission-paiement-en-ligne.md l. 22), jamais dans calcul_vague_b.py ; les données de chaque cas (fonctions, jours, établissements,
# comptes, factures, paiements) sont écrites ici, d'après le nom du cas. Taux de TVA légaux : 20 % (CGI, art. 278), 8,5 % en
# Guadeloupe, en Martinique et à La Réunion (CGI, art. 296), aucune TVA en Guyane.
from fractions import Fraction


def centimes(texte):
    return int(texte.replace(' ', '').replace(',', ''))


def a_l_unite(x):
    """Arrondi au centime le plus proche, la moitié vers le haut (montants positifs)."""
    x = Fraction(x)
    return int((x + Fraction(1, 2)).__floor__())


def lire_prix():
    af = regle('abonnements-formules.md')
    cpl = regle('commission-paiement-en-ligne.md')
    if len(af) < 54 or len(cpl) < 22:
        probs['A'].append('recalcul : abonnements-formules.md ou commission-paiement-en-ligne.md trop court au commit %s' % COMMIT)
        return None
    l19, l33, l48, l54, l22 = n(af[18]), n(af[32]), n(af[47]), n(af[53]), n(cpl[21])
    lus = {
        'forfait': re.search(r'le forfait, (\d+) € HT par mois', l19),
        'plafond': re.search(r'au plus (\d+) € HT par mois', l54),
        'annee_plafond': re.search(r'soit ([\d ]+,\d{2}) € HT', l54),
        'exemple_total': re.search(r'total (\d+,\d{2}) € HT', l54),
        'etab': re.search(r'chaque établissement ouvert en plus de celui compris, (\d+) € HT', l33),
        'compte': re.search(r'chaque compte en plus de celui compris, (\d+) € HT', l33),
        'facture': re.search(r'(\d+,\d{2}) € HT chacune', l33),
        'au_dela': re.search(r"au-delà du nombre de factures du mois, 20 sans l'option, (\d+,\d{2}) € HT", l33),
        'remise': re.search(r"à l'année, (\d+) % de moins", l48),
        'commission': re.search(r'(\d+,\d{2}) € TTC par paiement réussi', l22),
        'meme_partout': re.search(r'la même en métropole, en Corse, en Guadeloupe, en Martinique, à La Réunion, en Guyane, à Mayotte', l22),
    }
    manquent = [k for k, m in lus.items() if not m]
    fonctions = {f: int(p) * 100 for f, p in re.findall(r'« ([^»]+?) », (\d+) €', l19)}
    if manquent or len(fonctions) != 8:
        probs['A'].append('recalcul : prix introuvables dans les règles (%s ; %d fonctions lues sur 8)' % (', '.join(manquent) or '—',
                                                                                                         len(fonctions)))
        return None
    return {'forfait': int(lus['forfait'].group(1)) * 100, 'fonctions': fonctions, 'plafond': int(lus['plafond'].group(1)) * 100,
            'annee_plafond': centimes(lus['annee_plafond'].group(1)), 'exemple_total': centimes(lus['exemple_total'].group(1)),
            'etab': int(lus['etab'].group(1)) * 100, 'compte': int(lus['compte'].group(1)) * 100,
            'facture': centimes(lus['facture'].group(1)), 'au_dela': centimes(lus['au_dela'].group(1)),
            'remise': Fraction(int(lus['remise'].group(1)), 100), 'commission': centimes(lus['commission'].group(1))}


TAUX_LEGAUX = {'20': Fraction(20, 100), '8,5': Fraction(85, 1000), '0': Fraction(0)}


def recalcul_mois(Pr, jours_mois, fonctions, etabs=(), comptes=0, factures=0, au_dela=0, ajouts=(), jours_societe=None, plafond=None):
    """Mois d'abonnement (abonnements-formules.md l. 54) : chaque ligne, prix × jours comptés ÷ jours du mois, arrondie une fois ; la
    ligne du plafond ramène la somme du forfait et des fonctions à la somme, sur les jours comptés, du plus petit de (forfait + fonctions
    du jour) et du plafond, divisée par les jours du mois, si un jour dépasse le plafond et que la somme dépasse ce montant ; le siège
    est en métropole (20 %) ; etabs : [(taux, jours)]."""
    pl = Pr['plafond'] if plafond is None else plafond
    js = jours_mois if jours_societe is None else jours_societe

    def ligne(prix, jours):
        return a_l_unite(Fraction(prix * jours, jours_mois))

    somme = ligne(Pr['forfait'], js) + sum(ligne(Pr['fonctions'][f], js) for f in fonctions) + sum(
        ligne(Pr['fonctions'][f], js - premier + 1) for f, premier in ajouts)
    du_jour = [Pr['forfait'] + sum(Pr['fonctions'][f] for f in fonctions) + sum(Pr['fonctions'][f] for f, premier in ajouts if j >= premier)
               for j in range(1, js + 1)]
    plafonne = a_l_unite(Fraction(sum(min(p, pl) for p in du_jour), jours_mois))
    base = {'20': somme}
    if max(du_jour) > pl and somme > plafonne:
        base['20'] = plafonne
    for t, j in etabs:
        base[t] = base.get(t, 0) + ligne(Pr['etab'], j)
    base['20'] += (ligne(Pr['compte'] * comptes, js) if comptes else 0) + (ligne(Pr['facture'] * factures, js) if factures else 0)
    base['20'] += Pr['au_dela'] * au_dela
    tva = sum(a_l_unite(b * TAUX_LEGAUX[t]) for t, b in base.items())
    ht = sum(base.values())
    return {'ht': ht, 'tva': tva, 'ttc': ht + tva, 'base': base}


def recalcul_annee(Pr, base_mois):
    base = {t: a_l_unite(b * 12 * (1 - Pr['remise'])) for t, b in base_mois.items()}
    tva = sum(a_l_unite(b * TAUX_LEGAUX[t]) for t, b in base.items())
    ht = sum(base.values())
    return {'ht': ht, 'tva': tva, 'ttc': ht + tva, 'par_mois': a_l_unite(Fraction(ht, 12))}


def ht_de_la_retenue(retenu, taux):
    """commission-paiement-en-ligne.md l. 24 : le HT d'un taux est le plus haut B, en centimes, tel que B + arrondi(B × taux) ne dépasse
    pas R, ce que Stripe a retenu sur ses lignes ; la TVA est R − B."""
    b = retenu
    while b > 0 and b + a_l_unite(b * taux) > retenu:
        b -= 1
    return b, retenu - b


def recalcul_commissions(Pr, nombres):
    """nombres : [(taux, paiements)] ; chaque paiement retient le prix TTC de l. 22, le même dans tous les territoires ; HT et TVA de
    chaque taux tirés de la retenue (l. 24) ; montants HT des lignes : différence de deux cumuls ; TTC = retenu, rien à rendre."""
    ht = tva = retenu = 0
    lignes = {}
    for t, nb in nombres:
        r_ = Pr['commission'] * nb
        b_, v_ = ht_de_la_retenue(r_, TAUX_LEGAUX[t])
        ht += b_
        tva += v_
        retenu += r_
        avant, par_ligne = 0, {}
        for k in range(1, nb + 1):
            cumul = a_l_unite(Fraction(b_ * k, nb))
            par_ligne[euros_de(cumul - avant)] = par_ligne.get(euros_de(cumul - avant), 0) + 1
            avant = cumul
        lignes[t] = {'ht': euros_de(b_), 'tva': euros_de(v_), 'retenu': euros_de(r_), 'lignes': par_ligne}
    return {'ht': ht, 'tva': tva, 'ttc': retenu, 'retenu': retenu, 'par_taux': lignes}


def euros_de(c):
    if c is None:
        return None
    return ('−' if c < 0 else '') + '{:,}'.format(abs(c) // 100).replace(',', ' ') + ',%02d €' % (abs(c) % 100)


PRIX_LUS = lire_prix()
if PRIX_LUS:
    Pr = PRIX_LUS
    TOUTES_F = list(Pr['fonctions'])
    SAUF = lambda *f: [x for x in TOUTES_F if x not in f]  # noqa: E731
    ME4 = [('20', 31), ('20', 31), ('8,5', 31), ('0', 31)]
    ME_ = dict(comptes=12, factures=180)
    BDQ5 = ['Devis en ligne', 'TVA en temps réel', 'Charges', 'Chiffres clés', 'Trésorerie']
    attendu = {
        'ME-DEC': recalcul_mois(Pr, 31, TOUTES_F, ME4, **ME_),
        'ME-NOV': recalcul_mois(Pr, 30, TOUTES_F, [('20', 30), ('20', 30), ('20', 30), ('8,5', 19), ('0', 29)], au_dela=14, **ME_),
        'ME-SANS-DEVIS': recalcul_mois(Pr, 31, SAUF('Devis en ligne'), ME4, **ME_),
        'ME-SANS-STOCKAGE': recalcul_mois(Pr, 31, SAUF('Stockage'), ME4, **ME_),
        'ME-SANS-VC': recalcul_mois(Pr, 31, SAUF('Votre comptable'), ME4, **ME_),
        'ME-PRIX-FICTIF': recalcul_mois(Pr, 31, TOUTES_F, ME4, plafond=8400, **ME_),
        'AM-SEP': recalcul_mois(Pr, 30, TOUTES_F, comptes=3),
        'AM-OCT': recalcul_mois(Pr, 31, TOUTES_F, comptes=3),
        'AM-NOV': recalcul_mois(Pr, 30, TOUTES_F, comptes=3, jours_societe=13),
        'BQ-BRASSERIE-MOIS': recalcul_mois(Pr, 31, TOUTES_F, [('20', 31)], comptes=2),
        'BQ-ETAPES': recalcul_mois(Pr, 31, [], [('20', 31)], comptes=2),
        'BDQ-SANS-VC-MOIS': recalcul_mois(Pr, 31, BDQ5, [('20', 31)]),
        'BDQ-VC-MOIS': recalcul_mois(Pr, 31, BDQ5 + ['Votre comptable'], [('20', 31)]),
        'SM-NOV': recalcul_mois(Pr, 30, SAUF('Trésorerie'), ajouts=[('Trésorerie', 16)]),
        'SM-DEC': recalcul_mois(Pr, 31, TOUTES_F),
        'AL-MOIS': recalcul_mois(Pr, 31, []),
        'TM-NOV': recalcul_mois(Pr, 30, TOUTES_F, comptes=3, jours_societe=15),
    }
    attendu['ME-ANNEE'] = recalcul_annee(Pr, attendu['ME-DEC']['base'])
    attendu['HT-ANNEE'] = recalcul_annee(Pr, {'20': Pr['plafond']})
    attendu['ME-COM-NOV'] = recalcul_commissions(Pr, [('20', 42), ('8,5', 10), ('0', 5)])
    attendu['MF-COM-NOV'] = recalcul_commissions(Pr, [('20', 25)])
    # total de toutes les sociétés : chaque facture des commissions garde sa TVA, puis les factures s'additionnent (Q64)
    attendu['COM-NOV-TOUTES'] = {k_: attendu['ME-COM-NOV'][k_] + attendu['MF-COM-NOV'][k_] for k_ in ('ht', 'tva', 'ttc', 'retenu')}
    # facture complémentaire d'une commission de Montreuil et avoir de la même, remboursée par l'éditeur (l. 23, l. 30 ; questions.md Q73)
    attendu['ME-COM-COMPL'] = recalcul_commissions(Pr, [('20', 1)])
    b_av, v_av = ht_de_la_retenue(Pr['commission'], TAUX_LEGAUX['20'])
    attendu['ME-AVOIR-COM'] = {'ht': -b_av, 'tva': -v_av, 'ttc': -Pr['commission']}
    # versements de Stripe de Mobile Express (questions.md Q56) : (net versé, frais et commission retenus, paiements en métropole),
    # montants de la maquette
    VERSEMENTS = {'VERS-7Q2F-1202': (139146, 2860, 6), 'VERS-9K4D-1130': (67360, 1540, 2), 'VERS-4K9D-1206': (149487, 2353, 3),
                  'VERS-7Q2F-1125': (84217, 1930, 4), 'VERS-7Q2F-1118': (51500, 1180, 2)}
    for k, (net, retenu, nb) in VERSEMENTS.items():
        c_ = recalcul_commissions(Pr, [('20', nb)])
        c_['versement'] = {'paiements': euros_de(net + retenu), 'frais_de_stripe': euros_de(retenu - c_['retenu']),
                           'commission_de_piliqi': euros_de(c_['retenu']), 'net_verse': euros_de(net),
                           'frais_et_commission': euros_de(retenu), 'nombre_de_paiements': nb}
        c_['ttc'] = c_['retenu']
        c_['tva'] = c_['retenu'] - c_['ht']
        attendu[k] = c_
    # les exemples écrits dans la règle elle-même (l. 54) : le mois de 30 jours de l'exemple et le plafond de l'année
    if attendu['SM-NOV']['ht'] != Pr['exemple_total']:
        probs['A'].append('recalcul : l’exemple de abonnements-formules.md l. 54 donne %s HT, le recalcul %s' % (
            euros_de(Pr['exemple_total']), euros_de(attendu['SM-NOV']['ht'])))
    if attendu['HT-ANNEE']['ht'] != Pr['annee_plafond']:
        probs['A'].append('recalcul : abonnements-formules.md l. 54 donne %s HT à l’année au plafond, le recalcul %s' % (
            euros_de(Pr['annee_plafond']), euros_de(attendu['HT-ANNEE']['ht'])))
    # factures de l'année d'Hôtel des Tilleuls (abonnements-formules.md l. 48 ; questions.md Q65) : année payée du 06/02/2027 au
    # 05/02/2028, hausse de 20 à 50 factures par mois le 03/12/2027 (cas HT-HAUSSE), factures comptées aux dates des écrans
    import datetime
    l48_ = n(regle('abonnements-formules.md')[47]) if len(regle('abonnements-formules.md')) >= 48 else ''
    m48 = re.search(r"\((\d+) sans l'option\)", l48_)
    annee_avant = 12 * 20
    if not m48 or int(m48.group(1)) != annee_avant:
        probs['A'].append('recalcul : abonnements-formules.md l. 48 ne dit plus « (%d sans l’option) »' % annee_avant)
    debut_, fin_, hausse_ = datetime.date(2027, 2, 6), datetime.date(2028, 2, 5), datetime.date(2027, 12, 3)
    jours_annee = (fin_ - debut_).days + 1
    jours_restant = (fin_ - hausse_).days + 1
    de_plus = -((-(50 - 20) * 12 * jours_restant) // jours_annee)
    comptees = {'21/09/2027': 192, '26/10/2027': 241, '31/10/2027': 244, '30/11/2027': 251, '03/12/2027': 255, '07/01/2028': 290}

    def au_dela_de(nb):
        ht_ = Pr['au_dela'] * nb
        tva_ = a_l_unite(ht_ * TAUX_LEGAUX['20'])
        return {'nombre': nb, 'ht': euros_de(ht_), 'tva': euros_de(tva_), 'ttc': euros_de(ht_ + tva_)}
    attendu_ht_annee = {'nombre_de_l_annee_avant': annee_avant, 'de_plus_a_la_hausse': de_plus,
                        'nombre_de_l_annee_apres': annee_avant + de_plus, 'jours_restant': jours_restant,
                        'jours_de_l_annee': jours_annee, 'factures_comptees': comptees,
                        'au_dela_octobre_2027': au_dela_de(comptees['31/10/2027'] - annee_avant),
                        'au_dela_novembre_2027': au_dela_de(comptees['30/11/2027'] - comptees['31/10/2027'])}
    ANNEE_HT = {annee_avant, annee_avant + de_plus}
    PAR_CAS = {c['cas']: c for c in calc.get('cas', [])}
    if 'HT-FACTURES-ANNEE' not in PAR_CAS:
        probs['A'].append('recalcul : cas HT-FACTURES-ANNEE absent de calculs-vague-b.json')
    else:
        for champ, val in attendu_ht_annee.items():
            if (PAR_CAS['HT-FACTURES-ANNEE'].get('donnees') or {}).get(champ) != val:
                probs['A'].append('recalcul : HT-FACTURES-ANNEE, « %s » %s, %s au recalcul' % (
                    champ, (PAR_CAS['HT-FACTURES-ANNEE'].get('donnees') or {}).get(champ), val))
    for k_ in PAR_CAS:
        if k_ not in attendu and (k_.startswith(('ME-COM', 'MF-COM', 'COM-', 'VERS-')) or 'remise_d_une_hausse_du_taux' in PAR_CAS[k_]
                                  or 'trop_retenu_a_rendre' in PAR_CAS[k_]):
            probs['A'].append('recalcul : cas %s de la commission que la porte ne recalcule pas (ni remise, ni trop retenu : '
                              'commission-paiement-en-ligne.md l. 24)' % k_)
    for k, v in attendu.items():
        c_ = PAR_CAS.get(k)
        if c_ is None:
            probs['A'].append('recalcul : cas %s absent de calculs-vague-b.json' % k)
            continue
        for champ in ('ht', 'tva', 'ttc', 'par_mois'):
            if champ in v and euros_de(v[champ]) != c_.get(champ):
                probs['A'].append('recalcul : %s, %s %s dans calculs-vague-b.json, %s au recalcul depuis les règles' % (
                    k, champ, c_.get(champ), euros_de(v[champ])))
        if 'retenu' in v and k.startswith(('ME-COM', 'MF-COM', 'COM-')) and euros_de(v['retenu']) != c_.get('retenu_par_stripe'):
            probs['A'].append('recalcul : %s, retenu par Stripe %s, %s au recalcul' % (k, c_.get('retenu_par_stripe'), euros_de(v['retenu'])))
        if k.startswith(('ME-COM', 'MF-COM')):
            lus_ = {str(x.get('taux', '')).split(' ')[0].replace('hors', '0'): x for x in c_.get('par_taux', [])}
            for t_, at_ in v.get('par_taux', {}).items():
                x_ = lus_.get(t_, {})
                if (x_.get('ht'), x_.get('tva'), x_.get('retenu'), x_.get('montants_ht_des_lignes')) != (at_['ht'], at_['tva'], at_['retenu'], at_['lignes']):
                    probs['A'].append('recalcul : %s, taux %s : %s HT, %s TVA, %s retenus, lignes %s dans calculs-vague-b.json ; %s, %s, %s, '
                                      'lignes %s au recalcul (commission-paiement-en-ligne.md l. 24)' % (
                                          k, t_, x_.get('ht'), x_.get('tva'), x_.get('retenu'), x_.get('montants_ht_des_lignes'),
                                          at_['ht'], at_['tva'], at_['retenu'], at_['lignes']))
        for champ, val in v.get('versement', {}).items():
            if (c_.get('versement') or {}).get(champ) != val:
                probs['A'].append('recalcul : %s, versement « %s » %s, %s au recalcul' % (
                    k, champ, (c_.get('versement') or {}).get(champ), val))

# ---------------------------------------------------------------------------------------------- B. conservation
vivantes_b, variantes_b, figees_b, vague_de = {}, {}, {}, {}
with open(RECOUV, encoding='utf-8') as h:
    for row in csv.DictReader(h, delimiter='\t'):
        vague_de[row['page_vivante']] = row['vague']
        for x in row['variantes_a_corriger'].split(';') + row['variantes_figees'].split(';'):
            if x.strip():
                vague_de[x.strip()] = row['vague']
        if row['vague'] != 'B':
            continue
        vivantes_b[row['page_vivante']] = row
        for x in row['variantes_a_corriger'].split(';'):
            if x.strip():
                variantes_b[x.strip()] = row['page_vivante']
        for x in row['variantes_figees'].split(';'):
            if x.strip():
                figees_b[x.strip()] = row['page_vivante']
table = {}
with open(TABLE, encoding='utf-8') as h:
    for row in csv.DictReader(h, delimiter='\t'):
        if row['page_vivante'] in table:
            probs['B'].append('vague-b-table.tsv : %s y est deux fois' % row['page_vivante'])
        table[row['page_vivante']] = row
vues = {}
for lot, e in ENTREES:
    vues.setdefault(e['chemin'], []).append(lot)
nommees = {fg for _, e in ENTREES for fg in e.get('figees', [])}
exclues = {}
for lot, d in donnees.items():
    for x in d.get('exclus', []):
        if isinstance(x, dict) and 'chemin' in x:
            exclues[x['chemin']] = lot
for c, ls in vues.items():
    if len(ls) > 1:
        probs['B'].append('%s : page dans plusieurs entrées (%s)' % (c, ', '.join(ls)))
    if os.path.basename(c).startswith('depart-'):
        probs['B'].append('%s : page depart-* dans un lot (elle ne se touche jamais)' % c)
    if vague_de.get(c) == 'C':
        probs['B'].append('%s (%s) : page de vague C dans un lot de la vague B' % (c, ls[0]))
for lot, e in ENTREES:
    c = e['chemin']
    if e.get('sorte') == 'variante à corriger':
        viv = e.get('variante_de')
        if viv not in vues:
            probs['B'].append('%s : variante de %s, page vivante absente des lots' % (e['id'], viv))
        elif vues[viv][0] != lot:
            probs['B'].append('%s : variante dans %s, sa page vivante dans %s' % (e['id'], lot, vues[viv][0]))
        continue
    t_ = table.get(c)
    if not t_:
        probs['B'].append('%s : page vivante absente de vague-b-table.tsv' % e['id'])
    elif t_['lot'] != lot:
        probs['B'].append('%s : dans %s, alors que vague-b-table.tsv dit « %s »' % (e['id'], lot, t_['lot']))
    if c not in vivantes_b and not (t_ and t_.get('raison')):
        probs['B'].append('%s : page qui n’est pas de vague B dans recouvrements.tsv, sans raison dans vague-b-table.tsv' % e['id'])
for c, row in vivantes_b.items():
    t_ = table.get(c)
    if not t_:
        probs['B'].append('%s : page vivante de vague B absente de vague-b-table.tsv' % c)
    elif t_['sorte'] == 'sortie de la vague B':
        if c in vues:
            probs['B'].append('%s : sortie de la vague B, mais dans le lot %s' % (c, vues[c][0]))
        if not regles_de(t_['raison']) and 'questions.md' not in t_['raison']:
            probs['B'].append('%s : sortie de la vague B sans règle ni question citée dans sa raison' % c)
        citations(t_['raison'], c, 'B')
    elif t_['sorte'] == 'page à retirer':
        if c not in RETIRES:
            probs['B'].append('%s : page à retirer, absente des « pages_a_retirer » des lots' % c)
    elif c not in vues:
        probs['B'].append('%s : page vivante de vague B dans aucun lot' % c)
for c, viv in variantes_b.items():
    if c not in vues and c not in nommees and table.get(viv, {}).get('sorte') not in ('sortie de la vague B', 'page à retirer'):
        probs['B'].append('%s : variante à corriger de %s, ni corrigée ni figée' % (c, viv))
for c, viv in figees_b.items():
    if c not in nommees and c not in vues and table.get(viv, {}).get('sorte') not in ('sortie de la vague B', 'page à retirer'):
        probs['B'].append('%s : variante figée de %s, absente des champs « figees »' % (c, viv))
for lot, e in ENTREES:
    for fg in e.get('figees', []):
        if exclues.get(fg) != lot:
            probs['B'].append('%s : variante figée %s, absente des « exclus » de son lot' % (e['id'], fg))
        if os.path.basename(fg).startswith('depart-'):
            probs['B'].append('%s : variante figée depart-* nommée (elle ne se touche jamais)' % e['id'])
for c in vues:
    if c in nommees:
        probs['B'].append('%s : à la fois corrigée et figée' % c)
for lot, r_ in RETRAITS:
    if vague_de.get(r_['chemin']) == 'C':
        probs['B'].append('%s : page de vague C retirée par la vague B' % r_['chemin'])

# ---------------------------------------------------------------------------------------------- B, C. pages corrigées
anciennes = json.load(open(EMPREINTES, encoding='utf-8')) if os.path.isfile(EMPREINTES) else {}
notees = {}
ECRANS_A_CONTROLER = []
carte_lignes = lire(CARTE).split('\n') if os.path.isfile(CARTE) else []


def garde(c, ident):
    if not existe(c):
        probs['B'].append('%s : variante figée absente %s' % (ident, c))
        return
    notees[c] = empreinte(chemin_page(c))
    if anciennes.get(c) not in (None, notees[c]):
        probs['C'].append('%s : la variante figée %s a changé (elle ne se touche pas)' % (ident, c))


def mentions(s, e):
    """« moi-même ici », « neuf fonctions », ancien nom de formule, prix « … € HT » hors des règles et « Paiement par lien » à 20 €
    de la page que les consignes de l'entrée ne visent pas."""
    out = []
    disp = [x['texte'] for x in e.get('doit_disparaitre', [])]
    bdisp = [x['texte'] for x in e.get('bande_doit_disparaitre', [])]
    v = visible(s)
    for x in sorted(disp, key=len, reverse=True):
        v = v.replace(n(x), ' ')
    for mot in (MOIMEME, NEUF):
        if mot in v:
            i = v.index(mot)
            out.append('texte visible : « …%s… »' % v[max(0, i - 60):i + 20].strip())
        for li in lignes_bande(s):
            if mot in li and not any(n(x) in n(li) or mot in n(x) for x in bdisp):
                out.append('bande : « %s… »' % li[:80])
    for m in ANCIENNE_FORMULE.finditer(v):
        out.append('ancien nom de formule : « …%s… »' % v[max(0, m.start() - 40):m.end() + 20].strip())
    for m in EUROS_HT.finditer(v):
        if '%s,00' % m.group(1) not in PERMIS_DE.get(e['id'], PRIX_REGLES):
            out.append('prix « %s » ni des règles ni des cas de l’entrée : « …%s… »' % (m.group(0), v[max(0, m.start() - 40):m.end() + 20].strip()))
    brut = html_entier(s).count(MOIMEME)
    compte = visible(s).count(MOIMEME) + texte_bande(s).count(MOIMEME) + len(e.get('attributs_a_corriger', []))
    if brut != compte:
        out.append('%d mention(s) « %s » dans le HTML pour %d visée(s) (texte, bande, attributs)' % (brut, MOIMEME, compte))
    for m in re.finditer(re.escape(PPL), v):
        fen = v[max(0, m.start() - 30):m.end() + 40]
        if PPL_PRIX.search(fen):
            out.append('« Paiement par lien » vendu à 20 € : « %s »' % fen.strip())
    return out


# Commission de chaque paiement en ligne (commission-paiement-en-ligne.md l. 28) : la bulle sur la page « Abonnement », « Changer vos
# fonctions et vos options » et les pages de l'abonnement, la page publique, la page « Intégrations », l'invitation d'un cabinet et les
# conditions ; la case à la connexion du compte Stripe ; le texte de la page « Paiement en ligne » de l'établissement, au propriétaire
# et au responsable ; jamais sur la page ni la fenêtre du lien, ni dans l'e-mail de la facture ou du lien.
LIEU_BULLE = re.compile(r'N24\.|N13\.5-invitation|N23\.5-integrations|site-public/SP(?:8|10)-|N10-politique')
LIEU_PAGE_PEL = re.compile(r'N23\.(?:1|2|6|9)-')
LIEU_CASE = re.compile(r'N23\.(?:6|8)-fenetre-brancher')
SANS_COMMISSION = re.compile(r'E6\.11|E23\.1-fenetre|E23\.3|EM23')


def sortes_commission(t):
    t = n(t)
    out = set()
    if 'Chaque paiement réussi par un lien :' in t or 'Aucune commission pour PILIQI : seuls' in t:
        out.add('bulle')
    if 'Chaque paiement réussi :' in t or re.search(r'Aucune commission pour PILIQI\.(?!\w)', t):
        out.add('page')
    if "J'accepte que Stripe retienne pour PILIQI" in t:
        out.add('case')
    return out


def sans_guillemets(t):
    """Le texte hors des « … » (les citations d'anciens textes), guillemets imbriqués compris."""
    out, prof = [], 0
    for ch in t:
        if ch == '«':
            prof += 1
        elif ch == '»' and prof:
            prof -= 1
        elif not prof:
            out.append(ch)
    return ''.join(out)


def consignes_b(ident, chemin, compte, a_montrer, a_changer):
    """a_montrer : textes que la page ou l'écran doit montrer (doit apparaître, HTML exigé, bande à faire apparaître, ligne « Changé »,
    menu cible, états) ; a_changer : ce qui change (ce_qui_change). Refus en B : ancien nom de formule montré, « Paiement par lien »
    vendu à 20 €, commission là où l. 28 ne la permet pas, texte de la place ou de la fin du lien qui n'est pas celui de sa règle."""
    for t in a_montrer:
        m = ANCIENNE_FORMULE.search(n(t))
        if m:
            probs['B'].append('%s : consigne qui montre un ancien nom de formule : « %s » (abonnements-formules.md l. 19)' % (ident, m.group(0)))
    for t in a_montrer + a_changer:
        t_ = n(t)
        for m in re.finditer(re.escape(PPL), t_):
            if PPL_PRIX.search(t_[max(0, m.start() - 30):m.end() + 40]):
                probs['B'].append('%s : consigne qui vend « Paiement par lien » à 20 € : « %s » (abonnements-formules.md l. 20)' % (
                    ident, t_[max(0, m.start() - 30):m.end() + 40].strip()))
    sortes = set()
    for t in a_montrer:
        sortes |= sortes_commission(t)
    if 'bulle' in sortes and not LIEU_BULLE.search(chemin):
        probs['B'].append('%s : texte de la bulle de la commission sur %s, où commission-paiement-en-ligne.md l. 28 ne le met pas' % (ident, chemin))
    if 'page' in sortes and (not LIEU_PAGE_PEL.search(chemin) or not re.match(r'(Propriétaire|Responsable)\b', compte)):
        probs['B'].append('%s : texte de la page « Paiement en ligne » sur %s (%s), où commission-paiement-en-ligne.md l. 28 ne le met pas' % (
            ident, chemin, compte or 'compte non dit'))
    if 'case' in sortes and (not LIEU_CASE.search(chemin) or not compte.startswith('Propriétaire')):
        probs['B'].append('%s : case de la commission sur %s (%s), où commission-paiement-en-ligne.md l. 28 ne la met pas' % (
            ident, chemin, compte or 'compte non dit'))
    if SANS_COMMISSION.search(chemin):
        for t in a_montrer:
            if re.search(r'[Cc]ommission|pour PILIQI', sans_guillemets(n(t))):
                probs['B'].append('%s : la commission sur %s (page ou fenêtre du lien, e-mail de la facture ou du lien), que '
                                  'commission-paiement-en-ligne.md l. 28 exclut' % (ident, chemin))
                break
    for t in a_montrer:
        t_ = n(t)
        for m in DEBUT_PLACE.finditer(t_):
            reste = t_[m.start():]
            if not any(reste.startswith(k) or k.startswith(reste.rstrip(' »')) for k in TEXTES_CONNUS):
                probs['B'].append('%s : texte de la place ou de la fin du lien qui n’est pas celui de sa règle : « %s »' % (ident, reste[:90]))


def mortes_de_la_ligne(li):
    """Citations mortes d'une ligne de bande : [(début, fin, texte cité)] (fichier absent du commit, ligne vide ou au-delà de la fin)."""
    out = []
    for m in CITATION.finditer(li):
        fic = m.group(1)
        if fic in ('questions.md', 'consignes-ecrans.md') or fic in EN_COURS_MD:
            continue
        lignes = regle(fic)
        nums = [int(x) for x in re.findall(r'\d+', m.group(2))]
        if not lignes or any(k > len(lignes) or not lignes[k - 1].strip() for k in nums):
            out.append((m.start(), m.end(), m.group(0)))
    return out


def ppl_vendu(s):
    """« Paiement par lien » vendu à 20 € ou avec une case à cocher (texte visible et HTML)."""
    out = []
    v = visible(s)
    for m in re.finditer(re.escape(PPL), v):
        fen = v[max(0, m.start() - 30):m.end() + 40]
        if PPL_PRIX.search(fen):
            out.append('« Paiement par lien » vendu à 20 € : « %s »' % fen.strip())
    for m in re.finditer(r'<label\b[^>]*>((?:(?!</label>).)*?)</label>', s, re.S):
        if PPL in tx(m.group(1)) and re.search(r'type="checkbox"', m.group(0)):
            out.append('« Paiement par lien » avec une case à cocher')
    for m in re.finditer(r'<input\b[^>]*type="checkbox"[^>]*>', s):
        voisin = tx(s[m.end():m.end() + 300])
        if voisin.startswith(PPL):
            out.append('« Paiement par lien » avec une case à cocher')
    return out


def bulle_juste(s, ident, gr):
    h_ = html_entier(s)
    for prix, unite in BULLE_PRIX.findall(h_):
        if n(prix) != '0,22 €' or unite != 'TTC':
            probs[gr].append('%s : bulle « Paiement par lien » à %s %s, pas au prix des règles (0,22 € TTC)' % (ident, prix, unite))
    if RELEVE_BULLE in h_:
        probs[gr].append('%s : texte de bulle du relevé (« %s »), pas celui de la règle' % (ident, RELEVE_BULLE))


# ---------------------------------------------------------------------------------------------- TOUR 2 : contrôles ajoutés
# Place dans le panneau d'un établissement : jamais un chiffre de la place, une barre, une alerte ni le bouton (place-des-documents.md
# l. 18 et l. 22) ; seul le refus d'un envoi, sans chiffre.
PLACE_PANNEAU = re.compile(r"Il reste [\d,]+ ?[MG]o|cet envoi pèse [\d,]+ ?[MG]o|[\d,]+ ?[MG]o (?:utilisés|restant)|Ajouter « Stockage »|sans limite avec « Stockage »"
                           r"|Vos documents déposés occupent|La place de vos documents déposés est pleine|« Stockage » a pris fin")
PLACE_NEGATIVE = re.compile(r"(?<![\w,])[-−]\s?\d[\d,]*\s?[MG]o\b")
LR = 'Logistique Rivage'
# place comprise du forfait propre de Logistique Rivage : 5 Go (questions.md Q67), jamais le 1 Go du forfait public
LR_PLACE = re.compile(r'(?<![\d,])1 Go compris')
TEXTES_COMMISSION = re.compile(r"Chaque paiement réussi par un lien :|Chaque paiement réussi :|J'accepte que Stripe retienne")
FICHE_EDITEUR = re.compile(r'N25\.4-fiche-societe|N25\.21-fiche-abonnement')
PLAFOND_TXT = re.compile(r'Plafond de (\d+) € HT par mois')
HT_SOC = 'Hôtel des Tilleuls'
HT_PAGE = re.compile(r'EM24\.1[34]-')
HT_MOIS = re.compile(r"Vos factures ce mois-ci|de votre forfait ce mois-ci|\bsur (?:20|40|50) au \d|\bsur les (?:20|40|50) de votre")
HT_ANNEE = re.compile(r"Vos factures de l'année : \d+ sur (\d+)|sur les (\d+) de (?:votre|l')année|factures de l'année pour (\d+)")
NOMBRES_AVANT = re.compile(r"(?<![\d,])(?<!\d )\b(?:490|510)\b(?![,\d]| \d{3})")
GLISSEES = [
    (re.compile(r"abonnements-formules\.md l\. 36 \(le bon de commande"), None,
     'abonnements-formules.md l. 36 ne dit pas le bon de commande (l. 20 le dit)'),
    (re.compile(r"administration-de-l-editeur\.md l\. (?:66|90)\b"), re.compile(r'N25\.18-'),
     'administration-de-l-editeur.md l. 66 et l. 90 ne disent pas les statistiques (l. 69 les dit)'),
]
TEXTES_L91 = ["Commissions possibles de ce paiement, déjà nées chez PILIQI :",
              "Vérifiez-les à l'onglet « Commissions » avant tout remboursement.",
              "Aucune commission possible de ce paiement chez PILIQI."]


def panneau_de(s):
    """Page du panneau d'un établissement : son texte visible commence par « P PILIQI Établissement »."""
    return re.match(r'\s*P PILIQI Établissement\b', visible(s)) is not None


def plafonds_permis(calcul):
    out = {PRIX_LUS['plafond'] // 100} if PRIX_LUS else set()
    if 'ME-PRIX-FICTIF' in (calcul or []):
        out.add(84)
    return out


def tour2_b(ident, chemin, compte, a_montrer, calcul, panneau, montre_page):
    """a_montrer : tous les textes que la consigne fait montrer ; montre_page : ceux qui vont sur la page (doit apparaître, HTML)."""
    for t in montre_page:
        m_ = ANCIENNE_COMMISSION.search(n(t))
        if m_:
            probs['B'].append('%s : ancien texte de la commission à montrer (« %s ») : 0,22 € TTC retenus, HT et TVA tirés de la retenue, '
                              'rien à rendre (commission-paiement-en-ligne.md l. 22 à l. 24)' % (ident, m_.group(0)))
    for t in a_montrer:
        m_ = ANCIENNE_COMMISSION.search(sans_guillemets(n(t)))
        if m_ and t not in montre_page:
            probs['B'].append('%s : ancien texte de la commission dans la consigne (« %s ») (commission-paiement-en-ligne.md l. 22 à '
                              'l. 24)' % (ident, m_.group(0)))
    for t in a_montrer:
        t_ = n(t)
        if panneau:
            m_ = PLACE_PANNEAU.search(t_)
            if m_:
                probs['B'].append('%s : la place dans le panneau d’un établissement (« %s »), que place-des-documents.md l. 18 et l. 22 '
                                  'excluent : seul le refus, sans chiffre' % (ident, m_.group(0)))
        m_ = PLACE_NEGATIVE.search(t_)
        if m_:
            probs['B'].append('%s : place négative « %s » (place-des-documents.md l. 22 : jamais un nombre négatif)' % (ident, m_.group(0)))
        if LR in compte and LR_PLACE.search(t_):
            probs['B'].append('%s : « 1 Go compris » pour Logistique Rivage, dont le forfait propre comprend 5 Go (questions.md Q67)' % ident)
        if LR in compte and TEXTES_COMMISSION.search(t_):
            probs['B'].append('%s : commission montrée à Logistique Rivage, dont le forfait propre la met à 0 € (questions.md Q37)' % ident)
        for m_ in PLAFOND_TXT.finditer(t_):
            if int(m_.group(1)) not in plafonds_permis(calcul):
                probs['B'].append('%s : « %s » : le plafond de la règle est %s € HT (abonnements-formules.md l. 54)' % (
                    ident, m_.group(0), ', '.join(str(x) for x in sorted(plafonds_permis(calcul)))))
        m_ = NOMBRES_AVANT.search(t_)
        if m_:
            probs['B'].append('%s : nombre de factures d’avant la carte « %s » (abonnements-formules.md l. 33 : 480 en plus, 500 par mois) : '
                              '« %s »' % (ident, m_.group(0), t_[max(0, m_.start() - 40):m_.end() + 30].strip()))
        if HT_SOC in compte or HT_PAGE.search(chemin):
            m_ = HT_MOIS.search(t_)
            if m_:
                probs['B'].append('%s : société payée à l’année, factures comptées au mois (« %s ») : elles se comptent sur l’année payée '
                                  '(abonnements-formules.md l. 48)' % (ident, m_.group(0)))
            for m_ in HT_ANNEE.finditer(t_):
                nb_ = int(next(g for g in m_.groups() if g))
                if nb_ not in ANNEE_HT_PERMIS:
                    probs['B'].append('%s : nombre de l’année %d, ni %s (abonnements-formules.md l. 48 ; cas HT-FACTURES-ANNEE)' % (
                        ident, nb_, ' ni '.join(str(x) for x in sorted(ANNEE_HT_PERMIS))))
        for rx_, lieu_, pourquoi in GLISSEES:
            if (lieu_ is None or lieu_.search(chemin)) and rx_.search(t_):
                probs['B'].append('%s : citation glissée à montrer : %s' % (ident, pourquoi))
    if FICHE_EDITEUR.search(chemin):
        for t in montre_page:
            t_ = n(t)
            if montants(t_) or EUROS_ENTIERS.search(t_) or re.search(r'[\d,]+ ?[MG]o utilisés', t_):
                probs['B'].append('%s : montant ou place utilisée sur la fiche d’une société vue par l’éditeur (« %s »), que '
                                  'administration-de-l-editeur.md l. 97 exclut' % (ident, t[:80]))


def tour2_bande_b(ident, chemin, s, bdisp):
    """Bande d'une page pas encore dessinée : chaque citation glissée et chaque 490 ou 510 doivent être dans bande_doit_disparaitre."""
    bd_ = [n(x) for x in bdisp if x]
    for li in lignes_bande(s):
        li_ = n(li)
        for rx_, lieu_, pourquoi in [(NOMBRES_AVANT, None, 'nombre de factures d’avant la carte (abonnements-formules.md l. 33)')] + GLISSEES:
            if lieu_ is not None and not lieu_.search(chemin):
                continue
            for m_ in rx_.finditer(li_):
                if not any(0 <= li_.find(t_) <= m_.start() and li_.find(t_) + len(t_) >= m_.end() for t_ in bd_):
                    probs['B'].append('%s : bande, « %s » : %s, que l’entrée ne remplace pas (bande_doit_disparaitre)' % (
                        ident, li_[max(0, m_.start() - 40):m_.end() + 30].strip(), pourquoi))


def tour2_c(ident, chemin, compte, s, v, nouveaux_montants, doit_manquer, panneau):
    """Page ou écran dessiné."""
    m_ = ANCIENNE_COMMISSION.search(v)
    if m_:
        probs['C'].append('%s : ancien texte de la commission à l’écran (« %s ») (commission-paiement-en-ligne.md l. 22 à l. 24)' % (ident, m_.group(0)))
    if panneau:
        m_ = PLACE_PANNEAU.search(v)
        if m_:
            probs['C'].append('%s : la place dans le panneau d’un établissement (« %s »)' % (ident, m_.group(0)))
    for t in doit_manquer:
        if n(t) in v:
            probs['C'].append('%s : « %s » est sur l’écran, qui ne doit pas le montrer' % (ident, t))
    m_ = PLACE_NEGATIVE.search(v)
    if m_:
        probs['C'].append('%s : place négative « %s »' % (ident, m_.group(0)))
    if LR in compte and LR_PLACE.search(v):
        probs['C'].append('%s : « 1 Go compris » à l’écran de Logistique Rivage (5 Go : questions.md Q67)' % ident)
    if LR in compte and BULLE_PRIX.findall(html_entier(s)):
        probs['C'].append('%s : bulle de la commission à un prix, sur une page de Logistique Rivage (0 € : questions.md Q37)' % ident)
    m_ = NOMBRES_AVANT.search(v) or NOMBRES_AVANT.search(texte_bande(s))
    if m_:
        probs['C'].append('%s : nombre de factures d’avant la carte « %s » (abonnements-formules.md l. 33)' % (ident, m_.group(0)))
    if FICHE_EDITEUR.search(chemin) and nouveaux_montants:
        probs['C'].append('%s : montant nouveau sur la fiche d’une société vue par l’éditeur (%s ; administration-de-l-editeur.md '
                          'l. 97)' % (ident, ', '.join(sorted(nouveaux_montants))))
    for m_ in PLAFOND_TXT.finditer(v):
        if PRIX_LUS and int(m_.group(1)) not in plafonds_permis(['ME-PRIX-FICTIF']):
            probs['C'].append('%s : « %s » à l’écran (abonnements-formules.md l. 54)' % (ident, m_.group(0)))
    bt = texte_bande(s)
    for rx_, lieu_, pourquoi in GLISSEES:
        if (lieu_ is None or lieu_.search(chemin)) and rx_.search(bt):
            probs['C'].append('%s : citation glissée dans la bande : %s' % (ident, pourquoi))


ANNEE_HT_PERMIS = ANNEE_HT if PRIX_LUS else {240, 305}

for lot, e in ENTREES:
    ident = e['id']
    c = e['chemin']
    index = c.endswith('/index.html')
    if not existe(c):
        probs['B'].append('%s : page à corriger absente %s' % (ident, c))
        continue
    p = chemin_page(c)
    s = lire(p)
    for fg in e.get('figees', []):
        garde(fg, ident)
    textes = json.dumps({k: e.get(k) for k in ('raison', 'ce_qui_change', 'ligne_changee_proposee', 'bande_doit_disparaitre', 'who')},
                        ensure_ascii=False)
    questions_citees(textes, ident)
    raison = e.get('raison', '')
    for t_ in [x['texte'] for x in e.get('bande_doit_disparaitre', [])]:
        raison = raison.replace('« %s »' % t_, '« … »')
    if not regles_de(raison):
        probs['B'].append('%s : la raison ne cite aucune règle' % ident)
    citations(raison, ident, 'B')
    anciens = [x['texte'] for x in e.get('bande_doit_disparaitre', [])]
    consignes_bande = []
    for y in e.get('bande_doit_disparaitre', []):
        cons = y.get('consigne', '')
        if cons.startswith('citation morte'):
            # une consigne de citation morte nomme les citations mortes de la ligne : seule la citation juste, après « par », se lit
            m_ = re.search(r'par « (.+) » \(questions\.md', cons)
            if not m_:
                probs['B'].append('%s : consigne de citation morte sans la citation juste : « %s »' % (ident, cons[:90]))
                continue
            if not mortes_de_la_ligne(n(y['texte'])):
                probs['B'].append('%s : « %s » donnée comme citation morte, mais vivante au commit %s' % (ident, y['texte'], COMMIT))
            consignes_bande.append(m_.group(1))
        else:
            consignes_bande.append(cons)
    for x in e.get('ce_qui_change', []) + consignes_bande:
        for t_ in anciens:
            x = x.replace('« %s »' % t_, '« … »')
        citations(x, ident, 'B')
    for li in e.get('ligne_changee_proposee', []):
        if not li.startswith('Changé · '):
            probs['B'].append('%s : ligne proposée qui ne commence pas par « Changé · »' % ident)
        if MOIMEME in li or NEUF in li:
            probs['B'].append('%s : ligne proposée qui nomme un ancien texte' % ident)
        if not regles_de(li) & regles_de(raison):
            probs['B'].append('%s : ligne proposée qui ne cite aucune règle de la raison : %s' % (ident, li[:90]))
        citations(li, ident, 'B')
    if not index and not e.get('ligne_changee_proposee'):
        probs['B'].append('%s : aucune ligne « Changé » proposée' % ident)
    cc = e.get('consigne_de_la_carte')
    if cc:
        m_ = re.fullmatch(r'travail/carte/consignes-ecrans\.md l\. (\d+)', cc.get('source', ''))
        if not m_ or int(m_.group(1)) > len(carte_lignes) or n(cc.get('texte_de_la_carte', ''))[:40] not in n(carte_lignes[int(m_.group(1)) - 1]):
            probs['B'].append('%s : consigne de la carte introuvable à %s' % (ident, cc.get('source')))
    cible = e.get('menu_cible')
    if cible and not caisse_en_tete(cible):
        probs['B'].append('%s : le menu cible n’a pas « Caisse » en tête de « Ventes »' % ident)
    disp = [x['texte'] for x in e.get('doit_disparaitre', [])]
    app = [x['texte'] for x in e.get('doit_apparaitre', [])]
    req = [x['texte'] if isinstance(x, dict) else x for x in e.get('html_doit_contenir', [])]
    cibles_txt = ' | '.join(n(t) for t in app + req + (cible or []))
    for t in disp:
        if n(t) in cibles_txt:
            probs['B'].append('%s : « %s » doit disparaître, mais un texte qui doit apparaître le contient' % (ident, t))
    for t in app + req:
        if n(t).startswith('Chaque paiement réussi') or n(t).startswith('Aucune commission') or n(t).startswith("J'accepte que Stripe"):
            if n(t) not in TEXTES_CONNUS:
                probs['B'].append('%s : texte de la commission qui n’est pas celui de la règle : « %s »' % (ident, t[:80]))
    consignes_b(ident, c, e.get('who', ''), app + req + [x['texte'] for x in e.get('bande_doit_apparaitre', [])]
                + list(e.get('ligne_changee_proposee', [])) + list(cible or []), list(e.get('ce_qui_change', [])))
    tour2_b(ident, c, e.get('who', ''), app + req + [x['texte'] for x in e.get('bande_doit_apparaitre', [])]
            + list(e.get('ligne_changee_proposee', [])), e.get('calcul') or [], panneau_de(s), app + req)
    if not dessinee(lot, e):
        tour2_bande_b(ident, c, s, [x['texte'] for x in e.get('bande_doit_disparaitre', [])])
    if not dessinee(lot, e):
        v = visible(s)
        bt = texte_bande(s)
        for x in disp:
            if n(x) not in v:
                probs['B'].append('%s : consigne fausse, « %s » n’est pas sur %s' % (ident, x, c))
        for x in app:
            if n(x) in v:
                probs['B'].append('%s : consigne fausse, « %s » est déjà sur %s' % (ident, x, c))
        ms = menus(s)
        if cible:
            if not ms:
                probs['B'].append('%s : menu cible donné, mais la page n’a pas de menu' % ident)
            for m in ms:
                if m != e.get('menu_avant'):
                    probs['B'].append('%s : le menu de la page n’est plus menu_avant (consigne à refaire)' % ident)
                if m == cible:
                    probs['B'].append('%s : le menu de la page est déjà le menu cible' % ident)
        elif e.get('who', '').startswith('Propriétaire'):
            for m in ms:
                if not caisse_en_tete(m):
                    probs['B'].append('%s : menu du propriétaire sans « Caisse » en tête de « Ventes », sans menu cible' % ident)
        for x in e.get('bande_doit_disparaitre', []):
            if n(x['texte']) not in bt:
                probs['B'].append('%s : « %s » n’est pas dans la bande' % (ident, x['texte']))
        for x in e.get('bande_doit_apparaitre', []):
            if n(x['texte']) in bt:
                probs['B'].append('%s : « %s » est déjà dans la bande' % (ident, x['texte']))
        if not index:
            bdisp_n = [n(x['texte']) for x in e.get('bande_doit_disparaitre', [])]
            for li in lignes_bande(s):
                li_ = n(li)
                for debut, fin, cite in mortes_de_la_ligne(li_):
                    if not any(0 <= li_.find(t_) <= debut and li_.find(t_) + len(t_) >= fin for t_ in bdisp_n if t_):
                        probs['B'].append('%s : citation morte « %s » de la bande, que l’entrée ne remplace pas (bande_doit_disparaitre)'
                                          % (ident, cite))
        for t in req:
            if n(t) in html_entier(s):
                probs['B'].append('%s : « %s » est déjà dans le HTML' % (ident, t))
        if e.get('bande_a_creer') and BANDE.search(s):
            probs['B'].append('%s : « bande à créer », mais la page a une bande' % ident)
        for x in mentions(s, e):
            probs['B'].append('%s : texte à changer sans consigne, %s' % (ident, x))
        notees[c] = empreinte(p)
        a_dessiner.append('%s %s (copie avant absente : %s)' % (ident, c, avant_de(lot, e)[len(AVANT):]))
        continue
    # ------------------------------------------------------------------ C. la page est dessinée
    dessinees['C'] += 1
    sa = lire(avant_de(lot, e))
    va, v = visible(sa), visible(s)
    bt = texte_bande(s)
    for x in disp:
        if n(x) not in va:
            probs['B'].append('%s : consigne fausse, « %s » n’était pas sur la copie avant' % (ident, x))
        if n(x) in v:
            probs['C'].append('%s : « %s » est encore sur la page' % (ident, x))
    for x in app:
        if n(x) not in v:
            probs['C'].append('%s : « %s » n’est pas sur la page' % (ident, x))
    for m in sorted(montants(v) - montants(va) - PERMIS_DE[ident]):
        probs['A'].append('%s : montant %s nouveau sur la page, ni d’un de ses cas (%s) ni des règles' % (
            ident, m, ', '.join(e.get('calcul') or []) or 'aucun'))
    if sa == s:
        probs['C'].append('%s : page identique à sa copie avant' % ident)
    if MOIMEME in html_entier(s):
        probs['C'].append('%s : « %s » reste dans le HTML de la page (texte, bande ou attribut)' % (ident, MOIMEME))
    if NEUF in v:
        probs['C'].append('%s : « %s » reste à l’écran' % (ident, NEUF))
    for m_ in ANCIENNE_FORMULE.finditer(v):
        probs['C'].append('%s : ancien nom de formule à l’écran : « %s » (le forfait et les fonctions, abonnements-formules.md l. 19)'
                          % (ident, m_.group(0)))
    for x in ppl_vendu(s):
        probs['C'].append('%s : %s' % (ident, x))
    bulle_juste(s, ident, 'C')
    tour2_c(ident, c, e.get('who', ''), s, v, montants(v) - montants(va), [], panneau_de(sa))
    ms = menus(s)
    if cible:
        if not ms:
            probs['C'].append('%s : la page n’a plus de menu' % ident)
        for m in ms:
            if m != [n(x) for x in cible]:
                en_trop = [x for x in m if x not in cible]
                manquent = [x for x in cible if x not in m]
                probs['C'].append('%s : menu différent du menu cible (en trop : %s ; manquent : %s%s)' % (
                    ident, ', '.join(en_trop) or '—', ', '.join(manquent) or '—', '' if en_trop or manquent else ' ; ordre différent'))
    if e.get('who', '').startswith('Propriétaire'):
        for m in ms:
            if not caisse_en_tete(m):
                probs['C'].append('%s : « Caisse » n’est pas en tête de « Ventes » dans le menu du propriétaire' % ident)
    if RE_RETIRE:
        for m_ in RE_RETIRE.finditer(s):
            probs['C'].append('%s : lien vers la page retirée %s' % (ident, m_.group(1)))
    for t in req:
        if n(t) not in html_entier(s):
            probs['C'].append('%s : « %s » absent du HTML' % (ident, t))
    if index:
        continue
    for x in e.get('bande_doit_disparaitre', []):
        if n(x['texte']) in bt:
            probs['C'].append('%s : « %s » est encore dans la bande' % (ident, x['texte']))
    for x in e.get('bande_doit_apparaitre', []):
        if n(x['texte']) not in bt:
            probs['C'].append('%s : « %s » n’est pas dans la bande' % (ident, x['texte']))
    m = BANDE.search(s)
    if not m:
        probs['C'].append('%s : pas de bande <aside class="annotation">' % ident)
    else:
        citations(tx(m.group(0)), ident, 'C')
        ma = BANDE.search(sa)
        if len(re.findall(r'>\s*Changé\s*<', m.group(0))) <= len(re.findall(r'>\s*Changé\s*<', ma.group(0) if ma else '')):
            probs['C'].append('%s : la bande n’a pas de nouvelle ligne « Changé »' % ident)
        attendues = regles_de(raison)
        if attendues and not attendues & regles_de(tx(m.group(0))):
            probs['C'].append('%s : la bande ne cite aucune des règles de son entrée (%s)' % (ident, raison[:120]))
    dessinees['E'] += 1
    ECRANS_A_CONTROLER.append((e['page'], p, s, lot))

# ---------------------------------------------------------------------------------------------- B, C. écrans nouveaux
ids_vus = {}
chemins_ecrans = {}
for lot, x in ECRANS:
    ident = '%s %s' % (lot, x.get('id'))
    for k in ('lot', 'id', 'chemin', 'nom', 'depart', 'page_de_depart', 'compte', 'modele', 'regle', 'calcul', 'etats', 'doit_apparaitre',
              'lien_maquette_cliquable'):
        if k not in x:
            probs['B'].append('%s : champ « %s » absent de l’écran nouveau' % (ident, k))
    if x.get('lot') != lot:
        probs['B'].append('%s : écran nouveau marqué du lot « %s »' % (ident, x.get('lot')))
    if x.get('id') in ids_vus:
        probs['B'].append('%s : identifiant déjà pris dans %s' % (ident, ids_vus[x.get('id')]))
    ids_vus[x.get('id')] = lot
    c = x.get('chemin', '')
    if c in chemins_ecrans:
        probs['B'].append('%s : chemin déjà pris par %s' % (ident, chemins_ecrans[c]))
    chemins_ecrans[c] = ident
    if not re.fullmatch(r'images-module-[\w-]+/[\w.-]+\.html', c) or os.path.basename(c).startswith('depart-'):
        probs['B'].append('%s : chemin « %s » qui n’est pas une page d’un module' % (ident, c))
    et = x.get('etats', {})
    for k in ('rempli', 'vide', 'refus'):
        if not str(et.get(k, '')).strip():
            probs['B'].append('%s : état « %s » absent' % (ident, k))
    if not existe(x.get('modele', '')):
        probs['B'].append('%s : modèle absent %s' % (ident, x.get('modele')))
    dep = x.get('page_de_depart')
    if dep and not existe(dep):
        probs['B'].append('%s : page de départ absente %s' % (ident, dep))
    if dep and dep not in str(x.get('depart', '')) and os.path.basename(dep) != 'images-module-%s-%s' % tuple(
            (re.search(r'images-module-([0-9a-z]+)/([\w.-]+\.html)', str(x.get('depart', ''))) or re.match('(.)(.)', '--')).groups()):
        probs['B'].append('%s : page de départ %s qui n’est ni celle de « depart » ni sa copie vivante' % (ident, dep))
    if not dep and not x.get('lien_maquette_cliquable'):
        probs['B'].append('%s : ni page de départ ni raison de l’absence de lien' % ident)
    if re.search(r'[Cc]abinet|expert-comptable', str(x.get('compte', ''))):
        probs['B'].append('%s : écran vu par un cabinet ou l’expert-comptable déclaré (vague C)' % ident)
    if not regles_de(str(x.get('regle', ''))):
        probs['B'].append('%s : l’écran nouveau ne cite aucune règle' % ident)
    citations(str(x.get('regle', '')), ident, 'B')
    citations(json.dumps(et, ensure_ascii=False), ident, 'B')
    questions_citees(json.dumps(x, ensure_ascii=False), ident)
    for t in x.get('doit_apparaitre', []):
        if n(t).startswith('Chaque paiement réussi') or n(t).startswith('Aucune commission') or n(t).startswith("J'accepte que Stripe"):
            if n(t) not in TEXTES_CONNUS:
                probs['B'].append('%s : texte de la commission qui n’est pas celui de la règle : « %s »' % (ident, t[:80]))
    consignes_b(ident, c, str(x.get('compte', '')), list(x.get('doit_apparaitre', [])) + [str(v_) for v_ in et.values()], [])
    modele_s = lire(chemin_page(x['modele'])) if existe(x.get('modele', '')) else ''
    if x.get('espace') not in (None, 'panneau', 'societe'):
        probs['B'].append('%s : espace « %s », ni « panneau » ni « societe »' % (ident, x.get('espace')))
    panneau_x = x.get('espace') == 'panneau' or (x.get('espace') is None and bool(modele_s) and panneau_de(modele_s))
    tour2_b(ident, c, str(x.get('compte', '')), list(x.get('doit_apparaitre', [])) + [str(v_) for v_ in et.values()],
            x.get('calcul') or [], panneau_x, list(x.get('doit_apparaitre', [])))
    if x.get('espace') == 'panneau':
        manque_ = [t for t in ('Il reste', 'Ajouter « Stockage »') if t not in x.get('doit_manquer', [])]
        if manque_:
            probs['B'].append('%s : écran du panneau d’un établissement sans « doit_manquer » de %s (place-des-documents.md l. 18)' % (
                ident, ', '.join('« %s »' % t for t in manque_)))
    for t in x.get('doit_manquer', []):
        if any(n(t) in n(a_) for a_ in x.get('doit_apparaitre', [])):
            probs['B'].append('%s : « %s » doit manquer, mais un texte qui doit apparaître le contient' % (ident, t))
    if 'administration-de-l-editeur.md l. 91' in str(x.get('regle', '')):
        for t in TEXTES_L91:
            if t not in x.get('doit_apparaitre', []):
                probs['B'].append('%s : cite administration-de-l-editeur.md l. 91 sans faire montrer « %s »' % (ident, t))
    if c in vues or c in RETIRES:
        probs['B'].append('%s : le chemin de l’écran nouveau est déjà une page des lots' % ident)
    if not existe(c):
        a_dessiner.append('%s %s (écran nouveau : %s)' % (ident, c, x.get('nom', '')))
        continue
    dessinees['C'] += 1
    s = lire(chemin_page(c))
    v = visible(s)
    for t in x.get('doit_apparaitre', []):
        if n(t) not in v:
            probs['C'].append('%s : « %s » n’est pas sur l’écran nouveau' % (ident, t))
    modele = lire(chemin_page(x['modele'])) if existe(x.get('modele', '')) else ''
    for m in sorted(montants(v) - montants(visible(modele)) - PERMIS_DE[ident]):
        probs['A'].append('%s : montant %s sur l’écran nouveau, ni d’un de ses cas, ni des règles, ni de son modèle' % (ident, m))
    if MOIMEME in html_entier(s):
        probs['C'].append('%s : « %s » dans le HTML de l’écran nouveau' % (ident, MOIMEME))
    if NEUF in v:
        probs['C'].append('%s : « %s » à l’écran' % (ident, NEUF))
    mf = ANCIENNE_FORMULE.search(v)
    if mf:
        probs['C'].append('%s : ancien nom de formule à l’écran : « %s » (le forfait et les fonctions, abonnements-formules.md l. 19)'
                          % (ident, mf.group(0)))
    for y in ppl_vendu(s):
        probs['C'].append('%s : %s' % (ident, y))
    bulle_juste(s, ident, 'C')
    tour2_c(ident, c, str(x.get('compte', '')), s, v, montants(v) - montants(visible(modele)), x.get('doit_manquer', []), panneau_x)
    if str(x.get('compte', '')).startswith('Propriétaire'):
        for m in menus(s):
            if not caisse_en_tete(m):
                probs['C'].append('%s : « Caisse » n’est pas en tête de « Ventes » dans le menu du propriétaire' % ident)
    if RE_RETIRE:
        for m_ in RE_RETIRE.finditer(s):
            probs['C'].append('%s : lien vers la page retirée %s' % (ident, m_.group(1)))
    m = BANDE.search(s)
    if not m:
        probs['C'].append('%s : pas de bande <aside class="annotation">' % ident)
    else:
        citations(tx(m.group(0)), ident, 'C')
        if not regles_de(str(x.get('regle', ''))) & regles_de(tx(m.group(0))):
            probs['C'].append('%s : la bande ne cite pas la règle de l’écran (%s)' % (ident, x.get('regle')))
        premiere = (lignes_bande(s) or [''])[0]
        if not premiere.startswith('Nouvel écran'):
            probs['C'].append('%s : la bande ne commence pas par la ligne « Nouvel écran » (consignes-w20.md l. 48)' % ident)
    if modele and n(s) == n(modele):
        probs['C'].append('%s : écran nouveau identique à son modèle %s' % (ident, x.get('modele')))
    dessinees['E'] += 1
    ECRANS_A_CONTROLER.append((os.path.basename(c)[:-5], chemin_page(c), s, lot))

fusion = dict(anciennes)
for k_, v_ in notees.items():
    fusion.setdefault(k_, v_)
json.dump(fusion, open(EMPREINTES, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# ---------------------------------------------------------------------------------------------- E. écrans et captures
SANS_RAPPORT = set()


def rapport_de(lot):
    try:
        return json.load(open(RAPPORTS + 'ECH-%s/rapport-cumule.json' % lot, encoding='utf-8'))
    except (OSError, ValueError):
        if lot not in SANS_RAPPORT:
            SANS_RAPPORT.add(lot)
            probs['E'].append('%s : page dessinée, mais dessin-1d/ECH-%s/rapport-cumule.json absent ou illisible' % (lot, lot))
        return {}


def controle_ecran(nom, chemin, s, rap):
    hors = BANDE.sub('', s)
    for c in MARQ.findall(hors):
        if MAUV & set(c.split()):
            probs['E'].append('%s : marque de travail à l’écran : class="%s"' % (nom, c))
            break
    if re.search(r'data-etiquette="(Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)"', hors):
        probs['E'].append('%s : étiquette de travail (data-etiquette) à l’écran' % nom)
    vis = visible(s)
    if re.search(r'\bmagasins?\b', vis, re.I):
        probs['E'].append('%s : le mot « magasin » à l’écran' % nom)
    if re.search(r'\.md\b|\(Q\d+(\.\d+)*\)|\bQW?\d+-\d+\b', vis):
        probs['E'].append('%s : citation de règle ou de question à l’écran (hors de la bande)' % nom)
    for v_ in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = os.path.join(os.path.dirname(chemin), '%s-%s.webp' % (nom, v_))
        if not os.path.isfile(im):
            probs['E'].append('%s : image absente %s' % (nom, v_))
        elif os.path.getmtime(im) + 2 < os.path.getmtime(chemin):
            probs['E'].append('%s : image %s plus vieille que la page (recapturer)' % (nom, v_))
    for a in rap.get(nom, []):
        if re.search(r'contraste|trop haute', a, re.I) or (re.search(r'défilement de côté|hors de l.écran', a, re.I) and re.match(r'\[(light|dark) 1280\]', a)):
            probs['E'].append('%s : alerte %s' % (nom, a[:160]))


for nom, chemin, s, lot in ECRANS_A_CONTROLER:
    controle_ecran(nom, chemin, s, rapport_de(lot))

# ---------------------------------------------------------------------------------------------- B. pages hors des lots qui lient la page retirée
dans_lots = {e['chemin'] for _, e in ENTREES} | set(chemins_ecrans)
retires_set = set(RETIRES)
docs_nommes = {}
for lot, r_ in RETRAITS:
    for dn in r_.get('documents_qui_la_nomment', []):
        docs_nommes[dn['document']] = (lot, r_['chemin'], dn)
if RE_RETIRE:
    for racine, _, fichiers in os.walk(EC):
        for f in fichiers:
            if not f.endswith('.html') or f.startswith('depart-'):
                continue
            c = os.path.relpath(os.path.join(racine, f), EC)
            if c in dans_lots or c in retires_set or c in docs_nommes:
                continue
            s = lire(chemin_page(c))
            for m_ in RE_RETIRE.finditer(s):
                probs['B'].append('%s : lien vers la page retirée %s, hors de tout lot' % (c, m_.group(1)))
for doc, (lot, c, dn) in docs_nommes.items():
    if doc.endswith('.html') and doc not in dans_lots:
        probs['B'].append('%s : document html qui lie la page retirée %s, hors des lots (son lien s’ôte dans une entrée)' % (doc, c))

# ---------------------------------------------------------------------------------------------- B. liens de la maquette cliquable
try:
    liens = json.load(open(LIENS, encoding='utf-8'))
except (OSError, ValueError) as e:
    liens = []
    probs['B'].append('lots/WB-liens.json illisible : %s' % e)
cles_retirees = set()
fichier_de_cle = {}
CLE_DE_FICHIER = {}
for f in sorted(os.listdir(MOTEUR + 'parties')):
    sf = MOTEUR + 'parties/%s/sources.json' % f
    if os.path.isfile(sf):
        for page, fichier in json.load(open(sf, encoding='utf-8')).items():
            rel_ = fichier[len(EC):] if fichier.startswith(EC) else fichier
            CLE_DE_FICHIER[rel_] = '%s:%s' % (f, page)
            if rel_ in retires_set:
                cles_retirees.add('%s:%s' % (f, page))
                fichier_de_cle['%s:%s' % (f, page)] = rel_


def cle_nouvelle(chemin):
    """Clé « partie:page » d'un écran nouveau dans la maquette cliquable, sur le modèle des pages intégrées :
    images-module-1d/images-module-XX-NOM.html et images-module-XX/NOM.html deviennent XX:NOM."""
    m_ = re.fullmatch(r'images-module-1d/images-module-([0-9a-z]+)-(.+)\.html', chemin) or re.fullmatch(r'images-module-([0-9a-z]+)/(.+)\.html', chemin)
    return '%s:%s' % (m_.group(1), m_.group(2)) if m_ else None


def pages_partie(p):
    fi = MOTEUR + 'parties/%s/inventaire.json' % p
    if not os.path.isfile(fi):
        return set()
    return {x['page'] for x in json.load(open(fi, encoding='utf-8'))['pages']}


cles_nouvelles = {cle_nouvelle(c): (lot_id, c) for c, lot_id in chemins_ecrans.items() if cle_nouvelle(c)}
for k_, (lot_id, c_) in sorted(cles_nouvelles.items()):
    p_, pg_ = k_.split(':', 1)
    if pg_ in pages_partie(p_) and CLE_DE_FICHIER.get(c_) != k_:
        probs['B'].append('%s : la clé %s de l’écran nouveau est déjà celle d’une autre page de la maquette cliquable' % (lot_id, k_))
couverts = set()
cibles_liees = set()
if not isinstance(liens, list):
    probs['B'].append('lots/WB-liens.json : ce n’est pas une liste')
    liens = []
for l_ in liens:
    if not isinstance(l_, dict) or not all(k in l_ for k in ('page', 'libelle', 'cible')):
        probs['B'].append('WB-liens : entrée sans page, libelle et cible : %s' % str(l_)[:100])
        continue
    if not re.fullmatch(r'[\w.-]+:[\w.-]+', l_['cible']):
        probs['B'].append('WB-liens : cible « %s » qui n’est pas « <partie>:<page> »' % l_['cible'])
        continue
    if l_['cible'] in cles_retirees:
        probs['B'].append('WB-liens : %s mène à une page retirée (%s)' % (l_['page'], l_['cible']))
    p2, pg2 = l_['cible'].split(':')
    if l_['cible'] in cles_nouvelles:
        cibles_liees.add(l_['cible'])
        lot_id, c_ = cles_nouvelles[l_['cible']]
        if existe(c_):
            dessinees['D'] += 1
            depart_ = [f_ for f_, k2 in CLE_DE_FICHIER.items() if k2 == '%s:%s' % (l_.get('partie'), l_['page'])]
            if not depart_ or not existe(depart_[0]):
                probs['D'].append('%s : écran nouveau dessiné, mais la page de départ de son lien (%s:%s) n’est plus dans la maquette' % (
                    lot_id, l_.get('partie'), l_['page']))
        a_relier.append('WB-liens : %s « %s » → %s (écran nouveau %s ; index à relire sur la page dessinée)' % (
            l_['page'], l_['libelle'], l_['cible'], lot_id))
    elif pg2 not in pages_partie(p2):
        probs['B'].append('WB-liens : cible %s absente de la maquette cliquable et des écrans nouveaux' % l_['cible'])
    else:
        a_relier.append('WB-liens : %s « %s » → %s (décision à changer : %s ; index %s à relire)' % (
            l_['page'], l_['libelle'], l_['cible'], l_.get('decision_a_changer', '—'), l_.get('index_avant_dessin')))
    if l_.get('partie') and l_['page'] not in pages_partie(l_['partie']) and '%s:%s' % (l_['partie'], l_['page']) not in cles_nouvelles:
        probs['B'].append('WB-liens : page de départ %s:%s absente de la maquette cliquable' % (l_['partie'], l_['page']))
    couverts.add((l_.get('partie'), l_['page'], l_.get('index_avant_dessin')))
for k_, (lot_id, c_) in sorted(cles_nouvelles.items()):
    x_ = [x for l, x in ECRANS if '%s %s' % (l, x.get('id')) == lot_id]
    dep = (x_[0].get('page_de_depart') or '') if x_ else ''
    if dep in CLE_DE_FICHIER and k_ not in cibles_liees:
        probs['B'].append('%s : écran nouveau sans lien dans WB-liens.json depuis sa page de départ (%s)' % (lot_id, CLE_DE_FICHIER[dep]))
    elif dep not in CLE_DE_FICHIER and not str(x_[0].get('lien_maquette_cliquable', '') if x_ else ''):
        probs['B'].append('%s : page de départ hors de la maquette cliquable, sans raison écrite (lien_maquette_cliquable)' % lot_id)
    for l_ in liens:
        if isinstance(l_, dict) and l_.get('cible') == k_ and dep in CLE_DE_FICHIER and '%s:%s' % (l_.get('partie'), l_.get('page')) != CLE_DE_FICHIER[dep]:
            probs['B'].append('%s : lien de WB-liens.json depuis %s:%s, pas depuis sa page de départ %s' % (
                lot_id, l_.get('partie'), l_.get('page'), CLE_DE_FICHIER[dep]))
for d in donnees.values():
    for b_ in d.get('boutons_otes', []):
        couverts.add((b_['partie'], b_['page'], b_['index_avant']))


def cle_cible(p, c):
    if not c:
        return None
    return c.split('|')[0] if ':' in c else '%s:%s' % (p, c.split('|')[0])


parties = [f for f in sorted(os.listdir(MOTEUR + 'parties')) if os.path.isdir(MOTEUR + 'parties/' + f)]
for p in parties:
    fd = MOTEUR + 'parties/%s/decisions.json' % p
    if not os.path.isfile(fd):
        continue
    dd_ = json.load(open(fd, encoding='utf-8'))
    for x in dd_.get('elements', []):
        source = '%s:%s' % (p, x.get('page'))
        cc_ = cle_cible(p, x.get('cible_hors') or x.get('cible'))
        if source in cles_retirees:
            a_relier.append('parties/%s/decisions.json : élément #%s de la page retirée %s' % (p, x.get('index'), source))
            continue
        if cc_ in cles_retirees:
            a_relier.append('parties/%s/decisions.json : %s #%s « %s » mène encore à %s' % (p, x.get('page'), x.get('index'), x.get('libelle', ''), cc_))
            if (p, x.get('page'), x.get('index')) not in couverts:
                probs['B'].append('moteur : %s #%s « %s » mène à %s, sans cible dans WB-liens.json ni bouton ôté' % (
                    source, x.get('index'), x.get('libelle', ''), cc_))
    for x in dd_.get('regles', []):
        cc_ = cle_cible(p, x.get('cible_hors') or x.get('cible'))
        if cc_ in cles_retirees:
            a_relier.append('parties/%s/decisions.json : règle « %s » mène encore à %s' % (p, x.get('cle'), cc_))
            if not any(l_.get('partie') == p and x.get('cle', '#') in l_.get('decision_a_changer', '') for l_ in liens if isinstance(l_, dict)):
                probs['B'].append('moteur : règle « %s » de la partie %s mène à %s, sans cible dans WB-liens.json' % (x.get('cle'), p, cc_))
rel = json.load(open(MOTEUR + '_reliure.json', encoding='utf-8')).get('liens', {}) if os.path.isfile(MOTEUR + '_reliure.json') else {}
for p, pages in rel.items():
    for page, els in pages.items():
        if '%s:%s' % (p, page) in cles_retirees:
            a_relier.append('_reliure.json : liens de la page retirée %s:%s' % (p, page))
            continue
        for i, c_ in els.items():
            cc_ = cle_cible(p, c_)
            if cc_ in cles_retirees:
                a_relier.append('_reliure.json : %s:%s #%s mène encore à %s' % (p, page, i, cc_))
                if (p, page, int(i)) not in couverts:
                    probs['B'].append('moteur : _reliure %s:%s #%s mène à %s, sans cible dans WB-liens.json ni bouton ôté' % (p, page, i, cc_))
glob_ = json.load(open(MOTEUR + 'parties/_global.json', encoding='utf-8')) if os.path.isfile(MOTEUR + 'parties/_global.json') else {}
for k_ in sorted(cles_retirees):
    if k_ in glob_:
        a_relier.append('parties/_global.json : la page retirée %s y est encore' % k_)

# ---------------------------------------------------------------------------------------------- D. documents ; F. retraits
for lot, r_ in RETRAITS:
    c = r_['chemin']
    if existe(c):
        a_retirer.append('%s (%s ; encore dans la maquette ; le coordinateur la retire après le dessin de son lot)' % (c, lot))
        continue
    dessinees['D'] += 1
    nom = os.path.basename(c)[:-5]
    motif = re.compile(r'(?<![\w-])%s(?![\w-])' % re.escape(nom))
    for dn in r_.get('documents_qui_la_nomment', []):
        doc = dn['document']
        if not existe(doc):
            probs['D'].append('%s : document absent' % doc)
            continue
        t = lire(chemin_page(doc))
        if doc.endswith('.html'):
            if RE_RETIRE and RE_RETIRE.search(t):
                probs['D'].append('%s : lie encore la page retirée %s' % (doc, nom))
            continue
        for i, li in enumerate(t.split('\n'), 1):
            if motif.search(li) and 'retirée' not in li:
                probs['D'].append('%s l. %d : nomme la page retirée %s sans la dire « retirée »' % (doc, i, nom))
    for im in r_.get('images', []):
        if existe(im):
            probs['D'].append('%s : image de la page retirée encore là' % im)

# ---------------------------------------------------------------------------------------------- sortie
lignes = []
total = 0
titres = (('A', 'Montants'), ('B', 'Consignes justes avant le dessin'), ('C', 'Pages corrigées et écrans nouveaux'),
          ('D', 'Liens et documents'), ('E', 'Écrans et captures'))
for k, titre in titres:
    note = ''
    if k in dessinees and not dessinees[k] and not probs[k]:
        note = ' (pas encore dessiné)'
    lignes.append('== %s. %s : %d problème(s)%s' % (k, titre, len(probs[k]), note))
    lignes += ['   ' + x for x in probs[k]]
    total += len(probs[k])
lignes.append('== Reste à dessiner : %d page(s) et écran(s) (pas encore dessiné)' % len(a_dessiner))
lignes += ['   ' + x for x in a_dessiner]
lignes.append('== F. Reste à retirer (coordinateur) : %d page(s)' % len(a_retirer))
lignes += ['   ' + x for x in a_retirer]
lignes.append('== G. Reste à relier (maquette cliquable, après le dessin) : %d lien(s)' % len(a_relier))
lignes += ['   ' + x for x in a_relier]
total += len(a_dessiner) + len(a_retirer) + len(a_relier)
lignes.append('TOTAL : %d (dont %d à dessiner, %d à retirer et %d à relier)' % (total, len(a_dessiner), len(a_retirer), len(a_relier)))
annexe = ['', '== Annexe (hors total) : lignes de règle citées par les lots, au commit %s : %d' % (COMMIT, len(EXTRAITS))]
annexe += ['   %s : %s' % (k, v) for k, v in sorted(EXTRAITS.items())]
os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(lignes + annexe) + '\n')


def jetons_du_lot(lot):
    """Ce qui désigne une ligne du lot : identifiants d'entrée et d'écran, chemins et noms de page, variantes figées, page retirée et
    ses clés « partie:page » dans le moteur, et le nom du lot lui-même."""
    d = donnees.get(lot, {})
    j = {lot}
    for e in d.get('pages_a_corriger', []):
        j.update(x for x in (e.get('id'), e.get('chemin'), e.get('page')) if x)
        j.update(e.get('figees', []))
    for x in d.get('ecrans_nouveaux', []):
        j.update(y for y in (x.get('chemin'), os.path.basename(x.get('chemin', ''))[:-5]) if y)
    for r_ in d.get('pages_a_retirer', []):
        j.add(r_['chemin'])
        j.update(k_ for k_, c_ in fichier_de_cle.items() if c_ == r_['chemin'])
    return j


def du_lot(ligne, jetons):
    return any(re.search(r'(?<![\w./:-])%s(?![\w-])' % re.escape(x), ligne) for x in jetons)


if LOT_AFFICHE is None:
    print('\n'.join(l_ for l_ in lignes if l_.startswith('==') or l_.startswith('TOTAL')))
else:
    a_moi = jetons_du_lot(LOT_AFFICHE)
    autres = set().union(*(jetons_du_lot(x) for x in LOTS))
    sans_lot = []
    sortie_lot = ['(lot %s seul ; fichier complet : %s)' % (LOT_AFFICHE, SORTIE)]
    for l_ in lignes:
        if l_.startswith('==') or l_.startswith('TOTAL'):
            sortie_lot.append(l_)
        elif du_lot(l_, a_moi):
            sortie_lot.append(l_)
        elif not du_lot(l_, autres):
            sans_lot.append(l_)
    sortie_lot.append('== Lignes qui ne sont d’aucun lot : %d' % len(sans_lot))
    sortie_lot += sans_lot
    print('\n'.join(sortie_lot))
sys.exit(1 if total else 0)
