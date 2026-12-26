import json, os
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
EC = M + '/maquette-et-cahier/en-cours'
d = json.load(open(W + '/lots/W29f.json', encoding='utf-8'))

TRANS = ('Ce qu\'aura le nouveau propriétaire : tous les droits, vente comprise ; la phrase sur la case de vente s\'ôte',
         'comptes-et-equipe.md l. 33, l. 103 et l. 107 ; caisse-et-clotures.md l. 40')
INFO = {
    'C1': ('Comptes · transmettre la propriété', 'Fenêtre : la proposition attend la fermeture des caisses personnelles, une caisse vide se fermant d\'elle-même ; la bande dit la mention « fermée automatiquement »', 'comptes-et-equipe.md l. 103 ; caisse-et-clotures.md l. 40'),
    'C2': ('Menu de référence · propriétaire, espace de la société', 'Écran inchangé ; la bande cite la règle actuelle (vente comprise) et ses citations mortes sont corrigées', 'comptes-et-equipe.md l. 32 et l. 33'),
    'C3': ('Menu de référence · propriétaire, espace client proposé', 'Écran inchangé ; la bande cite la règle actuelle (vente comprise)', 'comptes-et-equipe.md l. 32 et l. 33'),
    'C4': ('Menu de référence · propriétaire, à Montreuil', '« Caisse » en tête de « Ventes » ; « À quoi sert cette page » dit la vente d\'office', 'comptes-et-equipe.md l. 32 et l. 33 ; caisse-et-clotures.md l. 18'),
    'C5': ('Transmission · la proposition',) + TRANS,
    'C7': ('Transmission · refuser la proposition',) + TRANS,
    'C9': ('Transmission · la propriété est acceptée', '« À faire » ne garde que « Signez les attestations à la main »', 'comptes-et-equipe.md l. 103'),
    'C10': ('Transmission · adresse changée',) + TRANS,
    'C12': ('Transmission · adresse prise',) + TRANS,
    'C14': ('Transmission · mot de passe incorrect',) + TRANS,
    'C16': ('Transmission · mot de passe égal à l\'identifiant',) + TRANS,
    'C18': ('Transmission · caisse ouverte', 'Vente comprise, phrase sur la case ôtée ; la caisse qui retient la propriété porte des ventes du jour', TRANS[1]),
}
for v, p in (('C6', 'C5'), ('C8', 'C7'), ('C11', 'C10'), ('C13', 'C12'), ('C15', 'C14'), ('C17', 'C16'), ('C19', 'C18')):
    INFO[v] = INFO[p]

L = ['# Lot W29f : transmission de la propriété et menus de référence du propriétaire', '',
     'Le propriétaire a tous les droits, vente comprise, et vend d\'office dans chaque établissement de sa société : '
     'sur les 19 pages du lot (12 pages vivantes, 7 variantes), aucun texte ne parle plus d\'une case à cocher ou à décocher. '
     'Le menu de référence de Montreuil a « Caisse » en tête de « Ventes ». Chaque page reçoit une ligne « Changé » dans sa bande. '
     'Les variantes figées ne sont pas touchées.', '',
     '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |',
     '|---|---|---|---|---|---|---|---|']
fichiers = []
for e in d['pages_a_corriger']:
    k = e['id'].split('-')[1]
    dossier, nom = e['chemin'].split('/')
    nom = nom[:-5]
    titre, montre, regles = INFO[k]
    L.append('| ' + ' | '.join([e['id'], dossier, nom, titre, e['who'], e['sorte'], montre, regles]) + ' |')
    base = 'maquette-et-cahier/en-cours/' + dossier + '/' + nom
    fichiers.append(base + '.html')
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        fichiers.append(base + '-' + v + '.webp')
lis = 'images-module-1d/LISEZMOI-ECH-W29f.md'
open(EC + '/' + lis, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
fichiers.append('maquette-et-cahier/en-cours/' + lis)
manque = [f for f in fichiers if not os.path.isfile(M + '/' + f)]
assert not manque, manque
open(W + '/travail/W29-proprietaire-vend/W29f-a-commiter.txt', 'w', encoding='utf-8').write('\n'.join(fichiers) + '\n')
print(len(fichiers))
