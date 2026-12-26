import json
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
LOT = json.load(open(W + 'lots/W29c.json', encoding='utf-8'))
MF, ME = 'C. Ferrand · Propriétaire', 'S. Haddad · Propriétaire'
F = 'comptes-et-equipe.md l. 33 ; societe-et-etablissements.md l. 45'
G = 'comptes-et-equipe.md l. 33'
P = 'comptes-et-equipe.md l. 33 ; societe-et-etablissements.md l. 45'
L = {
 'C1': ('Créer un établissement · code 68.20', ME, 'Étape 2 sur 3, « Ensuite : Récapitulatif » : activités d’un code 68.20 et sa limite connue.', F),
 'C2': ('Créer un établissement · limites connues', ME, 'Étape 2 sur 3 : les limites connues des activités cochées.', F),
 'C3': ('Créer un établissement · premier hébergement', ME, 'Étape 2 sur 3 : « Hébergement » cochée et le premier hébergement.', F),
 'C4': ('Créer un établissement · code 55', ME, 'Étape 2 sur 3 : « Hébergement » proposée, « Restauration » à cocher.', F),
 'C5': ('Fiche d’établissement · enregistrée', ME, 'La fiche de Paris 11e après « Enregistrer », sans carte de vente.', G),
 'C6': ('Fiche d’établissement · Gérer', ME, 'La fiche de Paris 11e ouverte par « Gérer », sans carte de vente.', G),
 'C7': ('Index du module 09', 'aucun (index du module)', 'La légende de la fiche de gestion ne nomme plus la case.', G),
 'C8': ('Créer un établissement · bulle du territoire', MF, 'Étape 1 sur 3, bulle « Territoire » ouverte.', F),
 'C9': ('Créer un établissement · étape 1', MF, 'Étape 1 sur 3, Répertoire Sirene.', F),
 'C10': ('Créer un établissement · étape 3, Récapitulatif', MF, 'Récapitulatif sans bloc de vente : le mot de passe juste avant « Créer l’établissement ».', F),
 'C11': ('Créer un établissement · Guyane', MF, 'Étape 1 sur 3, territoire de Guyane et son avertissement.', F),
 'C12': ('Créer un établissement · étape 2', MF, 'Étape 2 sur 3, activités, « Ensuite : Récapitulatif ».', F),
 'C13': ('Fiche · décocher « Objets d’occasion »', ME, 'La fenêtre de décochage, sur la fiche sans carte de vente.', G),
 'C14': ('Fiche · décocher « Revente d’articles »', MF, 'La fenêtre de décochage, sur la fiche sans carte de vente.', G),
 'C15': ('Fiche d’établissement · modification', MF, 'La fiche de Lyon · Les Halles sans carte de vente.', G),
 'C16': ('Fiche · activité utilisée, refus', MF, 'Le refus de décocher une activité utilisée, sur la fiche sans carte de vente.', G),
 'C17': ('Créer un établissement · occasion sans revente, refus', MF, 'Étape 2 sur 3 : « Objets d’occasion » demande aussi « Revente d’articles ».', F),
 'C18': ('Créer un établissement · objets d’occasion', ME, 'Étape 2 sur 3 : les limites connues des objets d’occasion.', F),
 'C19': ('Créer un établissement · dernière étape avant la validation', MF, 'Étape 3 sur 3 : « Rien n’est facturé avant la validation de votre société. », puis le mot de passe avant « Créer l’établissement ».', F),
 'C20': ('Créer un établissement (formulaire) · bulle', MF, 'Le formulaire sans bloc de vente, bulle « Territoire » ouverte, mot de passe vide avant « Créer ».', P),
 'C21': ('Créer un établissement (formulaire) · étape 1', MF, 'Le formulaire sans bloc de vente, mot de passe vide avant « Créer ».', P),
 'C22': ('Créer un établissement (formulaire) · rempli', MF, 'Le formulaire rempli, sans bloc de vente : mot de passe tapé avant « Créer ».', P),
 'C23': ('Créer un établissement (formulaire)', MF, 'Le formulaire sans bloc de vente, mot de passe vide avant « Créer ».', P),
 'C24': ('Créer un établissement (formulaire) · occasion sans revente, refus', MF, 'Le refus « demande aussi Revente d’articles », sans bloc de vente, mot de passe avant « Créer ».', P),
}
out = ['# Lot W29c : création et fiche d’un établissement, sans « Votre vente »', '',
       'La création passe de quatre à trois étapes : l’étape et le bloc de la vente s’ôtent, et le mot de passe de la création se demande juste avant « Créer » (societe-et-etablissements.md l. 45). La fiche d’un établissement perd la carte de la vente : le propriétaire vend d’office dans chaque établissement (comptes-et-equipe.md l. 33). La légende de l’index du module 09 suit.', '',
       '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |', '|---|---|---|---|---|---|---|---|']
commit = []
for e in LOT['pages_a_corriger']:
    k = e['id'].split('-')[1]
    titre, compte, montre, regles = L[k]
    dossier, fichier = e['chemin'].split('/')
    page = fichier[:-5]
    societe = e['who'].split(' · ', 1)
    out.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (e['id'], dossier, page, titre, compte, e['sorte'], montre, regles))
    base = 'maquette-et-cahier/en-cours/' + e['chemin']
    commit.append(base)
    if e['sorte'] != 'index':
        commit += [base[:-5] + '-%s.webp' % v for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390')]
commit.append('maquette-et-cahier/en-cours/images-module-1d/LISEZMOI-ECH-W29c.md')
open(EC + 'images-module-1d/LISEZMOI-ECH-W29c.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
open(W + 'travail/W29-proprietaire-vend/W29c-a-commiter.txt', 'w', encoding='utf-8').write('\n'.join(commit) + '\n')
import os
manque = [c for c in commit if not os.path.isfile('/tmp/claude-0/s/776445562285/scratchpad/maquette/' + c)]
print(len(commit), 'fichiers ; manquants', manque)
