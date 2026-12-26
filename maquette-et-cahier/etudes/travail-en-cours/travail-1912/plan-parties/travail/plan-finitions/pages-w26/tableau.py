"""Écrit tableau-rangement.md (tableaux de pages-w26.md) d'après rangement.tsv."""
import csv

ICI = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions/pages-w26'
rows = list(csv.DictReader(open(f'{ICI}/rangement.tsv', encoding='utf-8'), delimiter='\t'))


def sorte(b):
    if 'role-sans-acces' in b:
        return 'refus : « Cette page n’est pas ouverte à votre compte. »'
    if 'sans-mission' in b:
        return 'mission non prévue par la lettre de mission'
    if 'lien-termine' in b:
        return 'lien terminé'
    if b.endswith('-decision.html'):
        return 'fenêtre d’aperçu de la décision des associés, ouverte depuis l’onglet lu par le propriétaire'
    if b.endswith('-recepisse.html'):
        return 'fenêtre d’aperçu du récépissé du dépôt des comptes, ouverte depuis l’onglet lu par le propriétaire'
    if 'proprietaire' in b:
        return 'onglet lu par le propriétaire du cabinet (lecture seule)'
    return 'onglet ouvert par la gestionnaire de paie, dossier sans signataire'


ordre = ['cabinet/paie-et-dsn', 'cabinet/juridique', 'cabinet/conseil-et-is']
out = []
for p in ordre:
    rs = sorted([r for r in rows if r['partie'] == p], key=lambda r: r['chemin'])
    out.append(f'#### {p} ({len(rs)})\n')
    out.append('| Page (`en-cours/images-module-18/`) | Titre | Sorte |')
    out.append('|---|---|---|')
    for r in rs:
        b = r['chemin'].split('/')[-1]
        out.append(f"| `{b}` | {r['titre'].replace(' · PILIQI', '')} | {sorte(b)} |")
    out.append('')
autres = [r for r in rows if r['partie'] not in ordre and r['partie'] != 'hors']
out.append('#### Les cinq autres pages\n')
out.append('| Page (`en-cours/`) | Partie | Titre | Raison |')
out.append('|---|---|---|---|')
for r in sorted(autres, key=lambda r: r['chemin']):
    out.append(f"| `{r['chemin'].replace('en-cours/', '')}` | {r['partie']} | {r['titre'].replace(' · PILIQI', '')} | "
               f"{r['raison']} |")
open(f'{ICI}/tableau-rangement.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
hors = [r for r in rows if r['partie'] == 'hors']
open(f'{ICI}/liste-hors.md', 'w', encoding='utf-8').write(
    ', '.join(f"`{r['chemin'].replace('en-cours/', '').replace('/index.html', '')}`" for r in hors) + '\n')
print(sum(1 for x in out if x.startswith('| `')), 'pages rangées ;', len(hors), 'hors')
