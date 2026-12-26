"""Range les pages de travail/pages-nouvelles-hors-releve.txt (lot W26 de la maquette, commit 9e5a6807).

Chaque page ajoutée par W26 va dans la partie de l'écran dont elle est l'état, la fenêtre ou le refus :
même code d'écran que ses pages sœurs déjà rangées (donnees/ecrans-par-partie.tsv), et, pour les onglets du dossier
(R18.1-onglets-*), la partie de l'onglet que la page montre (paie → cabinet/paie-et-dsn, juridique → cabinet/juridique,
conseil → cabinet/conseil-et-is), comme les pages R18.1-onglets-* déjà rangées. Le titre de chaque page est contrôlé
(il commence par le nom de l'onglet ou de l'écran attendu).
Les pages index.html (galeries des dossiers de la maquette) restent hors, comme dans le relevé.

Sortie : rangement.tsv (chemin, partie ou « hors », raison) ; avec --ecrire, ajoute les pages rangées à la clé
« ecrans_hors_releve » de decoupage/autres.json (après sa copie d'avant dans retires/plan-finitions/).
"""
import csv
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad'
P = f'{R}/plan-parties'
M = f'{R}/maquette/maquette-et-cahier'
ICI = f'{P}/travail/plan-finitions/pages-w26'
LISTE = f'{P}/travail/pages-nouvelles-hors-releve.txt'
AUTRES = f'{P}/decoupage/autres.json'
COPIE = f'{R}/retires/plan-finitions/decoupage/autres.json'

ONGLETS = {
    'paie': ('cabinet/paie-et-dsn', 'Paie et DSN'),
    'juridique': ('cabinet/juridique', 'Juridique'),
    'conseil': ('cabinet/conseil-et-is', 'Conseil et IS'),
}
# pages hors des onglets R18.1 : (partie, début attendu du titre, écran d'origine)
AUTRES_PAGES = {
    'en-cours/images-module-14/R14.1-fenetre-encaissements-carte-troc-nantes.html':
        ('cabinet/ventes-et-achats', 'Encaissements par carte · fenêtre de lecture',
         'fenêtre de lecture ouverte depuis le suivi des pièces de « Ventes et achats » (R14.1), comme les 15 '
         'pages R14.1-fenetre-* déjà rangées dans cette partie'),
    'en-cours/images-module-14/R14.1-fenetre-reglement-du-deposant.html':
        ('cabinet/ventes-et-achats', 'Règlement du déposant · fenêtre de lecture',
         'fenêtre de lecture ouverte depuis le suivi des pièces de « Ventes et achats » (R14.1), comme les 15 '
         'pages R14.1-fenetre-* déjà rangées dans cette partie'),
    'en-cours/images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html':
        ('societe/impots-et-taxes', 'Impôts et taxes · dépôt noté',
         'état « dépôt noté » de la page « Impôts et taxes » (titre h1 « Impôts et taxes »), vu par l’expert-comptable '
         'déclaré, jumeau de N17.10-impots-et-taxes-depot-note.html et de N17.10-impots-et-taxes-expert-comptable-'
         'declare.html, rangés dans societe/impots-et-taxes'),
    'en-cours/images-module-17/N17.12-charge-validee-collaboratrice.html':
        ('societe/charges', 'Charges · charge validée',
         'état « charge validée » de la page « Charges » vue dans l’onglet « Charges » du dossier par la collaboratrice '
         'comptable ; l’onglet du dossier est un bouton de societe/charges, où sont les autres pages N17.12 des charges'),
    'en-cours/images-module-2/X1-inscription-close-telecharger-mes-donnees.html':
        ('acces/inscription', 'Télécharger mes données',
         'fenêtre ouverte par le bouton « Télécharger mes données » de la page « Inscription close » (X1), rangée '
         'avec X1-inscription-close.html et X1-inscription-close-menu-du-compte.html dans acces/inscription ; '
         'l’export lui-même est l’action de acces/profil (P16, connexion-et-securite.md:59)'),
}
REMARQUE = ('Pages nées après le relevé des écrans : les 61 pages ajoutées par le lot W26 de la maquette (commit '
            '9e5a6807) sont rangées par « ecrans_hors_releve », chacune dans la partie de l’écran dont elle est l’état, '
            'la fenêtre ou le refus (même code d’écran que ses pages sœurs ; pour les pages R18.1-onglets-*, la partie '
            'de l’onglet montré : Paie et DSN, Juridique, Conseil et IS). Les pages index.html des dossiers de la '
            'maquette, galeries d’images, ne sont pas des écrans et restent hors, comme dans le relevé (« sans '
            'depart-* ni index »). Rangement et raisons : travail/plan-finitions/pages-w26.md.')
RAISON_INDEX = ('galerie d’images d’un dossier de la maquette, pas un écran de PILIQI : le relevé des écrans les '
                'exclut (pied de historique/parties/ecrans-par-partie.tsv : « pages lues (écrans et copies, sans '
                'depart-* ni index) ») et aucune partie ni « ecrans_hors_releve » n’en range une')


def titre(chemin):
    t = re.search(r'<title>(.*?)</title>', open(f'{M}/{chemin}', encoding='utf-8').read(), re.S)
    return re.sub(r'\s+', ' ', t.group(1)).strip() if t else ''


def main():
    pages = [x for x in open(LISTE, encoding='utf-8').read().split('\n') if x.strip()]
    deja = {r['chemin']: r['partie'] for r in csv.DictReader(open(f'{P}/donnees/ecrans-par-partie.tsv',
                                                                    encoding='utf-8'), delimiter='\t')}
    # une page déjà écrite dans « ecrans_hors_releve » (relance après --ecrire) se recontrôle : même partie attendue
    ecrites = {e['chemin']: e['partie'] for e in json.load(open(AUTRES, encoding='utf-8'))['ecrans_hors_releve']}
    erreurs = []
    lignes = []
    for c in pages:
        if c in deja and c not in ecrites:
            erreurs.append(f'déjà rangée par le relevé : {c} → {deja[c]}')
            continue
        if not os.path.isfile(f'{M}/{c}'):
            erreurs.append(f'introuvable dans la maquette : {c}')
            continue
        base = os.path.basename(c)
        t = titre(c)
        if base == 'index.html':
            lignes.append((c, 'hors', RAISON_INDEX, t))
            continue
        m = re.fullmatch(r'R18\.1-onglets-(?:role-sans-acces|sans-mission|proprietaire|lien-termine)?-?'
                         r'(paie|juridique|conseil)-.*\.html', base)
        if base.startswith('R18.1-onglets-'):
            if not m:
                erreurs.append(f'onglet non reconnu : {c}')
                continue
            partie, nom = ONGLETS[m.group(1)]
            if not t.startswith(nom) and not (nom == 'Juridique' and re.match(
                    r'(Décision des associés|Récépissé du dépôt des comptes) · aperçu', t)):
                erreurs.append(f'titre inattendu pour l’onglet « {nom} » : {c} · « {t} »')
                continue
            if t.startswith(nom):
                sorte = ('refus « Cette page n’est pas ouverte à votre compte. » de l’onglet' if 'role-sans-acces' in base
                         else 'onglet sans la mission à la lettre de mission' if 'sans-mission' in base
                         else 'onglet, lien terminé' if 'lien-termine' in base
                         else 'onglet lu par le propriétaire du cabinet' if 'proprietaire' in base
                         else 'onglet')
                raison = (f'{sorte} « {nom} » du dossier (R18.1) : partie de l’onglet, comme les pages '
                          f'R18.1-onglets-* déjà rangées (lettre-de-mission-sans-*, partage-ferme-*, lien-termine, '
                          f'sans-role-page-introuvable)')
            else:
                raison = ('fenêtre d’aperçu ouverte depuis l’onglet « Juridique » du dossier lu par le propriétaire '
                          'du cabinet (R18.1-onglets-proprietaire-juridique-0641-claire-d.html) : partie de l’onglet')
            lignes.append((c, partie, raison, t))
            continue
        if c in AUTRES_PAGES:
            partie, debut, raison = AUTRES_PAGES[c]
            if not t.startswith(debut):
                erreurs.append(f'titre inattendu : {c} · « {t} » (attendu « {debut}… »)')
                continue
            code = base.split('-')[0]
            soeurs = sorted({p for ch, p in deja.items() if os.path.basename(ch).split('-')[0] == code
                             and os.path.dirname(ch) == os.path.dirname(c) and ch not in ecrites})
            if partie not in soeurs:
                erreurs.append(f'aucune page sœur {code} dans {partie} : {c} (sœurs dans {soeurs})')
                continue
            lignes.append((c, partie, raison, t))
            continue
        erreurs.append(f'page sans règle de rangement : {c}')
    for c, p, _, _ in lignes:
        if c in ecrites and ecrites[c] != p:
            erreurs.append(f'déjà écrite dans une autre partie : {c} → {ecrites[c]} (attendu {p})')
        if p == 'hors' and c in ecrites:
            erreurs.append(f'page hors écrite dans « ecrans_hors_releve » : {c}')
    if erreurs:
        for e in erreurs:
            print('ERREUR', e)
        sys.exit(1)
    with open(f'{ICI}/rangement.tsv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['chemin', 'partie', 'raison', 'titre'])
        w.writerows(lignes)
    print(f'{len(pages)} pages lues ; {sum(1 for x in lignes if x[1] != "hors")} rangées '
          f'(dont {sum(1 for x in lignes if x[0] in ecrites)} déjà écrites dans « ecrans_hors_releve », '
          f'à la même partie), {sum(1 for x in lignes if x[1] == "hors")} hors ; 0 erreur')
    if '--ecrire' in sys.argv:
        if not os.path.exists(COPIE):
            sys.exit(f'copie d’avant absente : {COPIE}')
        texte = open(AUTRES, encoding='utf-8').read()
        d = json.loads(texte)
        if json.dumps(d, ensure_ascii=False, indent=1) + '\n' != texte:
            sys.exit('decoupage/autres.json ne se relit pas à l’identique : rien n’est écrit')
        presents = {e['chemin'] for e in d['ecrans_hors_releve']}
        nouveaux = [{'chemin': c, 'partie': p} for c, p, _, _ in sorted(lignes) if p != 'hors' and c not in presents]
        d['ecrans_hors_releve'].extend(nouveaux)
        if REMARQUE not in d['remarques']:
            d['remarques'].append(REMARQUE)
        open(AUTRES, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
        print(f'{len(nouveaux)} entrées ajoutées à « ecrans_hors_releve » ({len(d["ecrans_hors_releve"])} en tout)')


main()
