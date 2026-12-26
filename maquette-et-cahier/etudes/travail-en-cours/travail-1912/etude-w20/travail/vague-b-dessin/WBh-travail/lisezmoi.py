import json
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
D = 'images-module-25'
A = 'Opérateur A (Administrateur de l’éditeur)'
B = 'Opérateur B (Opérateur)'
F = 'Opérateur F (compte limité à l’approbation)'
L = [
 ('WBh-C1', 'N25.16-avoir-de-piliqi', 'Émettre un avoir de PILIQI', A, 'corrigée', 'Reste dû 306,00 puis 282,00 € TTC ; bouton vers l’avoir d’une commission remboursée', 'administration-de-l-editeur.md l. 46'),
 ('WBh-C2', 'N25.16-facture-de-piliqi', 'Facture de PILIQI', A, 'corrigée', 'Total 306,00 € TTC, reste dû 282,00 € TTC après l’avoir', 'administration-de-l-editeur.md l. 46'),
 ('WBh-C3', 'N25.16-virement-recu', 'Noter un virement reçu', A, 'corrigée', 'Montant reçu 282,00 €', 'administration-de-l-editeur.md l. 46'),
 ('WBh-C4', 'N25.16-vue-du-mois', 'Abonnements et factures', A, 'corrigée', 'Onglets « Factures et avoirs » et « Commissions », les deux factures des commissions de novembre, le cabinet retiré', 'commission-paiement-en-ligne.md l. 32'),
 ('WBh-C5', 'N25.18-statistiques-jour', 'Statistiques', A, 'corrigée', 'Fonctions prises, place utilisée par toutes les sociétés, commissions du mois', 'abonnements-formules.md l. 19 ; administration-de-l-editeur.md l. 69'),
 ('WBh-C6', 'N25.21-ecrire-formule-propre', 'Écrire un forfait propre', A, 'corrigée', 'Formulaire du forfait propre : fonctions, factures, prix, plafond, place, commission', 'administration-de-l-editeur.md l. 32'),
 ('WBh-C7', 'N25.21-fiche-abonnement-formule-propre-en-vigueur', 'Abonnement, forfait propre en vigueur', A, 'corrigée', 'Forfait propre en vigueur, sans aucun prix', 'administration-de-l-editeur.md l. 32 et 46'),
 ('WBh-C8', 'N25.21-fiche-abonnement-sans-formule-propre', 'Abonnement, sans forfait propre', A, 'corrigée', '« Forfait propre : aucun » et le bouton pour en écrire un', 'administration-de-l-editeur.md l. 32'),
 ('WBh-C9', 'N25.21-geste-formule-propre-en-attente', 'Forfait propre en attente d’approbation', B, 'corrigée', 'Le second opérateur relit le geste, puis approuve ou refuse', 'administration-de-l-editeur.md l. 30 et 32'),
 ('WBh-C10', 'N25.21-geste-formule-propre-refus-meme-operateur', 'Forfait propre, refus au même opérateur', A, 'corrigée', '« Un autre opérateur doit approuver ce geste. »', 'administration-de-l-editeur.md l. 30'),
 ('WBh-C11', 'N25.4-fiche-societe-validee-abonnement', 'Fiche d’une société, abonnement', A, 'corrigée', 'Forfait et fonctions nommées, plafond atteint, sans montant', 'administration-de-l-editeur.md l. 46'),
 ('WBh-C12', 'index', 'Sommaire des images', '—', 'corrigée (sans capture)', '« Forfait propre » au lieu de l’ancien nom, cinq vignettes nouvelles', '—'),
 ('W30-COMMISSIONS-TOTAUX', 'N25.16-commissions-totaux-du-mois', 'Commissions : totaux de chaque mois', B, 'écran nouveau', 'Totaux de novembre, de toutes les sociétés et par société', 'commission-paiement-en-ligne.md l. 29 et 32'),
 ('W30-COMMISSIONS-LISTE', 'N25.16-commissions-liste-du-mois', 'Commissions : liste d’un mois', B, 'écran nouveau', 'La liste des commissions, par page', 'commission-paiement-en-ligne.md l. 32'),
 ('W30-COMMISSIONS-REFUS', 'N25.16-commissions-refus-approbation', 'Commissions : page fermée à ce compte', F, 'écran nouveau', 'Le refus au compte limité à l’approbation', 'commission-paiement-en-ligne.md l. 32'),
 ('W30-A-TRAITER', 'N25.7-a-traiter-commissions', '« À traiter » : commissions', B, 'écran nouveau', 'Remboursement hors de PILIQI, aucun passage, paiements illisibles, « Marquer traitée »', 'commission-paiement-en-ligne.md l. 30 ; administration-de-l-editeur.md l. 91'),
 ('W30-AVOIR-A-DEUX', 'N25.16-avoir-d-une-commission-remboursee', 'Avoir d’une commission remboursée', A, 'écran nouveau', 'Préparé, en attente du second opérateur ; −0,22 € TTC', 'commission-paiement-en-ligne.md l. 30'),
]
# identifiants des écrans nouveaux repris du fichier du lot
lot = json.load(open(W + '/lots/WBh.json', encoding='utf-8'))
ids = {}
def walk(x):
    if isinstance(x, dict):
        c = x.get('chemin') or x.get('page')
        if x.get('id') and isinstance(c, str):
            ids[c.split('/')[-1].replace('.html', '')] = x['id']
        for v in x.values():
            walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)
walk(lot)
t = ('# Lot WBh — forfait propre, commissions du paiement en ligne et factures de PILIQI, côté éditeur\n\n'
     '17 pages (11 corrigées avec captures, l’index sans capture, 5 écrans nouveaux), 64 images ; données d’exemple fixes.\n\n'
     '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |\n|---|---|---|---|---|---|---|---|\n')
for i, page, titre, compte, sorte, montre, regles in L:
    i = ids.get(page, i)
    t += '| %s | %s | %s.html | %s | %s | %s | %s | %s |\n' % (i, D, page, titre, compte, sorte, montre, regles)
open(EC + 'images-module-1d/LISEZMOI-ECH-WBh.md', 'w', encoding='utf-8').write(t)
P = 'maquette-et-cahier/en-cours/'
liste = []
for _, page, *_r in L:
    liste.append(P + D + '/' + page + '.html')
    if page != 'index':
        liste += [P + D + '/%s-%s-%d.webp' % (page, m, l) for m in ('clair', 'sombre') for l in (1280, 390)]
liste.append(P + 'images-module-1d/LISEZMOI-ECH-WBh.md')
import os
base = EC[:-len(P.split('/', 1)[1])] if False else EC.replace('/maquette-et-cahier/en-cours/', '/')
manque = [x for x in liste if not os.path.isfile(base + x)]
assert not manque, manque
open(W + '/travail/vague-b-dessin/WBh-a-commiter.txt', 'w', encoding='utf-8').write('\n'.join(liste) + '\n')
print(len(liste), sorted(ids.values()))
