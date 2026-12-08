"""Prouve que la lecture de cahier/6 par le nouveau verifier.py redonne exactement REGLES_AU_MESSAGE_GENERIQUE de
l'ancien (verifier.avant.py), et que l'ancien C6 et le nouveau passent tous deux sur la maquette."""
import importlib.util
import pathlib
import sys

ICI = pathlib.Path(__file__).parent
OUTILS = ICI / 'copie' / 'maquette-et-cahier' / 'maquette' / 'outils'
sys.dont_write_bytecode = True
sys.path.insert(0, str(OUTILS))
import verifier as nouveau  # noqa: E402

spec = importlib.util.spec_from_file_location('verifier_avant', ICI / 'verifier.avant.py')
ancien = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ancien)

LIBELLES = {'designation': 'désignation', 'reference_lue': 'référence lue', 'valeur_du_code': 'valeur du code', 'prepare_par_le_geste': 'préparée par le geste', 'figee': 'figée', 'jamais_supprime': 'jamais supprimée', 'hors_module': 'hors du module', 'referentiel': 'référentiel'}
c = nouveau.chemins(OUTILS.parent)
lu = nouveau.lire_la_correspondance(c)
relu = {}
for ligne in lu['regles']:
    nom = f'{ligne["table"]}.{ligne["regle"]}'
    if ligne['raison'] is None:
        continue
    if ligne['raison'] == 'précontrôle':
        relu[nom] = ('precontrole', ligne['message'])
    else:
        cle = [k for k, v in LIBELLES.items() if v == ligne['raison']]
        relu[nom] = cle[0] if cle else ligne['raison']
attendu = dict(ancien.REGLES_AU_MESSAGE_GENERIQUE)
print('entrées de l\'ancienne liste :', len(attendu), '; relues de cahier/6 :', len(relu))
print('égales :', relu == attendu)
for nom in sorted(set(relu) | set(attendu)):
    if relu.get(nom) != attendu.get(nom):
        print('  écart', nom, attendu.get(nom), relu.get(nom))
print('illisibles :', lu['illisibles'])
ancien_c = ancien.chemins(OUTILS.parent)
print('ancien C6 :', ancien.c6_messages(ancien_c))
print('nouveau C6 :', nouveau.c6_messages(c))
print('nouveau C11 :', nouveau.c11_correspondance(c))
print('lignes de règles :', len(lu['regles']), '; phrases :', len(lu['phrases']), '; sections :', lu['sections'])
