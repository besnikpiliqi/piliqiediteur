"""Essai du dessin de AB1 : applique les 17 changements de plan.json à images-module-24/N24.1-abonnement-actif.html, dans la copie
etude-abonnements/essai-dessin/depot (jamais dans la maquette). Chaque remplacement vise un seul endroit de l'écran (hors de la bande),
puis les lignes « bande » du plan s'ajoutent à la fin de la bande. Usage : python3 -I changer_n24_1.py <dossier en-cours de la copie>"""
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = os.path.abspath(sys.argv[1]) + '/'
if os.path.normpath(EC).startswith(os.path.normpath(R + 'maquette')):
    raise SystemExit('copie hors de la maquette seulement')
REL = 'images-module-24/N24.1-abonnement-actif.html'
PLAN = json.load(open(R + 'etude-abonnements/plan.json', encoding='utf-8'))
x = next(p for p in PLAN['lots']['AB1'] if p['page'] == REL)

t = open(EC + REL, encoding='utf-8').read()
i, j = t.index('<main class="main" id="main">'), t.index('</main>')
tete, ecran, pied = t[:i], t[i:j], t[j:]


def un(av, ap):
    global ecran
    n = ecran.count(av)
    if n != 1:
        raise SystemExit('%d fois (1 attendu) : %s' % (n, av[:120]))
    ecran = ecran.replace(av, ap)


def ligne(code, lieu, jours, ht, taux, gris=False):
    return ('<tr%s><td data-l="Ligne"><b>%s</b><small>%s</small></td><td data-l="Jours ou nombre">%s</td>'
            '<td class="r" data-l="HT prévu">%s</td><td data-l="Taux">%s</td></tr>') % (' class="p24-gris"' if gris else '', code, lieu, jours, ht, taux)


# 1. phrase de la formule
un('<p class="p24-sous">Un seul prix, sans limite : caisses, comptes, documents, plateforme agréée et export au départ.</p>',
   '<p class="p24-sous">Formule Complète · chaque mois · tout de l’Étendue, plus la comptabilité générale, votre comptable et le paiement par lien.</p>')
# 2. prix, 14. compteur de factures et sa barre, 15. deux boutons du propriétaire
un('<div class="p24-prix"><b>49,00 €</b><span>HT par établissement ouvert et par mois, tout compris, au jour près.</span>'
   '<span class="p24-fictif">Prix fictif</span></div><p class="p24-sous">Vous ne payez que les jours où chaque établissement est ouvert.</p>',
   '<div class="p24-prix"><b>245,00 €</b><span>HT par mois : la Complète, 79,00 € HT, avec 1 établissement, 3 comptes et 20 factures '
   'compris ; vos options : 4 établissements, 10 comptes et 180 factures en plus.</span></div>'
   '<p class="p24-sous">Un établissement en plus se compte au jour près, les jours où il est ouvert.</p>'
   '<p class="p24-sous">Vos factures ce mois-ci : 23 sur 200 au 03/12/2027</p>'
   '<div role="progressbar" aria-label="Vos factures ce mois-ci" aria-valuemin="0" aria-valuemax="200" aria-valuenow="23" '
   'style="height:8px;border-radius:999px;background:var(--sf3);overflow:hidden;max-width:420px">'
   '<span style="display:block;height:100%;width:11%;background:var(--ac)"></span></div>'
   '<div class="p24-btns"><a class="bouton bouton--principal" href="#">Changer votre formule et vos options</a>'
   '<a class="bouton bouton--secondaire" href="#">Passer à l’année : 15 % de moins</a></div>')
# 3. en-tête du tableau
un('<th>Établissement</th><th>Jours comptés</th><th class="r">HT prévu</th><th>Taux</th>',
   '<th>Ligne</th><th>Jours ou nombre</th><th class="r">HT prévu</th><th>Taux</th>')
# 4 à 9. lignes du tableau : la formule (siège) en tête, puis les établissements en plus ; 10. comptes et factures en plus
m = re.search(r'<tbody>.*?</tbody>', ecran, re.S)
if not m or ecran.count('<tbody>') != 1:
    raise SystemExit('tbody introuvable')
corps = ('<tbody>'
         + ligne('Formule Complète · avec Mobile Express · Paris 11e · Oberkampf', 'PAR · Métropole (siège)', '31 jours sur 31', '79,00 €', '20 %')
         + ligne('Établissement en plus · Mobile Express · Montreuil · Croix-de-Chavaux', 'MTR · Métropole', '31 jours sur 31', '20,00 €', '20 %')
         + ligne('Établissement en plus · Mobile Express · Vincennes · Château', 'VIN · Métropole', '31 jours sur 31', '20,00 €', '20 %')
         + ligne('Établissement en plus · Mobile Express · Créteil · Soleil', 'CRS · Métropole', '0 jour · fermé le 30/11/2027', '—', '20 %', gris=True)
         + ligne('Établissement en plus · Mobile Express · Saint-Denis · Centre', 'SDE · La Réunion', '31 jours sur 31', '20,00 €', '8,5 %')
         + ligne('Établissement en plus · Mobile Express · Cayenne · Centre', 'CAY · Guyane', '31 jours sur 31', '20,00 €', 'Sans TVA')
         + ligne('Comptes en plus', '13 comptes, dont 3 compris', '10 × 5,00 €', '50,00 €', '20 %')
         + ligne('Factures en plus', '200 par mois, dont 20 comprises', '18 × 2,00 €', '36,00 €', '20 %')
         + '</tbody>')
ecran = ecran[:m.start()] + corps + ecran[m.end():]
# 11. totaux (pied du tableau : étiquettes mobiles comprises)
un('<td class="r" data-l="HT prévu">33,57 €</td>', '<td class="r" data-l="HT prévu">42,70 €</td>')
un('<td class="r" data-l="HT prévu">278,57 €</td>', '<td class="r" data-l="HT prévu">287,70 €</td>')
k = ecran.index('<tfoot>')
l_ = ecran.index('</tfoot>')
ecran = ecran[:k] + ecran[k:l_].replace('data-l="Établissement"', 'data-l="Ligne"').replace('data-l="Jours comptés"', 'data-l="Jours ou nombre"') + ecran[l_:]
# 12. dernière facture, 13. montant prévu
un('K7Q2XD9M4PTH8WRC-000012 · 316,24 € TTC', 'K7Q2XD9M4PTH8WRC-000012 · 308,12 € TTC')
un('<div><span>Montant prévu</span><b>278,57 € TTC</b></div>', '<div><span>Montant prévu</span><b>287,70 € TTC</b></div>')
# 16. contrat payé chaque mois
un('<p class="p24-sous">Vous résiliez à tout moment, en ligne, sans frais ni préavis.</p>',
   '<p class="p24-sous">Payé chaque mois : vous résiliez à tout moment, en ligne, sans frais ni préavis.</p>')

# bande : une ligne par changement, à la fin, les lignes d'avant telles quelles
lis = ''
for ch in x['changements']:
    lab, reste = ch['bande'].split(' · ', 1)
    lis += '<li><b>%s</b> · %s</li>' % (lab, reste)
if tete.count('</ul></aside>') != 1:
    raise SystemExit('fin de bande introuvable')
tete = tete.replace('</ul></aside>', lis + '</ul></aside>')
open(EC + REL, 'w', encoding='utf-8').write(tete + ecran + pied)
print('écrit : %s (%d lignes de bande ajoutées)' % (REL, len(x['changements'])))
