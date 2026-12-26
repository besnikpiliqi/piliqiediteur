"""Tour 2 (point 7) : onglets « Banque » des pages du cabinet et leurs cibles ; pages que seul « etat- » de APRES écarte.
Lecture seule."""
import collections, re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions')
import liens_finitions as L  # noqa: E402
import commun  # noqa: E402
parts, pages, finals, servies, ordre, rel = L.charger()
etat = [k for k in ordre if re.search('etat-', k.split(':', 1)[1]) and not re.search(
    r'apres|-apres|validee|note|ajoutee|supprimee|corrigee|produit|remis|fige|depot-note', k.split(':', 1)[1], re.I)
    and pages[k].get('sp') == 'cab' and L.dossier(pages[k]) and L.actif(pages[k])]
print('pages du cabinet (dossier et onglet) que seul « etat- » écarte :')
for k in etat:
    print('  ', k, L.personne(pages[k]), L.dossier(pages[k]), L.actif(pages[k]), pages[k]['a_fenetre'])
for nn, n, e, sorte, t, df, juste in L.parcourir(pages, finals, servies, ordre, rel):
    if sorte == 'onglet' and commun.norm(e['libelle']) == 'Banque' and df:
        p = pages[nn + ':' + n]
        print('Banque en défaut', nn + ':' + n, L.personne(p), L.dossier(p), t, df, juste)
