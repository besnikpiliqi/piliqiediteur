"""Altère une à une, chacune dans une copie fraîche du plan (outils, données, découpage, sortie), ce que lit la fusion
(outils/fusionner_propositions.py) et vérifie qu'elle trouve chaque défaut : un conflit ou un défaut de forme de plus
que la fusion de départ, et, pour --ecrire avec conflit, aucun fichier changé. Écrit le relevé dans
travail/plan-finitions/mutations/mutations-fusion.txt ; n'écrit ailleurs que dans
travail/plan-finitions/mutations/racine-mutation-fusion/
(deux copies, depart et m, recopiées par-dessus à chaque altération ; rien n'est effacé).

Usage : python3 -I essai_mutations_fusion.py
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys

PLAN = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
ICI = f'{PLAN}/travail/plan-finitions/corrections-1/mutations-fusion'
M = f'{ICI}/racine-mutation-fusion'
SORTIE = f'{ICI}/mutations-fusion.txt'
A_COPIER = ['outils', 'donnees', 'decoupage', 'sortie']


def copie(nom):
    """Copie du plan, remise à l'état du plan par recopie par-dessus (rien n'est effacé : une altération ne crée
    aucun fichier, elle en change un, que la recopie suivante remet)."""
    d = f'{M}/{nom}'
    os.makedirs(d, exist_ok=True)
    for x in A_COPIER:
        shutil.copytree(f'{PLAN}/{x}', f'{d}/{x}', ignore=shutil.ignore_patterns('__pycache__'), dirs_exist_ok=True)
    return d


def lancer(d, *args):
    p = subprocess.run([sys.executable, '-I', f'{d}/outils/fusionner_propositions.py', '--racine', d, *args],
                       capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def remplacer(f, a, b):
    t = open(f, encoding='utf-8').read()
    assert t.count(a) >= 1, (f, a[:70])
    open(f, 'w', encoding='utf-8').write(t.replace(a, b, 1))


def champ(f, nom, k, valeur):
    """Met `valeur` dans la colonne k (0 à 6) de la ligne du nom dans un .noms.tsv ou le registre."""
    lignes = open(f, encoding='utf-8').read().split('\n')
    for i, l in enumerate(lignes):
        if l.startswith(nom + '\t'):
            x = l.split('\t')
            x[k] = valeur
            lignes[i] = '\t'.join(x)
            break
    else:
        raise SystemExit(f'{nom} absent de {f}')
    open(f, 'w', encoding='utf-8').write('\n'.join(lignes))


def empreintes(d):
    h = {}
    for base, _, fs in os.walk(d):
        if '__pycache__' in base:
            continue
        for f in fs:
            p = os.path.join(base, f)
            h[os.path.relpath(p, d)] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return h


def defauts(out):
    return {l for l in out.split('\n') if l.startswith(('CONFLIT', 'FORME'))}


d0 = copie('depart')
c0, out0 = lancer(d0)
DEPART = defauts(out0)
relevé = [f'départ : code de sortie {c0}, {len(DEPART)} conflit(s) ou défaut(s) de forme']
relevé += ['\t' + l for l in sorted(DEPART)]
resultats = []


def essai(titre, mut, attendu):
    d = copie('m')
    mut(d)
    c, out = lancer(d)
    neufs = sorted(defauts(out) - DEPART)
    trouve = any(attendu in l for l in neufs)
    resultats.append(trouve)
    relevé.append(f'{"trouvé" if trouve else "RATÉ"}\t{titre}\tcode de sortie {c}\t{len(neufs)} nouveau(x)')
    relevé.extend('\t\t' + l for l in neufs[:3])


REG = 'donnees/noms-partages.tsv'
COMMUN = 'sortie/commun/tables-de-la-base.noms.tsv'
CHARGES = 'sortie/societe/charges.noms.tsv'

# 1. B2 : le propriétaire fixe une autre signature que celle fixée au registre (CONSIGNES.md, « Noms partagés »)
essai('signature du propriétaire différente de celle fixée au registre (retirer_le_contexte)',
      lambda d: remplacer(f'{d}/{COMMUN}', 'retirer_le_contexte\tfonction de la base\t()',
                          'retirer_le_contexte\tfonction de la base\t(p_tout boolean)'),
      'signature fixée au registre différente de celle du propriétaire')
# 2. le registre change seul la signature d'un nom que son propriétaire fixe
essai('registre changé à la main sans la partie propriétaire (forme_compacte)',
      lambda d: remplacer(f'{d}/{REG}', 'forme_compacte\tfonction de la base\t(texte text)',
                          'forme_compacte\tfonction de la base\t(p_texte text)'),
      'signature fixée au registre différente de celle du propriétaire')
# 3. un preneur appelle un nom fixé avec une autre signature
essai('preneur avec une autre signature qu’un nom fixé (sans_casse_ni_accents chez charges)',
      lambda d: champ(f'{d}/{CHARGES}', 'sans_casse_ni_accents', 2, '(p_texte text) RETURNS text'),
      'sans_casse_ni_accents : societe/charges l’appelle avec')


# 4. deux preneurs, deux signatures, aucune fixée
def m4(d):
    lignes = open(f'{d}/{REG}', encoding='utf-8').read().split('\n')
    open(f'{d}/{REG}', 'w', encoding='utf-8').write('\n'.join(l for l in lignes if not l.startswith('EnregistrerJeton\t')))
    remplacer(f'{d}/{CHARGES}', 'EnregistrerJeton\taction\t(?string $jeton', 'EnregistrerJeton\taction\t(string $jeton')


essai('deux preneurs, deux signatures, aucune fixée (EnregistrerJeton hors du registre)', m4,
      'EnregistrerJeton : ')


# 5. table nouvelle proposée par une partie qui n'en est pas propriétaire
def m5(d):
    p = f'{d}/sortie/societe/charges.tables-proposees.json'
    x = json.load(open(p, encoding='utf-8'))
    x.append({'table': 'tables_inventees_essai', 'partie_proprietaire': 'etablissement/produits', 'niveau': 'Établissement',
              'regle': 'tables-de-la-base.md:33', 'extrait': 'Établissement', 'colonnes': 'id bigint',
              'raison': 'altération de l’essai'})
    json.dump(x, open(p, 'w', encoding='utf-8'), ensure_ascii=False)


essai('table nouvelle proposée par une partie non propriétaire', m5, 'tables_inventees_essai')


# 6. niveau d'une table changé
def m6(d):
    p = f'{d}/sortie/etablissement/factures.tables-proposees.json'
    x = json.load(open(p, encoding='utf-8'))
    for e in x:
        if e['table'] == 'modeles_repetes' and not e.get('colonne_seule'):
            e['niveau'] = 'Société'
            break
    else:
        raise SystemExit('modeles_repetes introuvable')
    json.dump(x, open(p, 'w', encoding='utf-8'), ensure_ascii=False)


essai('niveau d’une table changé par son propriétaire (modeles_repetes)', m6, 'modeles_repetes')
essai('en-tête du .noms.tsv faux',
      lambda d: remplacer(f'{d}/{CHARGES}', '# nom\tsorte\tsignature', '# nom\tsorte\tsig'), 'en-tête du .noms.tsv')
essai('nom sans lot dans un .noms.tsv',
      lambda d: champ(f'{d}/{CHARGES}', 'GenererLesEcritures', 4, ''), 'GenererLesEcritures sans lot')
essai('signature « nom à confirmer »',
      lambda d: champ(f'{d}/{CHARGES}', 'GenererLesEcritures', 2, 'nom à confirmer'), 'nom à confirmer')
essai('deux lots pour un nom (GenererLesEcritures chez un preneur)',
      lambda d: champ(f'{d}/{CHARGES}', 'GenererLesEcritures', 4, 'L38'), 'GenererLesEcritures : 2 lots')
essai('index demandé absent de la fiche du propriétaire (factures)',
      lambda d: remplacer(f'{d}/sortie/etablissement/tableau-de-bord.md', '\n## 9.',
                          '\nIndex demandé : `factures_essai_inexistant_idx ON factures (etablissement_id, montant_essai)`.\n\n## 9.'),
      'factures_essai_inexistant_idx')

# 12. --ecrire avec conflit : aucun fichier changé
d = copie('m')
avant = empreintes(d)
c, out = lancer(d, '--ecrire')
apres = empreintes(d)
changes = sorted(k for k in set(avant) | set(apres) if avant.get(k) != apres.get(k))
ok = c != 0 and not changes
resultats.append(ok)
relevé.append(f'{"trouvé" if ok else "RATÉ"}\t--ecrire avec conflit : rien d’écrit\tcode de sortie {c}\t'
              f'{len(changes)} fichier(s) changé(s)')

copie('m')
relevé.append(f'fin (copie remise à l’état du plan) : {sum(resultats)} sur {len(resultats)} comme attendu')
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(relevé) + '\n')
print('\n'.join(relevé))
sys.exit(0 if all(resultats) else 1)
