import json, os, re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
P = R + 'maquette/maquette-et-cahier/cahier/5-plan-de-construction.md'
t = open(P, encoding='utf-8').read()
A = {e['lot']: e for e in json.load(open(R + 'audit-attend-ecran/rapport.json', encoding='utf-8'))}
REL = "relevé des marques du 19/12/2026, `etudes/releve-des-marques-attend-l-ecran.md`"

def cites(lot):
    codes = {}
    for el in A[lot]['elements']:
        if el['verdict'] == 'absent':
            continue
        for f in el['fichiers']:
            d = os.path.dirname(f)
            if not d.startswith('images-module'):
                continue
            b = os.path.basename(f).replace('.html', '')
            if b == 'index':
                continue
            m = re.match(r'(images-module-[0-9a-z]+-)?([A-Z]+[0-9]+(?:\.[0-9]+)?)', b)
            c = m.group(2) if m else b
            codes.setdefault(d, [])
            if c not in codes[d]:
                codes[d].append(c)
    return ' ; '.join('`%s/` (%s)' % (d, ', '.join(v)) for d, v in codes.items())

def bloc_bornes(lot):
    i = t.index('#### %s ' % lot)
    j = t.index('\n#### ', i + 5)
    k = t.find('\n### ', i + 5)
    if k != -1 and k < j:
        j = k
    return i, j

def remplacer_dans_lot(lot, old, new):
    global t
    i, j = bloc_bornes(lot)
    b = t[i:j]
    assert b.count(old) == 1, (lot, b.count(old), old[:80])
    t = t[:i] + b.replace(old, new) + t[j:]

def lever(lot, raison):
    m = A[lot]['marque']
    assert m.startswith('« Attend') and m.endswith('».'), (lot, m[-5:])
    remplacer_dans_lot(lot, m[:-1], 'La marque %s est levée le 19/12/2026 : %s (%s)' % (m[:-1], raison, REL))

def reduire(lot, nouvelle, suite):
    m = A[lot]['marque']
    assert m.startswith('« Attend') and m.endswith('».'), (lot, m[-5:])
    remplacer_dans_lot(lot, m[:-1], '%s ; %s (%s)' % (nouvelle, suite, REL))

ACC = "acceptés par l'éditeur (décision du 13/12/2026, aucun refus sur leur page de revue)"
# Levées entières : écrans dessinés
for lot in ['L07', 'L08', 'L10', 'L31', 'L33', 'L37', 'L38', 'L40', 'L50', 'L62', 'L68', 'L74', 'L78', 'L79', 'L80']:
    lever(lot, 'ses écrans sont dessinés et ' + ACC + ' : ' + cites(lot))
lever('L09', "ses écrans sont dessinés et " + ACC + " : " + cites('L09') + " ; la page X1 « Inscription close », dessinée avant S151, se corrige sur une page à part (lot W13) : le code suit S151")
lever('L17', "ses écrans sont dessinés et " + ACC + " : " + cites('L17'))
lever('L24', "ses écrans sont dessinés et " + ACC + " : " + cites('L24'))
lever('L71', "les écrans 222, 095 et 084 sont corrigés selon l'étude de la partie 18 et " + ACC + " : " + cites('L71'))
lever('L110', "les pages légales N9 « Mentions légales », N10 « Politique de confidentialité », N11 « Conditions générales » et N12 « Cookies et traceurs » de `images-module-2b/` sont acceptées par l'éditeur (« oui » à chacune sur la page de revue de la partie 2, le 10/12/2026), et le menu du compte y mène (`images-module-26/` E26.1, E26.2) ; leur texte suit les règles, dont `donnees-personnelles.md` pour la politique de confidentialité")
lever('L36', "086 et 087 sont dessinés (" + cites('L36') + ") ; les comptes de démonstration `jmorel`, `srenaud` et `drak` ne changent pas le code : le panneau de chaque établissement montre ce que ses activités ouvrent, comme pour tout compte")
lever('L53', "la fenêtre « Nouveau dossier » (`images-module-13/` R13.3) remplace l'assistant, depuis l'étude de la partie 13 ; ni modèle de dossier ni choix des exercices à la création : aucune règle ne les demande, ils ne se codent pas (décision de Claude, option recommandée, 19/12/2026)")
lever('L58', "la balance âgée et les propositions de lettrage sont dessinées (" + cites('L58') + ") ; ni acceptation par lot ni refus d'une proposition : la règle ne les demande pas (`comptabilite-cloture-banque-et-tresorerie.md`, « tout autre lettrage est proposé, jamais créé seul »), ils ne se codent pas (décision de Claude, option recommandée, 19/12/2026)")
lever('L63', "la revue analytique (variations) et la supervision (visas) sont dessinées (" + cites('L63') + ") ; ni ratios ni notes au superviseur : aucune règle ne les demande, ils ne se codent pas (décision de Claude, option recommandée, 19/12/2026)")
lever('L69', "le temps, la facturation et « Honoraires à facturer » sont dessinés (" + cites('L69') + ") ; l'établissement du cabinet a les écrans de tout établissement (REF-13), lus selon ses activités")
lever('L73', "le prévisionnel, les simulations, le pilotage et les dossiers (E-M21-01 à E-M21-04) sont hors du premier PILIQI (étude de la partie 18, Q18.6, option recommandée, 13/12/2026 ; `missions-du-cabinet.md`, « Conseil, missions particulières et déclarations complémentaires ») : ni ces écrans, ni leurs exigences, ni la recette R33, ni les tests des simulations et des hypothèses ne se codent ; ce que le lot garde, l'estimation de l'impôt sur les sociétés et les notes de conseil, est dessiné (`images-module-18/` R18.1)")
lever('L75', "les missions d'assurance, l'assistance au contrôle fiscal et la liste des missions (E-M23-01, E-M23-03) sont hors du premier PILIQI (étude de la partie 18, Q18.6, option recommandée, 13/12/2026) et ne se codent pas ; l'attestation particulière se remet comme un livrable de L68, dont la remise est dessinée (`images-module-17/` N17.3)")
lever('L77', "l'échéancier du dossier, ses échéances IFU et 2777 et leurs états « faite » et « sans objet » sont dessinés (" + cites('L77') + ") ; la taxe sur les salaires, l'état récapitulatif et l'enquête statistique des échanges de biens en sont d'autres lignes ; les taxes sur les véhicules ne sont pas dans la règle (`missions-du-cabinet.md`, Q18.6 a) et ne se codent pas")

# Réductions : il reste un écran à dessiner (lot W13)
reduire('L14', "« Attend l'écran de la maquette : la case « Gérer les fournisseurs de la société » dans la fenêtre d'un compte de 101, sous le libellé de la règle (S124) »", "la page « Fournisseurs » de l'espace de la société est dessinée : " + cites('L14'))
reduire('L28', "« Attend l'écran de la maquette : « Livre des recettes » et « Registre des achats » parmi les types de « Télécharger les documents » (TA, partie 7.1) »", "les deux livres sont dessinés : " + cites('L28'))
reduire('L30', "« Attend l'écran de la maquette : deux taux, sur place et à emporter, sur la fiche d'un produit d'un établissement « Restauration » et à sa création depuis la ligne d'achat (TA, partie 7.1) »", "le choix « Sur place / À emporter » et les deux taux d'un article fabriqué sont dessinés : " + cites('L30'))
reduire('L32', "« Attend l'écran de la maquette : la sous-traitance en autoliquidation dans « Créer Facture » et « Créer Devis » d'un établissement « Chantiers » (TA, partie 7.1) »", "« Chantiers », « Nouvelle situation », la retenue de garantie et les mentions sont dessinés : " + cites('L32'))
reduire('L48', "« Attend l'écran de la maquette : page d'activation du client invité, et ses états lien expiré et déjà utilisé (`en-cours/CLIENT-PAS-SUR-PILIQI.md`, point 7) »", "la fenêtre « Inviter sur PILIQI » est dessinée : " + cites('L48'))
reduire('L55', "« Attend l'écran de la maquette : modèles d'écritures du cabinet (`equipe-du-cabinet.md`, méthodes du cabinet) »", "les abonnements d'écritures et l'import d'écritures (E-M04-03, E-M04-04) ne se codent pas : aucune règle ne les demande (décision de Claude, option recommandée, 19/12/2026)")
reduire('L61', "« Attend l'écran de la maquette : immobilisations du dossier du cabinet (client non lié, « Tenue par mon cabinet ») et aperçu de l'écriture des dotations (E-M09-01 à E-M09-03) »", "celles de la société sont dessinées : " + cites('L61'))
reduire('L64', "« Attend l'écran de la maquette : aperçu des écritures de clôture, des à-nouveaux et de l'affectation du résultat (E-M12-01) »", "les étapes de la clôture sont dessinées : " + cites('L64'))
reduire('L66', "« Attend l'écran de la maquette : contrôles de la liasse et comptes d'origine case par case dans le dossier (E-M14-01) »", "la liasse, ses imprimés et son dépôt noté sont dessinés : " + cites('L66'))
reduire('L67', "« Attend l'écran de la maquette : fenêtre « Composer » de la plaquette et son aperçu paginé (E-M15-01, E-M15-02) »", "la plaquette et sa remise sont dessinées : " + cites('L67'))

# Champs « Écrans » périmés
for lot in ['L30', 'L31', 'L32', 'L33']:
    remplacer_dans_lot(lot, ' Aucun n\'est encore dans la maquette.', ' Dessinés depuis : ' + cites(lot) + ' (' + REL + ' ; la marque dit ce qui reste).')
remplacer_dans_lot('L62', '- **Écrans** : dans « Écritures » et « Contrôles ».', "- **Écrans** : dans « Écritures » et « Contrôles » ; la maquette montre les travaux d'inventaire à l'étape 3 de la clôture (`images-module-17/` N17.1), et le code les y met.")

# 3.11 : phrase périmée sur L82
old = "Relevé des lots (19/12/2026) : depuis, les études des parties 23 à 25 ont dessiné les écrans de L82, L83, L84 et L107, que leur « Écrans » cite ; L82 attend encore celui de la connexion du compte Stripe par Stripe Connect."
assert t.count(old) == 1
t = t.replace(old, "Relevé des lots (19/12/2026) : depuis, les études des parties 23 à 25 ont dessiné les écrans de L82, L83, L84 et L107, que leur « Écrans » cite, et les lots W7, W8 et W9 la connexion du compte Stripe par Stripe Connect ; L78, L79 et L80 ont aussi leurs écrans dessinés (" + REL + ").")

# 4.7 : reste à dessiner
old = "Reste à dessiner : les pages légales (L110) ; la connexion du compte Stripe par Stripe Connect et le choix des traceurs de Stripe (L82), et la sortie du micro (L105), sont dessinés par les lots W7, W8 et W9 de l'étude."
assert t.count(old) == 1
t = t.replace(old, "Les pages légales (L110) sont dessinées et acceptées (N9 à N12 de `images-module-2b/`) ; la connexion du compte Stripe par Stripe Connect et le choix des traceurs de Stripe (L82), et la sortie du micro (L105), sont dessinés par les lots W7, W8, W9 et W11 de l'étude.")

# 4.8 : liste des lots qui attendent un écran
i = t.index("- **Écrans nécessaires que la maquette ne montre pas** : 42 lots portent")
j = t.index('\n', i)
RESTE = ['L14', 'L21', 'L28', 'L30', 'L32', 'L45', 'L48', 'L55', 'L61', 'L64', 'L66', 'L67']
nouv = ("- **Écrans nécessaires que la maquette ne montre pas** : %d lots portent « Attend l'écran de la maquette » : %s ; chaque marque dit l'écran qui manque, à dessiner par le lot W13 de l'étude, hors L45, dont les règles manquent aussi. "
        "Les autres lots ont leurs écrans dessinés : leur marque est levée, ou réduite à ce qui manque (%s). "
        "Relevé des lots : L81, retiré, n'attend plus rien ; L82 et L105 n'attendent plus rien, leurs écrans dessinés par les lots W7, W8, W9 et W11 de l'étude ; L84 non plus, ses écrans dessinés par l'étude de la partie 25 et par le lot W10.") % (len(RESTE), ', '.join(RESTE), REL)
t = t[:i] + nouv + t[j:]

open(P, 'w', encoding='utf-8').write(t)

# Vérifications
for lot in A:
    i, j = bloc_bornes(lot)
    b = t[i:j]
    reste = re.findall(r"(?<!La marque )« Attend l'écran", b)
    if lot in RESTE:
        assert reste, lot
    else:
        assert not reste, lot
print('ok', len(t))
