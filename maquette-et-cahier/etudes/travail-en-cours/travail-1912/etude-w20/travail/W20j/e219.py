import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-1d/images-module-24-N24.1-abonnement-cabinet.html'
NOM = 'N24.1-onglet-factures-piliqi-cabinet-exemple'
m = lire('images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html')
mm = re.search(r'<main.*?</main>', m, re.S).group(0)
mm = rep(mm, 'SAS Mobile Express', 'Cabinet Exemple')
# retire le bandeau du reste dû
mm, n = re.subn(r'<div class="p24-bandeau p24-bandeau--att" role="status">.*?</div><div class="p24-btns">.*?</div></div>', '', mm, count=1, flags=re.S)
assert n == 1
# modèle de ligne
tb = re.search(r'<tbody>(.*?)</tbody>', mm, re.S)
ligne = re.search(r'<tr><td data-l="Facture"><b>K7Q2XD9M4PTH8WRC-000009</b>.*?</tr>', mm, re.S).group(0)
serie = 'C9M4XQ7R2TLH5WBD'
mois = [(12, 'Novembre 2027', '01/12/2027', '15/12/2027', None), (11, 'Octobre 2027', '01/11/2027', '15/11/2027', '15/11/2027'), (10, 'Septembre 2027', '01/10/2027', '15/10/2027', '15/10/2027'),
        (9, 'Août 2027', '01/09/2027', '15/09/2027', '15/09/2027'), (8, 'Juillet 2027', '01/08/2027', '15/08/2027', '15/08/2027'), (7, 'Juin 2027', '01/07/2027', '15/07/2027', '15/07/2027')]
rows = ''
for no, per, em, ech, pay in mois:
    r = ligne.replace('K7Q2XD9M4PTH8WRC-000009', '%s-%06d' % (serie, no)).replace('Septembre 2027', per)
    r = r.replace('01/10/2027', em).replace('15/10/2027', ech)
    r = r.replace('196,00 €<small>235,20 € TTC</small>', '86,00 €<small>103,20 € TTC</small>')
    if pay is None:
        r = r.replace('<span class="pastille pastille--ok"><span class="pastille__point"></span>Payée le %s</span>' % ech, '<span class="pastille pastille--info"><span class="pastille__point"></span>Prélèvement prévu le %s</span>' % ech)
    rows += r
assert 'K7Q2' not in rows and rows.count('<tr>') == 6, rows[:300]
mm = mm[:tb.start(1)] + rows + mm[tb.end(1):]
assert 'K7Q2' not in mm and 'Mobile' not in mm
s = nettoie(lire(DEP))
s = bande(s, [
 NOUV + 'Onglet « Factures de PILIQI » de Cabinet Exemple : les factures mensuelles de l’abonnement du cabinet, de juin à novembre 2027, avec leur état et leur dépôt sur la plateforme (abonnements.md l. 43, l. 47 et l. 53).',
 '<b>Ajout</b> · liste de 25 par page : numéro, période, date d’émission, HT et TTC, échéance, état (« Prélèvement prévu le 15/12/2027 », « Payée le … »), transmission (« Déposée sur la plateforme le … ») et « Télécharger le PDF » (abonnements.md l. 43, l. 47 et l. 53).',
 '<b>Ajout</b> · filtres « Toutes », « À payer », « Avoirs » : ils filtrent les lignes déjà chargées, sans appel au serveur (ecrans.md l. 26).',
 '<b>Ajout</b> · aucun reste dû : pas de bandeau ni de « Régler maintenant » ; le cabinet ne paie rien pour ses clients, aucune facture ne parle d’une autre société (abonnements-formules.md l. 27).',
])
a = s.find('<main'); b = s.find('</main>') + len('</main>')
s = s[:a] + mm + s[b:]
s = titre(s, 'Factures de PILIQI du cabinet')
s = marques_css(s)
ecrire('images-module-24', NOM, s)
liens('E219', [
 {"page": NOM, "libelle": "Toutes", "cible": "affichage"},
 {"page": NOM, "libelle": "À payer", "cible": "affichage"},
 {"page": NOM, "libelle": "Avoirs", "cible": "affichage"},
 {"page": NOM, "libelle": "Télécharger le PDF", "cible": "affichage"},
 {"page": NOM, "libelle": "Abonnement", "cible": "24:N24.1-abonnement-cabinet"},
])
