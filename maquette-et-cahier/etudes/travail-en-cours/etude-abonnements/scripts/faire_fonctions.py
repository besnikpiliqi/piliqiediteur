"""Range les 185 fonctions de etude-formules.md § 10 (et celles qu'ajoute la page de l'éditeur) dans les quatre formules,
d'après les listes de la page des quatre formules (décisions de l'éditeur des 16, 17 et 18/12/2026).
Usage : python3 -I faire_fonctions.py [--revue]   écrit ../fonctions-quatre-formules.md"""
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
F = R + 'maquette/maquette-et-cahier/etudes/formules/etude-formules.md'
OUT = R + 'etude-abonnements/fonctions-quatre-formules.md'
t = open(F, encoding='utf-8').read()
deb = t.index('## 10. Les 185 fonctions')
rows = []
for l in t[deb:].split('\n'):
    m = re.match(r'\| (P\d\d-\d\d) \| ([^|]*) \| (.*) \| ([^|]*) \| (.*) \| ([^|]*) \|$', l)
    if m:
        rows.append([x.strip() for x in m.groups()])
assert len(rows) == 185, len(rows)

# Règles de rangement : (motif sur la fonction, formule, raison). La première qui s'applique gagne ; sinon « toutes ».
PAGE = "page des quatre formules"
REGLES = [
    (r'\bAPI\b|jetons? d.API|webhook', 'aucune', "l'API n'est dans aucune formule (abonnements.md l. 35, gardée)"),
    (r'Stripe|paiement en ligne|par un lien de paiement|lien de paiement|payer en ligne|paie en ligne', 'Complète', PAGE + ", « Paiement par lien » (Complète)"),
    (r'(cabinet|expert-comptable|comptable lié|Mon cabinet|dossiers? du cabinet|lettre de mission|révision|livrables)', 'Complète', PAGE + ", « Votre comptable » (Complète ; QM156)"),
    (r'(grand livre|balance|lettrage|rapprochement|immobilisation|amortissement|liasse|comptes annuels|\bFEC\b|écritures? (comptables?|saisies?|générées)|plan de comptes|clôture de l.exercice comptable|journaux comptables|bilan d.ouverture|à-nouveaux|exercice comptable|comptabilité générale)', 'Complète', PAGE + ", « Comptabilité » (Complète ; décision de l'éditeur du 18/12/2026)"),
    (r'(indemnités? kilométriques?|notes? de frais|Importer en charge|\bcharges?\b(?! de (la|l.)? ?(caisse|stock))|tableau des charges)', 'Étendue', PAGE + ", « Charges » (Étendue)"),
    (r'(CA3|déclaration de TVA|crédit de TVA|TVA (du mois|de chaque mois|en temps réel|estimée|à payer|déductible)|report de crédit)', 'Étendue', PAGE + ", « TVA en temps réel » (Étendue)"),
    (r'(chiffres clés|graphiques?|marge brute|meilleurs produits|comparés? à l.année)', 'Étendue', PAGE + ", « Chiffres clés » (Étendue)"),
    (r'(Trésorerie|semaines à venir)', 'Étendue', PAGE + ", « Trésorerie » (Étendue)"),
    (r'(stock bas|Proposer depuis|quantités? (à commander )?proposées?|fidélité)', 'Étendue', PAGE + ", « Stock et fidélité » (Étendue)"),
    (r'(Envoyer par e-mail.*devis|devis.*(envoy\w* par e-mail|lien|en ligne|accepte en ligne|Bon pour accord)|signé en ligne|contrat de location.*lien|lien.*contrat)', 'Essentielle', PAGE + ", « Devis en ligne » (Essentielle ; décision de l'éditeur du 17/12/2026)"),
]
ORDRE = {'toutes': 0, 'Simple': 0, 'Essentielle': 1, 'Étendue': 2, 'Complète': 3, 'aucune': 9}
# Rangements fixés à la main après relecture de chaque fonction (le motif seul se tromperait) : n° -> (formule, raison)
MAIN = {}
exec(open(R + 'etude-abonnements/scripts/fonctions_main.py', encoding='utf-8').read())


def ranger(fonction, qui, num):
    if num in MAIN:
        return MAIN[num]
    if qui == 'Comptable':
        return CPL
    for motif, f, raison in REGLES:
        if re.search(motif, fonction, re.I):
            return f, raison
    return 'toutes', PAGE + ", « Dans chaque formule »"


def nom(f):
    return {'toutes': 'toutes', 'aucune': 'aucune', 'Essentielle': 'Essentielle, Étendue, Complète', 'Étendue': 'Étendue, Complète', 'Complète': 'Complète'}[f]


def ancien(f):
    f = f.lower()
    if 'complète' in f and 'étendue' in f:
        return 'Étendue'
    if 'complète' in f:
        return 'Complète'
    if 'toutes' in f:
        return 'toutes'
    return f


res = []
for num, qui, fonction, classe, loi, form in rows:
    f, raison = ranger(fonction, qui, num)
    res.append((num, qui, fonction, classe, form, f, raison))

if '--revue' in sys.argv:
    for num, qui, fonction, classe, form, f, raison in res:
        if f != 'toutes' or re.search(r'devis|lien|TVA|charge|comptab|cabinet|stock|export|FEC|écriture|e-mail|tréso|graph|chiffre|fidél|commande|livre', fonction, re.I):
            print('%s | %-10s | %-28s | %s | %s' % (num, qui[:10], nom(f), form[:22], fonction[:150]))
    sys.exit()

AJOUTS = [
    ("A01", "Société", "Les acomptes d'un devis, déduits de la facture finale, et les chantiers (situations, retenue de garantie, réception) partent d'un devis : ils sont dans chaque formule.", 'toutes', "page, annotation : « les acomptes et les chantiers y sont aussi » (décision de l'éditeur du 17/12/2026)"),
    ("A02", "Société", "Le devis de dépannage et le devis signé chez le client, avec le droit de rétractation.", 'toutes', "page, « Devis » dans chaque formule (décision de l'éditeur du 17/12/2026)"),
    ("A03", "Société", "Vos devis envoyés par e-mail, avec leur lien.", 'Essentielle', "page, « Devis en ligne » (décision de l'éditeur du 17/12/2026)"),
    ("A04", "Client", "Le client accepte et signe son devis en ligne : son nom tapé et « Bon pour accord ».", 'Essentielle', "page, « Devis en ligne »"),
    ("A05", "Client", "Les contrats de location acceptés par le même lien.", 'Essentielle', "page, « Devis en ligne »"),
    ("A06", "Société", "La TVA de chaque mois en temps réel, estimée jusqu'à la déclaration ; le crédit de TVA suivi et reporté ; les lignes de la CA3 préparées.", 'Étendue', "page, « TVA en temps réel » ; dépôt par le cabinet après l'accord de la société dans la Complète (QM175)"),
    ("A07", "Société", "Le propriétaire valide lui-même ses charges quand aucun comptable ne les valide.", 'Étendue', "page, « Charges » : « Vous validez vous-même vos charges » (charges-et-tva.md l. 17)"),
    ("A08", "Société", "Votre comptable valide vos charges à votre place.", 'Complète', "page, « Votre comptable »"),
    ("A09", "Société", "Chaque question, demande ou message du comptable prévient tout de suite les comptes qui peuvent y répondre, par la cloche et par e-mail ; ce qui attend une réponse est dans l'« À faire », « En retard » après sa date ; échanges gardés dix ans et copie en PDF à la fin du lien.", 'Complète', "page, « Votre comptable » (echanges-cabinet-client.md)"),
    ("A10", "Société", "Sans comptabilité générale, l'exercice « Tenue hors de PILIQI par mon expert-comptable » : écritures faites d'elles-mêmes et exportées au format du FEC, sans le nom légal d'un FEC.", 'toutes', "décision de l'éditeur du 18/12/2026 ; comptabilite.md l. 17 et l. 37"),
    ("A11", "Société", "Le livre des recettes du micro-entrepreneur et le registre des achats.", 'toutes', "décision de l'éditeur du 18/12/2026 (comptabilite.md l. 89)"),
    ("A12", "Société", "Le régime de TVA suivi, avec sa date d'effet.", 'toutes', "décision de l'éditeur du 18/12/2026 : « Le régime de TVA reste dans la base, dans « Vendre » »"),
    ("A13", "Société", "Les relances des factures impayées, chacune à son délai.", 'toutes', "page, « Vendre » ; « À confirmer » : QM157, option a"),
    ("A14", "Société", "Options : établissements en plus (20 € HT), comptes en plus (5 € HT), factures en plus par 10 (0,20 € HT), factures au-delà (0,30 € HT) ; paiement à l'année, 15 % de moins.", 'toutes', "décisions de l'éditeur des 16 et 17/12/2026"),
    ("A15", "Société", "Autant de caisses que vous voulez.", 'toutes', "page, « Encaisser »"),
    ("A16", "Société", "Commandes à vos fournisseurs ; marchandise reçue avant sa facture ; factures saisies deux fois et comptes bancaires de fournisseur à confirmer, signalés.", 'toutes', "page, « Acheter et stocker »"),
    ("A17", "Société", "Une facture reçue de frais importée en charge.", 'Étendue', "page, « Charges » ; facture-electronique.md l. 46 (décision de l'éditeur du 16/12/2026)"),
]

ecarts = [(num, fonction, form, f, raison) for num, qui, fonction, classe, form, f, raison in res if ancien(form) != f and not (ancien(form) == 'toutes' and f == 'toutes')]
compte = {}
for x in res:
    compte[x[5]] = compte.get(x[5], 0) + 1
md = ['# Les fonctions de PILIQI dans les quatre formules (étude des abonnements, 19/12/2026)', '',
      "Source : etude-formules.md § 10 (185 fonctions, classées le 14/12/2026 pour les trois formules d'alors) et la page des quatre formules de l'éditeur (listes « Dans chaque formule », Essentielle, Étendue, Complète ; décisions des 16, 17 et 18/12/2026). Chaque formule a tout ce qu'a celle d'en dessous : « Essentielle » se lit « Essentielle, Étendue et Complète », « Étendue » se lit « Étendue et Complète ». Produit par scripts/faire_fonctions.py (motifs de la page, puis relecture de chaque fonction, scripts/fonctions_main.py).", '',
      '## Compte', '']
for k in ['toutes', 'Essentielle', 'Étendue', 'Complète', 'aucune']:
    md.append('- %s : %d' % ({'toutes': 'dans chaque formule', 'aucune': 'dans aucune formule'}.get(k, k), compte.get(k, 0)))
md += ['', '## Écarts avec § 10', '', "§ 10 rangeait 181 fonctions dans chaque formule et en réservait 4 (P10-10 et P11-02 à l'Étendue et la Complète, P22-01 et P23-01 à la Complète). Chaque écart ci-dessous vient d'une liste de la page de l'éditeur :", '']
for num, fonction, form, f, raison in ecarts:
    md.append('- %s · %s · § 10 : %s → %s · pourquoi : %s' % (num, fonction, form, nom(f), raison))
md += ['', '## Les 185 fonctions', '', '| N° | Qui | Fonction | Classe (§ 10) | Formules (§ 10) | Formules (quatre formules) | Pourquoi |', '|---|---|---|---|---|---|---|']
for num, qui, fonction, classe, form, f, raison in res:
    md.append('| %s | %s | %s | %s | %s | %s | %s |' % (num, qui, fonction, classe, form, nom(f), raison))
md += ['', "## Fonctions qu'ajoute la page de l'éditeur", '', "Lignes de la page sans fonction propre au § 10 (le § 10 les comptait dans une fonction plus large, ou ne les avait pas).", '', '| N° | Qui | Fonction | Formules | Source |', '|---|---|---|---|---|']
for num, qui, fonction, f, src in AJOUTS:
    md.append('| %s | %s | %s | %s | %s |' % (num, qui, fonction, nom(f), src))
md += ['', "## Fonctions proposées par l'étude des logiciels (QL)", '', "Les semaines à venir de la « Trésorerie » (QL3), les quantités proposées depuis le stock bas (QL4) et la remise de fidélité (QL8) : Étendue et Complète, comme le disait abonnements.md l. 33 ; les indemnités kilométriques (QL6) passent de chaque formule à l'Étendue et la Complète (décision de l'éditeur du 16/12/2026) ; les factures récurrentes, les variantes, le bon de commande, le logo, le bon de livraison et « Écrire à l'éditeur » restent dans chaque formule ; « Lien ouvert le … » (QL16) ne se fait dans aucune formule.", '']
open(OUT, 'w', encoding='utf-8').write('\n'.join(md))
print(compte, len(ecarts), 'écarts')
