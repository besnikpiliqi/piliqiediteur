"""Plan des écrans d'abonnement (lots AB1 à AB4), qui remplace les lots W4 et W5 du plan W.
Écrit etude-abonnements/plan.json (format de etude-w/plan.json) et plan.md, et vérifie chaque paire « avant » → « après » :
le texte d'avant doit être à l'écran de la page de base au commit c88b3302 (ecrans88.json, scripts/dump88.py), le texte d'après
sans guillemets ni flèche. Usage : python3 -I faire_plan.py"""
import json
import re
import sys

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/scripts')
import lignes_reelles  # noqa: E402
import lire88  # noqa: E402
import montants_plan  # noqa: E402

R = '/tmp/claude-0/s/776445562285/scratchpad/'
ICI = R + 'etude-abonnements/'
E = json.load(open(ICI + 'ecrans88.json', encoding='utf-8'))
W = json.load(open(R + 'etude-w/plan.json', encoding='utf-8'))
K = json.load(open(R + 'etude-caisses/plan.json', encoding='utf-8'))
assert not montants_plan.verifier(), montants_plan.verifier()
assert not lignes_reelles.verifier(), lignes_reelles.verifier()

M24, D24, C24 = 'images-module-24/', 'images-module-1d/images-module-24-', 'images-module-1c/images-module-24-'


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u202f', ' ').replace('\u00a0', ' ')).strip()


def sep(s):
    return re.sub(r'\s+', ' ', ns(s).replace('·', ' ')).strip()


def ecran(rel):
    if rel in E:
        return E[rel]['ecran'] or ''
    return lire88.ecran(rel) or ''


def bande(rel):
    if rel in E:
        return E[rel]['bande'] or []
    return lire88.bande(rel) or []


# ------------------------------------------------------------------------------------------------ changements
# QM175 (décision de Claude, option recommandée, 19/12/2026) : la ligne de la CA3 de la page des formules, vraie de chaque formule
CA3_ETENDUE = 'Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous'
CA3_COMPLETE = 'Votre déclaration de TVA déposée par votre cabinet, après votre accord'
CA3_DIT = ('dans l’Étendue, « %s » ; dans la Complète, au groupe « Votre comptable », « %s »' % (CA3_ETENDUE, CA3_COMPLETE))
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')


def ch(texte, regles, quoi=None):
    """Un changement : son texte (paires « avant » → « après »), ses règles, et la ligne de bande à ajouter."""
    if quoi is None:
        quoi = PAIRE.sub(lambda m: '« %s »' % m.group(2), texte)
    # citations : lignes réelles du commit 31ef574e de la branche des règles (scripts/lignes_reelles.py)
    regles = lignes_reelles.cite(regles)
    return {'texte': texte, 'regles': regles, 'bande': '%s (%s)' % (quoi, regles), 'erreurs': []}


def P(a, b, regles, note='', etiquette='Changé', quoi=None):
    t = '%s · « %s » → « %s »' % (etiquette, a, b) + (' ; ' + note if note else '')
    return ch(t, regles, quoi)


def A(texte, regles):
    return ch('Ajout · ' + texte, regles)


Q241 = A('ligne de bande seule : « Q24.1 close le 19/12/2026 : formules, prix et options sont ceux de la page des quatre formules '
         'acceptée par l’éditeur ; le prestataire d’encaissement et la plateforme restent des exemples (Q24.4, Q24.5). » ; '
         'l’ancienne ligne Q24.1 reste telle quelle au-dessus', 'A1')

# ---- textes partagés de la page « Abonnement »
UNPRIX = 'Un seul prix, sans limite : caisses, comptes, documents, plateforme agréée et export au départ.'
PRIX49 = ('49,00 € HT par établissement ouvert et par mois, tout compris, au jour près. Prix fictif Vous ne payez que les jours où '
          'chaque établissement est ouvert.')
ENTETE, ENTETE2 = 'Établissement Jours comptés HT prévu Taux', 'Ligne Jours ou nombre HT prévu Taux'
COMPLETE = 'Formule Complète · chaque mois · tout de l’Étendue, plus la comptabilité générale, votre comptable et le paiement par lien.'
ETENDUE = ('Formule Étendue · chaque mois · tout de l’Essentielle, plus la TVA en temps réel, les charges, les chiffres clés et la '
           'trésorerie ; l’espace du cabinet est dans chaque formule.')
CONTRAT = 'Vous résiliez à tout moment, en ligne, sans frais ni préavis.'
EN_PLUS = 'Un établissement en plus se compte au jour près, les jours où il est ouvert.'
R_PRIX = 'F1, F5, F7, F8, F9, F10 ; A1 (Q24.1 close)'
R_LIGNES = 'A10 ; A13 (TVA : siège pour la formule, les comptes et les factures ; territoire de chaque établissement en plus)'
ME_ETAB = [('Montreuil · Croix-de-Chavaux MTR · Métropole', '20 %'), ('Vincennes · Château VIN · Métropole', '20 %')]


def boutons(proprietaire, poste_reconnu=False):
    if poste_reconnu:
        return A('« Changer votre formule et vos options » et « Passer à l’année : 15 % de moins » ne se montrent pas, comme '
                 '« Résilier l’abonnement » sur ce poste : la phrase « L’abonnement ne se gère pas depuis un poste reconnu. » '
                 'les couvre', 'F14 ; abonnements.md l. 73 ; QM178')
    if not proprietaire:
        return A('aucun bouton : l’administrateur lit la formule, les options et le compteur de factures, sans « Changer votre formule '
                 'et vos options » ni « Passer à l’année »', 'abonnements.md l. 47 ; F14 ; QM178')
    return A('sous le prix, pour le propriétaire seul, deux boutons : « Changer votre formule et vos options » (ouvre N24.10) et '
             '« Passer à l’année : 15 % de moins » (ouvre N24.13), à côté de « Résilier l’abonnement »',
             'F14, F19, F20 ; abonnements.md l. 73 ; QM178, QM166')


def compteur(n, sur, date, note=''):
    pct = n * 100 // sur
    if 80 <= pct and n <= sur:
        note += (', barre à l’orange ; en haut de la page, le bandeau d’attention « Vous avez fait %d factures sur les %d de votre '
                 'forfait ce mois-ci. Au-delà, chaque facture coûte 0,30 € HT, comptée à la fin du mois ; rien ne s’arrête. » (alerte '
                 'à 80 %%)' % (n, sur))
    return A('sous le prix, la ligne « Vos factures ce mois-ci : %d sur %d au %s » et sa barre (%d %%)%s' % (n, sur, date, pct, note),
             'F11, F12, F13 ; QM155, QM172')


def me_mois(mois):
    """Changements de la page « Abonnement » de SAS Mobile Express : décembre (prévu au 03/12/2027) ou novembre (prévu au 16 ou
    au 25/11/2027)."""
    L = [P(UNPRIX, COMPLETE, 'F1, F5, F19'),
         P(PRIX49, '245,00 € HT par mois : la Complète, 79,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos '
           'options : 4 établissements, 10 comptes et 180 factures en plus. ' + EN_PLUS, R_PRIX,
           'l’étiquette Prix fictif part avec la phrase'),
         P(ENTETE, ENTETE2, 'A10', 'en-tête du tableau du mois')]
    if mois == 'dec':
        j, n = '31 jours sur 31', 31
        L.append(P('Mobile Express · Paris 11e · Oberkampf PAR · Métropole %s 49,00 € 20 %%' % j,
                   'Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) %s 79,00 € 20 %%' % j,
                   R_LIGNES, 'ligne placée en tête du tableau ; QM158'))
        for nom, t in ME_ETAB:
            L.append(P('Mobile Express · %s %s 49,00 € %s' % (nom, j, t),
                       'Établissement en plus · Mobile Express · %s %s 20,00 € %s' % (nom, j, t), R_LIGNES + ' ; F7, F9'))
        L.append(P('Mobile Express · Créteil · Soleil CRS · Métropole 0 jour · fermé le 30/11/2027 — 20 %',
                   'Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole 0 jour · fermé le 30/11/2027 — 20 %',
                   'F9 ; abonnements.md l. 20'))
        L.append(P('Mobile Express · Saint-Denis · Centre SDE · La Réunion %s 49,00 € 8,5 %%' % j,
                   'Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion %s 20,00 € 8,5 %%' % j, R_LIGNES))
        L.append(P('Mobile Express · Cayenne · Centre CAY · Guyane %s 49,00 € Sans TVA' % j,
                   'Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane %s 20,00 € Sans TVA' % j, R_LIGNES))
        L.append(A('sous les établissements, deux lignes : « Comptes en plus · 13 comptes, dont 3 compris · 10 × 5,00 € · 50,00 € · '
                   '20 % » et « Factures en plus · 200 par mois, dont 20 comprises · 18 × 2,00 € · 36,00 € · 20 % »',
                   'F7, F8, F10 ; A10, A13'))
        L.append(P('Total HT prévu 245,00 € TVA 33,57 € Total TTC prévu 278,57 €',
                   'Total HT prévu 245,00 € TVA 42,70 € Total TTC prévu 287,70 €', 'A13',
                   'TVA : 41,00 € à 20 % sur 205,00 € et 1,70 € à 8,5 % sur 20,00 € (Saint-Denis) ; Cayenne sans TVA'))
        L.append(P('K7Q2XD9M4PTH8WRC-000012 · 316,24 € TTC', 'K7Q2XD9M4PTH8WRC-000012 · 308,12 € TTC', 'A8, A10',
                   'facture de novembre : 261,20 € HT, dont 14 factures au-delà, 4,20 € HT'))
        L.append(P('Montant prévu 278,57 € TTC', 'Montant prévu 287,70 € TTC', 'A8'))
    else:
        j = '30 jours sur 30'
        L.append(P('Mobile Express · Paris 11e · Oberkampf PAR · Métropole %s 49,00 € 20 %%' % j,
                   'Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) %s 79,00 € 20 %%' % j,
                   R_LIGNES, 'ligne placée en tête du tableau ; QM158'))
        for nom, t in ME_ETAB + [('Créteil · Soleil CRS · Métropole', '20 %')]:
            L.append(P('Mobile Express · %s %s 49,00 € %s' % (nom, j, t),
                       'Établissement en plus · Mobile Express · %s %s 20,00 € %s' % (nom, j, t), R_LIGNES + ' ; F7, F9'))
        L.append(P('Mobile Express · Saint-Denis · Centre SDE · La Réunion 19 jours sur 30 31,03 € 8,5 %',
                   'Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion 19 jours sur 30 12,67 € 8,5 %',
                   R_LIGNES + ' ; A4'))
        L.append(P('Mobile Express · Cayenne · Centre CAY · Guyane 29 jours sur 30 47,37 € Sans TVA',
                   'Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane 29 jours sur 30 19,33 € Sans TVA',
                   R_LIGNES + ' ; A4'))
        L.append(A('sous les établissements, deux lignes : « Comptes en plus · 13 comptes, dont 3 compris · 10 × 5,00 € · 50,00 € · '
                   '20 % » et « Factures en plus · 200 par mois, dont 20 comprises · 18 × 2,00 € · 36,00 € · 20 % »',
                   'F7, F8, F10 ; A10, A13'))
        L.append(P('Total HT prévu 274,40 € TVA 41,84 € Total TTC prévu 316,24 €',
                   'Total HT prévu 257,00 € TVA 46,08 € Total TTC prévu 303,08 €', 'A4, A13',
                   'les factures au-delà se comptent à la fin du mois : la facture du 01/12/2027 en a 14, 308,12 € TTC'))
        L.append(P('Montant prévu 316,24 € TTC', 'Montant prévu 303,08 € TTC', 'A8'))
    L.append(P(CONTRAT, 'Payé chaque mois : vous résiliez à tout moment, en ligne, sans frais ni préavis.', 'F19 ; abonnements.md l. 87'))
    return L


def ajouts_me(date, n, proprietaire=True, poste_reconnu=False):
    return [compteur(n, 200, date), boutons(proprietaire, poste_reconnu), Q241]


RETARD = [P('235,20 € TTC dus depuis le 15/11/2027', '270,00 € TTC dus depuis le 15/11/2027', 'A8',
            'K7Q2XD9M4PTH8WRC-000010 : 294,00 € TTC, moins l’avoir K7Q2XD9M4PTH8WRC-000011 de 24,00 € TTC')]
FENETRE_PAYER = [P('Comment voulez-vous payer ? Prix fictif Prélèvement SEPA', 'Comment voulez-vous payer ? Prélèvement SEPA', 'A1')]


def am(etat):
    """SAS Atelier Morel (Complète, chaque mois, 1 établissement, 4 comptes)."""
    L = [P(UNPRIX, COMPLETE, 'F1, F5, F19'),
         P(PRIX49, '84,00 € HT par mois : la Complète, 79,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; votre '
           'option : 1 compte en plus.', R_PRIX, 'l’étiquette Prix fictif part avec la phrase'),
         P(ENTETE, ENTETE2, 'A10', 'en-tête du tableau du mois'),
         P('Atelier Morel · Grands Champs ATM · Métropole 0 jour · %s — 20 %%' % etat,
           'Formule Complète · avec Atelier Morel · Grands Champs ATM · Métropole (siège) 0 jour · %s — 20 %%' % etat, R_LIGNES),
         A('sous la formule, la ligne « Comptes en plus · 4 comptes, dont 3 compris · 0 jour · — · 20 % »', 'F7, F10 ; A4, A10'),
         P(CONTRAT, 'Payé chaque mois : vous résiliez à tout moment, en ligne, sans frais ni préavis.', 'F19 ; abonnements.md l. 87'),
         Q241]
    return L


def cabinet(espace):
    L = [P(UNPRIX, ETENDUE, 'F1, F4, F19 ; A5 (QM165)')]
    if espace:
        L += [P(PRIX49, '66,00 € HT par mois : l’Étendue, 45,00 € HT, avec 3 comptes et 20 factures compris ; vos options : 3 comptes '
                'et 30 factures en plus.', R_PRIX + ' ; A5', 'l’étiquette Prix fictif part avec la phrase'),
              P('Aucun établissement du cabinet n’est ouvert : tant que le cabinet a au moins un lien actif avec un client (6 liens '
                'actifs), il compte une ligne', 'Aucun établissement du cabinet n’est ouvert : tant que le cabinet a au moins un lien '
                'actif avec un client (6 liens actifs), il paie sa formule, son établissement compris s’appelant', 'A5 (QM165)',
                'le nom de ligne entre guillemets, Espace du cabinet, reste'),
              P('au prix d’un établissement. Ligne Jours comptés HT prévu Taux', ', sans établissement en plus. ' + ENTETE2,
                'A5 ; A10'),
              P('Espace du cabinet — · Métropole (siège) 31 jours sur 31 49,00 € 20 %',
                'Formule Étendue · Espace du cabinet — · Métropole (siège) 31 jours sur 31 45,00 € 20 %', 'A5, A10, A13'),
              A('sous la formule, deux lignes : « Comptes en plus · 6 comptes, dont 3 compris · 3 × 5,00 € · 15,00 € · 20 % » et '
                '« Factures en plus · 50 par mois, dont 20 comprises · 3 × 2,00 € · 6,00 € · 20 % »', 'F7, F10 ; A5 (QM165), A10'),
              P('Total HT prévu 49,00 € TVA 9,80 € Total TTC prévu 58,80 €',
                'Total HT prévu 66,00 € TVA 13,20 € Total TTC prévu 79,20 €', 'A13'),
              P('Montant prévu 58,80 € TTC', 'Montant prévu 79,20 € TTC', 'A8'),
              compteur(0, 50, '03/12/2027', ' : le cabinet n’émet aucune facture sans établissement ouvert')]
    else:
        L += [P(PRIX49, '86,00 € HT par mois : l’Étendue, 45,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos '
                'options : 1 établissement, 3 comptes et 30 factures en plus. ' + EN_PLUS, R_PRIX + ' ; A5',
                'l’étiquette Prix fictif part avec la phrase'),
              P(ENTETE, ENTETE2, 'A10', 'en-tête du tableau du mois'),
              P('Cabinet Exemple · Lyon 2e (siège) CAB · Métropole 31 jours sur 31 49,00 € 20 %',
                'Formule Étendue · avec Cabinet Exemple · Lyon 2e (siège) CAB · Métropole 31 jours sur 31 45,00 € 20 %', R_LIGNES),
              P('Cabinet Exemple · Lyon 7e LY7 · Métropole 31 jours sur 31 49,00 € 20 %',
                'Établissement en plus · Cabinet Exemple · Lyon 7e LY7 · Métropole 31 jours sur 31 20,00 € 20 %', R_LIGNES),
              A('sous les établissements, deux lignes : « Comptes en plus · 6 comptes, dont 3 compris · 3 × 5,00 € · 15,00 € · 20 % » '
                'et « Factures en plus · 50 par mois, dont 20 comprises · 3 × 2,00 € · 6,00 € · 20 % »', 'F7, F10 ; A5 (QM165), A10'),
              P('Total HT prévu 98,00 € TVA 19,60 € Total TTC prévu 117,60 €',
                'Total HT prévu 86,00 € TVA 17,20 € Total TTC prévu 103,20 €', 'A13'),
              P('Montant prévu 117,60 € TTC', 'Montant prévu 103,20 € TTC', 'A8'),
              compteur(4, 50, '03/12/2027')]
    L += [P(CONTRAT, 'Payé chaque mois : vous résiliez à tout moment, en ligne, sans frais ni préavis.', 'F19 ; abonnements.md l. 87'),
          boutons(True), Q241]
    return L


# ---- liste des factures de PILIQI de SAS Mobile Express (N24.2 et les aperçus N24.6 posés dessus)
LISTE = [P('Reste dû : 235,20 € TTC', 'Reste dû : 270,00 € TTC', 'A8'),
         P('01/12/2027 274,40 € 316,24 € TTC', '01/12/2027 261,20 € 308,12 € TTC', 'A8, A10', 'ligne de la facture de novembre'),
         P('22/11/2027 −49,00 € −58,80 € TTC', '22/11/2027 −20,00 € −24,00 € TTC', 'A10 ; paiements-et-avoirs.md',
           'ligne de l’avoir : Créteil comptée deux fois en octobre, 20,00 € HT, prix d’un établissement en plus'),
         P('reste dû 235,20 €', 'reste dû 270,00 €', 'A8', 'ligne de la facture d’octobre (245,00 € HT, 294,00 € TTC, inchangée)')]
# les factures de juin à septembre 2027 (-000006 à -000009) gardent 196,00 € HT, 235,20 € TTC : la Complète 79,00 €, Montreuil,
# Vincennes et Créteil en plus (60,00 €), 9 comptes en plus (45,00 €) et 60 factures en plus (12,00 €) ; les options montent le
# 01/10/2027 (donnees-fixes-proposees.md)
ADRESSE = P('4 place de la Croix-de-Chavaux, 93100 Montreuil', '112 rue Oberkampf, 75011 Paris', 'A10 ; CGI, ann. II, art. 242 nonies A',
            'adresse du siège de la société, celle de ses données fixes (l. 87 et l. 116)')
FACTURE_NOV = [
    P('Établissement Période Jours comptés Prix mensuel HT Montant HT Taux ou mention',
      'Ligne Période Jours ou nombre Prix HT Montant HT Taux ou mention', 'A10'),
    P('Mobile Express · Paris 11e · Oberkampf PAR · Métropole du 01/11 au 30/11/2027 30 sur 30 49,00 € 49,00 € 20 %',
      'Formule Complète · avec Mobile Express · Paris 11e · Oberkampf PAR · Métropole (siège) du 01/11 au 30/11/2027 30 sur 30 79,00 € '
      '79,00 € 20 %', R_LIGNES, 'ligne placée en tête')]
for nom in ['Montreuil · Croix-de-Chavaux MTR · Métropole', 'Vincennes · Château VIN · Métropole', 'Créteil · Soleil CRS · Métropole']:
    FACTURE_NOV.append(P('Mobile Express · %s du 01/11 au 30/11/2027 30 sur 30 49,00 € 49,00 € 20 %%' % nom,
                         'Établissement en plus · Mobile Express · %s du 01/11 au 30/11/2027 30 sur 30 20,00 € 20,00 € 20 %%' % nom,
                         R_LIGNES))
FACTURE_NOV += [
    P('Mobile Express · Saint-Denis · Centre SDE · La Réunion du 12/11 au 30/11/2027 19 sur 30 49,00 € 31,03 € 8,5 %',
      'Établissement en plus · Mobile Express · Saint-Denis · Centre SDE · La Réunion du 12/11 au 30/11/2027 19 sur 30 20,00 € 12,67 € '
      '8,5 %', R_LIGNES + ' ; A4'),
    P('Mobile Express · Cayenne · Centre CAY · Guyane du 02/11 au 30/11/2027 29 sur 30 49,00 € 47,37 € TVA non applicable',
      'Établissement en plus · Mobile Express · Cayenne · Centre CAY · Guyane du 02/11 au 30/11/2027 29 sur 30 20,00 € 19,33 € TVA non '
      'applicable', R_LIGNES + ' ; A4', 'la suite de la mention, art. L. 211-92 du CIBS, reste'),
    A('sous les établissements, trois lignes : « Comptes en plus · 13 comptes, dont 3 compris · du 01/11 au 30/11/2027 · 10 · 5,00 € · '
      '50,00 € · 20 % », « Factures en plus · 200 par mois, dont 20 comprises · novembre 2027 · 18 dizaines · 2,00 € · 36,00 € · 20 % » '
      'et « Factures au-delà · 214 factures pour 200 · novembre 2027 · 14 · 0,30 € · 4,20 € · 20 % »', 'F7, F8, F11 ; A8, A10, A13'),
    P('Total HT, taxable à 20 % 196,00 € Total HT, taxable à 8,5 % 31,03 € Total HT, hors TVA 47,37 € TVA à 20 % 39,20 € TVA à 8,5 % '
      '2,64 € Total HT 274,40 € Total TTC 316,24 €',
      'Total HT, taxable à 20 % 229,20 € Total HT, taxable à 8,5 % 12,67 € Total HT, hors TVA 19,33 € TVA à 20 % 45,84 € TVA à 8,5 % '
      '1,08 € Total HT 261,20 € Total TTC 308,12 €', 'A13 ; CGI, ann. II, art. 242 nonies A, I, 11°'),
    P('Prélèvement SEPA de 316,24 €', 'Prélèvement SEPA de 308,12 €', 'A8'),
    ADRESSE]
AVOIR = [
    P('Mobile Express · Créteil · Soleil CRS · Métropole Établissement compté deux fois',
      'Établissement en plus · Mobile Express · Créteil · Soleil CRS · Métropole Établissement compté deux fois', 'A10'),
    P('Établissement compté deux fois, par erreur de l’éditeur 31 sur 31 −49,00 € 20 %',
      'Établissement compté deux fois, par erreur de l’éditeur 31 sur 31 −20,00 € 20 %', 'A10 ; F7'),
    P('Total HT −49,00 € TVA à 20 % −9,80 € Total TTC −58,80 €', 'Total HT −20,00 € TVA à 20 % −4,00 € Total TTC −24,00 €', 'A13'),
    P('passe de 294,00 € à 235,20 € TTC', 'passe de 294,00 € à 270,00 € TTC', 'A8'),
    ADRESSE]

# ------------------------------------------------------------------------------------------------ pages
COMPTES = {
    'ME': 'S. Haddad · Propriétaire · SAS Mobile Express', 'ME_ADM': 'L. Fontaine · Administrateur de tous les établissements · SAS Mobile Express',
    'ME_ADM2': 'L. Fontaine · Administrateur · SAS Mobile Express', 'AM': 'J. Morel · Propriétaire · SAS Atelier Morel',
    'AM_H': 'H. Morel · Propriétaire · SARL Atelier Morel (nom et forme de la page)', 'AM_ADM': 'N. Bernard · Administrateur · Atelier Morel',
    'CAB': 'Claire D. · présidente · Cabinet Exemple (espace du cabinet)', 'BRA': 'É. Garnier · Propriétaire · SAS Brasserie du Quai',
    'BRA_ADM': 'M. Bailly · Administrateur de tous les établissements · SAS Brasserie du Quai',
    'MF': 'C. Ferrand · Propriétaire · SAS Maison Ferrand', 'TROC': 'J. Masson · Propriétaire · SARL Troc Multimédia',
    'HTL': 'S. Renaud · Propriétaire · SARL Hôtel des Tilleuls', 'EDIT': 'Opérateur A · Administrateur de l’éditeur (espace de l’éditeur)',
    'PUB': 'visiteur du site public, sans compte', 'EM_ME': 'e-mail à S. Haddad et L. Fontaine (SAS Mobile Express)',
    'EM_AM': 'e-mail à J. Morel, propriétaire de SAS Atelier Morel (la page dit H. Morel avant le lot, QM184)', 'EM_HTL': 'e-mail à S. Renaud (SARL Hôtel des Tilleuls)',
    'PRESTA': 'S. Haddad · Propriétaire · SAS Mobile Express (retour de la page du prestataire)',
}
LOTS = {'AB1': [], 'AB2': [], 'AB3': [], 'AB4': []}


def page(lot, pg, compte, facon, changements, src=None):
    LOTS[lot].append({'page': pg, 'compte': COMPTES.get(compte, compte), 'facon': facon, 'src': src, 'changements': changements})


# ---- AB1 : la page « Abonnement »
for nom, date, n in [('actif', '03/12/2027', 23), ('carte-expire', '03/12/2027', 23), ('mandat-revoque', '03/12/2027', 23),
                     ('prix-annonce', '03/12/2027', 23), ('resiliation-a-venir', '03/12/2027', 23),
                     ('suspension-annoncee', '03/12/2027', 23)]:
    L = me_mois('dec') + ajouts_me(date, n)
    if nom == 'prix-annonce':
        L.insert(0, P('Le prix de l’abonnement passe à 54,00 € HT par établissement et par mois le 01/04/2028.',
                      'Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options ne changent pas : votre '
                      'abonnement passe à 250,00 € HT par mois.', 'F18 ; abonnements.md l. 91',
                      'l’étiquette Prix fictif qui suit reste : le prix à venir est un exemple'))
    if nom == 'suspension-annoncee':
        L.insert(0, P('faute de paiement de 235,20 € TTC', 'faute de paiement de 270,00 € TTC', 'A8'))
    page('AB1', M24 + 'N24.1-abonnement-%s.html' % nom, 'ME', 'claude', L)
page('AB1', M24 + 'N24.1-abonnement-en-retard.html', 'ME', 'claude', RETARD + me_mois('nov') + ajouts_me('25/11/2027', 187))
page('AB1', M24 + 'N24.1-abonnement-paiement-echoue.html', 'ME', 'claude', me_mois('nov') + ajouts_me('16/11/2027', 121))
page('AB1', M24 + 'N24.1-abonnement-poste-reconnu.html', 'ME', 'claude', me_mois('dec') + ajouts_me('03/12/2027', 23, poste_reconnu=True))
page('AB1', M24 + 'N24.1-abonnement-vue-de-l-administrateur.html', 'ME_ADM', 'claude', me_mois('dec') + ajouts_me('03/12/2027', 23, False))
page('AB1', D24 + 'N24.1-abonnement-vue-de-l-administrateur.html', 'ME_ADM', 'copie', [], M24 + 'N24.1-abonnement-vue-de-l-administrateur.html')
page('AB1', C24 + 'N24.1-abonnement-vue-de-l-administrateur.html', 'ME_ADM', 'copie', [], M24 + 'N24.1-abonnement-vue-de-l-administrateur.html')
page('AB1', M24 + 'N24.1-abonnement-resiliee.html', 'AM', 'claude', am('résiliée le 30/11/2027'))
page('AB1', M24 + 'N24.1-abonnement-suspendue-par-l-editeur.html', 'AM', 'claude', am('société suspendue'))
page('AB1', M24 + 'N24.1-abonnement-suspendue-pour-impaye.html', 'AM', 'claude',
     [P('143,08 € TTC restent dus depuis le 15/10/2027', '245,28 € TTC restent dus depuis le 15/10/2027', 'A8',
        'H3M8WQ5R2NXV7D4P-000009 et -000010, 100,80 € TTC chacune ; -000011, du 01 au 13/11/2027, 43,68 € TTC')] + am('société suspendue'))
page('AB1', M24 + 'N24.1-abonnement-cabinet.html', 'CAB', 'claude', cabinet(False))
page('AB1', D24 + 'N24.1-abonnement-cabinet.html', 'CAB', 'copie', [], M24 + 'N24.1-abonnement-cabinet.html')
page('AB1', M24 + 'N24.1-abonnement-cabinet-espace-du-cabinet.html', 'CAB', 'claude', cabinet(True))
page('AB1', D24 + 'N24.1-abonnement-cabinet-espace-du-cabinet.html', 'CAB', 'copie', [], M24 + 'N24.1-abonnement-cabinet-espace-du-cabinet.html')

# ---- AB2 : fenêtres de la page, factures de PILIQI, espace de l'éditeur
for nom in ['fenetre-carte', 'fenetre-code-incorrect', 'fenetre-prelevement-sepa']:
    page('AB2', M24 + 'N24.3-%s.html' % nom, 'ME', 'claude', FENETRE_PAYER + me_mois('dec') + ajouts_me('03/12/2027', 23))
for nom, extra in [('regler-maintenant-choix', [P('235,20 € TTC à régler', '270,00 € TTC à régler', 'A8')]),
                   ('regler-maintenant-rien-a-payer', []),
                   ('regler-maintenant-virement', [P('235,20 € TTC à régler', '270,00 € TTC à régler', 'A8'),
                                                   P('Virez 235,20 € à l’éditeur', 'Virez 270,00 € à l’éditeur', 'A8')])]:
    page('AB2', M24 + 'N24.3-%s.html' % nom, 'ME', 'claude', extra + RETARD + me_mois('nov') + ajouts_me('25/11/2027', 187))
for nom in ['resilier-fenetre', 'resilier-date-future', 'resilier-refus-code', 'resilier-refus-nom', 'resilier-refus-poste-reconnu']:
    L = me_mois('dec') + ajouts_me('03/12/2027', 23, poste_reconnu=(nom == 'resilier-refus-poste-reconnu'))
    if nom == 'resilier-fenetre':
        L.append(A('dans la fenêtre, sous le choix de la date : « Payé chaque mois : votre dernière facture, le 1er du mois suivant, '
                   'compte vos jours jusqu’à la fin et les factures au-delà de ce mois. » ; à l’année, la fenêtre est N24.4-resilier-a-l-annee',
                   'F19 ; A8, A16 ; abonnements.md l. 87'))
    page('AB2', M24 + 'N24.4-%s.html' % nom, 'ME', 'claude', L)
for nom in ['reactiver-fenetre', 'reactiver-refus-societe-effacee', 'reactiver-refus-societe-revoquee']:
    L = am('résiliée le 30/11/2027')
    if nom == 'reactiver-fenetre':
        L.insert(0, P('Votre abonnement reprend aujourd’hui : vos établissements ouverts sont comptés dès ce jour.',
                      'Votre abonnement reprend aujourd’hui dans la formule Complète, avec 1 compte en plus et 20 factures par mois, payé '
                      'chaque mois : il se compte dès ce jour. Vous pourrez ensuite changer votre formule et vos options.', 'A17 (QM180)'))
    page('AB2', M24 + 'N24.5-%s.html' % nom, 'AM', 'claude', L)
page('AB2', M24 + 'N24.9-paiement-en-cours-de-confirmation.html', 'PRESTA', 'claude',
     [P('traite votre paiement de 235,20 €.', 'traite votre paiement de 270,00 €.', 'A8')])
page('AB2', M24 + 'N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html', 'ME', 'claude', LISTE + [Q241])
page('AB2', M24 + 'N24.6-facture-de-piliqi-deux-territoires.html', 'ME', 'claude', FACTURE_NOV + LISTE + [Q241])
page('AB2', M24 + 'N24.6-avoir-de-piliqi.html', 'ME', 'claude', AVOIR + LISTE + [Q241])
page('AB2', M24 + 'N24.8-changement-de-prix.html', 'ME', 'claude',
     [P('Le prix de l’abonnement passe à 54,00 € HT le 01/04/2028.', 'Le prix de la formule Complète passe à 84,00 € HT par mois le '
        '01/04/2028.', 'F18 ; abonnements.md l. 91', 'l’étiquette Prix fictif du bandeau reste : le prix à venir est un exemple')])
page('AB2', M24 + 'N24.8-suspension-annoncee.html', 'ME', 'claude',
     [P('faute de paiement de 235,20 € TTC', 'faute de paiement de 270,00 € TTC', 'A8')])
page('AB2', D24 + 'E24.7-a-attribuer-facture-de-piliqi.html', 'ME', 'part',
     [P('K7Q2XD9M4PTH8WRC-000012 01/12/2027 316,24 €', 'K7Q2XD9M4PTH8WRC-000012 01/12/2027 308,12 €', 'A8')])
# 1d E26.6 : « K7Q2XD9M4PTH8WRC-000009, 235,20 € » reste vrai (facture de septembre, 196,00 € HT) ; ses trois lignes du 02/11/2027
# se retirent en AB4 (QM182)
M25 = 'images-module-25/'
page('AB2', M25 + 'N25.16-avoir-de-piliqi.html', 'EDIT', 'claude',
     [P('Abonnement d’octobre 2027 · un établissement en moins : −49,00 € HT',
        'Abonnement d’octobre 2027 · un établissement en plus compté deux fois : −20,00 € HT', 'A10 ; F7'),
      P('Après Reste dû : 235,20 € TTC', 'Après Reste dû : 270,00 € TTC', 'A8')])
page('AB2', M25 + 'N25.16-facture-de-piliqi.html', 'EDIT', 'claude',
     [P('reste dû 235,20 € TTC', 'reste dû 270,00 € TTC', 'A8')])
page('AB2', M25 + 'N25.16-virement-recu.html', 'EDIT', 'claude', [P('Montant reçu 235,20 €', 'Montant reçu 270,00 €', 'A8')])
page('AB2', M25 + 'N25.16-vue-du-mois.html', 'EDIT', 'claude',
     [P('Prélèvement prévu 316,24 € TTC', 'Prélèvement prévu 308,12 € TTC', 'A8'),
      P('M4F8ZJ2N6VQ9T3BX-000007 SARL Atelier Morel 01/12/2027 Payée 117,60 € TTC',
        'C3K7PW5N9QTX2D8H-000012 SAS Cabinet Exemple 01/12/2027 Payée 103,20 € TTC', 'A8 ; A5',
        'ligne refaite : SAS Atelier Morel, suspendue pour impayé depuis le 14/11/2027 (série H3M8WQ5R2NXV7D4P), ne pouvait avoir une '
        'facture payée de deux établissements ; la facture de novembre de Cabinet Exemple la remplace (données fixes proposées)'),
      P('Rejetée 235,20 € TTC', 'Rejetée 199,70 € TTC', 'A8, A13', 'facture de novembre de SAS Maison Ferrand, Complète')])
page('AB2', M25 + 'N25.4-fiche-societe-validee-abonnement.html', 'EDIT', 'claude',
     [P('Établissements comptés 4', 'Formule Complète · chaque mois Établissements 5, dont 1 compris Comptes 13, dont 3 compris Factures '
        'par mois 200, dont 20 comprises', 'administration-de-l-editeur.md (proposée, après l. 44) ; QM178, QM183',
        'la fiche ne montre aucun montant ni le nombre de factures d’un mois ; cinq établissements ouverts au 03/12/2027, Saint-Denis · '
        'Centre (SDE) compris (QM183)')])

# ---- AB3 : e-mails, « À faire », sociétés suspendues, résiliées, révoquées ou parties
# QM184 (décision de Claude, option recommandée, 19/12/2026) : les données fixes font foi, J. Morel est le propriétaire de SAS Atelier
# Morel (donnees-fixes-des-images.md l. 118 ; m01.js l. 117, j.morel@atelier-morel.example) ; validée le 11/01/2027 (QM152 a du plan W)
R_MOREL = 'donnees-fixes-des-images.md l. 118 ; m01.js l. 117 ; QM184'
# sans chevrons : le code de la page les écrit &lt; et &gt;, et une paire qui en porte se lirait comme du balisage
MOREL = [P('À : H. Morel', 'À : J. Morel', R_MOREL),
         P('h.morel@atelier-morel.example', 'j.morel@atelier-morel.example', R_MOREL),
         P('Bonjour H. Morel,', 'Bonjour J. Morel,', R_MOREL)]
# QM186 (décision de Claude, option recommandée, 19/12/2026) : la légende de l'e-mail ne suppose pas le genre de J. Morel ; elle le
# nomme : « à J. Morel, propriétaire »
R_QM186 = 'donnees-fixes-des-images.md l. 118 ; m01.js l. 117 ; QM184, QM186'
AU_PROPRIETAIRE = [P('au propriétaire d’Atelier Morel', 'à J. Morel, propriétaire d’Atelier Morel', R_QM186)]
page('AB3', M24 + 'EM24.1-email-votre-facture-prelevement.html', 'EM_ME', 'claude',
     [P('Votre facture PILIQI de novembre 2027 est émise : 316,24 € TTC', 'Votre facture PILIQI de novembre 2027 est émise : 308,12 € TTC, '
        'dont 14 factures au-delà de vos 200, 4,20 € HT', 'A8 ; F11')])
page('AB3', M24 + 'EM24.1-email-votre-facture-carte.html', 'EM_ME', 'claude',
     [P('Votre facture PILIQI de novembre 2027 est émise : 316,24 € TTC', 'Votre facture PILIQI de novembre 2027 est émise : 308,12 € TTC, '
        'dont 14 factures au-delà de vos 200, 4,20 € HT', 'A8 ; F11')])
page('AB3', M24 + 'EM24.4-email-rappel-facture.html', 'EM_ME', 'claude',
     [P('reste due : 235,20 € TTC', 'reste due : 270,00 € TTC', 'A8')])
page('AB3', M24 + 'EM24.5-email-mise-en-demeure.html', 'EM_ME', 'claude',
     [P('K7Q2XD9M4PTH8WRC-000010 : 235,20 € TTC', 'K7Q2XD9M4PTH8WRC-000010 : 270,00 € TTC', 'A8')])
page('AB3', M24 + 'EM24.5-email-mise-en-demeure-resolution.html', 'EM_AM', 'claude',
     [P('et 143,08 € TTC restent dus', 'et 245,28 € TTC restent dus', 'A8')] + MOREL
     + [P('à la propriétaire d’une société suspendue pour impayé', 'à J. Morel, propriétaire d’une société suspendue pour impayé',
          R_QM186)])
page('AB3', M24 + 'EM24.6-email-societe-suspendue-pour-impaye.html', 'EM_AM', 'claude',
     [P('Faute de paiement de 58,80 € TTC', 'Faute de paiement de 100,80 € TTC', 'A8', 'facture de septembre, la Complète et 1 compte en plus')]
     + MOREL + AU_PROPRIETAIRE)
page('AB3', M24 + 'EM24.7-email-societe-de-nouveau-active.html', 'EM_AM', 'claude',
     [P('Paiement reçu le 03/12/2027 : 143,08 € TTC', 'Paiement reçu le 03/12/2027 : 245,28 € TTC', 'A8')] + MOREL + AU_PROPRIETAIRE)
page('AB3', M24 + 'EM24.11-email-le-prix-change.html', 'EM_ME', 'claude',
     [P('Le prix de votre abonnement change le 01/04/2028 , par établissement et par mois :',
        'Le prix de votre formule Complète change le 01/04/2028 ; vos options ne changent pas :', 'F18 ; abonnements.md l. 91'),
      P('Aujourd’hui : 49,00 € HT (58,80 € TTC à 20 %)', 'Aujourd’hui : 79,00 € HT (94,80 € TTC à 20 %) par mois', 'F1, F18'),
      P('À partir du 01/04/2028 : 54,00 € HT (64,80 € TTC à 20 %)', 'À partir du 01/04/2028 : 84,00 € HT (100,80 € TTC à 20 %) par '
        'mois ; votre abonnement passe de 245,00 € HT à 250,00 € HT par mois', 'F18', 'le prix à venir reste un exemple')])
page('AB3', D24 + 'E24.6-a-faire-changement-de-prix.html', 'ME', 'part',
     [P('Il passe à 54,00 € HT par établissement et par mois ;', 'La formule Complète passe à 84,00 € HT par mois, vos options ne '
        'changeant pas ;', 'F18 ; abonnements.md l. 91', 'l’étiquette Prix fictif reste : le prix à venir est un exemple')])
RET = [P('K7Q2XD9M4PTH8WRC-000010 · 235,20 € dus depuis le 15/11/2027.', 'K7Q2XD9M4PTH8WRC-000010 · 270,00 € dus depuis le 15/11/2027.', 'A8')]
page('AB3', D24 + 'E24.6-a-faire-retard-et-suspension.html', 'ME', 'part', RET)
page('AB3', D24 + 'E24.6-a-faire-vue-de-l-administrateur.html', 'ME_ADM2', 'part', RET)
page('AB3', C24 + 'E24.6-a-faire-vue-de-l-administrateur.html', 'ME_ADM2', 'copie', [], D24 + 'E24.6-a-faire-vue-de-l-administrateur.html')
DU = [P('143,08 € TTC restent dus depuis le 15/10/2027', '245,28 € TTC restent dus depuis le 15/10/2027', 'A8')]
page('AB3', D24 + 'E24.2-societe-suspendue-pour-impaye-proprietaire.html', 'AM_H', 'part', DU)
page('AB3', D24 + 'E24.2-societe-suspendue-pour-impaye-administrateur.html', 'AM_ADM', 'part', DU)
page('AB3', C24 + 'E24.2-societe-suspendue-pour-impaye-administrateur.html', 'AM_ADM', 'copie', [],
     D24 + 'E24.2-societe-suspendue-pour-impaye-administrateur.html')
page('AB3', D24 + 'E24.3-societe-resiliee-factures-et-reactivation.html', 'AM_H', 'part',
     [P('58,80 € TTC restent dus :', '100,80 € TTC restent dus :', 'A8', 'facture H3M8WQ5R2NXV7D4P-000011, novembre entier')])
page('AB3', 'images-module-1d/images-module-25-E25.3-societe-revoquee.html', 'AM_H', 'part',
     [P('58,80 € TTC restent dus :', '100,80 € TTC restent dus :', 'A8', 'facture H3M8WQ5R2NXV7D4P-000011, novembre entier')])
page('AB3', D24 + 'E24.10-apres-votre-depart-factures-de-piliqi.html', 'TROC', 'part',
     [P('29,40 € TTC restent dus', '50,40 € TTC restent dus', 'A4, A8',
        'facture T5N9XW2K7QDV4M8R-000011 : la Complète et 1 compte en plus, du 01 au 15/11/2027, 42,00 € HT')])

# ---- AB4 : premières étapes, validation, établissements, conditions générales, invitation du cabinet, site public
VAL = [P('Depuis le 06/12/2027, PILIQI compte vos établissements ouverts : 49,00 € HT (58,80 € TTC) par établissement et par mois, au '
         'jour près. Prix fictif', 'Depuis le 06/12/2027, votre abonnement compte la formule Complète, payée chaque mois : 99,00 € HT '
         '(118,80 € TTC) par mois, avec 2 établissements, dont 1 compris, 3 comptes et 20 factures par mois.', 'A7 ; F1, F5, F7, F8 ; QM181'),
       P('Établissements comptés aujourd’hui 2', 'Établissements aujourd’hui 2, dont 1 compris dans la formule', 'F9'),
       P('Première facture 01/01/2028, pour les jours du 06/12 au 31/12', 'Première facture 01/01/2028, pour les jours du 06/12 au 31/12 : '
         '83,03 € HT (99,64 € TTC)', 'A4, A7, A8')]
page('AB4', D24 + 'E24.1-verification-validee-abonnement-proprietaire.html', 'BRA', 'part', VAL)
page('AB4', D24 + 'E24.1-verification-validee-abonnement-administrateur.html', 'BRA_ADM', 'part', VAL)
page('AB4', C24 + 'E24.1-verification-validee-abonnement-administrateur.html', 'BRA_ADM', 'copie', [],
     D24 + 'E24.1-verification-validee-abonnement-administrateur.html')
page('AB4', D24 + 'E24.5-creation-derniere-etape-apres-la-validation.html', 'MF', 'part',
     [P('49,00 € HT par mois , au jour près. Prix fictif', '20,00 € HT par mois, au jour près, comme chaque établissement en plus de '
        'celui que comprend votre formule.', 'F7, F9 ; A13')])
page('AB4', D24 + 'E24.5-fermer-un-etablissement-fenetre.html', 'MF', 'part',
     [P('Son abonnement s’arrête ce jour :', 'Il n’est plus compté dans votre abonnement après ce jour :', 'F9 ; abonnements.md l. 20')])
page('AB4', D24 + 'E24.5-rouvrir-un-etablissement-fenetre.html', 'MF', 'part',
     [P('Son abonnement reprend aujourd’hui.', 'Il est de nouveau compté dans votre abonnement dès aujourd’hui : 20,00 € HT par mois, au '
        'jour près.', 'F7, F9 ; abonnements.md l. 20')])
page('AB4', D24 + 'E24.5-etablissements-compte-ce-mois.html', 'MF', 'part',
     [P('Compté ce mois : 31 jours', 'Compris dans votre formule · compté 31 jours ce mois', 'F9 ; QM158',
        'ligne de Lyon, établissement principal, siège', etiquette='Changé (une ligne)'),
      P('Compté ce mois : 31 jours', 'Établissement en plus · compté 31 jours ce mois', 'F7, F9',
        'lignes de Fort-de-France, Marigot et Saint-Pierre', etiquette='Changé (trois lignes)'),
      P('Compté ce mois : —', 'Établissement en plus · fermé, aucun jour compté ce mois', 'F9 ; abonnements.md l. 20', 'ligne de Gustavia')])
# QM182 (décision de Claude, option recommandée, 19/12/2026) : -000009 (septembre 2027, échéance le 15/10/2027) est payée le 15/10/2027,
# à son échéance (N24.2) ; une suspension pour impayé tomberait le trentième jour, le 14/11/2027, jamais le 02/11/2027.
# QM185 (décision de Claude, option recommandée, 19/12/2026) : le seul moyen de paiement de SAS Mobile Express, de sa validation au
# 03/12/2027, est le mandat PLQ-ME-000417, IBAN ••••1234, signé le 08/01/2027 (l. 132) ; -000010 y est prélevée le 15/11/2027 et rejetée
# (N24.1-abonnement-paiement-echoue, N24.8-prelevement-rejete) ; le 02/12/2027 à 10:42, S. Haddad passe par « Changer » et la page du
# prestataire, qui garde le même mandat (N24.9-moyen-enregistre, EM24.12, ligne « changé » du journal). Les lignes du 10/11/2027
# (SEPA ••••8802 retiré) et du 15/11/2027 (carte •••• 4242 ajoutée) ne sont pas de cette histoire : la page à part de E26.6 les perd ;
# les pages de la carte et du mandat révoqué sont des états illustratifs (donnees-fixes-proposees.md).
# La page à part de E26.6 (lot V6 du plan V, passé) perd ainsi cinq lignes de sa page 2, comme les trois pages V5 ci-dessus (QM109 a
# de la passe C : aucune palette à poser) ; l'original E26.6 reste tel quel. Le journal passe de 51 à 46 entrées : la page 2 sur 2
# montre les entrées 26 à 46 (25 − 5 + 1 = 21 lignes), la 46e étant « Première connexion » du 09/01/2027 à 10:30, la plus ancienne de
# l'original E26.6.
R_QM182 = 'abonnements.md l. 77 ; QM182'
R_QM185 = 'abonnements.md l. 67, l. 70, l. 71 et l. 73 ; donnees-fixes-des-images.md l. 132 ; QM185'
R_JOURNAL = 'abonnements.md l. 77 ; donnees-fixes-des-images.md l. 132 ; QM182, QM185'
page('AB4', 'images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html', 'ME', 'part',
     [ch('Retiré · « Suspension levée (paiement reçu) » → rien ; « Facture de PILIQI réglée : K7Q2XD9M4PTH8WRC-000009, 235,20 € » → '
         'rien ; « Société suspendue pour impayé » → rien', R_QM182,
         'Retiré · les trois lignes du 02/11/2027 (10:31 suspension levée, 10:30 K7Q2XD9M4PTH8WRC-000009 réglée, 08:00 société '
         'suspendue pour impayé) : -000009 est payée le 15/10/2027, à son échéance, et la société n’a pas été suspendue'),
      ch('Retiré · « Moyen de paiement de l’abonnement retiré : prélèvement SEPA, compte ••••8802 » → rien ; « Moyen de paiement de '
         'l’abonnement ajouté : carte •••• 4242 » → rien', R_QM185,
         'Retiré · les lignes du 10/11/2027 (prélèvement SEPA ••••8802 retiré) et du 15/11/2027 à 09:50 (carte •••• 4242 ajoutée) : le '
         'mandat PLQ-ME-000417, IBAN ••••1234, du 08/01/2027 est le seul moyen de paiement de la société'),
      P('51 entrées.', '46 entrées.', R_JOURNAL),
      P('Vincennes · Château S. Haddad Afficher Affichage de 26 à 50 sur 51 résultats',
        'Vincennes · Château S. Haddad Afficher 09/01/2027 10:30 Accès Première connexion La société (hors établissement) S. Haddad '
        'Afficher Affichage de 26 à 46 sur 46 résultats', R_JOURNAL,
        'après la dernière ligne « 09/01/2027 11:00 · Opérations · Établissement créé · Vincennes · Château », la ligne « Première '
        'connexion » du 09/01/2027 à 10:30, la 46e et la plus ancienne, telle que dans l’original E26.6 ; les autres lignes ne '
        'changent pas, les deux lignes du 31/10/2027 à l’heure répétée et celle du 15/11/2027 à 09:02 (Stripe) comprises'),
      P('Précédent 1 2 3 Suivant', 'Précédent 1 2 Suivant', R_JOURNAL, '« Suivant » inactif, comme « Précédent » sur la page 1')])
# même journal de SAS Mobile Express, vu en page 1 : ses 25 lignes ne changent pas (les cinq lignes retirées sont en page 2) ; son
# total, celui des 42 lignes de l'original E24.11, les perd
page('AB4', D24 + 'E24.11-journal-d-audit-abonnement.html', 'ME', 'part',
     [P('42 entrées.', '37 entrées.', R_JOURNAL, 'les trois lignes du 02/11/2027 (QM182) et celles du 10/11 et du 15/11/2027 (QM185), '
        'en page 2, ne sont plus au journal'),
      P('Affichage de 1 à 25 sur 42 résultats', 'Affichage de 1 à 25 sur 37 résultats', R_JOURNAL,
        'les 25 lignes de la page 1 et « 1 2 Suivant » ne changent pas')])
page('AB4', D24 + 'E24.8-premieres-etapes-rien-n-est-facture.html', 'BRA', 'part',
     [P('Ensuite, 49,00 € HT par établissement ouvert et par mois. Prix fictif', 'Ensuite, la formule que vous choisissez, payée chaque '
        'mois ou à l’année : la Simple, 13,00 € HT par mois, est choisie d’office et se change jusqu’à la validation.', 'F1, F14 ; QM177'),
      A('sous la phrase, le lien « Choisir votre formule », qui ouvre N24.11-premieres-etapes-votre-formule', 'F14 ; QM177')])
CG = M24 + 'E24.9-conditions-generales-abonnement.html'
CGP = M24 + 'E24.9-conditions-changent-prix.html'
page('AB4', D24 + 'E24.9-conditions-generales-abonnement.html', 'PUB', 'part-a-creer',
     [P('1. Le prix. L’abonnement coûte 49,00 € HT par établissement ouvert et par mois, tout compris : caisses, comptes, documents, '
        'plateforme agréée de facturation électronique, courrier recommandé de la vérification, export de vos données au départ.',
        '1. Les formules et leur prix. Votre société choisit l’une des quatre formules, Simple, Essentielle, Étendue ou Complète, à 13, '
        '25, 45 ou 79 € HT par mois, chacune avec 1 établissement, ses comptes et 20 factures par mois compris, et ses options : 20 € HT '
        'par établissement en plus, 5 € HT par compte en plus, des factures en plus par dizaines, à 0,20 € HT la facture ; chaque facture '
        'au-delà du nombre choisi coûte 0,30 € HT, comptée à la fin du mois. Les prix s’entendent hors taxes : PILIQI ne s’adresse qu’aux '
        'professionnels.', 'A18 ; F1, F7, F8 ; C. com., L. 441-1'),
      P('Prix fictif 2. Le début et la durée.', '2. Le début, la durée et le paiement à l’année.', 'A1, A18'),
      P('L’abonnement commence le jour de la validation et dure sans terme fixé.', 'L’abonnement commence le jour de la validation et '
        'dure sans terme fixé. Payé chaque mois, il se résilie à tout moment. Payé à l’année, il coûte 15 % de moins sur chaque ligne, se '
        'paie d’avance pour douze mois, n’est jamais remboursé et se renouvelle de lui-même, sauf si vous revenez au mois ou résiliez avant '
        'la fin de l’année payée ; nous vous le rappelons trente jours avant. Vous montez de formule ou prenez plus le jour même ; vous '
        'baissez le 1er du mois suivant, ou, à l’année, à la fin de l’année payée.', 'A18 ; F14, F19, F20, F21 ; QM166, QM167'),
      P('Chaque établissement compte pour les jours où il est ouvert, au calendrier de son territoire :', 'Votre formule et vos options '
        'comptent chaque jour où votre société n’est ni suspendue ni résiliée ; chaque établissement en plus compte pour les jours où il '
        'est ouvert, au calendrier de son territoire :', 'A4, A18 ; F9'),
      P('Chaque mois, le 1er, nous vous adressons, par notre plateforme agréée, la facture du mois écoulé, qui vaut notification du '
        'prélèvement :', 'Chaque mois, le 1er, nous vous adressons, par notre plateforme agréée, la facture du mois écoulé ; à l’année, la '
        'facture de l’année part le premier jour de l’année payée, et une facture part le 1er du mois pour les factures au-delà du mois '
        'écoulé. Chaque facture vaut notification du prélèvement :', 'A8, A9, A12, A18'),
      P('Vous résiliez à tout moment, en ligne, sans frais ni préavis, à la fin du jour que vous choisissez.', 'Payé chaque mois, vous '
        'résiliez à tout moment, en ligne, sans frais ni préavis, à la fin du jour que vous choisissez ; payé à l’année, la résiliation '
        'prend effet à la fin de l’année payée, sans remboursement.', 'A16, A18 ; abonnements.md l. 87 ; QM179'),
      P('Le prix ne change pas pendant les douze mois qui suivent la validation de votre société.', 'Pendant les douze mois qui suivent '
        'la validation de votre société, chaque formule et chaque option gardent le prix du jour de la validation ; une année payée garde '
        'son prix jusqu’à sa fin.', 'F17, A18 ; QM171')], CG)
page('AB4', D24 + 'E24.9-conditions-changent-prix.html', 'MF', 'part-a-creer',
     [P('Le prix de l’abonnement passe à 54,00 € HT par établissement et par mois le 01/04/2028 .', 'Le prix de la formule Complète passe '
        'à 84,00 € HT par mois le 01/04/2028 ; vos options ne changent pas.', 'F18 ; abonnements.md l. 91',
        'l’étiquette Prix fictif reste : le prix à venir est un exemple')], CGP)
INV = [P('Votre client paie son propre abonnement à PILIQI, dès la validation de sa société.', 'Votre client paie son propre abonnement '
         'à PILIQI, dès la validation de sa société ; le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose '
         'd’office.', 'A6 ; cabinets.md (proposée, l. 92) ; QM164', 'rien ne dit au cabinet la formule que le client choisit')]
page('AB4', M24 + 'R24.1-inviter-sur-piliqi-qui-paie.html', 'CAB', 'cabinet', INV)
page('AB4', 'images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html', 'CAB', 'copie', [],
     M24 + 'R24.1-inviter-sur-piliqi-qui-paie.html')
page('AB4', M24 + 'R24.1-dossiers-invitations-envoyees-qui-paie.html', 'CAB', 'cabinet', INV)
SP_QUATRE = ('Quatre formules : 13 €, 25 €, 45 € ou 79 € HT par mois pour votre société, un établissement et 20 factures par mois '
             'compris ; chaque mois, sans engagement, ou à l’année, 15 % de moins.')
page('AB4', 'site-public/SP1-accueil.html', 'PUB', 'claude',
     [P('Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois, sans engagement.', SP_QUATRE, 'F1, F19 ; A18'),
      P('L’abonnement compte vos établissements, et PILIQI', 'L’abonnement compte votre formule et vos options, et PILIQI', 'F8')])
page('AB4', 'site-public/SP8-abonnements.html', 'PUB', 'claude',
     [P('Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois, sans engagement.', SP_QUATRE, 'F1, F19'),
      P('Trois formules, un prix par établissement et par mois.', 'Quatre formules, un prix par mois pour votre société.', 'F1'),
      ch('Changé · tout le corps de la page, entre « Texte à jour au 03/12/2027. » et le pied, devient celui de la page des quatre formules '
         'de l’éditeur (etude-w/formules-editeur/abonnements-quatre-formules-v7.html), posé dans le gabarit actuel du site public (en-tête, '
         'menu, chapeau, sections, pied et styles de SP8) : le principe, le calculateur, les quatre formules et leurs fonctions, les options, '
         'le forfait, le paiement à l’année, ce qui compte, au-delà du nombre choisi, changer, payer, partir, les cabinets ; sans les notes '
         'datées des décisions, sans les encadrés à trancher, à confirmer ou proposé, sans la note des plateformes et de leurs coûts '
         '(#plateformes), sans les titres « Pages du site » (#t-pages) et « Pages légales » (#t-legales) ni leurs liens, que le pied du gabarit remplace', 'F1 à F22 ; A18, A19 ; ecrans.md (site public)'),
      ch('Retiré · « Factures par mois et par établissement » → rien ; « Sans engagement, sans remise à l’année » → rien ; « Seules vos '
         'factures comptent. Vos tickets, vos avoirs et vos factures d’acompte ne comptent jamais » → rien ; « Un établissement fermé n’est plus compté dès le lendemain de sa fermeture » → rien', 'F1, F11, F19', 'Retiré · les textes des trois formules par établissement'),
      A('dans la page des quatre formules posée sur SP8, la ligne de la déclaration de TVA est vraie de chaque formule (QM175) : dans la '
        'liste de l’Étendue et dans le tableau « Les formules, ligne par ligne », elle se lit « %s » (Simple : Non, Essentielle : Non, '
        'Étendue : Oui, Complète : Oui) ; dans la liste de la Complète, au groupe « Votre comptable », et dans le même groupe du tableau, '
        'une ligne de plus : « %s » (Non, Non, Non, Oui) ; la ligne de la page de l’éditeur qui finit par « déposée par votre cabinet '
        'après votre accord ou par vous » ne s’y lit plus' % (CA3_ETENDUE, CA3_COMPLETE), 'F4, F5 ; QM175'),
      A('sous les prix, la phrase « Prix hors taxes : PILIQI ne s’adresse qu’aux professionnels ; la TVA de la facture est celle du '
        'territoire de votre société, 20 % en métropole. »', 'A13, A18 ; C. com., L. 441-1 ; droit.md'),
      A('le bouton « Demander un devis » de 500 factures ou plus par mois ouvre SP10-aide-et-contact, sujet « Devis pour 500 factures ou '
        'plus »', 'A19 ; QM173')])

# ------------------------------------------------------------------------------------------------ nouveaux écrans
NOUVEAUX = []


def nouveau(lot, pg, depart, ce_qui, etat, compte, regles, donnees, textes, changements, telephone='une colonne'):
    regles = lignes_reelles.cite(regles)
    NOUVEAUX.append({'page': pg, 'depart': depart, 'ce_qui_se_montre': ce_qui, 'etat': etat, 'compte': COMPTES.get(compte, compte),
                     'lot': lot, 'telephone': telephone, 'regles': regles, 'donnees': donnees, 'textes': textes})
    LOTS[lot].append({'page': pg, 'compte': COMPTES.get(compte, compte), 'facon': 'nouveau', 'src': depart, 'etat': etat,
                      'ce_qui': ce_qui, 'changements': [A('nouvel écran : %s ; état « %s »' % (ce_qui, etat), regles)] + changements})


ACTIF = M24 + 'N24.1-abonnement-actif.html'
HTL_AN = ['Formule Complète · à l’année, jusqu’au 05/02/2028',
          '70,55 € HT par mois, payés à l’année : 846,60 € HT pour douze mois, 15 % de moins compris ; la Complète, avec 1 établissement, '
          '3 comptes et 20 factures compris ; votre option : 20 factures en plus.']
nouveau('AB1', M24 + 'N24.1-abonnement-a-l-annee.html', ACTIF,
        'page « Abonnement » de SARL Hôtel des Tilleuls, payée à l’année, le 03/12/2027, après la hausse à 40 factures du jour',
        'rempli', 'HTL', 'F19, F20, F21 ; A9, A12, A15, A16 ; QM166, QM168', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        HTL_AN + ['Votre année Ligne Période Jours ou nombre HT Taux',
                  'Formule Complète · avec Hôtel des Tilleuls HTL · Métropole (siège) du 06/02/2027 au 05/02/2028 12 mois 805,80 € 20 %',
                  'Factures en plus · 40 par mois, dont 20 comprises du 03/12/2027 au 05/02/2028 65 jours sur 365 7,27 € 20 %',
                  'Vos factures ce mois-ci : 4 sur 40 au 03/12/2027',
                  'Factures au-delà : chaque mois, 0,30 € HT la facture, sans remise, sur une facture du 1er du mois suivant.',
                  'Année payée : facture T4W8HN2Q6ZKD9R3V-000001 du 06/02/2027 · 966,96 € TTC · payée le 20/02/2027',
                  'Hausse du 03/12/2027 : facture T4W8HN2Q6ZKD9R3V-000004 · 8,72 € TTC · prélèvement prévu le 17/12/2027',
                  'Prochaine année 06/02/2028 Montant prévu 846,60 € HT, 1 015,92 € TTC Prélèvement prévu 20/02/2028',
                  'Payé à l’année : la résiliation prend effet à la fin de l’année payée, le 05/02/2028 ; rien n’est remboursé.',
                  'Changer votre formule et vos options', 'Revenir au paiement chaque mois', 'Résilier l’abonnement'],
        [A('la page de départ prise après son changement du lot AB1 ; tout ce qui est de Mobile Express devient Hôtel des Tilleuls', 'F19'),
         A('le tableau « Votre année » remplace « Ce mois-ci » : la formule pour l’année payée, et la ligne de la hausse du 03/12/2027',
           'A9, A10 ; F21'),
         A('« Passer à l’année : 15 % de moins » devient « Revenir au paiement chaque mois » (ouvre N24.13-revenir-au-mois-fenetre)', 'F20'),
         Q241])
nouveau('AB1', M24 + 'N24.1-abonnement-nombre-de-factures-proche.html', M24 + 'N24.1-abonnement-a-l-annee.html',
        'page « Abonnement » de SARL Hôtel des Tilleuls le 24/11/2027 (état illustratif), avant la hausse : 16 factures sur 20',
        'alerte à 80 %', 'HTL', 'F11, F13 ; QM172', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Vous avez fait 16 factures sur les 20 de votre forfait ce mois-ci. Au-delà, chaque facture coûte 0,30 € HT, comptée à la fin du '
         'mois ; rien ne s’arrête.', 'Prendre plus de factures', 'Vos factures ce mois-ci : 16 sur 20 au 24/11/2027',
         'la Complète, avec 1 établissement, 3 comptes et 20 factures compris ; aucune option.'],
        [A('bandeau d’attention en haut de la page, barre du compteur à l’orange dès 80 %', 'F13'),
         A('« Prendre plus de factures » ouvre N24.10-prendre-plus-de-factures-a-l-annee', 'F21')])
nouveau('AB1', M24 + 'N24.1-abonnement-au-dela-du-nombre.html', M24 + 'N24.1-abonnement-a-l-annee.html',
        'page « Abonnement » de SARL Hôtel des Tilleuls le 30/11/2027 (état illustratif) : 27 factures sur 20, 7 au-delà',
        'au-delà du nombre choisi', 'HTL', 'F11, F13 ; A8 ; QM169, QM172', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['27 factures sur 20 ce mois-ci : 7 au-delà, 2,10 € HT, sur une facture du 01/12/2027. Vos factures partent et votre caisse vend.',
         'Prendre plus de factures', 'Vos factures ce mois-ci : 27 sur 20 au 30/11/2027'],
        [A('bandeau d’information, sans couleur d’erreur : rien n’est bloqué', 'F11, F13')])
nouveau('AB1', M24 + 'N24.1-abonnement-baisse-a-venir.html', ACTIF,
        'page « Abonnement » de SAS Mobile Express le 03/12/2027, après une baisse de 200 à 150 factures par mois enregistrée ce jour',
        'baisse à venir', 'ME', 'F14, F15 ; A11 ; QM162', 'donnees-fixes-proposees.md, Mobile Express',
        ['Le 01/01/2028, vos factures en plus passent de 180 à 130 : votre abonnement passera à 235,00 € HT (275,70 € TTC) par mois.',
         'Annuler ce changement', 'Total HT prévu 245,00 € TVA 42,70 € Total TTC prévu 287,70 €'],
        [A('bandeau d’information sous l’en-tête ; le mois en cours garde 200 factures', 'F14 ; QM162')])
nouveau('AB1', M24 + 'N24.1-abonnement-annee-qui-se-renouvelle.html', M24 + 'N24.1-abonnement-a-l-annee.html',
        'page « Abonnement » de SARL Hôtel des Tilleuls le 07/01/2028 (état illustratif), trente jours avant le renouvellement',
        'renouvellement annoncé', 'HTL', 'F20 ; QM167 ; C. com., L. 441-1', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Votre année payée se renouvelle le 06/02/2028 : 846,60 € HT, 1 015,92 € TTC, pour douze mois payés d’avance et non remboursés. '
         'Vous pouvez revenir au paiement chaque mois ou résilier jusqu’au 05/02/2028.', 'Revenir au paiement chaque mois',
         'Résilier l’abonnement'], [])
nouveau('AB1', M24 + 'N24.10-changer-votre-formule-fenetre.html', ACTIF,
        'fenêtre « Changer votre formule et vos options » de SAS Mobile Express, baisse de 200 à 150 factures par mois', 'rempli', 'ME',
        'F1, F6, F7, F14, F15 ; abonnements.md l. 73 ; QM162, QM178', 'donnees-fixes-proposees.md, Mobile Express',
        ['Changer votre formule et vos options', 'Simple 13 € HT', 'Essentielle 25 € HT', 'Étendue 45 € HT', 'Complète 79 € HT · votre formule', CA3_ETENDUE, CA3_COMPLETE,
         'Établissements 5, dont 1 compris : ils suivent vos établissements ouverts', 'Comptes 13, dont 3 compris : ils suivent votre équipe',
         'Factures par mois 150 (aujourd’hui 200)', 'Dès le 01/01/2028 : 235,00 € HT par mois (275,70 € TTC), au lieu de 245,00 € HT.',
         'Une baisse prend effet le 1er du mois suivant ; vous pouvez l’annuler jusque-là.', 'Code de votre application d’authentification',
         'Annuler', 'Enregistrer le changement'],
        [A('jeton unique du geste, journal d’audit et e-mail EM24.15 aux comptes qui lisent l’abonnement', 'F14 ; demandes-repetees.md ; QM178'),
         A('ce que chaque formule ajoute se lit comme sur SP8, la ligne de la déclaration de TVA vraie de chaque formule : ' + CA3_DIT,
           'F4, F5, F22 ; QM175, QM181')],
        'les formules en liste, une par ligne, puis les options')
nouveau('AB1', M24 + 'N24.10-changer-votre-formule-sous-la-complete.html', M24 + 'N24.10-changer-votre-formule-fenetre.html',
        'même fenêtre, l’Étendue choisie : ce que SAS Mobile Express perd de la Complète', 'avertissement', 'ME',
        'F4, F5, F15 ; A6 ; comptabilite.md l. 110 ; QM156, QM163, QM175', 'donnees-fixes-proposees.md, Mobile Express',
        ['Étendue 45 € HT', 'Dès le 01/01/2028 : 211,00 € HT par mois (246,90 € TTC), au lieu de 245,00 € HT.',
         'Ce jour-là, votre lien avec Cabinet Exemple prend fin ; votre comptabilité générale passe en lecture seule : elle se lit, se '
         'télécharge et s’exporte, et vos écritures s’exportent toujours au format du FEC ; le paiement de vos factures par un lien '
         's’arrête. Rien ne s’efface.', 'Votre déclaration de TVA (CA3) reste préparée ; c’est vous qui la déposez.',
         'Enregistrer le changement'],
        [A('l’avertissement s’écrit dans la fenêtre, au-dessus du code, en couleur d’attention', 'F15 ; QM163')])
nouveau('AB1', M24 + 'N24.10-changer-votre-formule-refus-poste-reconnu.html', M24 + 'N24.4-resilier-refus-poste-reconnu.html',
        'refus de « Changer votre formule et vos options » depuis un poste reconnu', 'refus', 'ME', 'abonnements.md l. 73 ; QM178',
        'données fixes telles quelles', ['L’abonnement ne se gère pas depuis un poste reconnu.', 'Fermer'], [])
nouveau('AB1', M24 + 'N24.10-prendre-plus-de-factures-a-l-annee.html', M24 + 'N24.1-abonnement-a-l-annee.html',
        'fenêtre « Changer votre formule et vos options » de SARL Hôtel des Tilleuls, payée à l’année : de 20 à 40 factures par mois',
        'hausse en cours d’année', 'HTL', 'F21 ; A9, A12 ; QM168, QM176', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Factures par mois 40 (aujourd’hui 20)', 'Aujourd’hui : 7,27 € HT (8,72 € TTC), pour les 65 jours qui restent de votre année payée, '
         '15 % de moins compris. La facture part aujourd’hui et se prélève le 17/12/2027.', 'Dès le 06/02/2028, votre année coûte 846,60 € HT.',
         'Code de votre application d’authentification', 'Annuler', 'Enregistrer le changement'], [])
nouveau('AB1', M24 + 'N24.13-passer-a-l-annee-fenetre.html', ACTIF,
        'fenêtre « Passer à l’année » de SAS Mobile Express', 'rempli', 'ME', 'F19, F20 ; A9, A12, A15 ; QM166',
        'donnees-fixes-proposees.md, Mobile Express',
        ['Passer à l’année', 'Dès le 01/01/2028 : 2 499,00 € HT (2 934,54 € TTC) pour douze mois, payés d’avance, au lieu de 2 940,00 € HT '
         'en douze mois : 441,00 € HT de moins.', 'Facture le 01/01/2028, prélevée le 15/01/2028. Décembre reste payé au mois.',
         'Rien n’est remboursé si vous baissez, fermez un établissement ou résiliez avant la fin de l’année : la résiliation prend alors '
         'effet le 31/12/2028.', 'Vos factures au-delà restent facturées chaque mois, 0,30 € HT la facture, sans remise.',
         'Code de votre application d’authentification', 'Annuler', 'Passer à l’année'], [])
nouveau('AB1', M24 + 'N24.13-revenir-au-mois-fenetre.html', M24 + 'N24.1-abonnement-a-l-annee.html',
        'fenêtre « Revenir au paiement chaque mois » de SARL Hôtel des Tilleuls', 'rempli', 'HTL', 'F20 ; A4, A8 ; QM166',
        'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Revenir au paiement chaque mois', 'Votre année payée va jusqu’au 05/02/2028. Dès le 06/02/2028, vous payez chaque mois : 83,00 € HT '
         '(99,60 € TTC) ; la première facture, le 01/03/2028, compte les jours du 06/02 au 29/02/2028 : 68,69 € HT (82,43 € TTC).',
         'Code de votre application d’authentification', 'Annuler', 'Revenir au paiement chaque mois'], [])
nouveau('AB1', M24 + 'N24.4-resilier-a-l-annee.html', M24 + 'N24.4-resilier-fenetre.html',
        'fenêtre « Résilier l’abonnement » de SARL Hôtel des Tilleuls, payée à l’année', 'rempli', 'HTL', 'A15, A16 ; QM179 ; C. civ., 1103',
        'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Résilier l’abonnement', 'Payé à l’année : votre abonnement prend fin le 05/02/2028 au soir, à la fin de l’année payée. Rien n’est '
         'remboursé ; d’ici là, tout reste ouvert, et votre export et votre départ se font quand vous voulez.',
         'Vous pourrez annuler la résiliation jusqu’au 05/02/2028.', 'Code de votre application d’authentification', 'Annuler',
         'Confirmer la résiliation'], [A('pas de choix de date : à l’année, la seule date est la fin de l’année payée', 'A16')])
FAC = M24 + 'N24.6-facture-de-piliqi-deux-territoires.html'
nouveau('AB2', M24 + 'N24.6-facture-de-l-annee.html', FAC, 'aperçu de la facture de l’année T4W8HN2Q6ZKD9R3V-000001 de SARL Hôtel des '
        'Tilleuls, du 06/02/2027', 'rempli', 'HTL', 'A9, A12, A13 ; QM166 ; CGI, art. 289, I, 1, c ; CGI, ann. II, art. 242 nonies A, I, 8° '
        'à 11°', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Facture n° T4W8HN2Q6ZKD9R3V-000001', 'Date d’émission : 06/02/2027', 'Échéance : 20/02/2027',
         'Facturé à SARL Hôtel des Tilleuls · 3 place des Tilleuls, 21200 Beaune',
         'Prestations de services Abonnement PILIQI du 06/02/2027 au 05/02/2028, payé d’avance',
         'Formule Complète · avec Hôtel des Tilleuls HTL · Métropole (siège) 12 mois × 79,00 € 948,00 €',
         'Paiement à l’année, 15 % −142,20 €', 'Total HT 805,80 € TVA à 20 % 161,16 € Total TTC 966,96 €',
         'Factures au-delà : facturées chaque mois, à part, sans remise.'], [])
nouveau('AB2', M24 + 'N24.6-facture-factures-au-dela.html', FAC, 'aperçu de la facture des factures au-delà de novembre 2027, '
        'T4W8HN2Q6ZKD9R3V-000003, de SARL Hôtel des Tilleuls', 'rempli', 'HTL', 'A8, A12 ; F11 ; QM169',
        'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Facture n° T4W8HN2Q6ZKD9R3V-000003', 'Date d’émission : 01/12/2027', 'Échéance : 15/12/2027',
         'Factures au-delà · 27 factures pour 20 · novembre 2027 7 0,30 € 2,10 €', 'Total HT 2,10 € TVA à 20 % 0,42 € Total TTC 2,52 €'], [])
nouveau('AB2', M24 + 'N24.6-facture-hausse-en-cours-d-annee.html', FAC, 'aperçu de la facture de la hausse du 03/12/2027, '
        'T4W8HN2Q6ZKD9R3V-000004, de SARL Hôtel des Tilleuls', 'rempli', 'HTL', 'F21 ; A12 ; QM168, QM176',
        'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Facture n° T4W8HN2Q6ZKD9R3V-000004', 'Date d’émission : 03/12/2027', 'Échéance : 17/12/2027',
         'Factures en plus · de 20 à 40 par mois · du 03/12/2027 au 05/02/2028 · 65 jours sur 365 · 40,80 € pour un an, 15 % de moins '
         'compris 7,27 €', 'Total HT 7,27 € TVA à 20 % 1,45 € Total TTC 8,72 €'], [])
EM = M24 + 'EM24.11-email-le-prix-change.html'
nouveau('AB3', M24 + 'EM24.13-email-nombre-de-factures-proche.html', EM, 'e-mail du 24/11/2027 à S. Renaud : 16 factures sur 20',
        'rempli', 'EM_HTL', 'F13 ; QM172', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Objet : 16 factures sur les 20 de votre forfait', 'Au-delà, chaque facture coûte 0,30 € HT, comptée à la fin du mois ; rien ne '
         's’arrête. Vous pouvez prendre plus de factures dès aujourd’hui.', 'Voir mon abonnement'], [])
nouveau('AB3', M24 + 'EM24.14-email-premiere-facture-au-dela.html', EM, 'e-mail du 27/11/2027 à S. Renaud : première facture au-delà',
        'rempli', 'EM_HTL', 'F13 ; QM172', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Objet : votre première facture au-delà de 20 ce mois-ci', 'Elle part, comme les suivantes : chacune coûte 0,30 € HT, sur une '
         'facture du 01/12/2027.', 'Voir mon abonnement'], [])
nouveau('AB3', M24 + 'EM24.15-email-formule-ou-options-changees.html', EM, 'e-mail du 03/12/2027 à S. Haddad et L. Fontaine : 150 '
        'factures par mois dès le 01/01/2028', 'rempli', 'EM_ME', 'F14 ; QM178', 'donnees-fixes-proposees.md, Mobile Express',
        ['Objet : votre abonnement change le 01/01/2028', 'S. Haddad a choisi 150 factures par mois au lieu de 200. Dès le 01/01/2028, votre '
         'abonnement coûte 235,00 € HT (275,70 € TTC) par mois.', 'Voir mon abonnement'], [])
nouveau('AB3', M24 + 'EM24.16-email-annee-qui-se-renouvelle.html', EM, 'e-mail du 07/01/2028 à S. Renaud : l’année se renouvelle le '
        '06/02/2028', 'rempli', 'EM_HTL', 'F20 ; QM167', 'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Objet : votre année PILIQI se renouvelle le 06/02/2028', '846,60 € HT, 1 015,92 € TTC, pour douze mois payés d’avance et non '
         'remboursés. Vous pouvez revenir au paiement chaque mois ou résilier jusqu’au 05/02/2028.', 'Voir mon abonnement'], [])
nouveau('AB3', M24 + 'N24.12-a-faire-nombre-de-factures.html', D24 + 'E24.6-a-faire-changement-de-prix.html',
        '« À faire » de SARL Hôtel des Tilleuls le 24/11/2027 : 16 factures sur 20', 'alerte à 80 %', 'HTL', 'F13 ; QM172',
        'donnees-fixes-proposees.md, Hôtel des Tilleuls',
        ['Pour information Abonnement · 16 factures sur les 20 de votre forfait ce mois-ci. Au-delà, 0,30 € HT la facture.',
         'Voir mon abonnement'], [A('une seule carte par seuil et par mois, pour le propriétaire et les comptes qui lisent l’abonnement', 'F13')])
nouveau('AB4', M24 + 'N24.11-premieres-etapes-votre-formule.html', D24 + 'E24.8-premieres-etapes-rien-n-est-facture.html',
        'premières étapes de SAS Brasserie du Quai le 03/12/2027 : « Votre formule », la Complète choisie', 'rempli', 'BRA',
        'F1 à F8, F14, F19, F22 ; A18 ; QM177, QM181', 'donnees-fixes-proposees.md, Brasserie du Quai',
        ['Votre formule', 'Ce qu’il vous faut', 'Simple 13 € HT', 'Essentielle 25 € HT', 'Étendue 45 € HT', 'Complète 79 € HT · choisie', CA3_ETENDUE, CA3_COMPLETE,
         'Paiement Chaque mois · À l’année, 15 % de moins', 'Factures par mois 20', 'Établissements 2, dont 1 compris : 20,00 € HT pour Le Petit Quai',
         'Comptes 3, compris', 'Votre abonnement dès la validation : 99,00 € HT (118,80 € TTC) par mois.',
         'Rien n’est facturé avant la validation ; vous changez votre choix jusque-là.', 'Enregistrer'],
        [A('les conditions générales (E24.9) s’acceptent avant la validation, avant tout paiement', 'A18'),
         A('ce que chaque formule ajoute se lit comme sur SP8, la ligne de la déclaration de TVA vraie de chaque formule : ' + CA3_DIT,
           'F4, F5, F22 ; QM175, QM181')], 'les formules en liste')
nouveau('AB4', M24 + 'N24.11-societe-invitee-par-son-cabinet.html', M24 + 'N24.11-premieres-etapes-votre-formule.html',
        'premières étapes d’une société invitée par Cabinet Exemple (SAS Boulangerie des Quais, R24.1) : la Complète choisie d’office',
        'invitée', 'Propriétaire · SAS Boulangerie des Quais (invitée par Cabinet Exemple, R24.1)', 'F14 ; A6 ; QM164, QM177',
        'données fixes de R24.1 (Boulangerie des Quais, deux établissements)',
        ['Complète 79 € HT · choisie : elle a votre lien avec Cabinet Exemple', 'Dans une autre formule, l’invitation de votre cabinet '
         'attend que vous preniez la Complète.', 'Votre abonnement dès la validation : 99,00 € HT (118,80 € TTC) par mois.'], [])


# ---- pages d'abonnement sans changement de texte (etude-v/passe-c/mesure/abonnements-exclus.txt) : la palette de la passe C seule
# (décision de l'éditeur du 19/12/2026 : ces pages restent à c88b3302 et prennent la palette à leur redessin) ; chaque texte relu le
# 19/12/2026 avec les quatre formules. Les originaux E24.9 de la maquette unique restent tels quels : leurs pages à part (AB4) ont la
# palette, comme la passe C le fait pour un écran gardé.
R_PAL = 'décision de l’éditeur du 19/12/2026 (etude-v/passe-c/mesure/abonnements-exclus.txt) ; ecrans.md (palette)'


def seule(relu):
    return [A('aucun texte ne change ; la palette de la passe C seule (etude-v/passe-c/palette_c.py essai sur la page, puis sa ligne '
              'de bande ligne_de() à la fin) ; texte relu le 19/12/2026 avec les quatre formules : ' + relu, R_PAL)]


ADM_SEL = 'C. Lemoine · Administrateur d’une sélection · SAS Mobile Express'
page('AB1', M24 + 'N24.1-abonnement-compte-sans-acces.html', ADM_SEL, 'claude', seule('refus seul, sans formule ni montant'))
page('AB1', C24 + 'N24.1-abonnement-compte-sans-acces.html', ADM_SEL, 'copie', [], M24 + 'N24.1-abonnement-compte-sans-acces.html')
page('AB1', D24 + 'N24.1-abonnement-compte-sans-acces.html', ADM_SEL, 'copie', [], M24 + 'N24.1-abonnement-compte-sans-acces.html')
page('AB1', D24 + 'E24.4-menu-societe-abonnement.html', 'ME', 'part', seule('menu de la société et entrée « Abonnement », sans prix'))
page('AB2', M24 + 'N24.2-factures-de-piliqi-vide.html', 'BRA', 'claude',
     seule('« Votre première facture arrivera le 01/01/2028. » reste vrai pour la Brasserie, dans la Complète, sans montant'))
for nom, relu, cpt in [('N24.8-plateforme-a-designer', 'bandeau sans prix', 'AM'), ('N24.8-prelevement-rejete', 'bandeau sans prix '
                       'd’abonnement (K7Q2XD9M4PTH8WRC-000010 rejetée le 15/11/2027)', 'ME'), ('N24.8-sans-moyen', 'bandeau sans prix', 'ME'),
                       ('N24.9-moyen-enregistre', 'retour du prestataire, sans montant', 'PRESTA'),
                       ('N24.9-enregistrement-en-cours', 'retour du prestataire, sans montant', 'PRESTA')]:
    page('AB2', M24 + nom + '.html', cpt, 'claude', seule(relu))
for nom, relu, cpt in [('EM24.2-email-paiement-refuse', '294,00 € TTC : la facture d’octobre garde ce total (245,00 € HT)', 'EM_ME'),
                       ('EM24.3-email-facture-en-retard', '294,00 € TTC, inchangé', 'EM_ME'),
                       ('EM24.4-email-rappel-facture-carte', '294,00 € TTC, inchangé', 'EM_ME'),
                       ('EM24.8-email-carte-expire-bientot', 'sans prix', 'EM_ME'),
                       ('EM24.9-email-mandat-n-est-plus-valable', 'sans prix', 'EM_ME'),
                       ('EM24.12-email-alerte-moyen-de-paiement-change', 'alerte de sécurité, sans prix', 'e-mail à S. Haddad seul (SAS Mobile Express)'),
                       ('N24.9-moyen-refuse', 'retour du prestataire, sans montant', 'PRESTA'),
                       ('N24.9-rien-enregistre', 'retour du prestataire, sans montant', 'PRESTA')]:
    page('AB3', M24 + nom + '.html', cpt, 'claude', seule(relu))
for nom in ('EM24.10-email-rappel-designer-plateforme', 'EM24.10-email-resiliation-de-votre-abonnement'):
    # texte relu : sans prix ni formule ; seuls le nom du propriétaire (QM184) et la légende (QM186) changent
    page('AB3', M24 + nom + '.html', 'EM_AM', 'claude', list(MOREL) + AU_PROPRIETAIRE)
page('AB3', M25 + 'N25.4-fiche-societe-resiliee.html', 'EDIT', 'claude', seule('fiche de l’éditeur d’une société résiliée, sans prix'))
page('AB3', M25 + 'N25.4-fiche-societe-suspendue-impaye.html', 'EDIT', 'claude',
     seule('fiche de l’éditeur d’une société suspendue pour impayé, sans prix'))
for pg, relu, cpt in [('images-module-1d/images-module-2-S2-societe-resiliee.html', 'tableau de bord d’une société résiliée, sans prix', 'AM'),
                      (D24 + 'E24.2-societe-suspendue-par-l-editeur.html', 'ce qui reste ouvert et ce qui est arrêté, sans prix', 'AM'),
                      (D24 + 'E24.5-creation-derniere-etape-avant-la-validation.html', '« Rien n’est facturé avant la validation » reste '
                       'vrai', 'MF'),
                      (D24 + 'E24.6-a-faire-moyen-de-paiement.html', 'ligne de l’« À faire » sans prix', 'ME'),
                      (D24 + 'E24.6-a-faire-plateforme-a-designer.html', 'ligne de l’« À faire » sans prix', 'AM'),
                      (D24 + 'E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html', 'factures reçues des fournisseurs, sans '
                       'facture de PILIQI', 'ME'),
                      (D24 + 'E24.7-a-attribuer-sans-le-bouton.html', 'factures reçues des fournisseurs, sans facture de PILIQI', ADM_SEL)]:
    page('AB4', pg, cpt, 'part', seule(relu))
page('AB4', C24 + 'E24.7-a-attribuer-sans-le-bouton.html', ADM_SEL, 'copie', [], D24 + 'E24.7-a-attribuer-sans-le-bouton.html')
for nom in ['R24.2-accueil-du-cabinet-espace-du-cabinet', 'R24.2-accueil-du-cabinet-menu-et-a-faire']:
    page('AB4', M24 + nom + '.html', 'CAB', 'cabinet', seule('accueil du cabinet, sans prix d’abonnement'))
    page('AB4', D24 + nom + '.html', 'CAB', 'copie', [], M24 + nom + '.html')
page('AB4', M24 + 'F24.1-societe-suspendue-declaration-de-tva.html', 'AM', 'claude', seule('déclaration de TVA d’une société suspendue, '
     'sans prix'))
page('AB4', 'images-module-2c/VC6-cabinet-resilie.html', 'CAB', 'claude', seule('vérification d’un cabinet résilié, sans prix'))
page('AB4', 'images-module-2d/VC6-cabinet-resilie.html', 'CAB', 'copie', [], 'images-module-2c/VC6-cabinet-resilie.html')

# ---- galerie de la partie 24 (abonnements-exclus.txt : palette à son redessin)
R_GAL = 'ecrans.md (maquette et images) ; plan.json, nouveaux_ecrans'
page('AB4', M24 + 'index.html', 'galerie de la partie 24', 'galerie', [
    P('90 pages, chacune en mode clair et sombre, à 1 280 px et à 390 px (360 images, au facteur 2',
      '112 pages, chacune en mode clair et sombre, à 1 280 px et à 390 px (448 images, au facteur 2', R_GAL),
    P('4 écrans modernisés et 60 écrans nouveaux', '4 écrans modernisés et 82 écrans nouveaux', R_GAL),
    P('Le prix de l’abonnement passe à 54,00 € HT le 01/04/2028. Prix fictif',
      'Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028. Prix fictif', 'F18 ; abonnements.md l. 91',
      'carte de N24.8-changement-de-prix'),
    P('suspendue le 15/12/2027 faute de paiement de 235,20', 'suspendue le 15/12/2027 faute de paiement de 270,00', 'A8',
      'carte de N24.8-suspension-annoncee'),
    A('une carte par écran nouveau des lots AB1 à AB4 dans le dossier (22 écrans : plan.json, nouveaux_ecrans), rangée dans la section '
      'de son numéro, comme les autres cartes (titre, façon « Nouvel écran », nom de la page, une phrase, « Ouvrir la page », quatre '
      'images) ; sections nouvelles N24.10 « Changer votre formule et vos options », N24.11 « Premières étapes : votre formule », '
      'N24.12 « À faire : nombre de factures », N24.13 « Passer à l’année, revenir au mois », EM24.13 à EM24.16 (e-mails : nombre de '
      'factures proche, au-delà du nombre, facture de l’année, année qui se renouvelle), et leur ligne au sommaire', R_GAL),
    A('la règle sombre des liens de la passe C (etude-v/passe-c/palette_c.py, « galeries ») ; une galerie n’a pas de bande : la '
      'correction est dite dans images-module-1d/LISEZMOI-ECH-AB4.md', R_PAL)])
# images-module-1d n’a pas de galerie : ses pages à part se disent dans images-module-1d/LISEZMOI-ECH-AB4.md (une ligne par page)

# ------------------------------------------------------------------------------------------------ vérification des paires
fautes, n_paires = [], 0
for lot, xs in LOTS.items():
    for x in xs:
        if x['facon'] == 'nouveau':
            continue
        base = x['src'] if x['facon'] in ('copie', 'part-a-creer') else x['page']
        e_ = sep(ecran(base))
        if not e_:
            fautes.append('%s : page de base illisible (%s)' % (x['page'], base))
            continue
        for c_ in x['changements']:
            for a, b in PAIRE.findall(c_['texte']):
                n_paires += 1
                a2 = sep(a.rstrip('… ').strip() if a.endswith('…') else a)
                if len(a2) >= 8 and not re.search(r'(?<!\w)' + re.escape(a2) + r'(?!\w)', e_):
                    fautes.append('%s : avant absent : « %s »' % (x['page'], a[:90]))
                if '→' in b or '«' in b or '»' in b:
                    fautes.append('%s : après mal formé : « %s »' % (x['page'], b[:60]))
        if x['facon'] == 'copie' and ecran(x['page']) != ecran(x['src']):
            fautes.append('%s : copie non identique à sa source %s' % (x['page'], x['src']))
# « Retiré » de SP8 : chaque texte cité doit être à l'écran de SP8 avant le lot
sp8 = sep(ecran('site-public/SP8-abonnements.html'))
for t in ['Factures par mois et par établissement', 'Sans engagement, sans remise à l’année',
          'Seules vos factures comptent. Vos tickets, vos avoirs et vos factures d’acompte ne comptent jamais',
          'Un établissement fermé n’est plus compté dès le lendemain de sa fermeture']:
    if sep(t) not in sp8:
        fautes.append('SP8 : texte retiré absent : ' + t)

# ------------------------------------------------------------------------------------------------ façons, ids, sortie
PALETTE = ('puis la palette de la passe C posée sur la page, restée au commit c88b3302 hors de la passe C (etude-v/passe-c/palette_c.py '
           'essai sur la page changée, puis sa ligne de bande ligne_de() à la fin)')
EXCLUS = set(re.findall(r'^- (\S+\.html) : ', open(R + 'etude-v/passe-c/mesure/abonnements-exclus.txt', encoding='utf-8').read(), re.M))
LISTE_C = json.load(open(R + 'etude-v/passe-c/passe-c-liste.json', encoding='utf-8'))
EN_PLACE_C = set(LISTE_C['en_place'])
V_PLAN = json.load(open(R + 'etude-v/plan.json', encoding='utf-8'))
LOT_V = {x['page']: k for k, xs in V_PLAN['lots'].items() for x in xs}


def palette_de(x):
    pg = x['page']
    if pg in EXCLUS or x['facon'] in ('nouveau', 'part-a-creer'):
        return PALETTE
    if pg in EN_PLACE_C:
        return ('sa palette est celle de la passe C, posée en place avant les lots AB (etude-v/passe-c/passe-c-liste.json, « en_place ») : '
                'ses textes d’avant restent ceux du commit c88b3302 (la passe C ne change que les styles) et la ligne de bande de la '
                'passe C reste à sa place')
    if pg in LOT_V:
        return ('page du lot %s, hors de la passe C (ses pages tiennent déjà le contraste, QM109 a de la passe C) : aucune palette à '
                'poser' % LOT_V[pg])
    if pg.startswith('site-public/'):
        return 'page du site public, hors de la passe C : aucune palette à poser, le gabarit du site public garde ses styles'
    raise SystemExit('palette inconnue : ' + pg)


FACONS = {
    'claude': 'à sa place (page de Claude) ; une ligne de bande par changement, chacune avec sa règle, %s ; quatre images recapturées',
    'cabinet': 'écran de l’espace du cabinet, modernisé à sa place ; une ligne de bande par changement, %s ; quatre images recapturées',
}
changements_g, ids_de_texte, pages_q = [], {}, {}
QS = re.compile(r'QM1[5-8]\d')
for lot, xs in LOTS.items():
    for x in xs:
        if x['facon'] in FACONS:
            x['facon_texte'] = FACONS[x['facon']] % palette_de(x)
        elif x['facon'] == 'galerie':
            x['facon_texte'] = ('galerie (index.html du dossier), corrigée à sa place, sans image ni bande ; ses changements sont dits dans '
                                'images-module-1d/LISEZMOI-ECH-%s.md ; ' % lot
                                + ('restée au commit c88b3302 hors de la passe C (abonnements-exclus.txt), elle prend la règle sombre '
                                   'des liens de la passe C' if x['page'] in EXCLUS else 'galerie de la passe C (« galeries ») : sa '
                                   'règle des liens y est déjà'))
        elif x['facon'] == 'copie':
            x['facon_texte'] = ('copie identique de %s, recopiée après elle par script (comme etude-v/scripts/copies_bande_propre_v.py) ; '
                                'quatre images recapturées' % x['src'])
            src = next(y for ys in LOTS.values() for y in ys if y['page'] == x['src'])
            x['changements'] = [dict(c_) for c_ in src['changements']]
        elif x['facon'] == 'part':
            m = re.match(r'images-module-1d/images-module-(\d+)-(.*)$', x['page'])
            x['facon_texte'] = ('page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine '
                                '(images-module-%s/%s) ne change pas ; une ligne de bande par changement, %s ; quatre images '
                                'recapturées' % (m.group(1), m.group(2), palette_de(x)))
        elif x['facon'] == 'part-a-creer':
            x['facon_texte'] = ('page à part à créer dans images-module-1d/ depuis %s : bande qui commence par « Correction proposée », '
                                'puis les lignes de la page d’origine telles quelles, puis les nouvelles ; l’original ne change pas ; '
                                '%s ; quatre images' % (x['src'], PALETTE))
        elif x['facon'] == 'nouveau':
            x['facon_texte'] = ('nouvel écran à créer depuis %s (recopiée, puis changée comme dit ; la page de départ ne change pas, '
                                'prise après son changement du lot %s) ; première ligne de bande « Nouvel écran · %s ; état “%s” », '
                                'puis une ligne par changement, chacune avec sa règle ; %s ; quatre images (clair et sombre, 1 280 et '
                                '390 px)' % (x['src'], lot, x['ce_qui'], x['etat'], PALETTE))
        x['lot'] = lot
        x['ids'] = []
        qs = set()
        for c_ in x['changements']:
            cle = c_['texte']
            if cle not in ids_de_texte:
                ids_de_texte[cle] = 'Y%03d' % (len(ids_de_texte) + 1)
                changements_g.append({'id': ids_de_texte[cle], 'point': lot, 'etiquette': cle.split(' · ', 1)[0],
                                      'texte': cle, 'regles': c_['regles'], 'pages': 0, 'erreurs': []})
            g = changements_g[int(ids_de_texte[cle][1:]) - 1]
            g['pages'] += 1
            x['ids'].append(ids_de_texte[cle])
            qs |= set(QS.findall(c_['regles'] + ' ' + c_['texte']))
        x['points'] = [lot]
        x['questions'] = sorted(qs)
        for q in qs:
            pages_q.setdefault(q, []).append(x['page'])
            for i in x['ids']:
                pass

# questions de questions.txt
QTXT = open(ICI + 'questions.txt', encoding='utf-8').read()
questions = {}
for m in re.finditer(r'### (QM\d+) · (.*?)\n(.*?)(?=\n### |\Z)', QTXT, re.S):
    q, titre, corps = m.group(1), m.group(2).strip(), m.group(3)
    a = re.search(r'- a \((?:recommandée|décision de Claude, option recommandée, 19/12/2026)\) : (.*)', corps)
    dans = re.search(r'^Dans le plan : (.*)$', corps, re.M)
    chg = sorted({i for x in (y for ys in LOTS.values() for y in ys) if q in x['questions']
                  for i, c_ in zip(x['ids'], x['changements']) if q in c_['regles'] + c_['texte']})
    questions[q] = {'titre': titre, 'changements': chg, 'option_a': a.group(1).strip() if a else '',
                    'pages': ', '.join(sorted({p.split('/')[-1].replace('.html', '') for p in pages_q.get(q, [])})) or 'règles seulement',
                    'dans_le_plan': dans.group(1).strip() if dans else ''}

# pages partagées avec les lots K et W
mes_pages = {x['page'] for xs in LOTS.values() for x in xs} | {x['src'] for xs in LOTS.values() for x in xs if x['src']}
partage_k = sorted({(x['page'], k) for k, xs in K['lots'].items() for x in xs if x['page'] in mes_pages})
partage_w = sorted({(x['page'], k) for k, xs in W['lots'].items() if k not in ('W4', 'W5') for x in xs if x['page'] in mes_pages})
w45 = [(k, x['page'], x['facon']) for k in ('W4', 'W5') for x in W['lots'][k]]
mes_toutes = {x['page'] for xs in LOTS.values() for x in xs}
remplace = []
for k, pg, fa in w45:
    if pg in mes_toutes:
        remplace.append({'page': pg, 'lot_w': k, 'devient': next(l for l, xs in LOTS.items() for x in xs if x['page'] == pg)})
    else:
        remplace.append({'page': pg, 'lot_w': k, 'devient': 'abandonnée' if fa == 'nouveau' else 'sans changement (voir pages_relues)'})

RELUES = [
    (M24 + 'E24.5-creation-derniere-etape-avant-la-validation.html', '« Rien n’est facturé avant la validation » reste vrai'),
    ('site-public/SP2-ce-que-fait-piliqi.html', '« Ce paiement est dans la formule Complète. » reste vrai'),
    ('images-module-11/N11.1-*', 'les conditions générales de N11 (partie 2b) n’ont aucune clause d’abonnement : la partie « L’abonnement » '
                                 'des conditions générales est E24.9, changée en AB4'),
    (M24 + 'E24.4-menu-societe-abonnement.html', 'aucun prix d’abonnement'),
    (M24 + 'E24.9-conditions-generales-abonnement.html', 'écran gardé de la maquette unique, tel quel (abonnements-exclus.txt) : sa page '
     'à part créée en AB4 porte les quatre formules et la palette, comme la passe C le fait pour un écran gardé'),
    (M24 + 'E24.9-conditions-changent-prix.html', 'idem, page à part créée en AB4'),
]
# pages hors de l'abonnement que les questions QM182 à QM184 changent : liste et changements dans a-ajouter-ailleurs.md (les pages
# à part de E26.6 et de E24.11, que QM182 change aussi, sont dans AB4)
AILLEURS = [
    ('images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur.html', 'QM182',
     '« 49 entrées. » devient « 46 entrées. » et « Affichage de 1 à 25 sur 49 résultats » devient « Affichage de 1 à 25 sur 46 résultats » : '
     'le journal perd les trois lignes du 02/11/2027 (page 2) ; les lignes de la page 1 ne changent pas ; page du lot V6 du plan V, passé'),
    ('images-module-1d/images-module-25-E25.1-journal-d-audit-intervention-de-l-editeur.html', 'QM182', 'les deux mêmes changements'),
    ('images-module-25/N25.4-fiche-societe-validee.html', 'QM183', '« Établissements 4 » devient « Établissements 5 »'),
    ('images-module-25/N25.4-fiche-societe-validee-etablissements.html', 'QM183', 'une ligne de plus : Saint-Denis · Centre (SDE), 97400 Saint-Denis, SIRET 005 569 900 00078, La Réunion, « Vente, revente d’articles » (donnees-fixes-proposees.md)'),
    ('images-module-25/N25.10-*.html (5 pages), N25.4-fiche-societe-suspendue-editeur, N25.3-societes-liste, N25.12-journal-* (3 pages), '
     'index.html de la partie 25', 'QM184', '« SARL Atelier Morel » devient « SAS Atelier Morel »'),
]
TITRES = {
    'AB1': 'Page « Abonnement » : formule, forfait, compteur de factures, changer de formule, paiement à l’année (partie 24) ; '
           'palette seule sur le refus d’un compte sans accès et le menu de la société',
    'AB2': 'Fenêtres de paiement, de résiliation et de réactivation ; factures de PILIQI ; espace de l’éditeur (parties 24 et 25) ; '
           'palette seule sur l’onglet vide, trois bandeaux et deux retours du prestataire',
    'AB3': 'E-mails d’abonnement, « À faire », sociétés suspendues, résiliées, révoquées ou parties (parties 24 et 25) ; '
           'nom du propriétaire de SAS Atelier Morel dans ses e-mails (QM184) ; '
           'palette seule sur six e-mails, deux retours du prestataire et deux fiches de l’éditeur',
    'AB4': 'Premières étapes, validation, établissements, conditions générales, invitation du cabinet, site public (partie 24, site public) ; '
           'journal d’audit de SAS Mobile Express sans la suspension du 02/11/2027 (pages à part de E26.6 et de E24.11, QM182) ; palette seule sur les autres pages d’abonnement de la passe C ; galerie de la partie 24',
}
for xs in LOTS.values():
    for x in xs:
        x.pop('src', None)
        x.pop('ce_qui', None)
nb = sum(len(xs) for xs in LOTS.values())
PLAN = {
    'base': ('maquette au commit c88b3302 (pages d’abonnement hors de la passe C, restées à ce commit) ; règles de .claude/rules/ au '
             'commit 31ef574e de la branche des règles (19/12/2026) ; données fixes : 194 lignes, plus donnees-fixes-proposees.md ; pages '
             'relues le 19/12/2026'),
    'legende_des_regles': ('lignes réelles du commit 31ef574e de la branche des règles : « abonnements-formules.md l. n » (nouveau '
                           'fichier, l. 21 à l. 67) ; la dernière ligne de abonnements.md (l. 106), comptabilite.md (l. 110), devis.md '
                           '(l. 73), charges-et-tva.md (l. 132), facture-electronique.md (l. 125) et administration-de-l-editeur.md '
                           '(l. 94) ; « abonnements.md l. n » : ligne gardée, qui vaut encore ; une ligne d’abonnements.md remplacée se '
                           'cite par la ligne d’abonnements-formules.md qui la remplace ; table des codes de l’étude (A1 à A21, F1 à F22 '
                           'de regles-proposees.md) et des lignes remplacées : scripts/lignes_reelles.py'),
    'remplace': 'lots W4 et W5 de etude-w/plan.json (63 pages), dessinés sur trois formules par établissement',
    'lots': LOTS, 'titres_des_lots': TITRES,
    'ordre_des_lots': ['passe C du plan V', 'lots K (étude des caisses)', 'W1', 'W1b', 'W2', 'W3', 'AB1', 'AB2', 'AB3', 'AB4', 'W6'],
    'nombre_de_pages': nb, 'changements': changements_g, 'questions': questions, 'pages_retirees': [],
    'nouveaux_ecrans': NOUVEAUX,
    'pages_a_part_a_creer': [{'page': D24 + 'E24.9-conditions-generales-abonnement.html', 'origine': CG, 'lot': 'AB4'},
                             {'page': D24 + 'E24.9-conditions-changent-prix.html', 'origine': CGP, 'lot': 'AB4'}],
    'erreurs_sans_issue': [],
    'controles': [{'sorte': 'documents', 'script': 'c-documents.py', 'quoi': 'numéros, dates, TTC des factures de PILIQI',
                   'a_surveiller': 'K7Q2XD9M4PTH8WRC-000006 à -000012 (Mobile Express), H3M8WQ5R2NXV7D4P-000009 à -000011 (Atelier Morel), '
                                   'T4W8HN2Q6ZKD9R3V-000001 à -000004 (Hôtel des Tilleuls), C3K7PW5N9QTX2D8H-000012 (Cabinet Exemple)'},
                  {'sorte': 'calculs', 'script': 'c-calculs.py', 'quoi': 'HT, TVA par taux, TTC',
                   'a_surveiller': 'scripts/montants_plan.py : 29 montants vérifiés, 0 faute'},
                  {'sorte': 'compteurs', 'script': 'c-compteurs.py', 'quoi': 'compteur de factures',
                   'a_surveiller': '« Vos factures ce mois-ci : 23 sur 200 au 03/12/2027 » (Mobile Express), « 187 sur 200 au 25/11/2027 » avec le bandeau '
                                   'des 80 %, « 4 sur 40 » (Hôtel)'},
                  {'sorte': 'personnes', 'script': 'c-personnes.py', 'quoi': 'noms en en-tête',
                   'a_surveiller': 'S. Haddad, L. Fontaine, J. Morel (SAS Atelier Morel : après AB3, H. Morel ne reste que sur les '
                                   'originaux E et leurs pages de départ, gardés tels quels, QM184), S. Renaud, É. Garnier, M. Bailly et '
                                   'J. Bonnet (Brasserie du Quai)'}],
    'points': {k: {'ligne': TITRES[k], 'changements': sorted({i for x in xs for i in x['ids']})} for k, xs in LOTS.items()},
    'pages_relues': [{'page': p, 'raison': r} for p, r in RELUES],
    'pages_partagees_k': [{'page': p, 'lot_k': k} for p, k in partage_k],
    'pages_partagees_w': [{'page': p, 'lot_w': k} for p, k in partage_w] + [
        {'page': 'images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html', 'lot_w': 'W2',
         'note': 'aucune page commune, mais l’état nouveau de W2 nomme la formule Légère, qui n’existe plus : les quantités proposées '
                 'depuis le stock bas sont dans l’Étendue et la Complète (abonnements-formules.md l. 24 et l. 36) ; l’état devient « formule '
                 'Simple ou Essentielle » (QM140 de W2 à relire avec les quatre formules) ; W2 n’est pas changé ici : texte corrigé de '
                 'Z140, Z141, Z142 et de la page dans a-ajouter-ailleurs.md'},
        {'page': 'site-public/SP10-aide-et-contact.html', 'lot_w': 'W3',
         'note': 'aucune page commune : « Demander un devis » (SP8, AB4) ouvre « Écrire à l’éditeur » que W3 ajoute ; AB4 vient après W3 '
                 '(ordre_des_lots)'}],
    'a_ajouter_ailleurs': [{'page': p, 'question': q, 'changement': c} for p, q, c in AILLEURS],
    'a_reverifier_apres_les_lots_K': [p for p, k in partage_k],
    'remplacement_de_w4_w5': remplace,
    'pages_soeurs': [],
    'paires_verifiees': n_paires,
    'releve_hors_plan': ('Relevé du 19/12/2026 dans l’arbre de travail (texte seul, la passe C ne changeant que les styles), hors site '
                         'public et pages de départ : 87 pages portent une série de facture de PILIQI (K7Q2XD9M4PTH8WRC, H3M8WQ5R2NXV7D4P, '
                         'T5N9XW2K7QDV4M8R, R2H7KD5W9CL4P8NA, M4F8ZJ2N6VQ9T3BX), « par établissement et par mois », « Prix fictif », '
                         '« tout compris », « 49,00 € HT », « établissements comptés », « Légère » ou « formule Étendue/Complète » ; '
                         'hors du plan et des pages relues, il ne reste que les 17 originaux E24.1 à E26.6 de la maquette unique, gardés '
                         'tels quels et corrigés par leur page à part (images-module-1d) ; les statistiques et le tableau de bord de '
                         'l’éditeur (N25.18, N25.2) ne montrent ni montant ni formule (liste : scan/hits2.txt). Menus des sociétés d’exemple : scripts/scan_societes.py '
                         '(scan/societes.json) ; ils fixent leur formule (QM181, donnees-fixes-proposees.md)'),
    'site_public': ('La porte lit SP1 et SP8 comme toute page du lot AB4 (paires, bande, images en parties « -1 », « -2 »… acceptées par '
                    'la copie) ; elle ne lit pas le reste du site public (HORS) ; verif/essai-plan.py apres <dossier en-cours> refait la '
                    'lecture des paires de chaque page, SP1 et SP8 compris. Essai à blanc de la porte, sans rien dessiner (--base c88b3302, '
                    '--resultats et --avant controles/resultats/porte-V6 ; sorties verif/o-porte-AB<n>.txt) : elle lit tout le plan '
                    'sans erreur ; ses problèmes sont ceux d’avant le dessin (images, textes, bandes, LISEZMOI, pages de la passe C hors '
                    'plan avec cette base) et aucune erreur de contrôle ne reste sur une page des lots'),
}
json.dump(PLAN, open(ICI + 'plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pages : %d (nouvelles : %d) ; paires vérifiées : %d ; fautes : %d' % (nb, len(NOUVEAUX), n_paires, len(fautes)))
for f in fautes:
    print('  FAUTE', f)
for k, xs in LOTS.items():
    print(k, len(xs), 'pages,', sum(1 for x in xs if x['facon'] == 'nouveau'), 'nouvelles')
print('partagées K :', partage_k)
print('partagées W :', partage_w)
