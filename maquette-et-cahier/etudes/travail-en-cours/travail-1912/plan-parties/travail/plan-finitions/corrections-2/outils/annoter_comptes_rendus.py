"""Correction 2, point 4 (défaut non bloquant 3 de la vérification 2) : chaque ligne d'un compte rendu devenue inexacte
reçoit, sur la même ligne, l'état d'aujourd'hui et son renvoi ; aucune ligne n'est ajoutée ni retirée, pour que les
citations fichier:ligne de ces comptes rendus restent justes. Chaque ligne est d'abord vérifiée telle qu'attendue
(fin de ligne exacte), puis complétée ; une ligne qui ne finit pas ainsi arrête l'outil sans rien écrire.
Usage : python3 -I -B annoter_comptes_rendus.py"""
import sys

D = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions'
ANNOTATIONS = {
    'finitions-socle.md': [
        (14, "(`travail/plan-finitions/md5-decoupage-debut.txt`).",
         " État de ce compte rendu : depuis, `autres.json` a changé avec les pages W26 (pages-w26.md), "
         "`etablissement.json` et `societe.json` avec corrections-1.md, points 3 et 5."),
        (110, "Ce reste n'est pas bloquant.",
         " État de ce compte rendu : depuis, ces 49 identifiants et les 122 lignes abrégées sont ôtés, et la porte du "
         "découpage refuse cette forme (corrections-1.md, point 3)."),
        (142, "porte donc aussi sur les six tables.",
         " Lignes de ce compte rendu : aujourd'hui `:1927` et `:2185` (corrections-2.md, point 1)."),
        (161, "« ESSAI DU SOCLE : TOUT EST PASSÉ »",
         " (état de ce compte rendu : depuis 242, corrections-1.md, point 4, puis 247, corrections-2.md, point 1)"),
        (162, "(`travail/plan-socle/essai-socle.sortie.txt:2126`) ;",
         " aujourd'hui `:2190` (corrections-2.md, point 1) ;"),
        (166, "(`travail/plan-socle/essai-annexes.sortie.txt:387`).",
         " Aujourd'hui `:396` (corrections-2.md, point 1)."),
    ],
    'pages-w26.md': [
        (28, "Il reçoit 61 lignes, toutes à l'état « hors relevé ».",
         " État de ce compte rendu : depuis, la page N17.10 de l'expert-comptable déclaré est passée de societe/tva à "
         "societe/impots-et-taxes, seule ligne changée (corrections-1.md, point 5)."),
        (277, "aucune page déjà rangée n'a changé de partie. |",
         None),
        (281, "(`travail/plan-finitions/pages-w26/md5-fiches-essais-avant.txt`). |",
         None),
        (282, "| Seul `autres.json` a changé. |",
         None),
    ],
    'corrections-1.md': [
        (68, "    - un id qui n'est pas bigint ;",
         None),
        (77, "L'annexe 2 fait 32 710 caractères, l'annexe 3 en fait 30 929.",
         " État de ce compte rendu : depuis 32 868 et 31 390 (corrections-2.md, point 1)."),
        (78, "dans `sortie/commun/tables-de-la-base.donnees.md:8`.",
         " État de ce compte rendu : depuis 247 (corrections-2.md, point 1)."),
        (82, "    - cette liste paraît deux fois.",
         None),
        (86, "soit exactement 4 OK de plus que `C1/avant` (`C1/lancer-essai-socle.txt`).",
         " État de ce compte rendu : depuis 247 (corrections-2.md, point 1)."),
    ],
}
# remplacements de fin de ligne (texte inséré avant la fin attendue, dans une cellule de tableau ou avant « ; »)
REMPLACEMENTS = {
    ('pages-w26.md', 277): ("aucune page déjà rangée n'a changé de partie. |",
                            "aucune page déjà rangée n'a changé de partie. État de ce compte rendu : depuis, une ligne a "
                            "changé, celle de la page N17.10 (corrections-1.md, point 5). |"),
    ('pages-w26.md', 281): ("(`travail/plan-finitions/pages-w26/md5-fiches-essais-avant.txt`). |",
                            "(`travail/plan-finitions/pages-w26/md5-fiches-essais-avant.txt`). État de ce compte rendu : "
                            "depuis, les trois fiches sont refaites (corrections-1.md, point 5). |"),
    ('pages-w26.md', 282): ("| Seul `autres.json` a changé. |",
                            "| Seul `autres.json` a changé. État de ce compte rendu : depuis, `etablissement.json` et "
                            "`societe.json` aussi (corrections-1.md, points 3 et 5). |"),
    ('corrections-1.md', 68): ("    - un id qui n'est pas bigint ;",
                               "    - un id qui n'est pas bigint (état de ce compte rendu : depuis, `notifications` garde "
                               "son `id uuid` et V09 refuse chez elle tout autre type, tables-de-la-base.md:58, "
                               "corrections-2.md, point 1) ;"),
    ('corrections-1.md', 82): ("    - cette liste paraît deux fois.",
                               "    - cette liste paraît deux fois (état de ce compte rendu : depuis, la seconde porte aussi "
                               "`notifications`, et l'outil lit aussi tables-de-la-base.md:58 : corrections-2.md, point 1)."),
}
sorties = {}
for fichier, notes in ANNOTATIONS.items():
    lignes = open(f'{D}/{fichier}', encoding='utf-8').read().split('\n')
    for n, fin, ajout in notes:
        l = lignes[n - 1]
        if not l.endswith(fin):
            sys.exit(f'{fichier}:{n} ne finit pas par {fin!r} : {l[-120:]!r}')
        if ajout is None:
            avant, apres = REMPLACEMENTS[(fichier, n)]
            lignes[n - 1] = l[:len(l) - len(avant)] + apres
        else:
            lignes[n - 1] = l + ajout
    sorties[fichier] = lignes
for fichier, lignes in sorties.items():
    avant = open(f'{D}/{fichier}', encoding='utf-8').read()
    texte = '\n'.join(lignes)
    assert texte.count('\n') == avant.count('\n'), fichier
    open(f'{D}/{fichier}', 'w', encoding='utf-8').write(texte)
    print(fichier, avant.count('\n') + 1, 'lignes, gardées')
