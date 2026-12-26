"""Écrit lots/W27a.json … lots/W27i.json : écrans nouveaux et pages à corriger du lot W27 (caisse au comptoir en option).
Chaque page à corriger est vérifiée sur la page actuelle : ce qui doit disparaître y est, ce qui doit apparaître n'y est pas."""
import json, os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from communs import EC, W, vivantes, qui, present
from norm import lire, n
M = json.load(open(os.path.join(os.path.dirname(__file__), 'montants.json'), encoding='utf-8'))
ETUDE = json.load(open(W + 'travail/W27/etude-ecrans.json', encoding='utf-8'))
EX = ETUDE['existants']
AVERT = []
LOTS = {}
PRIX = "20,00 € HT par mois"
R_OPT = "caisse-et-clotures.md l. 122 (caisse au comptoir en option, désactivée à la création) ; abonnements-formules.md l. 54 (20 € HT par mois et par établissement dont la caisse est active, au jour près, TVA du territoire, aucune comprise)"
R_PROP = "caisse-et-clotures.md l. 126 (case non cochée par établissement à la validation, « Activer la caisse ») et l. 128 (le propriétaire seul, gardes d'une option)"
R_AFAIRE = "caisse-et-clotures.md l. 127 (« [Établissement] vend-il au comptoir ? Sa caisse coûte [prix] HT par mois. », « Activer la caisse », « Pas de caisse ici » ; l'administrateur sans bouton)"
R_DESACT = "caisse-et-clotures.md l. 129 (désactivation à la fin du jour, après la clôture du jour, jamais refusée, annulable, jour compté)"
R_SANS = "caisse-et-clotures.md l. 123 (sans caisse active, la caisse sécurisée reste : « Registre sécurisé », « Clôtures ») et l. 132 (aucun ticket, clôture d'elle-même à minuit, espèces « Hors des caisses »)"
R_FERM = "caisse-et-clotures.md l. 131 (pendant la fermeture, la caisse garde son état, aucun jour compté)"
R_ECR = "abonnements-formules.md l. 55 (rangée « Caisses au comptoir » de « Changer votre formule et vos options » ; premières étapes et « Vérification » : le prix seul)"
R_INUT = "abonnements-formules.md l. 56 (aucune formule ne se bloque ; ligne grisée avec sa raison ; formule proposée sans elle ; fenêtre « Garder la [formule proposée] » / « Choisir la [formule] »)"
R_JOUR = "abonnements.md (jour compté, au jour près) ; abonnements-formules.md l. 54 (comptée par jour comme un établissement en plus)"
def lot(nom, objet, apres=None):
    LOTS[nom] = {'lot': nom, 'objet': objet, 'apres_le_lot': apres or 'W26 (s’il touche une page de ce lot, W27 se dessine sur la page telle que W26 la laisse)',
                 'copies_avant': 'travail/W27/avant/%s/' % nom, 'regle_des_pages_vivantes': "Quand une page a une copie dans images-module-1d ou images-module-1c, la page vivante est la copie 1d, sinon la copie 1c ; une autre variante ne se corrige que si son texte visible est le même que celui de la page vivante ; sinon elle est figée et ne se touche pas (champ « figees »).",
                 'ecrans': [], 'pages_a_corriger': []}
def E(l, id_, page, dossier, ecran, depart, raison, modeles, autres=None, liens=None, contenu=None, absent=None, who=''):
    if not who and re.match(r"[A-ZÉ]\. [A-ZÉ][\w\-]+,", depart.get('compte', '')):
        who = depart['compte']
    LOTS[l]['ecrans'].append({'id': id_, 'ecran': ecran, 'page_nouvelle': page, 'dossier': dossier, 'who': who, 'depart': depart,
        'raison': raison, 'modeles_vus_par_un_autre_compte': modeles, 'autres_boutons': autres or [], 'liens_attendus': liens or [],
        'contenu_exige': contenu or [], 'contenu_interdit': absent or []})
    if os.path.exists(EC + dossier + '/' + page + '.html'):
        AVERT.append('page nouvelle déjà présente : %s/%s' % (dossier, page))
    if depart['chemin'] and not os.path.exists(EC + depart['chemin']) and not depart.get('nouvelle'):
        AVERT.append('départ absent : ' + depart['chemin'])
def D(chemin, compte, libelle, menu='contenu'):
    return {'page': os.path.basename(chemin)[:-5], 'chemin': chemin, 'compte': compte, 'libelle': libelle, 'menu': menu}
def C(l, chemin, change, raison, modele='', remp=(), dis=(), app=(), tout=False, ident=None, opt=(), who=None):
    """Page à corriger : remp = paires (ancien, nouveau) toujours attendues ; opt = paires prises là où l'ancien texte est ;
    dis/app = textes en plus. Se corrigent la page vivante (copie 1d, sinon 1c, sinon l'original) et les variantes au même
    texte visible ; les autres sont figées. Une variante sans rien à vérifier est laissée. tout=True : ce chemin seul."""
    corr, fig = ([chemin], []) if tout else vivantes(chemin)
    if not corr:
        AVERT.append('page absente : ' + chemin); return
    k = len(LOTS[l]['pages_a_corriger'])
    for p in corr:
        t = lire(EC + p)
        dd, aa = [], []
        rr = list(remp) + [(a, b) for a, b in opt if n(a) in t]
        for a, b in rr + [(x, None) for x in dis] + [(None, x) for x in app]:
            if a is not None:
                if n(a) in t: dd.append({'texte': n(a)})
                else: AVERT.append('%s : « %s » absent (doit disparaître)' % (p, a))
            if b is not None:
                if n(b) not in t: aa.append({'texte': n(b)})
                else: AVERT.append('%s : « %s » déjà là (doit apparaître)' % (p, b))
        if not dd and not aa:
            AVERT.append('rien à vérifier, page laissée : ' + p); continue
        k += 1
        LOTS[l]['pages_a_corriger'].append({'id': '%s-C%d' % (l, k), 'page': os.path.basename(p)[:-5], 'chemin': p, 'who': who or qui(p) or QUI_PAR_DEFAUT(p),
            'ce_qui_change': change, 'raison': raison, 'modele': modele, 'figees': fig, 'doit_disparaitre': dd, 'doit_apparaitre': aa})
def QUI_PAR_DEFAUT(p):
    b = os.path.basename(p)
    if b.startswith('SP'): return 'visiteur du site public'
    if 'N13.5' in b: return 'propriétaire de SARL Boulangerie des Quais (page de l’invitation de son cabinet)'
    if 'E24.1-verification-validee-abonnement-administrateur' in b: return 'administrateur de SAS Brasserie du Quai'
    if 'N25.' in b or 'E25.' in b: return 'opérateur de l’éditeur (espace de l’éditeur)'
    if 'N24.9-apercu' in b or 'E24.9' in b: return 'propriétaire (aperçu des conditions générales)'
    if b.startswith('EM24.5-email-mise-en-demeure-resolution') or b.startswith('EM24.6') or b.startswith('EM24.7'): return 'H. Morel, propriétaire de SAS Atelier Morel (e-mail reçu)'
    if b.startswith('EM24') or 'N24.9-paiement' in b: return 'S. Haddad, propriétaire de SAS Mobile Express (e-mail ou page reçus)'
    return ''
def ch(i):
    return EX[i]['changement']
# ---------------------------------------------------------------- remplacements de Mobile Express
def mm(k, c='ttc'): return M[k][c]
ME_DEC = [("245,00 € HT par mois", "345,00 € HT par mois"), ("Total HT prévu 245,00 €", "Total HT prévu 345,00 €"), ("TVA 42,70 €", "TVA 56,40 €"),
          ("Total TTC prévu 287,70 €", "Total TTC prévu 401,40 €"), ("Montant prévu 287,70 € TTC", "Montant prévu 401,40 € TTC"),
          ("41,00 € à 20 % sur 205,00 € et 1,70 € à 8,5 % sur 20,00 €", "53,00 € à 20 % sur 265,00 € et 3,40 € à 8,5 % sur 40,00 €"),
          ("000012 · 308,12 € TTC", "000012 · 437,19 € TTC"), ("vos options : 4 établissements, 10 comptes et 180 factures en plus", "vos options : 4 établissements, 5 caisses au comptoir, 10 comptes et 180 factures en plus")]
ME_NOV = [("245,00 € HT par mois", "345,00 € HT par mois"), ("Total HT prévu 257,00 €", "Total HT prévu 369,00 €"), ("TVA 46,08 €", "TVA 63,15 €"),
          ("Montant prévu 303,08 € TTC", "Montant prévu 432,15 € TTC"), ("000010 · 294,00 € TTC", "000010 · 390,00 € TTC"),
          ("vos options : 4 établissements, 10 comptes et 180 factures en plus", "vos options : 4 établissements, 5 caisses au comptoir, 10 comptes et 180 factures en plus")]
LIGNES_DEC = "Dans « Ce mois-ci », après la ligne de chaque établissement, sa ligne « Caisse au comptoir · [établissement] » : Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux et Vincennes · Château, 31 jours sur 31, 20,00 € à 20 % ; Saint-Denis · Centre, 31 jours sur 31, 20,00 € à 8,5 % ; Cayenne · Centre, 31 jours sur 31, 20,00 €, sans TVA. Sous « Un établissement en plus se compte au jour près, les jours où il est ouvert. », ajouter « Une caisse au comptoir aussi, les jours où elle est active et son établissement ouvert. »"
LIGNES_NOV = "Dans « Ce mois-ci » (novembre 2027), après chaque établissement, sa ligne « Caisse au comptoir · [établissement] » : Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux, Vincennes · Château et Créteil · Soleil, 30 jours sur 30, 20,00 € à 20 % ; Saint-Denis · Centre, 19 jours sur 30, 12,67 € à 8,5 % ; Cayenne · Centre, 29 jours sur 30, 19,33 €, sans TVA."
import lots_donnees
lots_donnees.remplir(globals())

for nom, d in LOTS.items():
    json.dump(d, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/corr-critique/essai-gen/out27/%s.json' % nom, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(nom, len(d['ecrans']), 'écrans nouveaux,', len(d['pages_a_corriger']), 'pages à corriger')
open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/corr-critique/essai-gen/out27/avert.txt', 'w', encoding='utf-8').write('\n'.join(AVERT) + '\n')
print(len(AVERT), 'avertissements')
