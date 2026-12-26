import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

pages = {}   # nom -> html

def doc_facture_vente(F, soc, adr_etab):
    pass

# ------------------------------------------------------------------ 1. ventes au comptoir
def liste_tickets():
    rows = [['<a class="d23__num" href="#">%s</a>' % t['num'], t['h'], esc(t['mode']), eur(t['ttc'])] for t in TICKETS]
    return table([('Ticket', 0), ('Heure', 0), ('Paiement', 0), ('TTC', 1)], rows, cls='d23__liste')

def w1():
    z = Z_LYO
    corps = ('<div class="d23">' + entete(SOC_LYO[:3], 'Ventes au comptoir',
             ['<p>Journée du %s</p>' % z['jour'], mono(z['num'])]) +
             '<p class="d23__tiers"><span>Tickets de caisse</span><b>%d tickets</b></p>' % z['n'] +
             liste_tickets() + pied_taux(z['V'], z['ht'], z['tva'], z['ttc']) +
             '<p class="d23__note">Chaque ticket s’ouvre en lecture ; la clôture de la journée arrête ces totaux.</p>'
             '<p>' + bouton('Voir la clôture ' + z['num'], 'secondaire', D_CALC) + '</p></div>' + etat_ligne(None))
    f = fenetre_doc('Ventes au comptoir du ' + z['jour'], None, D_DOC, corps, '<div class="fenetre__pied">' + bouton('Fermer') + '</div>')
    items = [
        NOUVEAU + ' · Ventes au comptoir du 01/11/2027 : la fenêtre que le numéro Z-LYO-2027-000250 ouvre dans le journal « Ventes » du dossier 0702, sur la disposition de l’écran d’origine (en-tête de l’établissement à gauche, type de la pièce, numéro et date à droite ; nombre de tickets ; TVA par taux et totaux) (' + R23 + ').',
        '<b>Ajout</b> · La liste des tickets de la journée (numéro, heure, mode de paiement, TTC), chaque ticket s’ouvrant en lecture comme une facture ; la phrase de l’origine sur la caisse sécurisée est remplacée par « Chaque ticket s’ouvre en lecture ; la clôture de la journée arrête ces totaux. » (' + R23 + ').',
        '<b>Ajout</b> · Les ventes au comptoir n’ont pas d’état à elles, seule la clôture de leur journée le porte : ni pastille d’état, ni « Marquer traitée », ni « Poser une question » ; « Voir la clôture Z-LYO-2027-000250 » ouvre la clôture (' + R23 + ').',
        '<b>Ajout</b> · Les 46 tickets et leurs 1 962,37 € TTC font la somme des lignes de la clôture du jour ; la liste défile dans la fenêtre (' + R23 + ').',
    ]
    pages['R14.1-fenetre-ventes-au-comptoir'] = page_sur('R14.1-journal-ventes', 'Ventes au comptoir · fenêtre de lecture', items, f)

# ------------------------------------------------------------------ 2. clôture de caisse
def w2(poser=False):
    z = Z_LYO
    lig = lambda lab, n, ht, tva, ttc: '<tr><td>%s</td><td class="r">%d</td><td class="r">%s</td><td class="r">%s</td><td class="r">%s</td></tr>' % (lab, n, eur(ht), eur(tva), eur(ttc))
    t1 = table([('Rubrique', 0), ('Nombre', 1), ('HT', 1), ('TVA', 1), ('TTC', 1)],
               [[ 'Tickets', '46', eur(z['ht']), eur(z['tva']), eur(z['ttc'])], ['Factures', '0', eur(0), eur(0), eur(0)], ['Avoirs', '0', eur(0), eur(0), eur(0)]],
               foot='<tr><td><b>Ventes nettes</b></td><td></td><td class="r"><b>%s</b></td><td class="r"><b>%s</b></td><td class="r"><b>%s</b></td></tr>' % (eur(z['ht']), eur(z['tva']), eur(z['ttc'])))
    t2 = table([('Encaissé par mode', 0), ('Paiements', 1), ('Contre-passations', 1), ('Montant', 1)],
               [[esc(m), str(ENC[m][0]), '0', eur(ENC[m][1])] for m in ORDRE_MODES])
    gt = ('<div class="d23__tot"><p><span>Grand total perpétuel réel</span><b>%s</b></p><p><span>Grand total perpétuel absolu</span><b>%s</b></p></div>' % (eur(GT_REEL), eur(GT_ABS)))
    corps = ('<div class="d23">' + entete(SOC_LYO[:3], 'Clôture de caisse',
             [mono(z['num']), '<p>Journée du %s</p>' % z['jour'], '<p class="d23__mu">Automatique, à minuit</p>']) + t1 + t2 + gt + '</div>' + etat_ligne('ok'))
    f = fenetre_doc('Clôture ' + z['num'], None, D_CALC, corps, pied_boutons('ok'))
    items = [
        NOUVEAU + ' · Clôture de caisse Z-LYO-2027-000250 : la fenêtre que « Voir la clôture » ouvre depuis les ventes au comptoir du 01/11/2027, sur la disposition de l’écran d’origine ; l’état « Traitée » porte la pièce (' + R23 + ').',
        '<b>Ajout</b> · Rubriques « Tickets », « Factures » et « Avoirs » avec leur nombre, ventes nettes, encaissé par mode avec « Paiements » et « Contre-passations », grands totaux perpétuels réel et absolu, auteur de la clôture (« Automatique, à minuit ») (' + R23 + ').',
        '<b>Ajout</b> · Une pièce « Traitée » montre « Remettre à traiter » à la place de « Marquer traitée » ; « Poser une question » ouvre la fenêtre « Poser une question au client » de la clôture (' + R23 + ' ; cabinet-hors-des-etablissements.md l. 29).',
        '<b>Ajout</b> · Les 46 paiements par mode font les 1 962,37 € TTC des ventes nettes : aucune facture ni aucun avoir ce jour-là (' + R23 + ').',
    ]
    pages['R14.1-fenetre-cloture-de-caisse'] = page_sur('R14.1-journal-ventes', 'Clôture de caisse · fenêtre de lecture', items, f)

# ------------------------------------------------------------------ 3. ticket
def w3():
    t = TK
    lignes = [[l[0], esc(l[1]), str(l[2]), eur(l[3]), taux_lab(l[4]), eur(l[2] * l[3])] for l in TK_LIGNES]
    tab = table([('Réf.', 0), ('Article', 0), ('Qté', 1), ('PU TTC', 1), ('TVA', 1), ('Total TTC', 1)], lignes)
    corps = ('<div class="d23">' + entete(SOC_LYO, 'Ticket', [mono(t['num']), '<p>Le 01/11/2027 à %s</p>' % t['h']]) + tab +
             '<p class="d23__tiers"><span>Mode de paiement</span><b>%s</b></p>' % esc(t['mode']) +
             pied_taux(TK_V, sum(v[1] for v in TK_V), sum(v[2] for v in TK_V), t['ttc']) + '</div>' + etat_ligne(None))
    pied = '<div class="fenetre__pied">' + bouton('Télécharger le PDF', 'secondaire', D_DL) + bouton('Retour aux ventes du jour', 'secondaire', D_ARROW) + bouton('Fermer') + '</div>'
    f = fenetre_doc('Ticket ' + t['num'], 'Clôture ' + Z_LYO['num'] + ' · lecture seule', D_TICKET, corps, pied)
    items = [
        NOUVEAU + ' · Ticket TK-LYO-2027-011382 ouvert en lecture depuis la liste des ventes au comptoir du 01/11/2027 : en-tête de l’établissement (nom, adresse, SIRET), numéro, date et heure, lignes, mode de paiement, TVA par taux, total (' + R23 + ' ; documents-de-vente.md l. 62 et l. 67).',
        '<b>Ajout</b> · Les lignes montrent la référence, l’article, la quantité, le PU TTC, le taux de TVA et le total TTC, sans PU HT ; le ticket est la facture simplifiée d’un particulier qui paie sur-le-champ (documents-de-vente.md l. 67 et l. 99).',
        '<b>Ajout</b> · « Télécharger le PDF », relu avec les droits du membre à chaque ouverture ; « Retour aux ventes du jour » rouvre la fenêtre des ventes au comptoir ; ni état ni question : seule la clôture de la journée porte l’état (' + R23 + ').',
    ]
    pages['R14.1-fenetre-ticket'] = page_sur('R14.1-journal-ventes', 'Ticket · fenêtre de lecture', items, f)

# ------------------------------------------------------------------ 4. facture
def lignes_vente(L):
    return table([('Désignation', 0), ('Qté', 1), ('PU TTC', 1), ('TVA', 1), ('Total TTC', 1)],
                 [[esc(n), str(q), eur(pu), taux_lab(t), eur(q * pu)] for n, q, pu, t in L])

def w4():
    F = FAC
    corps = ('<div class="d23">' + entete(SOC_LYO[:3], 'Facture', [mono(F['num']), '<p>Du %s</p>' % F['date']]) +
             '<p class="d23__tiers"><span>Client, tel qu’écrit sur la pièce</span><b>%s</b></p>' % esc(F['client']) +
             lignes_vente(F['lignes']) + pied_taux(F['V'], F['ht'], F['tva'], F['ttc']) +
             '<p>' + pastille_reste(F['ttc']) + '</p></div>' + etat_ligne('todo'))
    f = fenetre_doc('Facture ' + F['num'], None, D_DOC, corps, pied_boutons('todo'))
    items = [
        NOUVEAU + ' · Facture FAC-LYO-2027-000391 : la fenêtre que son numéro ouvre dans le journal « Ventes » du dossier 0702, sur la disposition de l’écran d’origine, état « À traiter » (' + R23 + ').',
        '<b>Ajout</b> · En-tête de l’établissement, numéro et date, client tel qu’écrit sur la pièce, lignes, TVA par taux, totaux et « Reste dû » ; aucune fiche client n’est lue (' + R23 + ' ; cabinet-hors-des-etablissements.md l. 18).',
        '<b>Ajout</b> · Sous la pièce, son état, « Lecture seule : la pièce est telle que l’établissement l’a émise ou reçue. », puis « Marquer traitée », « Poser une question » et « Fermer » selon l’état et les droits du rôle (' + R23 + ').',
    ]
    pages['R14.1-fenetre-facture'] = page_sur('R14.1-journal-ventes', 'Facture · fenêtre de lecture', items, f)

def pastille_reste(c):
    return '<span class="pastille pastille--attention"><span class="pastille__point"></span>Reste dû %s</span>' % eur(c)

# ------------------------------------------------------------------ 6, 7, 10. facture d'achat
def corps_achat(A, pj, etat, avec_fil=None):
    tab = table([('Désignation', 0), ('Qté', 1), ('PU HT', 1), ('TVA', 1), ('Total HT', 1)],
                [[esc(n), str(q), eur(pu), taux_lab(20), eur(q * pu)] for n, q, pu in A['lignes']])
    c = ('<div class="d23"><div class="d23__tete"><div><p class="d23__mu">Fournisseur, tel qu’écrit sur la pièce</p><p class="d23__em">%s</p></div>'
         '<div class="d23__droite"><p class="d23__type">Facture d’achat</p><p>N° du fournisseur <span class="d23__mono">%s</span></p><p>Du %s</p>'
         '<p class="d23__mu">Enregistrée sous <span class="d23__mono">%s</span>, %s</p></div></div>') % (esc(A['four']), esc(A['numf']), A['date'], A['num'], esc(SOC_NTE[1]))
    c += tab + pied_taux([(20, A['ht'], A['tva'])], A['ht'], A['tva'], A['ttc']) + pj + '</div>' + etat_ligne(etat)
    if avec_fil: c += fil(avec_fil)
    return c

PJ_EL = ('<div class="d23__piece"><span class="d23__pic">%s</span><div><b>Facture électronique</b>'
         '<p class="d23__mu">Reçue par la plateforme de dématérialisation : le fichier fait foi.</p></div></div>') % svg(D_BOLT, 22)
PJ_FICHIER = lambda nom: ('<div class="d23__piece"><span class="d23__pic">%s</span><div><b>%s</b><p class="d23__mu">Pièce jointe par l’établissement</p></div></div>') % (svg(D_CLIP, 22), esc(nom))
PJ_MANQUE = ('<div class="d23__piece d23__piece--manque"><span class="d23__pic">%s</span><div><b>Pièce jointe manquante</b>'
             '<p class="d23__mu">Demandez-la au client par une question.</p></div></div>') % svg(D_WARN, 22)

def w6():
    A = A0988
    f = fenetre_doc('Facture d’achat ' + A['num'], None, D_DOC, corps_achat(A, PJ_EL, 'todo'), pied_boutons('todo'))
    items = [
        NOUVEAU + ' · Facture d’achat F-2027-0988 : la fenêtre que son numéro ouvre dans le journal « Achats » du dossier 0655, avec sa facture électronique reçue, état « À traiter » (' + R23 + ').',
        '<b>Ajout</b> · Fournisseur tel qu’écrit sur la pièce, son numéro, numéro d’enregistrement et établissement, lignes hors taxes, TVA par taux, totaux, facture électronique reçue ; aucune fiche fournisseur n’est lue (' + R23 + ' ; cabinet-hors-des-etablissements.md l. 18).',
        '<b>Ajout</b> · Sous la pièce, son état, « Lecture seule : la pièce est telle que l’établissement l’a émise ou reçue. », puis « Marquer traitée », « Poser une question » et « Fermer » (' + R23 + ').',
    ]
    pages['R14.1-fenetre-facture-d-achat'] = page_sur('R14.1-journal-achats', 'Facture d’achat · fenêtre de lecture', items, f)

def w7():
    A = A1011
    f = fenetre_doc('Facture d’achat ' + A['num'], None, D_DOC, corps_achat(A, PJ_MANQUE, 'todo'), pied_boutons('todo'))
    items = [
        NOUVEAU + ' · Facture d’achat F-2027-1011 sans fichier : la fenêtre que son numéro ouvre dans le journal « Achats » du dossier 0655, avec « Pièce jointe manquante » et « Demandez-la au client par une question. » (' + R23 + ').',
        '<b>Ajout</b> · Même disposition que la facture d’achat avec son fichier ; la question se pose par « Poser une question » (' + R23 + ' ; cabinet-hors-des-etablissements.md l. 29).',
        '<b>Ajout</b> · Un fichier ajouté ensuite par l’établissement remet la pièce « À traiter » et entre dans le ZIP du mois (cabinet-hors-des-etablissements.md l. 29 et l. 30).',
    ]
    pages['R14.1-fenetre-facture-d-achat-piece-manquante'] = page_sur('R14.1-journal-achats', 'Facture d’achat sans fichier · fenêtre de lecture', items, f)

FIL_0988 = [('IB', 'Vous', '29/11 à 14:05', 'Cette facture est-elle la seule de la livraison du 03/11 ? L’avoir AV-2027-0044 en retire 120,00 € HT.'),
            ('TM', 'Troc Multimédia', '02/12 à 09:20 · <span class="petit13" style="display:inline">Réponse reçue</span>', 'Oui, c’est la seule ; l’avoir couvre trois manettes défectueuses renvoyées au fournisseur.')]
def w10():
    A = A0988
    f = fenetre_doc('Facture d’achat ' + A['num'], None, D_DOC, corps_achat(A, PJ_EL, 'q', FIL_0988), pied_boutons('q'))
    items = [
        NOUVEAU + ' · Pièce en question : la facture d’achat F-2027-0988 « Question au client », avec le fil de la question et de la réponse reçue le 02/12 (' + R23 + ').',
        '<b>Ajout</b> · La pièce reste « Question au client » même après la réponse ; seul le cabinet la marque traitée ; « Marquer traitée » et « Poser une question » restent donc offerts (cabinet-hors-des-etablissements.md l. 29).',
        '<b>Ajout</b> · Le fil montre la question du cabinet et la réponse du client, sans nom de personne au-delà de ce que la pièce porte (' + R23 + ' ; echanges-cabinet-client.md l. 18).',
    ]
    pages['R14.1-fenetre-piece-en-question'] = page_sur('R14.1-journal-achats', 'Pièce en question · fenêtre de lecture', items, f)

# ------------------------------------------------------------------ 8. rachat
def w8():
    r = RB
    tab = table([('Désignation', 0), ('Qté', 1), ('Prix d’achat', 1), ('TVA', 1)], [[esc(r['obj']), '1', eur(r['m']), '—']])
    bon = ('<div class="d23__piece"><span class="d23__pic">%s</span><div><b>Bon de rachat n° %s</b>'
           '<p class="d23__mu">Signé par le vendeur, qui certifie être propriétaire de l’objet · %s</p>'
           '<p class="d23__mu">Pièce d’identité : carte nationale d’identité · Relevée au livre de police n° %s</p></div></div>') % (svg(D_DOC, 22), r['bon'], r['date'], r['ordre'])
    corps = ('<div class="d23">' + entete(SOC_NTE, 'Rachat à un particulier', [mono(r['num']), '<p>Du %s</p>' % r['date']]) +
             '<p class="d23__tiers"><span>Vendeur, tel qu’écrit sur la pièce</span><b>%s</b></p>' % esc(r['vendeur']) + tab +
             '<div class="d23__pied"><span></span><div class="d23__tot"><p class="g" style="border-top:0;margin-top:0;padding-top:4px"><span>Total payé</span><b>%s</b></p></div></div>' % eur(r['m']) +
             bon + '</div>' + etat_ligne('ok'))
    f = fenetre_doc('Rachat n° ' + r['num'], 'Journal AC-NTE · lecture avec le bon de rachat', D_DOC, corps, pied_boutons('ok'))
    items = [
        NOUVEAU + ' · Rachat RB-NTE-2027-0412 : la fenêtre que son numéro ouvre dans le journal « Achats » du dossier 0655, avec son bon de rachat signé, état « Traitée » (' + R23 + ').',
        '<b>Ajout</b> · Le bon de rachat imprime la nature de la pièce d’identité et « Relevée au livre de police n° 2027-0412 », jamais le numéro d’une pièce d’identité, qui reste au seul livre de police (livre-de-police-et-occasion.md l. 41 ; cabinet-hors-des-etablissements.md l. 18).',
        '<b>Ajout</b> · Une pièce « Traitée » montre « Remettre à traiter » à la place de « Marquer traitée » ; ni la page du livre, ni le registre des objets, ni la copie de la pièce d’identité ne se lisent (' + R23 + ').',
    ]
    pages['R14.1-fenetre-rachat'] = page_sur('R14.1-journal-achats', 'Rachat · fenêtre de lecture', items, f)

# ------------------------------------------------------------------ 9. encaissements
def w9():
    e = ENCAISS
    tab = table([('Pièce réglée', 0), ('Référence', 0), ('Montant', 1)], [['<span class="d23__mono">%s</span>' % l[0], l[1], eur(l[2])] for l in e['lignes']],
                foot='<tr><td colspan="2"><b>Total</b> · 1 paiement</td><td class="r"><b>%s</b></td></tr>' % eur(e['total']))
    corps = ('<div class="d23">' + entete(SOC_LYN, 'Encaissements', ['<p>%s</p>' % esc(e['mode']), '<p>Journée du %s</p>' % e['jour']]) + tab + '</div>' + etat_ligne('todo'))
    f = fenetre_doc('%s du %s' % (e['mode'], e['jour']), None, D_DOC, corps, pied_boutons('todo'))
    items = [
        NOUVEAU + ' · Encaissements par carte bancaire du 01/11/2027 : la fenêtre que le numéro de la première ligne ouvre dans le journal « Encaissements » du dossier 0633 (' + R23 + ').',
        '<b>Ajout</b> · Mode et journée, tableau « Pièce réglée », « Référence » et « Montant », total et nombre de paiements ; la référence est « — » faute de référence saisie (' + R23 + ').',
        '<b>Ajout</b> · Sous la pièce, son état, « Lecture seule : la pièce est telle que l’établissement l’a émise ou reçue. », puis « Marquer traitée », « Poser une question » et « Fermer » (' + R23 + ').',
    ]
    pages['R14.1-fenetre-encaissements'] = page_sur('R14.1-journal-encaissements', 'Encaissements · fenêtre de lecture', items, f)

# ------------------------------------------------------------------ 11. poser une question à la clôture
PHRASE = 'Le client la reçoit dans son espace ; la pièce reste « Question au client » jusqu’à ce que vous la marquiez traitée.'
def w11():
    # même fenêtre que R14.1-fenetre-poser-une-question, avec la clôture pour pièce
    src = lire(IM + 'R14.1-fenetre-poser-une-question.html')
    a = src.find('<div class="voile voile--centre">'); b = src.rfind('</section></div>') + len('</section></div>')
    assert a > 0 and b > a
    fen = src[a:b]
    ancien = re.search(r'<p class="qpiece"><b>(.*?)</b><span>(.*?)</span></p>', fen)
    assert ancien
    fen = fen.replace(ancien.group(0), '<p class="qpiece"><b>%s</b><span>%s · %s</span></p>' % (Z_LYO['num'], SOC_LYO[1], Z_LYO['jour']))
    assert PHRASE in fen and '10/12/2027' in fen
    # la fenêtre 11 se pose sur le fond de la clôture, qui est celui du journal « Ventes »
    h = lire(IM + 'R14.1-fenetre-poser-une-question.html')
    css_w23d = re.search(r'<style>\n?\.date15.*?</style>', h, re.S).group(0)
    items = [
        NOUVEAU + ' · Poser une question au client sur la clôture Z-LYO-2027-000250 : la fenêtre ouverte par « Poser une question » de la clôture du 01/11/2027, avec le numéro de la clôture, son établissement et sa date (' + R23 + ').',
        '<b>Ajout</b> · Même fenêtre que R14.1-fenetre-poser-une-question : la phrase « ' + PHRASE + ' », « Votre question » exigée, « Réponse attendue le » proposée sept jours après le jour de la question (03/12/2027 → 10/12/2027), que l’auteur change, « Envoyer la question » et « Annuler » (' + R23 + ').',
        '<b>Ajout</b> · « Envoyer la question » porte un jeton unique, lié au contenu de la demande, et s’inscrit au journal d’audit de la société de la pièce, au nom du compte du cabinet (demandes-repetees.md l. 24).',
    ]
    pages['R14.1-fenetre-poser-une-question-cloture'] = page_sur('R14.1-journal-ventes', 'Poser une question au client · clôture', items, fen, css=css_w23d)

def tout():
    for f in (w1, w2, w3, w4, w6, w7, w8, w9, w10, w11): f()
    return pages

if __name__ == '__main__':
    tout()
    for nom, contenu in pages.items():
        p = IM + nom + '.html'
        if os.path.exists(p) and '--force' not in sys.argv:
            print('existe déjà', nom); continue
        open(p, 'w', encoding='utf-8').write(contenu)
        print('écrit', nom, len(contenu))
