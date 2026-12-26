"""Écrit les fichiers du plan à part des caisses : plan.json (forme de etude-v/plan.json), plan.md, questions.txt,
donnees-fixes-proposees.md, inventaire.json et o-inventaire.txt, depuis plan-brut.json (faire_plan_caisses.py), donnees-caisses.json
(generer_caisses.py) et les résultats des contrôles (controles/resultats/avant/)."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cibles as C  # noqa: E402

ICI = C.ICI
P = json.load(open(ICI + 'plan-brut.json', encoding='utf-8'))
D = json.load(open(ICI + 'donnees-caisses.json', encoding='utf-8'))
M = D['montreuil']
TN = D['tva_de_novembre']
REM = D['remises_carte_du_22_11']
def _niv(c):
    J = D[c]['jours']
    moy = lambda mo: sum(v['total'] for k, v in J.items() if k[3:] == mo) // sum(1 for k in J if k[3:] == mo)
    return (moy('11/2027'), moy('10/2027'), J['01/12/2027']['total'], J['02/12/2027']['total'])
NIV = dict(paris=_niv('paris'), vincennes=_niv('vincennes'))
def _hors_txt():
    rel = {r['jour']: sum(l['encaisse'] for l in r['lignes']) for r in M['releves']}
    return ' ; '.join('%s %s' % (j['date'][:5], E(j['encaisse'] - rel[j['date']])) for j in M['jours']
                      if j['date'] in rel and int(j['numero'][-6:]) <= 258 and j['encaisse'] != rel[j['date']])
MTR_15_21 = sum(j['total'] for j in M['jours'] if j['date'][3:] == '11/2027' and 15 <= int(j['date'][:2]) <= 21)
ER1 = M['ereporting_0112']
def _tva(c):
    return (c * 20 * 2 + 120) // 240
_JER = [j for j in M['jours'] if int(j['numero'][-6:]) <= 258 and j['net_part'] > 0 and (j['date'][6:], j['date'][3:5]) >= ('2027', '09')]
_ER = [(j['date'], ER1['ht'] if j['date'] == '01/12/2027' else j['net_part'] - _tva(j['net_part']), ER1['tva'] if j['date'] == '01/12/2027' else _tva(j['net_part'])) for j in _JER]
NER, BASE_HT, TVA_ER = len(_ER), sum(x[1] for x in _ER), sum(x[2] for x in _ER)
AV = {k: json.load(open(ICI + 'controles/resultats/avant/%s.json' % k, encoding='utf-8')) for k in ('compteurs', 'totaux', 'caisses')}


def E(c):
    s = '−' if c < 0 else ''
    c = abs(c)
    return s + '{:,}'.format(c // 100).replace(',', ' ') + ',%02d €' % (c % 100)


HORS_TXT = _hors_txt()
PASSE_C = ['images-module-05/E5.1-liste-produits-lecture-seule.html', 'images-module-06/E6.11-paiement-lecture-seule.html',
           'images-module-10/E10.2-charges-etablissement-ferme.html', 'images-module-19/E19.1-produits-lecture-seule.html',
           'images-module-19/E19.10-bandeau-cession-en-cours.html']

# ------------------------------------------------------------------ questions (option a appliquée)
Q = {
    'QM115': dict(titre='Avoirs AV-MTR-2027-000037 (01/12) et 000038 (02/12) contre « aucun avoir » et l’absolu 406 756,03 € de la l. 150',
                  option_a='Garder les avoirs de la l. 131 : les Z-MTR-2027-000257 et 000258 portent « Avoirs 1 » ; le total du Z reste (tout ce qui fait monter le réel ce jour-là, '
                           'factures aux professionnels comprises, comme le 24/11) ; le grand total absolu du Z-258 devient 408 074,03 € (réel 403 881,23 € inchangé). '
                           'La règle écrite tranche : caisse-et-clotures.md l. 49 (toutes les ventes et leurs avoirs entrent dans les grands totaux) et l. 68 (absolu : avoirs en plus).',
                  option_b='Garder 406 756,03 € : dater AV-37 et AV-38 après le 02/12, ce qui change la l. 131 et les pages qui les montrent (E23.8, C9.1, fiches des factures).',
                  option_c='Sortir les avoirs aux professionnels des grands totaux : contraire à la l. 49.',
                  regles='caisse-et-clotures.md l. 49, l. 54, l. 68 ; donnees-fixes l. 131, l. 150'),
    'QM116': dict(titre='RAC-MTR-2027-000009, reçu le dimanche 28/11 et saisi le 29/11',
                  option_a='Il compte dans le Z-MTR-2027-000255 du 29/11, jour de sa saisie ; le Z-254 du dimanche reste à zéro. La règle écrite tranche : '
                           'caisse-et-clotures.md l. 57 (chaque paiement dans la clôture du jour de sa saisie) et paiements-et-avoirs.md l. 21.',
                  option_b='Le saisir le 28/11 : le Z-254 n’est plus à zéro, contraire à la l. 165 (E6.6-releves-aucune-caisse).',
                  regles='caisse-et-clotures.md l. 57 ; paiements-et-avoirs.md l. 21 ; donnees-fixes l. 125, l. 165'),
    'QM117': dict(titre='Factures non montrées FAC-MTR-2027-000400 à 000409 et 000411 : jours, montants, relevés',
                  option_a='FAC-400 à 402 le 30/11 (89,90 ; 64,90 ; 129,00 €), FAC-403 à 406 le 01/12 (49,90 ; 74,90 ; 119,00 ; 39,90 €), toutes à des professionnels, '
                           'payées par virement le jour même ; FAC-407 = 600,00 € (AV-37), FAC-408 = 358,80 €, FAC-409 = 145,00 € le 01/12 ; FAC-410 = 54,00 € (Marion Lefèvre, '
                           'particulier, due) et FAC-411 = 45,90 € (Julie Bernard, particulier, carte, R. Diallo à 16:30) le 02/12. Les paiements saisis hors du comptoir — '
                           'virements des factures aux professionnels, virement de l’acompte RAC-MTR-2027-000009 d’un particulier (reçu le 28/11, saisi le 29/11), chèque de '
                           'FAC-MTR-2027-000397 (professionnel) — sont enregistrés hors d’une caisse de vendeur : ils n’entrent que dans la clôture, pas dans un relevé ; une note '
                           '« Hors des caisses » sous les relevés de Montreuil (N6.10, E6.6, E8.9) les montre par journée (' + HORS_TXT + '), pour que les relevés et '
                           'l’« Encaissé » du Z se recoupent (c-caisses, règle 6) ; cette note est un ajout à six écrans, dont l’image s’accepte par l’éditeur (CLAUDE.md, '
                           'protocole, point 8). La règle écrite se tait : caisse-et-clotures.md '
                           'l. 18 met au nom du vendeur les ventes et les encaissements de sa caisse personnelle, sans dire si un virement saisi hors de la caisse y entre. '
                           'Les relevés et l’« Encaissé » des listes changent (25/11 : 2 107,06 € ; 27/11 : 2 364,83 € ; 02/12 : H. Perrin 1 482,01 € et 54,00 € de reste dû). '
                           'L’événement NON_RESIDENT_DECLARE de 17:29:10 par R. Diallo porte sur TK-MTR-2027-008187, son ticket de 17:29.',
                  option_b='Compter ces virements dans la caisse personnelle de H. Perrin (l. 18) : ses relevés du 30/11 et du 01/12 et leurs « Encaissé » changent encore.',
                  option_c='Autres jours ou montants pour ces factures, au choix de l’éditeur.',
                  regles='caisse-et-clotures.md l. 18 (muette sur ce point), l. 49, l. 57 ; donnees-fixes l. 124, l. 194'),
    'QM118': dict(titre='Listes « Toutes les dates » des clôtures, des ventes, des paiements et du registre',
                  option_a='Garder le filtre « Toutes les dates » que montrent les pages : c’est une autre période, choisie (ecrans.md l. 33 : le mois en cours au départ, '
                           'une autre période ouvre une nouvelle page) ; chaque liste se lit par pages (developpement.md l. 36) et montre sa page 1 de 25 lignes, son pied (« de 1 à 25 sur N ») et sa barre '
                           'justes ; les deux brouillons comptent dans « Tout », la tuile et le pied (QM95 a) ; le total de la liste est celui de toute la liste.',
                  option_b='Passer ces listes au mois en cours (ecrans.md l. 33 : une liste charge le mois en cours au départ) : tous leurs chiffres deviennent ceux de décembre.',
                  regles='ecrans.md l. 17 et l. 33 ; developpement.md l. 36 ; nouveau-piliqi.md l. 35 ; QM95 a'),
    'QM119': dict(titre='Listes des clôtures de E8.9 (VGO, LOR, LYP) et relevés de E8.9-releves-location',
                  option_a='État illustratif : ces pages gardent l’histoire de caisse de Montreuil sous leur propre code ; « Clôtures 54 » devient « Clôtures 258 » et leurs lignes '
                           'suivent la liste de Montreuil ; E8.9-releves-location garde les vendeurs de Montreuil.',
                  option_b='Donner à chacun de ces établissements sa propre histoire de caisse (une autre graine du script).',
                  regles='nouveau-piliqi.md l. 35 ; donnees-fixes l. 112'),
    'QM120': dict(titre='Suite Stripe de F23.1 (paiement en ligne de FAC-MTR-2027-000394, 177,06 €, le 02/12)',
                  option_a='Les « deux suites montrées chacune seule » de la l. 131 s’étendent au Z-258 : sur F23.1 seulement, l’encaissé du Z est 2 839,77 € '
                           '(2 662,71 € et 177,06 € en ligne) et la liste des paiements compte ce paiement (8 604 ; 397 364,27 €) ; les grands totaux ne changent pas '
                           '(un encaissement n’est pas une vente). « Contre-passations 0 » reste : la contre-passation est enregistrée après 09:08.',
                  option_b='Fondre les deux suites : le Z-258 compte partout le paiement en ligne, contraire à la l. 131.',
                  regles='integrations-et-paiement-en-ligne.md l. 17 ; caisse-et-clotures.md l. 57 ; donnees-fixes l. 131, l. 170'),
    'QM121': dict(titre='Six charges de novembre, grands livres 411, 707 et 512',
                  option_a='Les six charges que l’extrait ne montre pas ne s’inventent pas : F4.12-charges-aide-du-fournisseur les montre déjà, et leurs totaux font ceux '
                           'de la l. 149 (10 164,80 € TTC, 1 625,80 € de TVA) : loyers de Paris 11e (5 040,00 €) et de Vincennes (3 960,00 €), électricité de Paris 11e (312,00 €) '
                           'et de Vincennes (216,00 €), téléphone et internet (226,80 €), assurances (410,00 €, sans TVA, comme sur F4.12). Elles s’ajoutent aux listes qui ne '
                           'les montrent pas. Les grands livres 411 (Opérateur Mobile Exemple, 16 lignes) et 707 de Montreuil (29 lignes ; 707 = 60 % du HT des tickets et le '
                           'HT des factures, choix du plan) montrent toutes leurs lignes, avec leurs totaux. Le grand livre 512 et la balance : QM131. L’assurance sans TVA : QM129.',
                  option_b='Laisser les extraits des grands livres (QM91 a) et fixer seulement les six charges.',
                  regles='charges-et-tva.md l. 27 ; developpement.md l. 94 ; donnees-fixes l. 149, l. 178 ; QM91 a'),
    'QM122': dict(titre='Clôtures du mois et de l’exercice (N6.5)',
                  option_a='CLM-MTR-2027-000009 : aucun avoir aux particuliers en novembre (AV-36 est à un professionnel) ; « Factures aux professionnels (10) 7 732,41 € » et '
                           '« Avoirs aux professionnels (1) −118,04 € » ; encaissements par mode de tout le mois (47 848,45 €) ; « Crédits d’avoir utilisés 1 319,36 € » et '
                           '« Remboursements aux clients · virement 118,04 € » (ensemble les 1 437,40 € d’avoirs de la l. 150) ; « Produite par » des Z comme les listes. '
                           'L’exercice (état illustratif au 02/01/2028) et la fin anticipée au 30/11 ont leurs propres totaux ; la liste des mois reçoit CLM-1 à 3 (mars à mai).',
                  option_b='Garder les chiffres de N6.5 et changer les données fixes qui les contredisent (l. 124, l. 131).',
                  regles='caisse-et-clotures.md l. 51, l. 54, l. 57, l. 65, l. 73 ; donnees-fixes l. 112, l. 131, l. 150'),
    'QM123': dict(titre='Puces « Transformé » et « Chèque impayé » de E6.2-factures-puces-transforme-et-cheque-impaye, et décembre',
                  option_a='La page garde ses puces, montrées à titre d’exemple, avec une ligne de bande qui le dit : la transformation de TK-MTR-2027-008192 (avec son avoir '
                           'd’annulation, caisse-et-clotures.md l. 61) et le rejet du chèque de TK-MTR-2027-008190 viennent après 09:08. Décembre du 03/12 au 31/12 reste un état '
                           'illustratif (fiche de l’exercice) : la l. 131 « Rien après 000041 » vaut au 03/12 à 09:08.',
                  option_b='Dater la page plus tard et refaire sa liste, avec la facture née du ticket et son avoir d’annulation (AV-MTR-2027-000042).',
                  regles='caisse-et-clotures.md l. 61 ; donnees-fixes l. 131'),
    'QM124': dict(titre='Paiement en ligne de 129,00 € à Montreuil le 02/11 (R23.1)',
                  option_a='Le compte Stripe de Montreuil n’est branché que le 15/11/2027 (l. 170) : la ligne du Z-MTR-2027-000228 de R23.1 passe à 0,00 € en ligne et 1 919,00 € '
                           'au total, comme R14.1.',
                  option_b='Brancher Stripe plus tôt : contraire à la l. 170.',
                  regles='integrations-et-paiement-en-ligne.md l. 17 ; donnees-fixes l. 170'),
    'QM125': dict(titre='Tuiles au-dessus d’une liste filtrée (recherche, nature)',
                  option_a='Les tuiles comptent tout l’établissement ; l’onglet actif et le pied comptent la liste filtrée ; la recherche ou le filtre se voit à l’écran, et la '
                           'tuile « Ventes » n’est plus marquée choisie quand une recherche ou une nature filtre la liste (E6.2-factures-nature-et-recherche : 1 ligne, '
                           '« Tout 1 ») ; E6.2-factures-liste-vide choisit la période « Mars 2027 », où il n’y a aucun reçu d’acompte.',
                  option_b='Les tuiles suivent aussi les filtres (Ventes 1, À encaisser 0,00 €…).',
                  option_c='Garder la tuile « Ventes » choisie et ranger l’écart de c-totaux en exception : si l’éditeur lit ecrans.md l. 17 (écrans de la maquette unique gardés tels quels, '
                           'sans en changer une partie) comme interdisant de changer l’état choisi d’une tuile. Option a : la tuile reste, avec son compte ; seul l’état de l’exemple change ; '
                           'la barre de pages reste (« 1 Suivant »).',
                  regles='nouveau-piliqi.md l. 35 ; QM95 a ; donnees-fixes l. 125'),
    'QM126': dict(titre='Remises de carte du 22/11 : une par clôture (E11.6) ou une par semaine (banque « SEMAINE 3 »)',
                  option_a='Une remise par clôture, celle du 21/11 (Z-…-000247), comme le dit la page à part de E11.6 : Montreuil ' + E(REM['MTR']) + ', Paris 11e '
                           + E(REM['PAR']) + ', Vincennes ' + E(REM['VIN']) + ' (carte bancaire de leur Z du 21/11, données du script) ; les relevés de banque (F10.6, F10.7, '
                           'E10.7) disent « REMISE CB 21/11 » ; ces pages ne montrent aucun solde par ligne, et le solde du relevé reste celui de la l. 178 (QM121) : les '
                           'remises des autres jours sont dans les lignes que « Afficher plus » cache. La règle écrite se tait sur le rythme des remises.',
                  option_b='Une remise par semaine (9 765,84 € ; 12 947,37 € ; 7 628,70 €) : il faudrait que Montreuil encaisse plus de 9 765,84 € par carte du 15 au 21/11 '
                           '(' + E(MTR_15_21) + ' tous modes aujourd’hui) ; le script relèverait les ventes de cette semaine.',
                  regles='caisse-et-clotures.md l. 57 ; donnees-fixes l. 178'),
    'QM127': dict(titre='Registre de la caisse sécurisée : chaîne « Événements » et total',
                  option_a='Le registre a six chaînes (Tickets, Factures, Avoirs, Paiements, Clôtures, Événements) ; au 03/12 à 09:08, « Événements » est à 310 (le 311 est '
                           'de 09:12:40) ; « Les 100 plus récents sur 17 821 » (somme des six) ; la page 1, toutes chaînes, suit l’ordre des horodatages ; '
                           'E6.8-registre-nouveaux-evenements, vue après 09:12:40 (elle montre le 311), prend le filtre « Du 02/12/2027 », et son pied « 1 à 5 sur 5 » reste juste ; '
                           'l’événement 308 porte sur TK-MTR-2027-008187 (QM117 a).',
                  option_b='Montrer les 311 événements de la chaîne sur E6.8-registre-nouveaux-evenements, 25 par page.',
                  regles='caisse-et-clotures.md l. 76 ; nouveau-piliqi.md l. 35'),
    'QM128': dict(titre='E-reporting de Montreuil : catégories du 02/12 et liste des journées',
                  option_a='La base de l’e-reporting d’une journée est le net des particuliers de son Z (caisse-et-clotures.md l. 51 et l. 81) : le 02/12, 25 ventes, '
                           '2 263,92 € HT et 452,79 € de TVA ; TPS1 (prestations de services, 248,26 € HT) reste, TLB1 prend le reste (2 015,66 € HT, 403,15 €). '
                           'La liste part de la date d’obligation d’une PME, le 01/09/2027 (facture-electronique.md l. 17 : émission depuis le 01/09/2027 pour une PME ou une microentreprise ; l. 101 : '
                           'une société connectée après sa date d’obligation rattrape les périodes dues depuis cette date, et rien avant). SAS Mobile Express a 7 salariés '
                           '(données fixes l. 138) et un chiffre d’affaires d’un peu plus de 1 000 000 € par an (F10.1) : le plan met « PME ou microentreprise » à la taille de '
                           'l’entreprise de ses réglages fiscaux, qu’aucune page ne montre (societe-et-etablissements.md l. 73 : loi n° 2008-776, art. 51 ; seuils non écrits '
                           'dans les règles, à vérifier sur Légifrance) ; elle est donc obligée depuis le 01/09/2027 : 92 journées avec des ventes aux particuliers '
                           'du 01/09 au 02/12/2027, dimanche 21/11 compris ; la journée du 02/12 devient ER-MTR-2027-0092 (référence de dépôt SPDP-20271202-MTR-0092) '
                           'et tous les numéros montrés changent (ER-0044 à 0050 deviennent ceux de leur rang) ; HT et TVA de chaque journée d’après les données '
                           '(TVA du net, au centime le plus proche) ; chaque ligne est transmise jusqu’au 20/11, déposée ensuite (une journée est déposée le lendemain à 00:05 : « Aperçu, non transmis » de E26.5 et de F9.3 devient « Déposée » ; E26.5 ne montre pas son heure : '
                           'le plan la met au moment commun des pages de Montreuil, le 03/12/2027 au matin) ; '
                           '25 lignes par page, 4 pages ; Base HT ' + E(BASE_HT) + ' et TVA ' + E(TVA_ER) + ' (le 01/12 compte sa marge en TMA1, QM134) ; tuiles de E9.1 et E26.5 '
                           '(« Journées préparées », « Ce mois-ci », « TVA déclarée ») refaites de même. La journée du 01/12 : QM134 ; les services encaissés le 02/12 : QM133.',
                  option_b='Société de taille ETI ou grande : e-reporting depuis le 01/09/2026, donc depuis la première vente du 20/03/2027 (257 journées).',
                  option_c='Garder les 51 journées des pages : aucune règle ne fait partir l’e-reporting le 12/10/2027.',
                  regles='facture-electronique.md l. 17 et l. 101 ; societe-et-etablissements.md l. 73 ; donnees-fixes l. 138 ; caisse-et-clotures.md l. 51, l. 52, l. 81 ; ecrans.md l. 33'),
    'QM129': dict(titre='Assurance de novembre sans TVA (F4.12)',
                  option_a='F4.12 montre l’assurance de novembre (ACP-2027-11-ME, 410,00 €) avec 0,00 € de TVA déductible. charges-et-tva.md l. 37 permet une ligne '
                           '« sans TVA » et l. 70 prend la TVA telle que l’écrit la pièce du fournisseur : la TVA suit la pièce de l’assureur ; aucune règle ne dit si '
                           'une prime d’assurance porte une TVA (charges-et-tva.md et prix-et-tva-des-achats.md se taisent). On garde 0,00 € : les opérations '
                           'd’assurance sont exonérées de TVA (CGI, art. 261 C, 2°, cité de mémoire, à vérifier sur Légifrance avant d’écrire la règle dans '
                           'charges-et-tva.md). La balance N11.5 suit (616 sans TVA, QM131).',
                  option_b='Une TVA à 20 % sur la prime (68,33 €) : F4.12, son « Total du mois » et la l. 149 changent.',
                  regles='charges-et-tva.md l. 37 et l. 70 (TVA de la pièce) ; charges-et-tva.md, prix-et-tva-des-achats.md (muettes sur l’assurance) ; donnees-fixes l. 149 ; F4.12'),
    'QM130': dict(titre='Ventes du dimanche 28/11 à Vincennes et à Paris 11e',
                  option_a='Le dimanche 28/11, Montreuil ne vend rien (Z-MTR-2027-000254 à 0,00 €, l. 150) ; F6.8 montre sept journées de vente de Vincennes du 26/11 au 02/12, '
                           'donc le 28/11 ; le script fait vendre Vincennes et Paris 11e ce jour-là. Aucune règle ne dit si un établissement ouvre le dimanche '
                           '(caisse-et-clotures.md l. 47 dit seulement : un Z chaque jour, dimanches compris). On garde : Vincennes et Paris 11e vendent le dimanche 28/11 ; '
                           'Montreuil, sans caisse ce jour-là (l. 150, l. 165), vend les autres dimanches du script (07/11, 14/11, 21/11, que l’e-reporting compte, QM128).',
                  option_b='Aucun établissement n’ouvre le dimanche : Vincennes perd la journée du 28/11 sur F6.8 (« 1 à 6 sur 6 »), Paris 11e aussi, et Montreuil '
                           'ses autres dimanches (leurs ventes vont aux autres jours, la liste de l’e-reporting change).',
                  regles='caisse-et-clotures.md l. 47 ; donnees-fixes l. 150, l. 165 ; F6.8'),
    'QM131': dict(titre='Grand livre 512 et balance : règlements des charges de novembre',
                  option_a='Chaque règlement au 512 prend le montant de sa charge sur F4.12 : ligne 000429 (loyer de Montreuil) 4 560,00 € → 3 480,00 € ; 000430 (Vincennes) '
                           '3 720,00 € → 3 960,00 € ; 000431 (assurance) 760,00 € → 410,00 € ; 000432 (honoraires) 1 320,00 € sans changement ; les soldes suivent ; crédits de la '
                           'période 140 445,34 € → 139 255,34 € ; solde 184 192,23 € → 185 382,23 € D ; « Lignes 1 à 8 sur 53 » reste (extrait, QM91 a). La balance N11.5 au 03/12 '
                           'suit (512, 401, 613, 616, 44566 et les totaux des mouvements, toujours équilibrée). Comparaison avec la banque : pas possible sur cette page. '
                           'La période du grand livre va du 01/11 au 03/12/2027 (champs « Du » et « Au ») ; son solde est celui du 03/12, après les écritures du 03/12 '
                           '(N11.2 : BQ01 000472 à 000477, loyers, assurance et honoraires de décembre, et REL-BQ01-20271203, les opérations du 25/11 au 01/12) ; le relevé '
                           'de N10.5 (198 490,13 €) s’arrête au 30/11. Pas appliqué, à faire avec le plan du grand livre (il faut les achats de la société) : les dates et modes '
                           'de paiement — N10.5 montre l’assurance prélevée le 15/11 (le 512 la règle le 04/11 par virement) et FAC-CAB-2027-000293 est du 18/11 (réglée le 04/11) ; '
                           'les lignes 000431 et 000432 quitteraient l’extrait, et aucune page ni donnée ne dit lesquelles viennent à leur place : aucune ligne n’est inventée ici. '
                           'Décembre : les loyers de décembre prennent les montants de novembre de F4.12 (Montreuil 3 480,00 €, prélevé le 01/12 comme sur N10.5 ; Vincennes '
                           '3 960,00 € ; assurance 410,00 €) sur N11.2, N11.3 et F16.8 (aujourd’hui 4 560,00 €, 3 720,00 € et 760,00 €) et sur X9.1 (aujourd’hui 2 160,00 €).',
                  option_b='Les pages de la comptabilité gardent 4 560,00 €, 3 720,00 € et 760,00 €, et F4.12 change ses charges.',
                  regles='F4.12 ; developpement.md l. 94 ; QM91 a ; donnees-fixes l. 149 ; N10.5, N11.2, N11.5'),
    'QM132': dict(titre='TVA collectée de novembre et ventes de Paris 11e et de Vincennes',
                  option_a='Avant : les données du script donnaient 228 798,71 € TTC de ventes en novembre (Montreuil 48 564,47 € ; Paris 11e 129 304,78 € ; Vincennes '
                           '50 929,46 €), soit environ 38 133 € de TVA à 20 %, contre 16 278,00 € (et 341,37 € sur la marge) sur F10.1, F4.12, E10.3 et les autres pages de la TVA : '
                           'elle ne tenait pas. Les données fixes ne fixent pas le mois de Paris 11e ni de Vincennes ; Montreuil est fixé (l. 112 : net de novembre 40 850,10 € ; l. 150). '
                           'Exigibilité (tva-exigible-et-regimes.md l. 17 à 19, l. 23 et l. 46) : un bien au mois de sa livraison, payé ou non ; un acompte au mois de son '
                           'encaissement ; un service au mois de son encaissement. Montreuil en novembre : ' + E(TN['montreuil']) + ' au total de ses Z ; ses factures aux '
                           'professionnels vendent des biens, que montrent leurs pages (FAC-MTR-2027-000393 sur F9.1, 000394 sur E6.3, 000395 sur E9.3, 000396 sur E9.3, '
                           'au compte « Ventes de marchandises » sur N11.4 : téléphones, écouteurs, coques ; les frais de port suivent le bien) : leur TVA est de novembre, '
                           'même 000395 refusée et 000396 non payée ; RAC-MTR-2027-000008 (12/11) et 000009 (reçu le 28/11) sont des acomptes encaissés en novembre ; les '
                           'tickets sont payés au comptoir le jour de la vente ; FAC-MTR-2027-000398 (livraison intracommunautaire, N7.4) et 000399 (export, F7.7), 600,00 € '
                           'chacune, sont à 0 % : hors du taux de 20 % (QM136 pour la CA3). Montreuil compte donc ' + E(TN['montreuil_20']) + ' à 20 %. Les ventes de Paris 11e '
                           'et de Vincennes suivent la TVA de novembre : ventes à 20 % des trois établissements 97 668,00 € TTC (16 278,00 € × 6, TVA 16 278,00 €) ; '
                           'Paris 11e ' + E(TN['paris']) + ', Vincennes ' + E(TN['vincennes']) + ', dont 4 968,30 € de huit téléphones d’occasion (marge 1 706,93 € HT et 341,37 € '
                           'de TVA, objet par objet ; prix d’achat 2 920,00 €, ligne E2), tous vendus à Vincennes : Paris 11e n’a que « Revente d’articles » '
                           '(maquette-et-cahier/maquette/demo/fictif/m01.js l. 97) et n’a ni livre de police ni vente sur la marge (livre-de-police-et-occasion.md l. 14) ; '
                           'Vincennes a « Objets d’occasion » (m01.js l. 99), et son vendeur T. Girard la case « Livre de police : inscrire un rachat » (donnees-fixes l. 42) ; chaque '
                           'objet est racheté à un particulier et inscrit au livre de police de Vincennes avant sa vente (livre-de-police-et-occasion.md l. 67, l. 68, l. 72 ; K19). Les factures de Paris 11e '
                           'et de Vincennes de novembre (l. 126 : FAC-PAR-2027-000301 à 000321, FAC-VIN-2027-000257 du 22/11 sur N11.4) sont dans le total de leurs Z, '
                           'qu’aucune page ne détaille : le plan les tient pour des biens, hors FAC-PAR-2027-000303 (service, l. 175, « payée » sans date : le plan la met '
                           'payée en novembre, hypothèse du plan) ; chaque jour d’une facture compte au moins ses factures (FAC-PAR-2027-000321, 2 123,50 € le 23/11 : '
                           'Paris 11e ' + E(D['paris']['jours']['23/11/2027']['total']) + ' ce jour-là) ; les paiements de ces factures ne sont pas dans les modes du script '
                           '(encaissements au comptoir), et aucune page ne montre l’encaissé de Paris 11e ou de Vincennes ces jours-là (R14.1 montre le 02/11 et le 03/11, '
                           'fixés : FAC-PAR-2027-000301 y est payée le jour même). Partage entre Paris 11e '
                           '(70 %) et Vincennes (30 %) des ventes à 20 % qui restent : choix du plan, aucune page ne le fixe. Les jours fixés par une page restent (R14.1 : '
                           'Paris 11e 4 744,00 € le 02/11 et 4 241,00 € le 03/11 ; F6.8 : Vincennes). Les remises de carte de N10.5 tiennent (cartes du 17/11 : 3 892,00 € ; '
                           'du 30/11 : 4 320,50 €) ; REL-BQ01-20271203 (33 391,70 €) contient les cartes du 23/11 au 29/11 (' + E(TN['cartes_23_29_11']) + ') et laisse '
                           + E(3339170 - TN['cartes_23_29_11']) + ' aux espèces, chèques et virements. F6.3, E6.12 et E9.3 prennent ces ventes par nature (les 1 200,00 € à 0 % '
                           'de Montreuil en pièces détachées) et la liste des Z de novembre, un par jour et par établissement (l. 47, l. 112), 25 par page. Écart vu, '
                           'non corrigé : la balance N11.5 montre au 44585 « TVA d’une prestation en attente de son encaissement » un solde de 932,77 € C (12 755,27 € au '
                           'crédit, 11 822,50 € au débit, depuis l’ouverture) ; aucune facture montrée ne l’explique (celles de Montreuil de novembre vendent des biens) : '
                           'écart non expliqué, à vérifier par le plan de la TVA de SAS Mobile Express (des factures de services non montrées, encore dues au 03/12, '
                           'pourraient le porter ; rien ne le montre).',
                  option_b='Les pages de la TVA suivent les données d’avant (environ 38 133 € de TVA collectée) : une centaine de pages, la l. 178 et l’historique changent.',
                  option_c='Les ventes suivent F6.3 (119 982 € HT) : la TVA de novembre change, et la colonne de Montreuil de F6.3 contredit déjà les l. 112 et 150.',
                  regles='tva-exigible-et-regimes.md l. 17, l. 18, l. 19, l. 23, l. 46 ; livre-de-police-et-occasion.md l. 14, l. 67, l. 68, l. 72 ; donnees-fixes l. 42, '
                         'l. 112, l. 124, l. 126, l. 144, l. 150, l. 175 ; maquette/demo/fictif/m01.js l. 97 et l. 99 ; caisse-et-clotures.md l. 47 ; F10.1, F9.1, E6.3, E9.3, N7.4, F7.7, N11.4, N11.5, '
                         'R14.1, F6.8, N10.5, N11.2'),
    'QM133': dict(titre='Encaissements de services du 02/12 (561,60 €)',
                  option_a='Le 02/12, les services vendus (TPS1 248,26 € HT, 49,64 € de TVA, soit 297,90 € TTC) sont payés au comptoir ; la seule facture payée ce jour-là, '
                           'FAC-MTR-2027-000411 (45,90 €), vend un bien : « Encaissements des prestations de services » 561,60 € (dont 93,60 €) → 297,90 € (dont 49,64 €) sur '
                           'F9.2, E9.2, E9.4, E9.1 et l’index du module 09 (facture-electronique.md l. 56 : paiements de particuliers pour des services, par jour '
                           'd’encaissement). 561,60 € ne tenait pas : au plus 297,90 € + 45,90 €. Les autres jours de E9.1 (01/12 353,90 € … 23/11 451,80 €) restent : rien ne '
                           'les contredit. Le 93,60 de F6.3, E6.12 et E9.3 est un autre montant (« 9 493,60 € »).',
                  option_b='FAC-MTR-2027-000411 vend un service : 343,80 € dont 57,29 €.',
                  regles='facture-electronique.md l. 56 ; tva-exigible-et-regimes.md l. 17, l. 19, l. 46'),
    'QM134': dict(titre='Exportation et vente d’occasion des pages des catégories de l’e-reporting (F9.3, E9.2-…-marge-et-non-soumis)',
                  option_a='Ces deux pages montrent la journée du 01/12/2027 (Z-MTR-2027-000257, ER-MTR-2027-00' + '%02d' % (NER - 1) + '), où le script met, parmi les tickets, '
                           'une exportation expédiée par l’établissement hors de l’Union (150,00 €, 0 %, TNT1, facture-electronique.md l. 76-78) et la vente de l’iPhone SE (2022) '
                           'du rachat 2027-322 (l. 145), acheté 130,00 €, vendu 180,00 € : marge 50,00 € TTC, 41,67 € HT, 8,33 € de TVA, en TMA1 (l. 98-99 ; '
                           'caisse-et-clotures.md l. 52) ; TLB1 ' + E(ER1['TLB1'][0]) + ' HT ; TPS1 294,92 € HT et 58,98 € (les 353,90 € de services encaissés de E9.1) ; total déclaré '
                           + E(ER1['ht']) + ' HT et ' + E(ER1['tva']) + ' de TVA ; le total du Z-257 reste 2 977,92 € (l. 150). E9.2 garde le 02/12 sans exportation ni occasion.',
                  option_b='Les deux pages gardent le 02/12 : le Z-MTR-2027-000258 reçoit l’exportation et la vente d’occasion, et E9.2, E9.4 et les pages du Z-258 changent.',
                  regles='facture-electronique.md l. 56, l. 76-78, l. 98-99 ; caisse-et-clotures.md l. 51, l. 52 ; donnees-fixes l. 145, l. 150'),
    'QM135': dict(titre='Historique des CA3 de 2027 et TVA de novembre de la l. 178',
                  option_a='Vu en recoupant la TVA de novembre, non appliqué (à faire par un plan de la TVA de SAS Mobile Express) : le tableau « Déclarations de TVA 2027 » '
                           'de F10.1 montre des ventes en janvier (96 604 € HT) et en février (92 459 €), avant les premières ventes du 20/03/2027 (l. 112) : ces deux lignes '
                           'passent à 0 € de ventes et de TVA collectée ; de mars à octobre, les ventes de Paris 11e et de Vincennes du script suivent les ventes HT de '
                           'l’historique. La l. 178 donne 10 922,73 € de TVA de novembre (N10.7, semaine 4) ; F10.1 et F4.12 donnent 11 262,57 € (11 262 € déclarés) : '
                           'N10.7 prend 11 262,00 €, ses soldes de fin de semaine suivent, et la l. 178 est précisée. Niveau des ventes : pour tenir la TVA de novembre, '
                           'Paris 11e vend en moyenne ' + E(NIV['paris'][0]) + ' par jour en novembre, contre ' + E(NIV['paris'][1]) + ' en octobre, '
                           + E(NIV['paris'][2]) + ' le 01/12 et ' + E(NIV['paris'][3]) + ' le 02/12 (R14.1 fixe 4 744,00 € le 02/11 et 4 241,00 € le 03/11) ; '
                           'Vincennes ' + E(NIV['vincennes'][0]) + ' par jour en novembre, contre ' + E(NIV['vincennes'][1]) + ' en octobre, '
                           + E(NIV['vincennes'][2]) + ' le 01/12 et ' + E(NIV['vincennes'][3]) + ' le 02/12 (F6.8) : le plan de la TVA dira si ces niveaux '
                           'restent ou si l’historique et les jours d’avant et d’après changent.',
                  option_b='L’historique et la l. 178 restent ; les ventes du script de mars à octobre et les premières ventes du 20/03 changent.',
                  regles='donnees-fixes l. 112, l. 178 ; F10.1, F4.12, N10.7, R14.1, F6.8'),
    'QM136': dict(titre='Lignes E1 et F2 de la CA3 de novembre (FAC-MTR-2027-000398 et 000399)',
                  option_a='Vu en recoupant la TVA de novembre, non appliqué (à faire par un plan de la TVA de SAS Mobile Express) : Montreuil vend en novembre, à 0 %, '
                           'FAC-MTR-2027-000398 du 29/11 (livraison intracommunautaire à Handyteile Berlin GmbH, 600,00 €, N7.4) et 000399 du 30/11 (export vers le '
                           'Royaume-Uni expédié par l’établissement, 600,00 €, F7.7) ; declaration-de-tva.md l. 63 met les exportations en E1 et les livraisons '
                           'intracommunautaires en F2 ; or les pages qui montrent les lignes de la CA3 de novembre (F10.1, F10.2, F10.3, F10.10, E7.9, les quatre E10.3 et '
                           'leurs copies) n’ont ni E1 ni F2. Elles reçoivent E1 600 € et F2 600 € ; A1 (83 097 €) et la TVA ne changent pas.',
                  option_b='Les pages de la CA3 restent sans E1 ni F2, et FAC-MTR-2027-000398 et 000399 quittent novembre : contraire à la l. 124 (29/11 et 30/11) et à N7.4 et F7.7.',
                  regles='declaration-de-tva.md l. 63 ; donnees-fixes l. 124 ; N7.4, F7.7, F10.1, E10.3'),
    'QM137': dict(titre='FAC-PAR-2027-000321 (2 123,50 €) payée en espèces (l. 126, N10.6)',
                  option_a='Vu en recoupant les factures de Paris 11e : la l. 126 et trois pages N10.6 (recettes-documents-et-banque, recettes-marquer-une-recette, '
                           'recettes-recette-marquee) montrent FAC-PAR-2027-000321, 2 123,50 € TTC, payée en espèces le 25/11/2027 ; paiements-et-avoirs.md l. 26 refuse les '
                           'espèces, même en partie, pour une vente de plus de 1 000,00 € TTC. La place de marché la règle par virement le 25/11/2027 : « Espèces » → '
                           '« Virement » sur les trois pages, et la l. 126 est précisée (K21).',
                  option_b='Une partie en espèces jusqu’à 1 000,00 € : refusée aussi (l. 26 : même en partie).',
                  regles='paiements-et-avoirs.md l. 26 ; donnees-fixes l. 126 ; N10.6'),
}

# ------------------------------------------------------------------ erreurs des contrôles et changements qui les corrigent
pages = {x['page']: x for lt in P['lots'].values() for x in lt}


def cles(e):
    """Textes d'avant qu'un changement doit citer pour corriger l'erreur e (le texte de l'écran que l'erreur montre)."""
    t, k = e['ecran'], []
    m = re.search(r'Affichage de 1 à (\d+) sur (\d+)', t)
    if m:
        k.append(r'Affichage de 1 à %s sur %s\b' % m.groups())
    if 'lignes montrées' in t:
        k.append(r'^Ajout · ligne')
    for rx, f in ((r'« Tout » (\d+)', r'Tout %s\b'), (r'tuile « (\w+) » (\d+)', r'%s %s\b'), (r'^(Ventes \d+) ', r'%s\b'), (r'^(Tickets|Clôtures) (?:Séquence)?(\d+)', r'%s (?:Séquence )?%s\b'),
                  (r'(Total TTC : [\d ]+,\d\d €)', r'%s'), (r'(Règlement de [^–]+ de novembre – [\d ]+,\d\d)', r'%s'), (r'^(Total de la journée)', r'%s'), (r'après (TK-MTR-2027-\d+)', r'« %s '), (r'e-reporting du \S+ : ([\d ]+,\d\d €) TTC', r'%s')):
        m = re.search(rx, t)
        if m:
            k.append(f % tuple(re.escape(g) for g in m.groups()))
    if 'e-reporting du' in t:
        k.append(r'Total déclaré')
    return k


def couvre(page_err, ctl, err):
    cib = C.cible(page_err)[0]
    if err.get('regle') == 'suite':
        cib = 'images-module-1d/images-module-06-E6.7-fiche-cloture-documents-et-ereporting.html'
    x = pages.get(cib)
    if not x:
        return None
    ids = []
    for k in cles(err):
        ids += [i for i, ch in zip(x['ids'], x['changements']) if re.search(k, ch['texte']) and i not in ids]
    for i, ch in zip(x['ids'], x['changements']):
        if i in ids and ctl not in ch['erreurs']:
            ch['erreurs'].append(ctl)
            ajoutees.append((i, ctl))
    return (cib, ids) if ids else None


ajoutees = []
sans_issue, couvertes = [], {}
for k, ctl in (('compteurs', 'c-compteurs'), ('totaux', 'c-totaux'), ('caisses', 'c-caisses')):
    couvertes[k] = 0
    for e in AV[k]['erreurs']:
        r = couvre(e['page'], ctl, e)
        if r:
            couvertes[k] += 1
            e['corrigee_par'] = '%s (%s)' % (r[0], ', '.join(r[1]))
        else:
            rs = ('QM134 a : journée de l’exportation et de la vente d’occasion' if e.get('regle') == 'e-reporting' else
                  'QM131 a : règlement au 512 égal à sa charge' if e.get('regle') == '512' else 'aucun changement du plan ne cite le texte de l’écran que montre l’erreur')
            sans_issue.append(dict(controle=k, page=e['page'], ecran=e['ecran'], raison=rs))
json.dump({k: v['erreurs'] for k, v in AV.items()}, open(ICI + 'o-erreurs-et-changements.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
CONNUES = [  # contradictions vues, qu'aucun contrôle n'attrape, chacune avec sa question
    ('images-module-11/N11.4-grand-livre-administrateur.html', 'QM131 (non appliqué) : assurance réglée le 04/11 par virement, prélevée le 15/11 sur N10.5 ; honoraires réglés le 04/11, pièce du 18/11'),
    ('images-module-11/N11.2-ecritures.html', 'QM131 (non appliqué) : loyers de décembre 4 560,00 € et 3 720,00 €, assurance 760,00 € (et N11.3, F16.8, leurs copies) ; X9.1 2 160,00 € ; N10.5 prélève 3 480,00 € le 01/12'),
    ('images-module-10/F10.1-tva-lignes-de-la-ca3-en-euros.html', 'QM135 (non appliqué) : ventes de janvier et février 2027 avant les premières ventes du 20/03 (l. 112) ; mars à octobre non recoupés'),
    ('images-module-10/N10.7-tresorerie-semaines-a-venir.html', 'QM135 (non appliqué) : TVA de novembre 10 922,73 € (l. 178) contre 11 262,57 € (F10.1, F4.12)'),
    ('images-module-10/F10.1-tva-lignes-de-la-ca3-en-euros.html', 'QM136 (non appliqué) : ni E1 (FAC-MTR-2027-000399, export, 600,00 €) ni F2 (FAC-MTR-2027-000398, '
     'livraison intracommunautaire, 600,00 €) ; de même F10.2, F10.3, F10.10, E7.9, les quatre E10.3 et leurs copies'),
]
for pg, rs in CONNUES:
    sans_issue.append(dict(controle='aucun contrôle (contradiction connue)', page=pg, ecran='', raison=rs))

# ------------------------------------------------------------------ plan.json
changements = []
for lt, ps in P['lots'].items():
    for x in ps:
        for i, ch in zip(x['ids'], x['changements']):
            changements.append(dict(id=i, point='K', etiquette=ch['texte'].split(' · ')[0], texte=ch['texte'], regles=ch['regles'], pages=1, page=x['page'], lot=lt,
                                    erreurs=ch['erreurs']))
pages_a_creer = sorted(x['page'] for ps in P['lots'].values() for x in ps if x['facon'] == 'part' and not os.path.exists(C.EC + x['page']))
qs = {}
for k, v in Q.items():
    ids = [c['id'] for c in changements if re.search(r'\b%s a\b' % k, c['regles'] + ' ' + c['texte'])]
    qs[k] = dict(v, changements=ids, application={'QM135': 'option a non appliquée : question à l’éditeur', 'QM136': 'option a non appliquée : question à l’éditeur',
                                                  'QM131': 'option a appliquée pour les montants ; dates, modes et loyers de décembre non appliqués'}.get(
        k, 'option a appliquée (décision de Claude, option recommandée)'))
controles = [
    dict(sorte='compteurs', script='controles/c-compteurs.py', quoi='onglet ou pied ≠ ses lignes', avant=AV['compteurs']['nombre'], corrigees=couvertes['compteurs'],
         apres=AV['compteurs']['nombre'] - couvertes['compteurs'], sortie_avant='controles/resultats/avant/compteurs.json'),
    dict(sorte='totaux', script='controles/c-totaux.py', quoi='pied ou tuile ≠ ses lignes', avant=AV['totaux']['nombre'], corrigees=couvertes['totaux'],
         apres=AV['totaux']['nombre'] - couvertes['totaux'], sortie_avant='controles/resultats/avant/totaux.json'),
    dict(sorte='caisses', script='controles/c-caisses.py (nouveau)', quoi='compteur sous le numéro, grand total ≠ réel du dernier Z, contenu d’un Z ≠ son total, '
         'grands totaux entre deux Z, ticket hors de sa suite, relevé faux (paiements hors des caisses montrés compris), e-reporting d’une journée différent d’une page à l’autre, règlement au 512 ≠ charge', avant=AV['caisses']['nombre'], corrigees=couvertes['caisses'],
         apres=AV['caisses']['nombre'] - couvertes['caisses'], sortie_avant='controles/resultats/avant/caisses.json'),
]
# après mesuré : c-caisses relancé sur les écrans « après » (controles/c-caisses-apres.py) ; compteurs et totaux lisent les tableaux, pieds et
# onglets de la vue de la page, que la simulation en texte n'atteint pas : leur après reste calculé (erreurs d'avant moins celles qu'un changement cite)
_AP = ICI + 'controles/resultats/apres/caisses.json'
AP = json.load(open(_AP, encoding='utf-8')) if os.path.exists(_AP) else None
for x in controles:
    x['par_regle'] = {}
    x['raisons'] = {}
    x['apres_calcule'] = x['apres']
    x['apres_mesure'] = None
    x['comment'] = 'calculé, non mesuré : avant moins les erreurs qu’un changement du plan cite (le contrôle lit les tableaux, pieds et onglets de la page)'
if AP is not None:
    controles[2]['apres_mesure'] = AP['nombre']
    controles[2]['apres'] = AP['nombre']
    controles[2]['sortie_apres'] = 'controles/resultats/apres/caisses.json'
    controles[2]['comment'] = 'mesuré : controles/c-caisses-apres.py, les huit règles de c-caisses.py sur les écrans « après » (%s)' % AP['notes'][1][:160]
    for e in AP['erreurs']:
        sans_issue.append(dict(controle='caisses', page=e['page'], ecran=e['ecran'], raison='après mesuré : ' + str(e['attendu'])[:160]))
for e in AV['caisses']['erreurs']:
    controles[2]['par_regle'][e['regle']] = controles[2]['par_regle'].get(e['regle'], 0) + 1
for e in sans_issue:
    for x in controles:
        if x['sorte'] == e['controle']:
            x['raisons'][e['raison']] = x['raisons'].get(e['raison'], 0) + 1
plan = dict(
    base='maquette au commit c88b3302 (plan V, lots V1 à V6), avant la passe C du plan V (qui ne change aucun texte d’écran) ; contrôles relancés sur cet état par les copies de '
         'etude-caisses/controles (resultats/avant)',
    lots=P['lots'], titres_des_lots=P['titres_des_lots'], ordre_des_lots=P['ordre_des_lots'], nombre_de_pages=P['nombre_de_pages'],
    changements=changements, questions=qs, pages_retirees=[], nouveaux_ecrans=[], pages_a_part_a_creer=pages_a_creer,
    erreurs_sans_issue=sans_issue, controles=controles,
    donnees='donnees-caisses.json (scripts/generer_caisses.py ; o-verifications.txt : %s)' % open(ICI + 'o-verifications.txt', encoding='utf-8').readline().strip(),
    passe_c=dict(pages_a_part_creees=['images-module-1d/' + p.replace('/', '-') for p in PASSE_C],
                 touchees_par_ce_plan=[p for p in PASSE_C if any(C.cible(p)[0] == x or p == x for x in pages)],
                 note='si un lot touche l’un de ces cinq écrans d’origine, sa façon devient « corriger la page à part existante » ; aucun n’est touché'),
    pages_sans_changement=P['pages_sans_changement'],
    points={'K': dict(ligne='consignes-etude-caisses.md (QM96 a : plan à part des caisses de SAS Mobile Express)', changements=[c['id'] for c in changements],
                      sans_changement='images-module-06/N6.5-mois-en-cours.html : « Clôtures du jour déjà produites 2 » (Z-MTR-2027-000257 et 000258) et « Prochaine clôture du jour 03/12/2027 à minuit » sont justes, rien à changer')},
)
json.dump(plan, open(ICI + 'plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ questions.txt
with open(ICI + 'questions.txt', 'w', encoding='utf-8') as f:
    f.write('Questions du plan à part des caisses (option a appliquée : décision de Claude, option recommandée)\n')
    for k, v in qs.items():
        f.write('\n%s · %s\n  a) %s\n  b) %s\n' % (k, v['titre'], v['option_a'], v['option_b']))
        if v.get('option_c'):
            f.write('  c) %s\n' % v['option_c'])
        f.write('  Règles : %s\n  Changements : %s\n' % (v['regles'], ', '.join(v['changements']) or '— (données du script seulement)'))

# ------------------------------------------------------------------ donnees-fixes-proposees.md
z258 = M['z258']
c9 = M['clotures_du_mois'][8]
LIGNES = [
    ('K1', 'Grands totaux de Montreuil (précise la l. 150, QM115 a) : AV-MTR-2027-000037 (01/12, 600,00 €) et 000038 (02/12, 59,00 €) entrent dans les Z-MTR-2027-000257 et '
           '000258 (« Avoirs 1 ») ; le Z-258 a %s de réel et %s d’absolu (avoirs cumulés 2 096,40 €) ; la fin de novembre garde 398 245,60 €, 401 120,40 € et '
           '1 437,40 € d’avoirs (1 319,36 € utilisés en crédit, 118,04 € remboursés par virement).' % (E(z258['reel']), E(z258['absolu']))),
    ('K2', 'Contenu du Z-MTR-2027-000258 (QM115 a, QM117 a) : 23 tickets (2 616,81 €), FAC-MTR-2027-000410 et 000411 aux particuliers (99,90 €), AV-MTR-2027-000038 à un '
           'professionnel (−59,00 €) ; net des particuliers 2 716,71 € à 20 %% (25 ventes, l’e-reporting du 02/12) ; encaissements CB %s, espèces %s, chèque %s, '
           'total %s ; crédit d’avoir utilisé 59,00 € ; total de la journée 2 657,71 €.' % (E(z258['encaissements']['CB']), E(z258['encaissements']['ESP']), E(z258['encaissements']['CHQ']), E(z258['encaisse']))),
    ('K3', 'Factures de Montreuil non montrées (précise la l. 124, QM117 a) : FAC-400 à 402 le 30/11 (89,90 ; 64,90 ; 129,00 €) et FAC-403 à 406 le 01/12 (49,90 ; 74,90 ; '
           '119,00 ; 39,90 €), à des professionnels, payées par virement le jour même ; FAC-407 600,00 €, FAC-408 358,80 €, FAC-409 145,00 € le 01/12 ; FAC-410 54,00 € '
           '(Marion Lefèvre, due) et FAC-411 45,90 € (Julie Bernard, carte, 16:30, R. Diallo) le 02/12 ; FAC-1 à 383 (hors 262) sont des factures aux professionnels '
           'non montrées, du 22/03 au 07/09. Les paiements saisis hors du comptoir (virements, chèque de FAC-MTR-2027-000397) n’entrent dans aucun relevé '
           'de vendeur, seulement dans la clôture ; les relevés de Montreuil les montrent par journée sous la liste (« Hors des caisses » : ' + HORS_TXT + ').'),
    ('K4', 'RAC-MTR-2027-000009 (300,00 €), reçu le dimanche 28/11, est saisi le 29/11 et compte dans le Z-MTR-2027-000255 (précise la l. 125, QM116 a).'),
    ('K5', 'Ventes nettes des particuliers de Montreuil par mois (précise la l. 112) : mars 12 480,00 € (CLM-MTR-2027-000001, Z-1 à 12), avril 31 260,00 € (CLM-2), '
           'mai 34 115,60 € (CLM-3), puis juin à novembre comme N6.5 ; lignes sur la marge 8 500,00 € d’avril à octobre ; reçus d’acompte RAC-1 à 7 de 150,00 € '
           '(10/04 au 16/10).'),
    ('K6', 'Clôtures automatiques de Montreuil au 02/12 : 11 (25/03, 18/04, 23/05, 27/06, 15/08, 19/09, 24/10, 25/11, 28/11, 29/11, 02/12) ; les autres par H. Perrin.'),
    ('K7', 'Listes de Montreuil au 03/12/2027 à 09:08, « Toutes les dates » (QM118 a) : %s clôtures du jour (Total TTC %s) ; ventes %s (413 factures dont 2 brouillons, '
           '8 192 tickets ; Total TTC %s) ; paiements %s (%s reçus) ; registre : six chaînes, %s événements.' % (
               M['liste_clotures']['nombre'], E(M['liste_clotures']['total_ttc']), '{:,}'.format(M['liste_ventes']['tuile_ventes']).replace(',', ' '),
               E(M['liste_ventes']['total_ttc']), '{:,}'.format(M['liste_paiements']['nombre']).replace(',', ' '), E(M['liste_paiements']['recus']),
               '{:,}'.format(M['registre']['total_evenements']).replace(',', ' '))),
    ('K8', 'Relevés de Montreuil : la caisse de chaque vendeur s’ouvre à sa première vente ; heures d’ouverture des relevés montrés (30/11, 01/12, 02/12) gardées ; '
           'le 02/12, H. Perrin 12 ventes 1 536,01 €, encaissé 1 482,01 €, reste dû 54,00 € (FAC-410) ; R. Diallo 13 ventes 1 180,70 €.'),
    ('K9', 'CLM-MTR-2027-000009 (QM122 a) : net 40 850,10 €, factures aux professionnels (10) 7 732,41 €, avoirs aux professionnels (1) 118,04 €, aucun avoir aux particuliers ; '
           'encaissements CB %s, espèces %s, chèque %s, virement %s.' % (E(c9['encaisse']['CB']), E(c9['encaisse']['ESP']), E(c9['encaisse']['CHQ']), E(c9['encaisse']['VIR']))),
    ('K10', 'Six charges de novembre que la liste en extrait ne montre pas (précise la l. 149, QM121 a), prises de F4.12-charges-aide-du-fournisseur, qui les montre : ' + ' ; '.join('%s %s (%s, %s) %s TTC, TVA %s' % (
        x['type'], x['etablissement'], x['fournisseur'], x['numero'], E(x['ttc']), E(x['tva'])) for x in D['charges_de_novembre_ajoutees']) + '.'),
    ('K11', 'Remises de carte du 22/11/2027 (QM126 a) : une par clôture du 21/11 : Montreuil %s, Paris 11e %s, Vincennes %s.' % (
        E(D['remises_carte_du_22_11']['MTR']), E(D['remises_carte_du_22_11']['PAR']), E(D['remises_carte_du_22_11']['VIN']))),
    ('K12', 'Pages E8.9 (VGO, LOR, LYP) : histoire de caisse de Montreuil sous leur code, état illustratif (QM119 a).'),
    ('K13', 'Suite Stripe (précise la l. 131, QM120 a) : sur F23.1, l’encaissé du Z-258 est 2 839,77 € (177,06 € en ligne pour FAC-MTR-2027-000394 à 14:05) ; '
            'les grands totaux ne changent pas.'),
    ('K14', 'R23.1 : le Z-MTR-2027-000228 du 02/11 n’a aucun paiement en ligne (Stripe branché le 15/11, l. 170) : 1 919,00 € (QM124 a).'),
    ('K15', 'Registre : chaîne « Événements » à 310 au 03/12 à 09:08 ; l’événement 308 (NON_RESIDENT_DECLARE, 02/12 à 17:29:10, R. Diallo) porte sur TK-MTR-2027-008187 (QM127 a).'),
    ('K16', 'E-reporting de Montreuil (QM128 a ; SAS Mobile Express, 7 salariés, l. 138 : PME ou microentreprise, obligée depuis le 01/09/2027) : %d journées du 01/09 au '
            '02/12/2027 (ER-MTR-2027-0001 à %04d), une par journée avec des ventes aux particuliers, dimanche 21/11 compris ; base : net des particuliers de chaque Z, '
            'plus la marge des lignes d’occasion (TMA1) ; Base HT %s, TVA %s ; le 02/12 : TLB1 2 015,66 € HT (403,15 €), TPS1 248,26 € HT (49,64 €), total 2 263,92 € HT '
            'et 452,79 € de TVA ; services encaissés le 02/12 : 297,90 € dont 49,64 € (QM133 a).' % (NER, NER, E(BASE_HT), E(TVA_ER))),
    ('K17', 'Journée du 01/12 de Montreuil (QM134 a) : parmi ses 20 tickets, une exportation expédiée hors de l’Union (150,00 €, 0 %%) et la vente de l’iPhone SE (2022) · noir '
            'du rachat 2027-322 (acheté 130,00 €, vendu 180,00 €, marge 50,00 €) ; total du Z-257 2 977,92 € ; e-reporting : TLB1 %s HT (%s), TPS1 294,92 € HT (58,98 €), '
            'TNT1 150,00 €, TMA1 41,67 € (8,33 €).' % (E(ER1['TLB1'][0]), E(ER1['TLB1'][1]))),
    ('K18', 'Grand livre 512 de novembre (QM131 a) : règlements égaux aux charges de F4.12 (loyers de Montreuil 3 480,00 € et de Vincennes 3 960,00 €, assurance 410,00 €, '
            'honoraires 1 320,00 €) ; période du 01/11 au 03/12/2027 : débits 128 473,86 €, crédits 139 255,34 €, solde 185 382,23 € D au 03/12, le même que la balance au 03/12.'),
    ('K19', 'Ventes de novembre (QM132 a) : Montreuil %s à 20 %% et 1 200,00 € à 0 %% (FAC-MTR-2027-000398 et 000399) ; Paris 11e %s ; Vincennes %s, dont huit '
            'téléphones d’occasion (prix 4 968,30 €, marge 1 706,93 € HT, TVA 341,37 €), chacun racheté à un particulier et inscrit au livre de police de Vincennes '
            'avant sa vente (prix d’achat 2 920,00 € en tout ; numéros d’ordre à la suite de ceux de Vincennes, non montrés) : %s ; ventes à 20 %% des trois '
            'établissements 97 668,00 € TTC, soit la TVA de novembre de F10.1 ; factures de Paris 11e et de Vincennes de novembre : des biens, hors '
            'FAC-PAR-2027-000303 (service payé en novembre, hypothèse du plan) ; le Z de chaque jour d’une facture compte au moins ses factures (Paris 11e '
            'le 23/11 : %s, dont FAC-PAR-2027-000321 2 123,50 €) ; leurs paiements ne sont pas dans les modes (encaissements au comptoir) ; '
            'cartes du 17/11 3 892,00 € et du 30/11 4 320,50 € (N10.5).'
            % (E(TN['montreuil_20']), E(TN['paris']), E(TN['vincennes']),
               ', '.join('%s %s (achat %s)' % (x['date'][:5], E(x['prix']), E(x['achat'])) for x in D['occasions_de_novembre']),
               E(D['paris']['jours']['23/11/2027']['total']))),
    ('K20', 'Assurance sans TVA (QM129 a) ; ventes du dimanche 28/11 à Vincennes et à Paris 11e, Montreuil sans caisse ce jour-là (l. 165) et ouvert '
            'les autres dimanches (QM130 a).'),
    ('K21', 'FAC-PAR-2027-000321 (2 123,50 €, du 23/11/2027) est payée par virement le 25/11/2027, pas en espèces (précise la l. 126, QM137 a ; '
            'paiements-et-avoirs.md l. 26).'),
]
with open(ICI + 'donnees-fixes-proposees.md', 'w', encoding='utf-8') as f:
    f.write('# Données fixes proposées par le plan à part des caisses\n\nLignes sans numéro, à ajouter à donnees-fixes-des-images.md ; elles précisent, sans les réécrire, '
            'les l. 112, 124, 125, 131, 138, 145, 149, 150 et 178. Chiffres : donnees-caisses.json (scripts/generer_caisses.py).\n\n')
    for k, t in LIGNES:
        f.write('- %s · %s\n' % (k, t))

# ------------------------------------------------------------------ inventaire
MT = r'−? ?\d{1,3}(?: \d{3})*,\d\d €'
FIXE = [(r'Z-MTR-2027-00025[4-8]|Grand total perpétuel', 'l. 150'), (r'FAC-MTR-2027-000(?:3[89]\d|4[01]\d)', 'l. 124'), (r'AV-MTR-2027-0000[34]\d', 'l. 131'),
        (r'TK-MTR-2027-0081[0-9]\d', 'l. 146 et l. 194'), (r'RAC-MTR', 'l. 125'), (r'chiffrées sur 15|Lignes 1 à', 'l. 149'), (r'Z-MTR-2027-000228', 'l. 170'),
        (r'CLM-MTR|CLE-MTR', 'l. 112 et l. 150')]
inv = []
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
for lt, ps in P['lots'].items():
    for x in ps:
        if x['facon'] == 'copie':
            continue
        code = 'MTR'
        m = re.search(r'Z-([A-Z]{3})-2027', ' '.join(ch['texte'] for ch in x['changements']))
        if m:
            code = m.group(1)
        if 'remises' in x['groupes']:
            code = 'MTR, PAR, VIN'
        if 'charges' in x['groupes'] or 'gl411' in x['groupes']:
            code = 'société'
        for i, ch in zip(x['ids'], x['changements']):
            for a, b in PAIRE.findall(ch['texte']):
                dt = re.search(r'\d\d/\d\d/\d{4}', a)
                lf = next((l for rx, l in FIXE if re.search(rx, a)), '')
                inv.append(dict(page=x['page'], source=x['source'], etablissement=code, date=dt.group(0) if dt else '03/12/2027 à 09:08 (état de la page)',
                                valeur=a, valeur_du_plan=b, ligne_des_donnees_fixes=lf, changement=i))
contra = [dict(controle='caisses', regle=e['regle'], page=e['page'], ecran=e['ecran'], attendu=e['attendu']) for e in AV['caisses']['erreurs']]
json.dump(dict(chiffres=inv, contradictions=contra, nombre=len(inv)), open(ICI + 'inventaire.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(ICI + 'o-inventaire.txt', 'w', encoding='utf-8') as f:
    f.write('Inventaire des chiffres de caisse de SAS Mobile Express montrés par les pages et changés par le plan : %d chiffres, %d pages ; '
            '%d contradictions trouvées par controles/c-caisses.py\n' % (len(inv), len(set(x['page'] for x in inv)), len(contra)))
    f.write('\nContradictions (c-caisses, état d’aujourd’hui)\n')
    for e in contra:
        f.write('  [%s] %s | %s | attendu : %s\n' % (e['regle'], e['page'], e['ecran'][:140], str(e['attendu'])[:160]))
    f.write('\nChiffres (page · établissement · date · valeur → valeur du plan · ligne des données fixes · changement)\n')
    for x in inv:
        f.write('  %s · %s · %s · « %s » → « %s » · %s · %s\n' % (x['page'], x['etablissement'], x['date'], x['valeur'][:150], x['valeur_du_plan'][:150],
                                                              x['ligne_des_donnees_fixes'] or '—', x['changement']))

# ------------------------------------------------------------------ plan.md
nch = len(changements)
with open(ICI + 'plan.md', 'w', encoding='utf-8') as f:
    w = f.write
    w('# Plan à part des caisses de SAS Mobile Express\n\n')
    w('Étude seulement (QM96, option a). Données : `donnees-caisses.json`, écrit par `scripts/generer_caisses.py` (déterministe, centimes entiers ; '
      '%s vérifications, toutes justes : `o-verifications.txt`).\n\n' % open(ICI + 'o-verifications.txt', encoding='utf-8').readline().split(' : ', 1)[1].split(',')[0].strip())
    w('## Synthèse\n\n')
    ncop = sum(1 for x in pages.values() if x['page'] in C.SOURCE_DE or x['page'] in C.COPIES)
    w('- %d pages, dont %d page à part de 1d à créer (%s) ; pages qui ont des copies ou en sont : %d (groupes_de_copies relus) ; %d changements ; %d lots (K1 à K%d, 35 pages au plus).\n' % (
        P['nombre_de_pages'], len(pages_a_creer), ', '.join(pages_a_creer), ncop, nch, len(P['lots']), len(P['lots'])))
    w('- Après chaque lot, la porte du lot relit l’écran ; la passe C du plan V ne change aucun texte d’écran, mais une page qu’elle touche se relit avant son lot '
      '(`scripts/faire_plan_caisses.py` revérifie que chaque texte d’avant est encore à l’écran). Le plan ne compte jamais les lignes de bande d’une page.\n')
    if os.path.exists(ICI + 'o-simulation-porte.txt'):
        w('- Porte des lots simulée sur les écrans « après » (scripts/simuler_porte.py : paires appliquées dans l’ordre, puis les règles de etude-v/verif/porte-lot-v.py) : %s\n'
          % open(ICI + 'o-simulation-porte.txt', encoding='utf-8').readline().split(' : ', 1)[1].strip())
    w('- « Après » des contrôles : pour c-caisses, mesuré sur les écrans « après » ; pour c-compteurs et c-totaux, calculé (nombre attendu une fois les lots passés) ; chaque erreur d’avant est rattachée au changement qui remplace le texte qu’elle montre '
      '(`o-erreurs-et-changements.json`, champ « corrigee_par »).\n')
    w('- Chaque texte d’avant est pris sur l’écran de sa page aujourd’hui (lecture de la porte des lots) : %d paires, toutes présentes (scripts/faire_plan_caisses.py le vérifie).\n'
      % sum(len(PAIRE.findall(c['texte'])) for c in changements))
    w('- Contrôles, avant → après le plan :\n')
    for x in controles:
        w('  - %s : %d → %d, %s ; %d corrigées par un changement du plan%s\n' % (x['sorte'], x['avant'], x['apres'], x['comment'], x['corrigees'],
                                                                        (' ; ' + ', '.join('%s %d' % kv for kv in x['par_regle'].items())) if x['par_regle'] else ''))
    w('- c-caisses.py, deux règles précisées : la règle 8 ne signale un règlement au 512 que s’il ne vaut aucune charge montrée de même sorte (l’avant passe de '
      '32 à 31 : le faux positif des honoraires de X9.4 part) ; la règle 6 ajoute aux relevés des vendeurs les paiements saisis hors des caisses que la page '
      'montre (note « Hors des caisses », QM117 a ; l’avant reste à 31, aucune page ne la montrant encore).\n')
    w('- Erreurs sans issue : %d (%d des contrôles, %d contradictions connues qu’aucun contrôle n’attrape), toutes dans plan.json, « erreurs_sans_issue » :\n' % (
        len(sans_issue), sum(1 for e in sans_issue if e['controle'] != 'aucun contrôle (contradiction connue)'), len(CONNUES)))
    for e in sans_issue:
        w('  - %s · %s · %s\n' % (e['controle'], e['page'], e['raison']))
    w('- Grands livres : le 411 et le 707 sont refaits en entier ; au 512, les quatre règlements de novembre et les totaux de la période suivent F4.12, et la balance N11.5 '
      'suit (QM131) ; la période du grand livre finit le 03/12 : son solde ne se compare pas au relevé du 30/11 (198 490,13 €). Dates et modes de paiement au 512, '
      'loyers de décembre : QM131, non appliqués (aucune ligne inventée).\n')
    w('- Passe C du plan V : aucune des cinq pages à part qu’elle crée (%s) n’est touchée par ce plan.\n' % ', '.join(p.split('/')[-1] for p in PASSE_C))
    w('- Questions : QM115 à QM%d, option a appliquée (décision de Claude, option recommandée), sauf QM135 et QM136 (questions seules) et, dans QM131, les dates et modes '
      'de paiement et les loyers de décembre ; `questions.txt`.\n' % (114 + len(Q)))
    w('- Données fixes proposées : `donnees-fixes-proposees.md` (K1 à K%d).\n' % len(LIGNES))
    w('- Non tranché (question écrite, option a non appliquée) : dates et modes des règlements au 512 et loyers de décembre (QM131) ; historique des CA3 de 2027 et '
      'TVA de novembre de la l. 178 (QM135) ; lignes E1 et F2 de la CA3 de novembre (QM136). Recoupé et tenu : TVA collectée de novembre (QM132 : ventes de Paris 11e et de Vincennes refaites, ventes à 0 % de Montreuil hors du taux de 20 %, occasions toutes à Vincennes ; solde du 44585 non expliqué par les factures montrées), services encaissés du 02/12 (QM133). Autres : l’avoir d’annulation de TK-MTR-2027-008192 '
      '(AV-MTR-2027-000042) et décembre après le 03/12 à 09:08, laissés en état illustratif (QM123 a) ; les ventes du dimanche 28/11 à Vincennes et à Paris 11e (QM130 a) ; le détail des acomptes dans les fiches CLM et CLE (non montré par N6.5, non ajouté) ; les virements des factures aux professionnels hors des relevés de vendeur (QM117 a, l. 18 se tait).\n')
    w('- Dérogation à une valeur fixée : l’absolu du Z-MTR-2027-000258 (406 756,03 €, l. 150) et « aucun avoir » des Z de E26.5 ne tiennent pas avec AV-MTR-2027-000037 '
      'et 000038 de la l. 131 ; QM115 a les garde et passe l’absolu à 408 074,03 € (caisse-et-clotures.md l. 49 et l. 68). À confirmer par l’éditeur.\n\n')
    w('## Valeurs fixées et valeurs montrées\n\n')
    w('- Données au script et égales : N6.5 (398 245,60 € ; 401 120,40 € ; 1 437,40 € d’avoirs), Z de E26.5 (29/11 à 02/12), Z-254 (394 838,88 € ; 397 713,68 €), '
      'Z-258 réel 403 881,23 €, tickets de la l. 144 et de la l. 146, Clôtures 258, Clôtures automatiques 11, 177,06 €.\n')
    w('- Changées, avec leur raison : absolu du Z-258 406 756,03 € → 408 074,03 € (QM115) ; 872 → 8 605 ventes, 864 → 8 603 paiements, 54 → 258 clôtures '
      '(une suite continue depuis le 20/03, l. 112) ; « 17 ventes » et 1 640,00 € → 25 ventes et 2 716,71 € ; 2 834,77 € → 2 839,77 € (QM120) ; e-reporting du 02/12 : '
      'TLB1 1 966,48 € → 2 015,66 € HT, total déclaré 2 214,74 € → 2 263,92 € HT, ER-MTR-2027-0051 → 0092, 51 → %d journées, Base HT 77 723,42 € → %s, TVA 15 545,43 € → %s (QM128) ; '
      'services encaissés le 02/12 561,60 € → 297,90 € (QM133) ; F9.3 et E9.2-…-marge : journée du 01/12 (QM134) ; 512 : 4 560,00 → 3 480,00 €, 3 720,00 → 3 960,00 €, '
      '760,00 → 410,00 €, solde 184 192,23 → 185 382,23 € D (QM131) ; F6.3 : 119 982 € HT → ventes des données (QM132) ; '
      'charges ajoutées prises de F4.12 (QM121).\n\n' % (NER, E(BASE_HT), E(TVA_ER)))
    w('## Lots\n\n')
    for lt, ps in P['lots'].items():
        w('### %s · %s (%d pages)\n\n' % (lt, P['titres_des_lots'][lt], len(ps)))
        for x in ps:
            w('- `%s` — %s ; %s\n' % (x['page'], x['facon_texte'], x['compte'] or 'compte de sa source'))
            for i, ch in zip(x['ids'], x['changements']):
                t = ch['texte'] if len(ch['texte']) <= 700 else ch['texte'][:700] + ' […] (texte entier : plan.json, ' + i + ')'
                w('  - %s %s — %s%s\n' % (i, t, ch['regles'], (' ; erreurs : ' + ', '.join(ch['erreurs'])) if ch['erreurs'] else ''))
        w('\n')
    w('## Questions\n\n')
    for k, v in qs.items():
        w('### %s · %s\n\n- a) %s\n- b) %s\n' % (k, v['titre'], v['option_a'], v['option_b']))
        if v.get('option_c'):
            w('- c) %s\n' % v['option_c'])
        w('- Règles : %s\n- Changements : %s\n\n' % (v['regles'], ', '.join(v['changements']) or '— (données du script seulement)'))
print('étiquettes d’erreur ajoutées', len(ajoutees), ajoutees[:12])
print('plan.json', len(changements), 'changements ; contrôles', [(x['sorte'], x['avant'], x['apres']) for x in controles], '; sans issue', len(sans_issue), '; inventaire', len(inv))
