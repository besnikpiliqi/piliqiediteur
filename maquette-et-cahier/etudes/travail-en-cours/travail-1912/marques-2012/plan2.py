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

W = "`images-module-1d/`"
# L48 : fenêtre « Inviter sur PILIQI » corrigée (W13g-1) et société invitée validée sans courrier (W13g-4)
dans_lot('L48', "- **Relevé des lots (19/12/2026)** : le lien avec un cabinet et l'expert-comptable déclaré n'existent que dans la Complète : garde de L90 ; leur fin par une baisse de formule : L83.",
         "- **Relevé des lots (19/12/2026)** : le lien avec un cabinet et l'expert-comptable déclaré n'existent que dans la Complète : garde de L90 ; leur fin par une baisse de formule : L83. Le lot W13 de l'étude (20/12/2026) a corrigé la fenêtre « Inviter sur PILIQI » (R13.3, R24.1 : le mot de passe redemandé avant l'envoi, les activités nommées comme les règles) et les premières étapes d'une société invitée (N24.11 : validée sans courrier, sans choix de formule, QW13-6), à leur place (`images-module-1d/LISEZMOI-ECH-W13g.md`).")
# L09 : N24.11 d'une société invitée
dans_lot('L09', "- **Relevé des lots (19/12/2026)** : le choix de la formule aux premières étapes (N24.11) écrit la formule de la société par L90 ; L90 se code avant L09, sans attendre Q24.5 (décision de l'éditeur du 19/12/2026, L90 ; écart 1 de 4.3).",
         "- **Relevé des lots (19/12/2026)** : le choix de la formule aux premières étapes (N24.11) écrit la formule de la société par L90 ; L90 se code avant L09, sans attendre Q24.5 (décision de l'éditeur du 19/12/2026, L90 ; écart 1 de 4.3). Une société invitée par son cabinet choisit sa formule sur la page de son invitation (N13.5, L48) : ses premières étapes n'ont pas de choix de formule (`abonnements-formules.md`, QW13-6, décision de Claude, option recommandée, 20/12/2026 ; N24.11 corrigée par le lot W13).")
# L82 : onglets retirés, trop-perçu, paiement en attente, « À faire » sans « Reconnecter »
dans_lot('L82', "sont retirés et ne se codent pas ; des noms de fichiers gardent « branche », l'écran dit « connecté », et le code suit les règles.",
         "sont retirés et ne se codent pas ; des noms de fichiers gardent « branche », l'écran dit « connecté », et le code suit les règles. Le lot W13 de l'étude (20/12/2026) retire des pages N23.8, N23.11 et N23.12 les onglets « Compte », « Notifications » et « Versements » et la rangée « Dernière notification reçue », qu'aucune règle ne demande (`images-module-1d/LISEZMOI-ECH-W13e.md`, `LISEZMOI-ECH-W13f.md`) ; il dessine la fiche d'une facture avec un trop-perçu, remboursé depuis le crédit sans avoir (" + W + " E23.1, `images-module-23-E23.1-fiche-facture-trop-percu.html`, QW13-4), et corrige sur des pages à part le paiement en ligne en attente, payé par carte (`images-module-23-E23.1-fiche-facture-paiement-en-attente.html`), et l'« À faire » du propriétaire dans un établissement, sans « Reconnecter » (`images-module-23-E23.9-a-faire-etablissement-proprietaire.html`) (`LISEZMOI-ECH-W13g.md`).")
# L110 : N10 et N12 corrigées sur des pages à part
dans_lot('L110', "leur texte suit les règles, dont `donnees-personnelles.md` pour la politique de confidentialité (relevé des marques du 19/12/2026, `etudes/releve-des-marques-attend-l-ecran.md`).",
         "leur texte suit les règles, dont `donnees-personnelles.md` pour la politique de confidentialité (relevé des marques du 19/12/2026, `etudes/releve-des-marques-attend-l-ecran.md`). Le lot W13 de l'étude (20/12/2026) corrige N10 et N12 sur des pages à part, pour les traceurs de Stripe de la seule page d'un lien de paiement et pour la plateforme agréée qui reçoit les factures : `images-module-1d/images-module-2b-N12-cookies-et-traceurs.html` et `images-module-1d/images-module-2b-N10-politique-de-confidentialite.html` (`images-module-1d/LISEZMOI-ECH-W13b.md`).")
# 4.8
a48 = "- **Écrans nécessaires que la maquette ne montre pas** : 12 lots portent « Attend l'écran de la maquette » : L14, L21, L28, L30, L32, L45, L48, L55, L61, L64, L66, L67 ; chaque marque dit l'écran qui manque, à dessiner par le lot W13 de l'étude, hors L45, dont les règles manquent aussi. Les autres lots ont leurs écrans dessinés : leur marque est levée, ou réduite à ce qui manque (relevé des marques du 19/12/2026, `etudes/releve-des-marques-attend-l-ecran.md`)."
b48 = "- **Écrans nécessaires que la maquette ne montre pas** : 1 lot porte « Attend l'écran de la maquette » : L45, dont les règles manquent aussi. Les autres lots ont leurs écrans dessinés : leur marque est levée, ou réduite à ce qui manque (relevé des marques du 19/12/2026, `etudes/releve-des-marques-attend-l-ecran.md`) ; le lot W13 de l'étude a dessiné les écrans qui manquaient à L14, L21, L48, L55 et L64, et les marques de L28, L30, L32, L61, L66 et L67 sont levées sans dessin, leurs écrans déjà dessinés ou sans règle (" + REL + ")."
assert t.count(a48) == 1
t = t.replace(a48, b48)
open(P, 'w', encoding='utf-8').write(t)
print('ok')
