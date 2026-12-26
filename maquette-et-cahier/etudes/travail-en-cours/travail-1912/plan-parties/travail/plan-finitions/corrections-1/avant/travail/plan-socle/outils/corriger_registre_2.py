"""Correction à la main du registre donnees/noms-partages.tsv (CONSIGNES.md, « Noms partagés » : la partie propriétaire
change une signature à raison, Claude corrige la ligne du registre après sa copie d'avant dans retires/) :
- garde_auteur_de_l_etablissement : signature refaite (statut relu sous le verrou, ligne sans établissement, niveaux) ;
- verrouiller_lien_du_cabinet : signature refaite (verrou du compte, statut) ;
- garde_auteur_avec_expert_comptable : nom nouveau de commun/tables-de-la-base, L50 ;
- renvois aux points de la section 9 du commun par leur sujet, non plus par leur numéro.
Les signatures sont prises dans sortie/commun/tables-de-la-base.noms.tsv. Usage : python3 -I corriger_registre_2.py"""
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
F = f'{P}/donnees/noms-partages.tsv'
commun = {}
for l in open(f'{P}/sortie/commun/tables-de-la-base.noms.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    c = l.rstrip('\n').split('\t')
    commun[c[0]] = c
lignes = open(F, encoding='utf-8').read().rstrip('\n').split('\n')
out = []
vus = set()
for l in lignes:
    c = l.split('\t')
    if l.startswith('#') or len(c) < 7:
        out.append(l)
        continue
    nom = c[0]
    if nom in ('garde_auteur_de_l_etablissement', 'verrouiller_lien_du_cabinet'):
        c[2] = commun[nom][2]
        vus.add(nom)
    if nom == 'verrouiller_lien_du_cabinet':
        assert 'section 9, point 12' in c[6]
        c[6] = c[6].replace('section 9, point 12', 'section 9, point « verrouiller_lien_du_cabinet »')
    if nom == 'EnregistrerJeton':
        assert 'section 9, points 10 et 16' in c[6]
        c[6] = c[6].replace('section 9, points 10 et 16', 'section 9, points « EnregistrerJeton » et « signatures du registre »')
    if nom == 'InscrireAuJournal':
        assert 'section 9, point 16' in c[6]
        c[6] = c[6].replace('section 9, point 16', 'section 9, point « signatures du registre »')
    if nom == 'garde_auteur_de_l_etablissement' and 'cabinets.md:61' not in c[6]:
        c[6] = c[6] + ' ; cabinets.md:61 ; cahier/2/users.md:24'
    if nom == 'garde_auteur_avec_expert_comptable':
        vus.add(nom)
    out.append('\t'.join(c))
    if nom == 'verrouiller_proprietaire_de_la_societe' and not any(x.startswith('garde_auteur_avec_expert_comptable\t') for x in lignes):
        g = commun['garde_auteur_avec_expert_comptable']
        out.append('\t'.join(g[:6] + ['commun/tables-de-la-base ; comptes-et-equipe.md:58 ; cabinets.md:61 ; comptes-et-equipe.md:57']))
        vus.add('garde_auteur_avec_expert_comptable')
assert vus == {'garde_auteur_de_l_etablissement', 'verrouiller_lien_du_cabinet', 'garde_auteur_avec_expert_comptable'}, vus
open(F, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out) - 1, 'lignes au registre')
