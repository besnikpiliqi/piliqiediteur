"""Fiches, parties et lots de la société sans comptable. Passé une seule fois."""
import json, pathlib, re, sys
P = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties'); T = {}
def rem(f, a, b, n=1):
    s = T.setdefault(f, (P / f).read_text(encoding='utf-8'))
    if s.count(a) != n: print('!!', f, s.count(a), a[:80]); return
    T[f] = s.replace(a, b)
m, r = 'tables/modeles_ecriture.md', 'tables/regles_affectation.md'
rem(m, '- Niveau : Cabinet', '- Niveau : Société'); rem(r, '- Niveau : Cabinet', '- Niveau : Société')
rem(m, "les modèles d'écritures du cabinet, une ligne par version ; un modèle appliqué dans un dossier crée un brouillard de la société,", "les modèles d'écritures d'un cabinet, pour ses dossiers, ou d'une société, pour sa comptabilité, une ligne par version ; un modèle appliqué crée un brouillard,")
rem(m, '- Règles : MET16-21,23-25,', '- Règles : CPT81, MET16-21,23-25,')
rem(m, 'compte du plan standard, sens,', 'compte du plan standard du cabinet ou du plan de la société, sens,')
rem(m, '| propriétaire du cabinet |', '| propriétaire du cabinet ou de la société |')
rem(m, "« Méthodes du cabinet » et « Depuis un modèle »", "« Méthodes du cabinet », « Modèles d'écritures » et « Depuis un modèle »")
rem(m, 'un compte absent du plan standard,', 'un compte absent du plan standard du cabinet ou, dans une entreprise, du plan de la société,')
rem(m, 'un auteur autre que le propriétaire du cabinet', 'un auteur autre que le propriétaire du cabinet ou de la société')
rem(r, "celles du cabinet et celles d'un dossier, une ligne par version ;", "celles d'un cabinet, celles d'un dossier et celles d'une société pour sa propre banque, une ligne par version ;")
rem(r, '- Règles : MET16-21,27-31,', '- Règles : CCB72, MET16-21,27-31,')
rem(r, 'vide pour une règle du cabinet |', 'vide pour une règle du cabinet ou de la société |')
rem(r, "rang parmi les règles du cabinet, ou du dossier, dont les règles passent avant", "rang parmi les règles du cabinet ou de la société, ou du dossier, dont les règles passent avant")
rem(r, '| compte proposé, au plan standard |', '| compte proposé, au plan standard du cabinet ou au plan de la société |')
rem(r, '| propriétaire du cabinet, ou chef de mission ou signataire du dossier |', '| propriétaire du cabinet ou de la société, ou chef de mission ou signataire du dossier |')
rem(r, "— « Méthodes du cabinet », dernière version de chaque règle", "— « Méthodes du cabinet » et « Règles d'affectation » de la société, dernière version de chaque règle")
rem(r, "un compte de tiers dans une règle du cabinet, ou sans compte auxiliaire dans une règle d'un dossier, et un compte de TVA", "un compte de tiers dans une règle du cabinet ou de la société, ou sans compte auxiliaire dans une règle d'un dossier, et un compte de TVA déductible ou collectée (`4456`, `4457` et leurs subdivisions)")
rem(r, "une règle du cabinet d'un autre que son propriétaire,", "une règle du cabinet ou de la société d'un autre que son propriétaire,")
rem(r, 'dans le cabinet, ou dans un dossier', 'dans le cabinet ou la société, ou dans un dossier')
rem('tables/comptes_annuels.md', '- Règles : CCB12-23,', '- Règles : CCB12-23,62,')
rem('tables/exercices.md', "avant l'arrêté des comptes,", "avant l'arrêté des comptes ou, à la déclaration contrôlée, avant la préparation de la 2035,")
d = json.loads((P / 'donnees/parties.json').read_text(encoding='utf-8')); q = d['parties']
if 'societe/pieces' not in q:
    b = dict(q['societe/lettrage']); b.update(id='societe/pieces', titre='Pièces', boutons=[{'libelle': 'Pièces', 'sorte': 'entrée de menu', 'comptes': 'Propriétaire qui tient la comptabilité de la société (« Tenue dans PILIQI »)'}], vient_de=['societe/ecritures-et-livres'],
        description="Pièces de la comptabilité qui attendent un geste du propriétaire qui la tient : factures électroniques reçues pas encore importées, écarts de comptage des caisses et, avec un expert-comptable, justificatifs déposés ; l'onglet « Pièces » du dossier est à cabinet/pieces.",
        paths=['app/Domain/Comptabilite/**/PieceAComptabiliser*', 'app/Filament/Societe/**/Pieces*', 'tests/**/PiecesSociete*', 'tests/Browser/Societe/Pieces*'], tables=[], lots=['L102'])
    n = {}
    for k, v in q.items():
        n[k] = v
        if k == 'societe/parametres-fiscaux': n['societe/pieces'] = b
    n.setdefault('societe/pieces', b); d['parties'] = n
T['donnees/parties.json'] = json.dumps(d, ensure_ascii=False, indent=1)
brut = (P / 'donnees/parties.json').read_text(encoding='utf-8'); print('indentation :', repr(brut[:60]))
if '--ecrit' in sys.argv: [(P / f).write_text(s, encoding='utf-8') for f, s in T.items()]
print(len(T))
