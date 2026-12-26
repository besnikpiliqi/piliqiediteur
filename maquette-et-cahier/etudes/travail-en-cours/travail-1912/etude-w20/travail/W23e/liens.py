import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from donnees import TICKETS
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
D = 'images-module-14'
F = lambda n: '14:R14.1-fenetre-' + n
ID1, ID2 = 'Inès B., collaboratrice comptable', 'Paul R., chef de mission'
CAB = 'cabinet-hors-des-etablissements.md l. 23'
def ecran(id_, texte, page, dep, dep_chemin, compte, libelle, menu, raison):
    return dict(id=id_, ecran=texte, page_nouvelle=page, dossier=D,
                depart=dict(page=dep, chemin=D + '/' + dep + '.html', compte=compte, libelle=libelle, menu=menu),
                raison=raison, modeles_vus_par_un_autre_compte=[], autres_boutons=[])
E = [
 ecran('W23e-1', 'Fenêtre de lecture « Ventes au comptoir du 01/11/2027 » (Maison Ferrand, Lyon · Les Halles) : nombre de tickets, liste des tickets (numéro, heure, mode de paiement, TTC), TVA par taux, totaux, « Voir la clôture », « Fermer » ; pas d’état à elle.',
       'R14.1-fenetre-ventes-au-comptoir', 'R14.1-journal-ventes', None, ID2, 'Z-LYO-2027-000250', 'contenu', CAB + ' (ventes au comptoir, liste des tickets, pas d’état à elles)'),
 ecran('W23e-2', 'Fenêtre de lecture « Clôture Z-LYO-2027-000250 » : rubriques Tickets, Factures, Avoirs, ventes nettes, encaissé par mode avec contre-passations, grands totaux perpétuels, auteur ; état « Traitée », « Remettre à traiter », « Poser une question », « Fermer ».',
       'R14.1-fenetre-cloture-de-caisse', 'R14.1-fenetre-ventes-au-comptoir', None, ID2, 'Voir la clôture Z-LYO-2027-000250', 'fenetre', CAB + ' (clôture de caisse) et l. 29'),
 ecran('W23e-3', 'Fenêtre de lecture d’un ticket de la journée (TK-LYO-2027-011382) : en-tête de l’établissement, numéro, date et heure, lignes, mode de paiement, TVA par taux, total, « Télécharger le PDF », « Retour aux ventes du jour », « Fermer » ; ni état ni question.',
       'R14.1-fenetre-ticket', 'R14.1-fenetre-ventes-au-comptoir', None, ID2, 'TK-LYO-2027-011382', 'fenetre', CAB + ' ; documents-de-vente.md l. 62 et l. 67'),
 ecran('W23e-4', 'Fenêtre de lecture « Facture FAC-LYO-2027-000391 » (À traiter) : client tel qu’écrit sur la pièce, lignes, TVA par taux, totaux, « Reste dû », « Marquer traitée », « Poser une question », « Fermer ».',
       'R14.1-fenetre-facture', 'R14.1-journal-ventes', None, ID2, 'FAC-LYO-2027-000391', 'contenu', CAB),
 ecran('W23e-6', 'Fenêtre de lecture « Facture d’achat F-2027-0988 » (Troc Multimédia) avec sa facture électronique reçue, état « À traiter ».',
       'R14.1-fenetre-facture-d-achat', 'R14.1-journal-achats', None, ID1, 'F-2027-0988', 'contenu', CAB + ' (facture d’achat, facture électronique reçue). Le numéro F-2027-0988 du journal ouvre la fenêtre de la pièce en question (W23e-10), cette pièce étant « Question au client » au suivi : cette fenêtre montre la même facture avant la question.'),
 ecran('W23e-7', 'Fenêtre de lecture « Facture d’achat F-2027-1011 » sans fichier : « Pièce jointe manquante » et « Demandez-la au client par une question. ».',
       'R14.1-fenetre-facture-d-achat-piece-manquante', 'R14.1-journal-achats', None, ID1, 'F-2027-1011', 'contenu', CAB + ' (fichier joint ou « Pièce jointe manquante »)'),
 ecran('W23e-8', 'Fenêtre de lecture « Rachat n° RB-NTE-2027-0412 » avec son bon de rachat signé (« Relevée au livre de police n° 2027-0412 », jamais le numéro de la pièce d’identité), état « Traitée ».',
       'R14.1-fenetre-rachat', 'R14.1-journal-achats', None, ID1, 'RB-NTE-2027-0412', 'contenu', CAB + ' ; cabinet-hors-des-etablissements.md l. 18 ; livre-de-police-et-occasion.md l. 41'),
 ecran('W23e-9', 'Fenêtre de lecture des encaissements par carte bancaire du 01/11/2027 (Lebrun Mobile) : pièce réglée, référence, montant, total et nombre de paiements.',
       'R14.1-fenetre-encaissements', 'R14.1-journal-encaissements', None, ID1, 'TK-LYN-2027-005012', 'contenu', CAB + ' (encaissements d’un mode et d’une journée)'),
 ecran('W23e-10', 'Fenêtre de lecture de la facture d’achat F-2027-0988 « Question au client » avec le fil de la question et de la réponse reçue, « Marquer traitée », « Poser une question », « Fermer ».',
       'R14.1-fenetre-piece-en-question', 'R14.1-journal-achats', None, ID1, 'F-2027-0988', 'contenu', CAB + ' ; cabinet-hors-des-etablissements.md l. 29'),
 ecran('W23e-11', 'Fenêtre « Poser une question au client » de la clôture Z-LYO-2027-000250 (même fenêtre que R14.1-fenetre-poser-une-question) : numéro, établissement et date de la clôture, phrase, « Votre question » exigée, « Réponse attendue le » 10/12/2027, « Envoyer la question », « Annuler ».',
       'R14.1-fenetre-poser-une-question-cloture', 'R14.1-fenetre-cloture-de-caisse', None, ID2, 'Poser une question', 'fenetre', CAB + ' ; cabinet-hors-des-etablissements.md l. 29 ; demandes-repetees.md l. 24'),
]
json.dump(dict(lot='W23e', ecrans=E), open(W + 'lots/W23e.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ liens des pages nouvelles
JV = '14:R14.1-journal-ventes'; JA = '14:R14.1-journal-achats'; JE = '14:R14.1-journal-encaissements'
L = []
def l(page, lib, cible): L.append(dict(page=page, libelle=lib, cible=cible))
P1 = 'R14.1-fenetre-ventes-au-comptoir'
l(P1, 'Fermer', 'depart')
for t in TICKETS: l(P1, t['num'], F('ticket'))
l(P1, 'Voir la clôture Z-LYO-2027-000250', F('cloture-de-caisse'))
P2 = 'R14.1-fenetre-cloture-de-caisse'
l(P2, 'Fermer', JV); l(P2, 'Remettre à traiter', 'affichage'); l(P2, 'Poser une question', F('poser-une-question-cloture'))
P3 = 'R14.1-fenetre-ticket'
l(P3, 'Fermer', JV); l(P3, 'Télécharger le PDF', 'affichage'); l(P3, 'Retour aux ventes du jour', F('ventes-au-comptoir'))
for p, etat in [('R14.1-fenetre-facture', 'todo'), ('R14.1-fenetre-facture-d-achat', 'todo'), ('R14.1-fenetre-facture-d-achat-piece-manquante', 'todo'),
                ('R14.1-fenetre-rachat', 'ok'), ('R14.1-fenetre-encaissements', 'todo'), ('R14.1-fenetre-piece-en-question', 'q')]:
    l(p, 'Fermer', 'depart')
    l(p, 'Remettre à traiter' if etat == 'ok' else 'Marquer traitée', 'affichage')
    l(p, 'Poser une question', '14:R14.1-fenetre-poser-une-question')
P11 = 'R14.1-fenetre-poser-une-question-cloture'
l(P11, 'Fermer', JV); l(P11, 'Votre question', 'affichage'); l(P11, 'Réponse attendue le', 'affichage')
l(P11, 'Annuler', JV); l(P11, 'Envoyer la question', JV)
json.dump(L, open(W + 'lots/W23e-liens.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ liens des numéros de pièce des pages de départ
C = []
def c(page, lib, cible): C.append(dict(page=page, libelle=lib, cible=cible))
for n in ['Z-LYO-2027-000250', 'Z-LYO-2027-000251', 'Z-LYO-2027-000252', 'Z-LYO-2027-000253', 'Z-LYO-2027-000254', 'Z-FDF-2027-000237', 'Z-FDF-2027-000238', 'Z-FDF-2027-000239', 'Z-FDF-2027-000240']:
    c('R14.1-journal-ventes', n, F('ventes-au-comptoir'))
c('R14.1-journal-ventes', 'FAC-LYO-2027-000391', F('facture'))
c('R14.1-journal-achats', 'F-2027-0988', F('piece-en-question'))
c('R14.1-journal-achats', 'F-2027-1011', F('facture-d-achat-piece-manquante'))
for n in ['RB-NTE-2027-0412', 'RB-NTE-2027-0413']: c('R14.1-journal-achats', n, F('rachat'))
c('R14.1-journal-achats', 'RB-NTE-2027-0415', '14:R14.1-piece-et-questions')
for n in ['DV-NTE-2027-0031', 'DV-NTE-2027-0032', 'AV-2027-0044']: c('R14.1-journal-achats', n, F('facture-d-achat'))
for n in ['TK-LYN-2027-005012', 'TK-LYN-2027-005013', 'FAC-LYN-2027-000118', 'TK-LYN-2027-005021', 'TK-LYN-2027-005030', 'TK-LYN-2027-005031', 'TK-LYN-2027-005044', 'TK-LYN-2027-005046']:
    c('R14.1-journal-encaissements', n, F('encaissements'))
for n in ['Z-PAR-2027-000228', 'Z-MTR-2027-000228', 'Z-VIN-2027-000228', 'Z-PAR-2027-000229']: c('R14.1-journal-clotures', n, F('cloture-de-caisse'))
c('R14.1-journal-clotures', 'TK-PAR-2027-008971', '14:R14.1-ticket-ouvert')
c('R14.1-suivi-des-pieces', 'TK-NTE-2027-008041', F('encaissements'))
c('R14.1-suivi-des-pieces', 'F-2027-1011', F('facture-d-achat-piece-manquante'))
c('R14.1-suivi-des-pieces', 'DV-NTE-2027-0031', F('facture-d-achat'))
c('R14.1-suivi-des-pieces', 'RB-NTE-2027-0415', '14:R14.1-piece-et-questions')
c('R14.1-suivi-des-pieces', 'F-2027-0988', F('piece-en-question'))
c('R14.1-suivi-des-pieces', 'RB-NTE-2027-0412', F('rachat'))
json.dump(C, open(W + 'lots/W23e-liens-pages-corrigees.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(E), len(L), len(C))
