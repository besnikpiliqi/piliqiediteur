"""Altère une à une les deux parties conformes du témoin sans accents graves (travail/plan-finitions/mutations/
temoin-sans-accents, témoin site-public/mentions-legales et partie d'essai de forme etablissement/postes-reconnus), dans
une copie, et vérifie que la porte trouve chaque défaut par le contrôle attendu. Copie de
travail/plan-finitions/mutations/essai_mutations.py (46 altérations), avec quatre altérations de plus pour le défaut 2 de
la vérification 1 des finitions (segments de code comme CommonMark) : un identifiant entre deux accents graves de chaque
côté, un identifiant collé à un accent grave seul, un identifiant dans un segment qui passe à la ligne suivante (C11
attendu), et un accent grave seul plus tôt dans un paragraphe, sans fermeture (aucun problème attendu : code « — »).
Les outils lus sont ceux de --outils DIR (outils/ du plan par défaut) ; le relevé s'écrit dans mutations-<nom>.txt à côté
de ce script (<nom> : --nom, « nouveau » par défaut), la copie dans racine-mutation-<nom>/.

Usage : python3 -I essai_mutations.py [--outils DIR] [--nom NOM]
"""
import os
import re
import shutil
import subprocess
import sys

PLAN = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
ICI = os.path.dirname(os.path.abspath(__file__))
OUTILS = sys.argv[sys.argv.index('--outils') + 1] if '--outils' in sys.argv else f'{PLAN}/outils'
NOM = sys.argv[sys.argv.index('--nom') + 1] if '--nom' in sys.argv else 'nouveau'
SOURCE = f'{PLAN}/travail/plan-finitions/mutations/temoin-sans-accents'
COPIE = f'{ICI}/racine-mutation-{NOM}'
SORTIE = f'{ICI}/mutations-{NOM}.txt'
ML = 'sortie/site-public/mentions-legales'
PR = 'sortie/etablissement/postes-reconnus'
PARTIES = ['site-public/mentions-legales', 'etablissement/postes-reconnus']

# la copie est remise à l'état de racine-essai (ses fichiers recopiés par-dessus, rien n'est effacé)
shutil.copytree(SOURCE, COPIE, ignore=shutil.ignore_patterns('parties', 'parties-en-blocs', 'retires-fusion'),
                dirs_exist_ok=True)

# (code attendu, ce qui est altéré, [(fichier, avant, après)], avant la porte)
# avant la porte : None, ou 'sans-index' (registre des index demandés mis de côté), ou 'fusion-essai' (fusion
# --ecrire-dans d'un registre d'essai, lu par la porte avec --donnees-de)
MUTATIONS = [
    ('C01', 'marque des règles absente', [(f'{ML}.md', '<!-- RÈGLES -->', '')], None),
    ('C02', 'ligne de règle de la partie non rangée',
     [(f'{PR}.regles.json', ', "connexion-et-securite.md:78"', '')], None),
    ('C03', '« À lire aussi » nomme un commun que la partie ne suit pas',
     [(f'{ML}.md', '`commun/organisation.md`.', '`commun/organisation.md`, `commun/stock.md`.')], None),
    ('C05', 'annexe non nommée dans le fichier principal',
     [(f'{PR}.md', 'postes-reconnus.donnees-2.md', 'l’annexe des index')], None),
    ('C06', 'fiche sans sa ligne « Modèle »',
     [(f'{PR}.donnees.md', '- Modèle : `PosteReconnu`, `BelongsToEtablissement`, `$fillable` : `nom` seul ; toute autre '
       'colonne s\'écrit par l\'action seule.\n', '')], None),
    ('C07', '.noms.tsv sans lot', [(f'{ML}.noms.tsv', '\tL88\t', '\t\t')], None),
    ('C07', '.noms.tsv différent de « Noms partagés »',
     [(f'{ML}.noms.tsv', 'site-public/mentions-legales\n',
       'site-public/mentions-legales\nAutreNom\tlecture\t() : autre\tsite-public/demonstration\tL88\tdemandé\t'
       'site-public/mentions-legales\n')], None),
    ('C08', 'signature différente de celle fixée',
     [(f'{ML}.noms.tsv', '() : adresse de la démonstration publique', '(langue) : adresse de la démonstration publique')],
     None),
    ('C09', 'sous-titre de section 4 absent', [(f'{ML}.md', '### Champs des écrans', '### Champs')], None),
    ('C10', 'commit des règles non noté', [(f'{ML}.md', 'Règles au commit : `84734c3d`.\n\n', '')], None),
    ('C11', 'identifiant entre accents graves', [(f'{ML}.md', '(`ecrans.md:41`)', '(§ecrans.md:41§)')], None),
    ('C11', 'identifiant entre deux accents graves de chaque côté',
     [(f'{ML}.md', '(`ecrans.md:41`)', '(§§ecrans.md:41§§)')], None),
    ('C11', 'identifiant collé à un accent grave seul', [(f'{ML}.md', '(`ecrans.md:41`)', '(§ecrans.md:41)')], None),
    ('C11', 'identifiant dans un segment qui passe à la ligne suivante du même paragraphe',
     [(f'{ML}.md', '(`ecrans.md:41`)', '(§la configuration\nde ecrans.md:41 page§)')], None),
    ('—', 'accent grave seul plus tôt dans un paragraphe, sans fermeture : aucune citation signalée',
     [(f'{ML}.md', '## 1. Boutons qui ouvrent la partie\n', '## 1. Boutons qui ouvrent la partie\n\nUn accent grave '
       'seul, § sans fermeture, puis `ecrans.md:41` et `ecrans.md:41`.\n')], None),
    ('C11', 'citation séparée `fichier.md`:N', [(f'{ML}.md', '(`ecrans.md:41`)', '(`ecrans.md`:41)')], None),
    ('C11', 'citation abrégée :N', [(f'{ML}.md', '(`ecrans.md:41`)', '(`ecrans.md:41`, :42)')], None),
    ('C11', 'plage de lignes', [(f'{ML}.md', '(`ecrans.md:41`)', '(`ecrans.md:41`–42)')], None),
    ('C11', 'fichier du cahier sans cahier/2/', [(f'{ML}.md', '(`ecrans.md:41`)', '(`ecrans.md:41`, `users.md:20`)')],
     None),
    ('C11', 'fichier de règles inconnu', [(f'{ML}.md', '(`ecrans.md:41`)', '(`ecrans.md:41`, regles-inventees.md:3)')],
     None),
    ('C11', 'fichier inconnu de cahier/2', [(f'{ML}.md', '(`ecrans.md:41`)', '(`ecrans.md:41`, cahier/2/inventee.md:3)')],
     None),
    ('C11', 'plage dans un commentaire SQL d’un bloc de code',
     [(f'{PR}.donnees.md', '## Tables de la partie\n', '```sql\n-- colonnes figées (tables-de-la-base.md:178-180)\n'
       'SELECT 1;\n```\n\n## Tables de la partie\n')], None),
    ('C12', 'citation d’une ligne vide', [(f'{ML}.md', '(`ecrans.md:41`)', '(`isolation-et-lectures.md:20`)')], None),
    ('C13', 'commit ancien : règle citée changée depuis',
     [(f'{ML}.md', 'Règles au commit : `84734c3d`.', 'Règles au commit : `3ca2e9b3`.'),
      (f'{ML}.md', '(`ecrans.md:41`)', '(`ecrans.md:41`, `comptes-et-equipe.md:33`)')], None),
    ('C14', '« Tables écrites » en liste',
     [(f'{ML}.md', '#### Tables écrites\n\nAucune.', '#### Tables écrites\n\n- `journal_audit` : inscription.')], None),
    ('C14', 'colonne « Étapes » remplacée par « Geste »',
     [(f'{PR}.md', '| Table | Partie propriétaire | Action appelée | Étapes |',
       '| Table | Partie propriétaire | Action appelée | Geste |')], None),
    ('C15', 'table écrite dite à une autre partie que la sienne',
     [(f'{PR}.md', '| `journal_audit` | commun/emails-audit-et-fichiers |', '| `journal_audit` | societe/comptes |')],
     None),
    ('C15', 'table écrite par une action d’une autre partie que la sienne',
     [(f'{PR}.md', '| `sessions` | acces/connexion | `FermerLesSessionsDuPoste` |',
       '| `sessions` | acces/connexion | `PosteReconnuDuTemoin` |')], None),
    ('C16', 'action d’écriture sans étape numérotée',
     [(f'{PR}.md', '3. `FermerLesSessionsDuPoste` ferme toutes les sessions ouvertes depuis ce poste, sauf celle de qui '
       'retire.', '3. Les sessions ouvertes depuis ce poste se ferment, sauf celle de qui retire.')], None),
    ('C16', 'garde sans étape numérotée',
     [(f'{PR}.md', '1. `GardeEquipeQuiSeGere` relit', '1. La garde relit')], None),
    ('C16', 'garde sans test de concurrence',
     [(f'{PR}.donnees-2.md', '`GardeEquipeQuiSeGere` sous verrou partagé', 'la garde sous verrou partagé')], None),
    ('C17', 'table de niveau « Cabinet » écrite hors du cabinet',
     [(f'{PR}.md', '| `sessions` | acces/connexion | `FermerLesSessionsDuPoste` | Retirer 3 |',
       '| `sessions` | acces/connexion | `FermerLesSessionsDuPoste` | Retirer 3 |\n'
       '| `ecritures` | cabinet/ecritures | `InscrireAuJournal` | Retirer 4 |')], None),
    ('C18', 'lot plus tardif dit « déjà là » (L88 après L110 dans cahier/5 § 3.1, avant par son numéro)',
     [(f'{ML}.md', '· L88 · arrive avec L88, ses tests compris ; d\'ici là, la page ne montre pas le bouton « Essayer la '
       'démonstration », et son test le vérifie.', '· L88 · déjà là')], None),
    ('C18', 'lot de la partie absent', [(f'{PR}.md', 'Lot de la partie : L07.', 'Lot : L07.')], None),
    ('C19', 'variante de rôle P+', [(f'{ML}.md', '| Geste | VI | P |', '| Geste | VI | P+ |')], None),
    ('C19', 'rôle hors de la liste fermée', [(f'{PR}.md', '| Geste | P | A | R | V | O |', '| Geste | P | Adm | R | V | O |')],
     None),
    ('C20', 'liste à compteurs sans CompteursDesListes',
     [(f'{PR}.md', 'États : liste vide ;', 'États : liste vide, son compteur à zéro ;')], None),
    ('C21', 'point de section 9 sans recommandation',
     [(f'{ML}.md', 'Recommandation : relire l\'article sur Légifrance au début du lot. ', '')], None),
    ('C22', 'terme retiré des règles',
     [(f'{ML}.md', '## 1. Boutons qui ouvrent la partie\n', '## 1. Boutons qui ouvrent la partie\n\nVoir aussi '
       '« Je vends moi-même ici ».\n')], None),
    ('C23', 'décision annoncée sans point en section 9',
     [(f'{ML}.md', '## 1. Boutons qui ouvrent la partie\n', '## 1. Boutons qui ouvrent la partie\n\nLe pied cite le '
       'Paiement par lien.\n')], None),
    ('C23', 'point de section 9 sur un autre effet de la même décision',
     [(f'{ML}.md', '## 1. Boutons qui ouvrent la partie\n', '## 1. Boutons qui ouvrent la partie\n\nLe pied cite le '
       'Paiement par lien.\n'),
      (f'{ML}.md', '## 9. Points ouverts\n\n', '## 9. Points ouverts\n\n- Décision annoncée : W30 rend le cabinet '
       'gratuit, contre `abonnements-formules.md:27`. Recommandation : suivre W30. Option (a), appliquée en attendant : '
       'la règle au commit.\n')], None),
    ('C24', 'conventions de la base réécrites',
     [(f'{PR}.donnees.md', '## Tables de la partie\n', '## Règles communes aux tables\n\nInstants en UTC.\n\n'
       '## Tables de la partie\n')], None),
    ('C24', 'instant sans précision',
     [(f'{PR}.donnees.md', '| `retire_le` | timestamptz(6) |', '| `retire_le` | timestamptz |')], None),
    ('C25', 'registre des index demandés absent', [], 'sans-index'),
    ('C25', 'index demandé à la partie, absent de sa fiche (fusion puis porte)',
     [(f'{ML}.md', '#### Tables lues\n\nAucune.',
       '#### Tables lues\n\n| Table | Partie propriétaire | Colonnes lues | Lecture permise | Index |\n'
       '|---|---|---|---|---|\n| `postes_reconnus` | etablissement/postes-reconnus | `nom` | '
       '`isolation-et-lectures.md:30` | `postes_reconnus_nom_idx ON postes_reconnus (nom)` |')], 'fusion-essai'),
    ('C26', 'colonne lue absente de la fiche ou de cahier/2',
     [(f'{PR}.md', '`name`, `role_societe`, `statut`', '`name`, `role_du_compte`, `statut`')], None),
    ('C26', 'colonnes lues sans accents graves',
     [(f'{PR}.md', '`name`, `role_societe`, `statut`', 'name, role_societe, statut')], None),
    ('C27', 'tests en navigateur dans une annexe .donnees',
     [(f'{PR}.donnees-2.md', '## Tests du serveur\n', '## Tests en navigateur\n\n- `tests/Browser` : la liste.\n\n'
       '## Tests du serveur\n')], None),
    ('C28', 'index de la fiche sans sa ligne dans le tableau des EXPLAIN',
     [(f'{PR}.donnees-2.md', '| Index | Lecture | EXPLAIN |', '| Index | Lecture | Plan |')], None),
    ('C28', 'index de la fiche avec une case EXPLAIN vide',
     [(f'{PR}.donnees-2.md', '| `Index Scan using postes_reconnus_etablissement_idx on postes_reconnus`, sans tri ni '
       'lecture de toute la table, sur la grappe d\'essai à 10 000 postes dans 50 établissements |', '| — |'),
      (f'{PR}.donnees-2.md', '| `Index Scan using postes_reconnus_etablissement_idx`, condition `retire_le IS NULL AND '
       'derniere_connexion_le < $2` |', '| — |')], None),
]


# le témoin écrit ses identifiants sans accents graves (preparer_temoin_sans_accents.py) : chaque altération est
# lue de même, sauf celle qui pose justement un identifiant entre accents graves (marqué §…§ ci-dessus)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preparer_temoin_sans_accents import sans_accents  # noqa: E402

MUTATIONS = [(code, quoi, [(f, sans_accents(a), sans_accents(b).replace('§', '`')) for f, a, b in changes], avant)
             for code, quoi, changes, avant in MUTATIONS]


def lancer(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def porte(donnees_de=None):
    cmd = [sys.executable, '-I', f'{OUTILS}/assembler.py', '--racine', COPIE, '--porte-seule']
    if donnees_de:
        cmd += ['--donnees-de', donnees_de]
    return lancer(cmd + PARTIES)


code0, sortie0 = porte()
lignes = [f'départ (copie du témoin sans accents graves, sans altération) : code de sortie {code0}, '
          + sortie0.split('\n', 1)[0]]
trouves = 0
for code, quoi, changes, avant in MUTATIONS:
    gardes = {}
    ok_change = True
    for f, a, b in changes:
        ch = f'{COPIE}/{f}'
        if ch not in gardes:
            gardes[ch] = open(ch, encoding='utf-8').read()
        t = open(ch, encoding='utf-8').read()
        if t.count(a) < 1:
            ok_change = False
            lignes.append(f'ALTÉRATION NON FAITE\t{code}\t{quoi}\t« {a[:60]} » absent de {f}')
            break
        open(ch, 'w', encoding='utf-8').write(t.replace(a, b))
    donnees_de = None
    mis_de_cote = None
    fusion = ''
    if ok_change and avant == 'sans-index':
        src = f'{COPIE}/donnees/index-demandes.tsv'
        mis_de_cote = f'{COPIE}/donnees/index-demandes.tsv.mis-de-cote'
        os.rename(src, mis_de_cote)
    if ok_change and avant == 'fusion-essai':
        donnees_de = f'{COPIE}/registres-essai-c25'
        cf, sf = lancer([sys.executable, '-I', f'{OUTILS}/fusionner_propositions.py', '--racine', COPIE,
                         '--ecrire-dans', donnees_de])
        fusion = '\n'.join('\t\tfusion : ' + l for l in sf.split('\n') if l.startswith('CONFLIT'))
    if ok_change:
        c, s = porte(donnees_de)
        pbs = [l for l in s.split('\n') if l.startswith('PROBLÈME')]
        vus = [l for l in pbs if f'[{code}]' in l]
        if code == '—':
            etat = 'trouvé' if (c == 0 and not pbs) else 'MANQUÉ'
        else:
            etat = 'trouvé' if (c == 1 and vus) else 'MANQUÉ'
        trouves += etat == 'trouvé'
        lignes.append(f'{etat}\t{code}\t{quoi}\tcode de sortie {c}\t{len(pbs)} problème(s)')
        if fusion:
            lignes.append(fusion)
        for l in (vus or pbs)[:3]:
            lignes.append('\t\t' + l[:260])
    for ch, t in gardes.items():
        open(ch, 'w', encoding='utf-8').write(t)
    if mis_de_cote:
        os.rename(mis_de_cote, f'{COPIE}/donnees/index-demandes.tsv')

code1, sortie1 = porte()
lignes.append(f'fin (copie remise à l’état de départ) : code de sortie {code1}, ' + sortie1.split('\n', 1)[0])
lignes.insert(0, f'outils : {OUTILS}')
lignes.insert(1, f'{trouves} altération(s) trouvée(s) sur {len(MUTATIONS)}, chacune par son contrôle, code de sortie 1 '
              '(« — » : aucun problème attendu, code de sortie 0)')
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
print('\n'.join(lignes))
sys.exit(0 if trouves == len(MUTATIONS) and code0 == 0 and code1 == 0 else 1)
