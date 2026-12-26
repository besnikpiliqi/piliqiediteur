import re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
P = R + 'maquette/maquette-et-cahier/cahier/5-plan-de-construction.md'
t = open(P, encoding='utf-8').read()
REL = "étude W13 du 20/12/2026, `etudes/etude-w13/classement.json` et `etudes/etude-w13/consignes-w13.md`"
ACC = "dessinés par le lot W13 de l'étude et acceptés par l'éditeur (décision du 13/12/2026, aucun refus sur leur page de revue)"

def bornes(lot):
    i = t.index('#### %s ' % lot)
    j = t.index('\n#### ', i + 5)
    k = t.find('\n### ', i + 5)
    if k != -1 and k < j:
        j = k
    return i, j

def dans_lot(lot, old, new):
    global t
    i, j = bornes(lot)
    b = t[i:j]
    assert b.count(old) == 1, (lot, b.count(old), old[:90])
    t = t[:i] + b.replace(old, new) + t[j:]

def lever(lot, raison):
    i, j = bornes(lot)
    b = t[i:j]
    ms = [m for m in re.finditer(r"« Attend l'écran de la maquette : ", b) if not b[:m.start()].endswith('La marque ')]
    assert len(ms) == 1, (lot, len(ms))
    d = ms[0].start()
    # fin de la marque : le « » » qui ferme les guillemets ouverts
    prof, k = 0, d
    while True:
        c = b[k]
        if c == '«':
            prof += 1
        elif c == '»':
            prof -= 1
            if prof == 0:
                break
        k += 1
    marque = b[d:k + 1]
    dans_lot(lot, marque, 'La marque %s est levée le 20/12/2026 : %s (%s)' % (marque, raison, REL))

# Levées sans dessin
lever('L28', "aucune règle ne met les deux livres parmi les types de « Télécharger les documents », dont la liste est fermée (`emails-audit-fichiers.md`) : ils se lisent par période dans la comptabilité, où ils sont dessinés")
lever('L30', "les taux sur place et à emporter, proposés par PILIQI et confirmés, sont dessinés sur la fiche d'un article d'un établissement « Restauration » (`images-module-05/` N5.1) ; la fiche d'un produit et sa création depuis la ligne d'achat prennent les mêmes champs (`catalogue.md`, « chaque produit et chaque article fabriqué »)")
lever('L32', "la sous-traitance en autoliquidation est une valeur de plus de « Nature de l'opération », dont la liste est dessinée (`images-module-07/` F7.1) ; le document en autoliquidation est dessiné (`images-module-08/` N8.5) et le formulaire « Chantiers » aussi (`images-module-1d/` E8.2) ; le libellé, la condition et le taux viennent des règles")
lever('L61', "l'aperçu de l'écriture des dotations est dessiné (`images-module-11/` N11.9, fenêtre « Valider le travail ») ; un dossier hors « Tenue dans PILIQI » n'a pas de fiches d'immobilisation (`comptabilite-cloture-banque-et-tresorerie.md`, « dans tout autre exercice, aucune fiche ne naît ») : elles ne se dessinent ni ne se codent")
lever('L66', "les comptes d'origine case par case sont dessinés (`images-module-11/` N11.11, qui fait foi pour la liasse du dossier, N17.2 n'en montrant que le résumé) ; aucune règle ne définit de contrôle propre à la liasse : il ne se code pas")
lever('L67', "la plaquette est un seul PDF que PILIQI produit, sans composition (`production-comptable-du-cabinet.md`, QW13-3, décision de Claude, option recommandée, 20/12/2026) : la fenêtre « Composer » et le « Modèle du cabinet » que montre `images-module-17/` N17.3 ne se codent pas ; la remise de la plaquette est dessinée (N17.3)")
# Levées après le dessin du lot W13
lever('L14', "la case « Gérer les fournisseurs de la société » est " + ACC.replace('dessinés', 'dessinée').replace('acceptés', 'acceptée') + " : `images-module-1d/images-module-04-E4.13-101-comptes-portee-et-autorisations-de-societe.html`")
lever('L21', "les lignes de débours et les lignes exonérées sont " + ACC.replace('dessinés', 'dessinées').replace('acceptés', 'acceptées') + " : `images-module-1d/images-module-06-E6.15-creer-facture-debours.html` et `images-module-1d/images-module-06-E6.15-creer-facture-ligne-exoneree.html` ; un devis ne porte pas de débours (`prix-et-tva.md`, QW13-1, décision de Claude, option recommandée, 20/12/2026)")
lever('L48', "la page d'activation du client invité, ses deux étapes et ses états (lien plus valable, adresse déjà prise, cabinet suspendu) sont " + ACC + " : `images-module-13/` N13.5 ; ses textes sont ceux de `cabinets.md` (QW13-5, décision de Claude, option recommandée, 20/12/2026)")
lever('L55', "les modèles d'écritures, les règles d'affectation, le réglage des cycles de révision et les modèles de lettres de mission ne se dessinent ni ne se codent tant que l'éditeur ne les a pas définis (`equipe-du-cabinet.md`, QW13-2, décision de Claude, option recommandée, 20/12/2026) ; le plan standard du cabinet est " + ACC.replace('dessinés', 'dessiné').replace('acceptés', 'accepté') + " : `images-module-16/` N16.7")
lever('L64', "l'écriture d'affectation et de distribution proposée est " + ACC.replace('dessinés', 'dessinée').replace('acceptés', 'acceptée') + " : `images-module-18/` N18.9 ; aucune règle ne demande d'aperçu des écritures de clôture avant la clôture (`comptabilite-cloture-banque-et-tresorerie.md`) : il ne se code pas")
# L09 : X1 corrigée
dans_lot('L09', "la page X1 « Inscription close », dessinée avant S151, se corrige sur une page à part (lot W13) : le code suit S151",
         "la page X1 « Inscription close », dessinée avant S151, est corrigée sur la page à part `images-module-1d/images-module-2-X1-inscription-close.html` (lot W13) : le code suit S151")
open(P, 'w', encoding='utf-8').write(t)
print('ok')
