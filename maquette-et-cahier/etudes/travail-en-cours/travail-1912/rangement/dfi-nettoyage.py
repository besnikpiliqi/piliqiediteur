"""Range donnees-fixes-des-images.md à l'état actuel, sans historique, en gardant les numéros des lignes 1 à 343.

Usage : python3 -I dfi-nettoyage.py <fichier> [--ecrire]
Sans --ecrire : écrit <fichier>.essai et affiche le nombre de lignes changées.
"""
import re
import sys

F = sys.argv[1]
ECRIRE = '--ecrire' in sys.argv
texte = open(F, encoding='utf-8').read()
L = texte.split('\n')
N0 = len(L)
assert N0 == 356 and L[-1] == '', (N0, repr(L[-1]))
avant = list(L)


def rep(n, a, b, compte=1):
    s = L[n - 1]
    c = s.count(a)
    assert c == compte, 'l. %d : %r trouvé %d fois (attendu %d)' % (n, a, c, compte)
    L[n - 1] = s.replace(a, b)


def sub(n, motif, b, compte=1):
    s = L[n - 1]
    nv, c = re.subn(motif, b, s)
    assert c == compte, 'l. %d : motif %r trouvé %d fois (attendu %d)' % (n, motif, c, compte)
    L[n - 1] = nv


# ------------------------------------------------------------ en-tête
rep(7, 'Décision de Claude (option recommandée), 14/12/2026.', 'Décision de Claude (option recommandée).')

# ------------------------------------------------------------ renvois aux règles partagées (numéros d'aujourd'hui)
rep(33, '`societe-et-etablissements.md` l. 111 et l. 119', '`activites-et-limites.md` l. 28 et l. 44')
rep(47, '`cabinets.md` l. 53', '`cabinets.md` l. 25')
rep(83, '`cabinets.md` l. 68', '`cabinets.md` l. 41')
rep(85, '`cabinets.md` l. 68', '`cabinets.md` l. 41')
rep(86, '`cabinets.md` l. 111 et l. 118', '`cabinets.md` l. 88 et l. 95')
rep(114, '`cabinets.md` l. 48', '`cabinets.md` l. 20')
rep(160, '`ecrans.md` l. 64', '`ecrans.md` l. 65')

# ------------------------------------------------------------ marques des questions et des études (l. 90 à 150)
QM = r' \(QM\d+(?: et QM\d+)?, option a\)'
for n, c in ((90, 3), (96, 1), (100, 1), (101, 1), (104, 1), (110, 1), (111, 1), (112, 1), (113, 1), (115, 1),
             (116, 1), (124, 1), (125, 1), (129, 1), (130, 1), (131, 1), (133, 1), (134, 1), (135, 1), (136, 1),
             (137, 1), (138, 1), (141, 1), (145, 1), (146, 1), (147, 1)):
    sub(n, QM, '', c)
rep(97, '(page à part E16.1 après le retrait ; QM40, option a)', '(page à part E16.1 après le retrait)')
rep(102, ' (QM51, option a),', ',')
rep(105, '(QM44, option a ; un Z par jour', '(un Z par jour')
rep(120, ' (QM48, option a ; QM70 et QM71, option a)', '')
rep(123, ' (QM72, option a)', '')
rep(126, '- Autres séries (QM64 et QM74, option a). ', '- Autres séries : ')

# ------------------------------------------------------------ lignes qui en remplaçaient d'autres : la valeur va à sa place
rep(100, 'Au 03/12/2027, fournisseurs de 0427 : 401000 8 688,00 €, 404000 22 200,00 €, 30 888,00 € à payer.',
    'Au 03/12/2027, fournisseurs de 0427 : 401000 9 532,20 €, 404000 22 200,00 €, 31 732,20 € à payer (détail : l. 121).')
rep(121, 'fournisseurs de 0427 (ces montants remplacent ceux de la ligne 100) :', 'fournisseurs de 0427 :')
rep(109, 'les rachats 2027-304, 305, 306, 312, 313, 314, 315, 320 et 321 sont de Montreuil',
    'les rachats 2027-322 à 2027-330 sont de Montreuil')
rep(109, '2027-306 est une tablette', '2027-329 est une tablette')
rep(145, ' Ces numéros remplacent, pour ces neuf rachats, ceux de la ligne 109.', '')
# chantiers de Rennes : numéros et dates de 2027 (l. 157), montants de N8.3
s126 = L[125]
i0 = s126.index('DEV-RRN-2026 (dates d’acceptation ; montants facturés TTC de N8.3) : ')
i1 = s126.index('DEV-RRN-2027 : 000049, SCI Les Mouettes')
vieux = s126[i0:i1]
assert vieux.count('000040, M. Kerven') == 1 and vieux.count('000071, M. et Mme Guéguen') == 1, vieux
m = re.search(r'15(.)000,00', vieux)
esp = m.group(1)
def mt(x):
    return x.replace(' ', esp)
L[125] = s126[:i0] + s126[i1:]
rep(126, 'DEV-RRN-2027 : 000049, SCI Les Mouettes', 'DEV-RRN-2027 (montants facturés TTC de N8.3 pour 000050, 000051, 000053 et 000054) : 000049, SCI Les Mouettes')
rep(126, ' ; 000052, M. Hamon,',
    mt(' ; 000050, M. Kerven, accepté le 22/03/2027, 15 000,00 € ; 000051, Mme Dubreuil, accepté le 24/03/2027, 9 600,00 € ; 000052, M. Hamon,'))
rep(126, ' ; 000055, SARL Constructions Armor,',
    mt(' ; 000053, SARL Bati Ouest, accepté le 25/03/2027, 14 000,00 € ; 000054, M. et Mme Guéguen, accepté le 29/03/2027, 24 800,00 € ; 000055, SARL Constructions Armor,'))
rep(126, 'payée en espèces le 25/11/2027', 'payée par virement le 24/11/2027')
rep(128, ' : « payée en espèces le 25/11/2027 » de la ligne 126 ne vaut plus, une vente de plus de 1 000,00 € TTC ne se payant pas en espèces',
    ' : une vente de plus de 1 000,00 € TTC ne se paie pas en espèces')
rep(157, 'Les quatre chantiers de 2026 de la l. 126 deviennent de 2027 ; cette ligne remplace, pour eux, les numéros et les dates de la l. 126 (montants inchangés) :',
    'Les quatre chantiers de 2027 (devis et montants : l. 126) :')
# preuve de sortie en retard de N7.4 : FAC-MTR-2027-000370 (l. 191)
rep(167, 'et celle de N7.4-preuves-export-en-retard est FAC-MTR-2027-000262 du 06/07/2027 à 10:40 (l. 124 ; FAC-MTR-2027-000385 est d’Opérateur Mobile Exemple)',
    'et celle de N7.4-preuves-export-en-retard est FAC-MTR-2027-000370 (l. 191)')
rep(191, "(étude V, QM103, décision de Claude, option recommandée ; remplace, pour `images-module-07/N7.4-preuves-export-en-retard`, la mention de FAC-MTR-2027-000262 de la l. 167) : la page montre",
    "(décision de Claude, option recommandée) : `images-module-07/N7.4-preuves-export-en-retard` montre")
rep(191, '; lignes et montants de la page inchangés ;', '; lignes et montants : ceux de la page ;')
# caisses : ce que fixe le plan des caisses
rep(149, ' : le plan U les fixe et les ajoute (QM88 et QM91, option a).', ' (l. 171).')
sub(149, QM, '', 1)
rep(150, ' (QM88, option a),', ',')
rep(150, 'la fin anticipée et l’e-reporting restent au plan U (QM88).', 'la fin anticipée et l’e-reporting : l. 171.')
s171 = L[170]
assert s171.startswith('- Caisses et listes qui montrent un extrait (étude U, QM96, décision de Claude, option recommandée) : '), s171[:120]
L[170] = ('- Caisses et listes qui montrent un extrait (décision de Claude, option recommandée) : aucune ligne ne s’ajoute aux '
          'listes de caisse ; la période, les tuiles, l’onglet, le pied et le total de chacune suivent les seules lignes qu’elle '
          'montre (`ecrans.md` ; pages et valeurs : `images-module-1d/LISEZMOI-ECH-K1.md`, `LISEZMOI-ECH-K2.md` et '
          '`LISEZMOI-ECH-K3.md`). Cela vaut pour les listes des clôtures, des ventes, des paiements et des relevés de caisse, '
          'le registre de la caisse sécurisée, « Clôtures » et « Clôtures automatiques » des pages E8.9, le total du jour de '
          'F23.1-cloture-du-jour-paiement-en-ligne (paiement en ligne de 177,06 €) et le contenu du Z-MTR-2027-000258 sur sa '
          'fiche, avec AV-MTR-2027-000037 (l. 131 et l. 150). Les six charges de novembre 2027 absentes de la liste, les lignes '
          'des grands livres (l. 149), la fiche de l’exercice, la fin anticipée et l’e-reporting de N6.5 (l. 150) restent ceux '
          'que les pages montrent : aucune valeur n’est fixée au-delà.')

# ------------------------------------------------------------ lignes des conflits du registre et autres marques (l. 151 à 206)
rep(151, '- Étude U, conflits C01 à C10 du registre :', '- Conflits C01 à C10 du registre :')
rep(152, '- Étude U, conflit C03 :', '- Conflit C03 du registre :')
rep(153, '- Étude U, conflits C11 et C12 :', '- Conflits C11 et C12 du registre :')
rep(154, '- Étude U, conflit C13 :', '- Conflit C13 du registre :')
rep(155, '- Étude U, conflit C14 :', '- Conflit C14 du registre :')
rep(156, '(QM92, décision de Claude, option recommandée ; étude U, conflit C15)', '(décision de Claude, option recommandée ; conflit C15 du registre)')
rep(157, '(QM93, décision de Claude, option recommandée ; étude U, conflit C16)', '(décision de Claude, option recommandée ; conflit C16 du registre)')
rep(158, '(QM93, décision de Claude, option recommandée)', '(décision de Claude, option recommandée)')
rep(159, '- Étude U, conflit C17 :', '- Conflit C17 du registre :')
rep(160, '(QM94, décision de Claude, option recommandée)', '(décision de Claude, option recommandée)')
rep(160, 'celle du tableau `etude-u/etats-et-couleurs.md` de l’étude U', 'celle du tableau `etude-u/etats-et-couleurs.md`')
for n in (161, 162, 163, 164, 166):
    rep(n, ' (étude U)', '')
rep(167, '- Étude U, numéros et dates sans source (décision', '- Numéros et dates sans source (décision')
rep(168, '- Étude U, dossier 0388 et bordereau de détaxe (QM97 et QM98, décision de Claude, option recommandée)',
    '- Dossier 0388 et bordereau de détaxe (décision de Claude, option recommandée)')
rep(169, '- API retirée (étude U, point U16 ; `api-et-webhooks.md` l. 21 et `outillage.md` l. 30, décision de l’éditeur du 15/12/2026) : aucune image ne montre plus l’API publique, ses jetons ni ses webhooks, et les pages qui n’existaient que pour eux sont retirées (ligne « Pages retirées » d’un LISEZMOI de leur dossier).',
    '- Sans API (`api-et-webhooks.md` et `outillage.md`) : aucune image ne montre d’API publique, de jetons ni de webhooks, et aucune page n’existe pour eux (ligne « Pages retirées » d’un LISEZMOI de leur dossier).')
rep(170, '(étude U, point U17 ; QP1 à QP3, décisions de Claude, options recommandées, et QM99 ; `integrations-et-paiement-en-ligne.md` l. 17 à l. 22 et l. 72 ; `abonnements.md` l. 34)',
    '(décisions de Claude, options recommandées ; `integrations-et-paiement-en-ligne.md` l. 17 à l. 22 et l. 68 ; `abonnements-formules.md` l. 26)')
rep(170, 'est branché par S. Haddad le 22/11/2027', 'est connecté par S. Haddad le 22/11/2027')
rep(170, '(acct_…7Q2F, branché le 15/11/2027)', '(acct_…7Q2F, connecté le 15/11/2027)')
rep(170, 'Mobile Express · Vincennes et Mobile Express · Lyon ont chacun', 'Mobile Express · Vincennes et Créteil · Soleil ont chacun')
L[171] = ('- Règles partagées : `cabinets.md`, `societe-et-etablissements.md` et `paiements-et-avoirs.md` ont chacun une suite '
          'dans un autre fichier (`cabinet-hors-des-etablissements.md`, `activites-et-limites.md`, `demandes-repetees.md`) ; '
          'une règle citée ici se cherche dans le fichier nommé ou dans sa suite.')
L[172] = ('- Un renvoi à une règle se lit par la phrase citée ou par son sujet, dans le fichier nommé : les numéros de ligne '
          'des règles ne suivent pas les changements des règles.')
rep(174, '(QM100, décision de Claude, option recommandée ; étude U, « Douteux »)', '(décision de Claude, option recommandée)')
rep(174, 'Dans la l. 170 et sur N23.5, « Mobile Express · Lyon » se lit « Créteil · Soleil » : son propre compte Stripe au nom de la société est « Coupé d’office » depuis sa fermeture.',
    'Sur N23.5, la ligne « Mobile Express · Lyon » désigne « Créteil · Soleil », qui a son propre compte Stripe au nom de la société (l. 170), « Coupé d’office » depuis sa fermeture.')
rep(174, 'Ces pages se corrigent dans leurs lots U (plan U, W273 à W277) ; les pages de l’abonnement de SAS Atelier Morel',
    'Les pages de l’abonnement de SAS Atelier Morel')
for n in range(175, 190):
    sub(n, r', 14/12/2026, QL\d+(?:, QL\d+ et QL\d+)?\)', ')', 1)
rep(190, '(étude V, P22 ; précise la l. 66 sans la réécrire)', '(voir aussi la l. 66)')
rep(192, '(étude V, P13 ; précise la l. 167)', '(voir aussi la l. 167)')
rep(193, '(étude V, P13 ; précise la l. 138)', '(voir aussi la l. 138)')
rep(194, ' (étude V, P17)', '')
rep(195, "(étude W, lots W7 et W8, décisions de l'éditeur du 19/12/2026, S257 et S258 ; QM210 à QM216 ; ", "(décisions de l'éditeur, S257 et S258 ; ")
rep(195, ' ; précise la ligne « Paiement en ligne avec Stripe » sans la réécrire) : aucun compte Stripe n’est plus « branché » : chacun est « connecté » par Stripe Connect',
    ' ; voir aussi la l. 170) : chaque compte Stripe est « connecté » par Stripe Connect')
rep(196, '(étude W, lot W8, S257 ; QM210 ; ', '(S257 ; ')
rep(197, '(étude W, lot W8, décision de l’éditeur du 19/12/2026, S067 ; QM217 à QM220 ; ', '(décision de l’éditeur, S067 ; ')
rep(197, ' ; précise la ligne de R. Lemoine du tableau des comptes sans la réécrire)', ' ; voir aussi la ligne de R. Lemoine du tableau des comptes)')
rep(197, ' (QM217)', '')
rep(198, '(étude W, lot W8, S067 ; QM217 ; ', '(S067 ; ')
rep(199, "(étude W, lot W8 ; précise le tableau « Comptes que la base n'a pas » sans le réécrire)", "(complète le tableau « Comptes que la base n'a pas »)")
for n in range(200, 207):
    sub(n, r'\(étude W1\d, 20/12/2026 ; ', '(', 1)

# ------------------------------------------------------------ sections des écrans (l. 207 et suivantes)
rep(232, ' La phrase « TVA du mois après le report du crédit : 0,00 € » de l’ancienne page n’existe plus : le report se dit sur la ligne du tableau.',
    ' Le report se dit sur la ligne du tableau ; aucune phrase « TVA du mois après le report du crédit » sous le tableau.')
rep(262, ' La phrase « TVA du mois après le report du crédit : 0,00 € » de l’ancienne page n’existe plus : le report se dit sur la ligne du tableau.',
    ' Le report se dit sur la ligne du tableau ; aucune phrase « TVA du mois après le report du crédit » sous le tableau.')
for n in (248, 294):
    rep(n, 'Chiffres ajoutés par ce lot (tous les autres chiffres des pages restent ceux d’avant) :',
        'Chiffres fixés ici (les autres chiffres des pages sont ceux qu’elles montrent) :')
rep(290, 'Précision de la section W24a : le modèle a un total sous le tableau des clôtures (« Total · N lignes ») ; W24a ne l’avait pas, W24a2 l’a ajouté (« Total · 4 clôtures »).',
    'Sous le tableau des clôtures, comme le modèle (« Total · N lignes ») : « Total · 4 clôtures ».')
rep(301, 'Chiffres que le modèle montre et que ce lot n’ajoute pas,', 'Chiffres que le modèle montre et que ces pages n’ont pas,')
rep(304, '## W24f2 · fiche du dossier complétée', '## W24f2 · fiche du dossier')
# W24o : dix-neuf ventes (12 à Montreuil, 7 à Paris)
rep(335, 'puis seize ventes « Client comptoir »', 'puis dix-neuf ventes « Client comptoir » (12 à Montreuil, 7 à Paris)')
# W24k : dossier 0388
s351 = L[350]
assert s351.startswith('- Dossier 0388 (Dr A. K., médecin), « Fin d’exercice : Décembre » dans la colonne du tableau des pages 1, 3, 9, 13 et 15 : la valeur est celle que dit déjà `images-module-13/R13.1-accueil-cabinet-non-actif` pour ce dossier. '), s351[:200]
rep(351, '- Dossier 0388 (Dr A. K., médecin), « Fin d’exercice : Décembre » dans la colonne du tableau des pages 1, 3, 9, 13 et 15 : la valeur est celle que dit déjà `images-module-13/R13.1-accueil-cabinet-non-actif` pour ce dossier. ',
    '- Dossier 0388 (Dr A. K., médecin) : « Fin d’exercice » est « Décembre » sur `images-module-13/R13.1-accueil-cabinet-non-actif` (et sa copie) ; sur les pages 1, 3, 9, 13 et 15 de l’accueil du cabinet (et leurs copies), le dossier est « Demande reçue » et « Fin d’exercice » y est « — ». ')

# ------------------------------------------------------------ sections « correction » retirées (l. 344 à 347 et 352 à 355)
assert L[343] == '## W24o, correction' and L[344] == '' and L[345].startswith('- Dans la section W24o ci-dessus') and L[346] == '', L[343:347]
assert L[351] == '' and L[352] == '## W24k, correction' and L[353] == '' and L[354].startswith('- Dans la section W24k ci-dessus'), L[351:355]
del L[351:355]
del L[343:347]
assert len(L) == N0 - 8 and L[-1] == '' and L[-2].startswith('- Dossier 0388'), (len(L), L[-2][:40])

# ------------------------------------------------------------ contrôles
nouveau = '\n'.join(L)
for motif in (r'\b(1[459]|2[01])/12/2026', r'\bQM\d', r'[ÉE]tude [UVW]\b', r'\bplan U\b', r'remplace', r'n’est plus|n\'est plus', r'ci-dessus', r'd’avant\b'):
    for i, s in enumerate(L, 1):
        for m in re.finditer(motif, s):
            print('reste', i, motif, repr(s[max(0, m.start() - 60):m.end() + 40]))
chg = [i + 1 for i in range(343) if avant[i] != L[i]]
print('lignes changées (1 à 343) :', len(chg), '; lignes :', N0 - 1, '->', len(L) - 1, '; caractères :', len(texte), '->', len(nouveau))
open(F + '.essai', 'w', encoding='utf-8').write(nouveau)
if ECRIRE:
    open(F, 'w', encoding='utf-8').write(nouveau)
    print('écrit')
