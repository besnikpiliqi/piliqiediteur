import json
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
d = json.load(open(W + 'lots/W29d.json', encoding='utf-8'))
es = d['pages_a_corriger']

R = 'comptes-et-equipe.md l. 33'
RM = 'comptes-et-equipe.md l. 33 ; caisse-et-clotures.md l. 18'
RC = 'comptes-et-equipe.md l. 32 et l. 33'
F = 'C. Ferrand · Propriétaire'
S = 'S. Haddad · Propriétaire'
I = 'aucun (index du module)'

# id : (titre, ce qui se montre, règles)
T = {
 'C1': ('Rôle et autorisations · observateur', 'La fenêtre d’A. Vidal : « Caisse » en tête de « Ventes », la carte du propriétaire sans « Je vends moi-même ici ».', RC + ' ; caisse-et-clotures.md l. 18'),
 'C2': ('Rôle et autorisations · vendeur, objets d’occasion', 'La fenêtre de T. Girard : « Caisse » en tête de « Ventes », la carte du propriétaire sans interrupteur.', RC + ' ; caisse-et-clotures.md l. 18'),
 'C3': ('Rôle et autorisations · vendeur', 'La fenêtre de D. Roux : « Caisse » en tête de « Ventes », la carte du propriétaire sans interrupteur.', RC + ' ; caisse-et-clotures.md l. 18'),
 'C4': ('Équipe de l’établissement', 'La carte du propriétaire avec « Tous les droits » seul ; « Caisse » en tête de « Ventes ».', RC + ' ; caisse-et-clotures.md l. 18'),
 'C5': ('Compte créé', 'L’équipe après la création du compte, la carte du propriétaire sans interrupteur.', RC),
 'C6': ('Créer un compte', 'La fenêtre de création sur l’équipe sans l’interrupteur du propriétaire.', RC),
 'C7': ('Responsable nommé', 'L’équipe après la nomination, la carte du propriétaire sans interrupteur.', RC),
 'C8': ('Nommer responsable', 'La confirmation sur l’équipe sans l’interrupteur du propriétaire.', RC),
 'C9': ('Compte réactivé', 'L’équipe après la réactivation, la carte du propriétaire sans interrupteur.', RC),
 'C10': ('Réactiver un compte', 'La confirmation sur l’équipe sans l’interrupteur du propriétaire.', RC),
 'C11': ('Compte retiré de la société', 'L’équipe après le retrait, la carte du propriétaire sans interrupteur.', RC),
 'C12': ('Retirer de la société', 'La confirmation sur l’équipe sans l’interrupteur du propriétaire.', RC),
 'C13': ('Compte suspendu', 'L’équipe après la suspension, la carte du propriétaire sans interrupteur.', RC),
 'C14': ('Suspendre un compte', 'La confirmation sur l’équipe sans l’interrupteur du propriétaire.', RC),
 'C15': ('Index du module 1', 'Quatre écrans de la vente cochée ôtés du sommaire et de la galerie, la création en trois étapes dans les légendes.', R + ' ; societe-et-etablissements.md l. 45'),
 'C16': ('Équipe · accès redonné à A. Vidal', 'L’équipe après le geste, la carte du propriétaire sans interrupteur.', RC),
 'C17': ('Redonner l’accès · A. Vidal', 'La confirmation sur l’équipe sans l’interrupteur du propriétaire.', RC),
 'C18': ('Index de la partie 1', 'Le lien vers l’écran de la vente cochée à la création est ôté.', R),
 'C19': ('Rôle et autorisations · observateur (copie 1d)', '« Caisse » en tête de « Ventes », la fenêtre posée sous la bande.', RM),
 'C20': ('Rôle et autorisations · observateur (remise)', '« Caisse » en tête de « Ventes », bande créée et fenêtre posée sous elle.', RM + ' ; ecrans.md l. 64'),
 'C21': ('Rôle et autorisations · vendeur, objets d’occasion (copie 1d)', '« Caisse » en tête de « Ventes », la fenêtre posée sous la bande.', RM),
 'C22': ('Rôle et autorisations · vendeur (copie 1d)', '« Caisse » en tête de « Ventes », la fenêtre posée sous la bande.', RM),
 'C23': ('Rôle et autorisations · vendeur (remise)', '« Caisse » en tête de « Ventes », bande créée et fenêtre posée sous elle.', RM + ' ; ecrans.md l. 64'),
 'C24': ('Équipe de l’établissement (copie 1d)', 'L’équipe sans la section « Votre vente » ; « Caisse » en tête de « Ventes ».', RC + ' ; caisse-et-clotures.md l. 18'),
 'C25': ('Équipe de l’établissement (remise)', 'L’équipe sans la section « Votre vente » ; « Caisse » en tête de « Ventes ».', RC + ' ; caisse-et-clotures.md l. 18'),
}

lignes = []
for e in es:
    i = e['id'].split('-')[1]
    c = e['chemin'].split('en-cours/')[-1]
    dossier, page = c.rsplit('/', 1)
    who = e['who']
    compte = I if e['sorte'] == 'index' else (S if 'Mobile Express' in who else F)
    titre, montre, regles = T[i]
    lignes.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (e['id'], dossier, page[:-5], titre, compte, e['sorte'], montre, regles))

texte = ('# Lot W29d : équipe de l’établissement, sans « Je vends moi-même ici »\n\n'
         'Le propriétaire vend, facture et encaisse d’office dans chaque établissement de sa société (comptes-et-equipe.md l. 33) : '
         'l’interrupteur et la section « Votre vente » s’ôtent de l’équipe et des fenêtres qui s’ouvrent sur elle, et « Caisse » est en tête de « Ventes » dans son menu. '
         'Les deux index des modules 1 et 1b suivent. La variante figée de la remise « vendeur, objets d’occasion » n’est pas touchée.\n\n'
         '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |\n'
         '|---|---|---|---|---|---|---|---|\n' + '\n'.join(lignes) + '\n')
assert len(lignes) == 25 and 'magasin' not in texte
open(EC + 'images-module-1d/LISEZMOI-ECH-W29d.md', 'w', encoding='utf-8').write(texte)

import os
liste = []
for e in es:
    c = e['chemin'].split('en-cours/')[-1]
    liste.append('maquette-et-cahier/en-cours/' + c)
    if e['sorte'] != 'index':
        for v in ['clair-1280', 'clair-390', 'sombre-1280', 'sombre-390']:
            liste.append('maquette-et-cahier/en-cours/%s-%s.webp' % (c[:-5], v))
liste.append('maquette-et-cahier/en-cours/images-module-1d/LISEZMOI-ECH-W29d.md')
base = EC.split('maquette-et-cahier/')[0]
manque = [p for p in liste if not os.path.isfile(base + p)]
assert not manque and len(liste) == len(set(liste)), manque
open(W + 'travail/W29-proprietaire-vend/W29d-a-commiter.txt', 'w', encoding='utf-8').write('\n'.join(liste) + '\n')
print(len(lignes), len(liste))
