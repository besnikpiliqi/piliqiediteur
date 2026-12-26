"""Complète le registre réglé par regler_registre.py, sans relancer la fusion (tâche 3, critique A2 et B5).

- B5 : la signature de totaux_ventes_taux_jour dit sa clé exacte, celle de la fiche d'etablissement/factures ;
- A2 : les lignes de GenererLesEcritures portent le compte auxiliaire (comptabilite.md, compte 411 par client).

Même texte dans donnees/noms-partages.tsv et dans chaque .noms.tsv qui porte le nom. Chaque texte attendu doit être
trouvé une seule fois par ligne visée ; sinon rien n'est écrit.

Usage : python3 -I completer_registre.py RACINE
"""
import os
import sys

if len(sys.argv) != 2:
    sys.exit('usage : python3 -I completer_registre.py RACINE')
R = os.path.abspath(sys.argv[1])

B5_AVANT = ("une ligne par établissement, jour, territoire, taux et nature (biens, services, marge, oss, exonere, "
            "autoliquide, hors_champ), pays, type et trimestre OSS ;")
B5_APRES = ("unicité totaux_ventes_taux_jour_cle_unique NULLS NOT DISTINCT (etablissement_id, jour, territoire, "
            "taux_tva, nature, pays, type_oss, trimestre_corrige), nature parmi biens, services, marge, oss, exonere, "
            "autoliquide, hors_champ, pays, type_oss et trimestre_corrige nuls hors du guichet unique ;")
A2_AVANT = "lignes : compte, débit et crédit en centimes)"
A2_APRES = "lignes : compte, compte auxiliaire sur chaque ligne d'un compte de tiers, débit et crédit en centimes)"
CIBLES = {
    'donnees/noms-partages.tsv': {'totaux_ventes_taux_jour': (B5_AVANT, B5_APRES),
                                  'GenererLesEcritures': (A2_AVANT, A2_APRES)},
    'sortie/etablissement/factures.noms.tsv': {'totaux_ventes_taux_jour': (B5_AVANT, B5_APRES),
                                               'GenererLesEcritures': (A2_AVANT, A2_APRES)},
    'sortie/etablissement/tableau-de-bord.noms.tsv': {'totaux_ventes_taux_jour': (B5_AVANT, B5_APRES)},
    'sortie/societe/charges.noms.tsv': {'GenererLesEcritures': (A2_AVANT, A2_APRES)},
}
ECRITS = {}
for rel, noms in CIBLES.items():
    chemin = f'{R}/{rel}'
    lignes = open(chemin, encoding='utf-8').read().split('\n')
    vus = set()
    for i, l in enumerate(lignes):
        x = l.split('\t')
        if x[0] in noms:
            avant, apres = noms[x[0]]
            if len(x) < 3 or x[2].count(avant) != 1:
                sys.exit(f'{rel} : {x[0]} : texte attendu absent de la signature')
            x[2] = x[2].replace(avant, apres)
            lignes[i] = '\t'.join(x)
            vus.add(x[0])
    if vus != set(noms):
        sys.exit(f'{rel} : noms absents : {", ".join(sorted(set(noms) - vus))}')
    ECRITS[chemin] = '\n'.join(lignes)
for chemin, texte in ECRITS.items():
    with open(chemin, 'w', encoding='utf-8') as f:
        f.write(texte)
    print('ÉCRIT\t' + os.path.relpath(chemin, R))
