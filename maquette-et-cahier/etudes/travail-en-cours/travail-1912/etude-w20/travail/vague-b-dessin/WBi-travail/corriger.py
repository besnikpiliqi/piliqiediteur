import re, sys, json
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
LOT = json.load(open(W + 'lots/WBi.json'))
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
PLACE = {'ajout--bas', 'ajout--retour', 'ajout--menu'}
ETIQ = {'Ajout', 'Correction proposée', 'Nouvel écran', 'Nouveau', 'Changé', 'Retiré'}
TAG = re.compile(r'<[a-zA-Z](?:"[^"]*"|\'[^\']*\'|[^\'">])*>')
ASIDE = re.compile(r'<aside\b[^>]*annotation[^>]*>.*?</aside>', re.S)
SKIP = re.compile(r'<aside\b[^>]*annotation[^>]*>.*?</aside>|<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->', re.S)


def unwrap_menu(s):
    while True:
        m = re.search(r'<div class="ajout ajout--menu ajout--sans-marge" data-etiquette="Ajout">', s)
        if not m:
            return s
        depth, i = 1, m.end()
        for t in re.finditer(r'<(/?)div\b(?:"[^"]*"|\'[^\']*\'|[^\'">])*>', s[m.end():]):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                a, b = m.end() + t.start(), m.end() + t.end()
                s = s[:m.start()] + s[m.end():a] + s[b:]
                break
        else:
            raise SystemExit('div non fermé')


def strip_tag(t):
    g = t.group(0)
    m = re.search(r'\sclass="([^"]*)"', g)
    if m and MAUV & set(m.group(1).split()):
        keep = [c for c in m.group(1).split() if c not in MAUV and c not in PLACE]
        g = g[:m.start()] + (' class="%s"' % ' '.join(keep) if keep else '') + g[m.end():]
    g = re.sub(r'\sdata-etiquette="([^"]*)"', lambda q: '' if q.group(1) in ETIQ else q.group(0), g)
    return g


def strip_marks(s):
    out, last = [], 0
    for m in SKIP.finditer(s):
        out.append(TAG.sub(strip_tag, s[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(TAG.sub(strip_tag, s[last:]))
    return ''.join(out)


def rep(s, old, new, count, where):
    k = s.count(old)
    if count == '+':
        assert k >= 1, (where, old, k)
    else:
        assert k == count, (where, old, k, count)
    return s.replace(old, new)


def bande_li(s, start, new, where):
    """Remplace le <li> de la bande qui contient start par new (contenu du li)."""
    a = ASIDE.search(s)
    band = a.group(0)
    lis = [m for m in re.finditer(r'<li>.*?</li>', band, re.S) if start in m.group(0)]
    assert len(lis) == 1, (where, start, len(lis))
    m = lis[0]
    band = band[:m.start()] + '<li>' + new + '</li>' + band[m.end():]
    return s[:a.start()] + band + s[a.end():]


def bande_rep(s, old, new, count, where):
    a = ASIDE.search(s)
    band = rep(a.group(0), old, new, count, where)
    return s[:a.start()] + band + s[a.end():]


def bande_add(s, ligne):
    a = ASIDE.search(s)
    band = a.group(0)
    assert ligne.startswith('Changé · ')
    li = '<li><b>Changé</b> · ' + ligne[len('Changé · '):] + '</li>'
    assert li not in band
    i = band.rindex('</ul>')
    band = band[:i] + li + band[i:]
    return s[:a.start()] + band + s[a.end():]


M = 'comptabilite.md'
NOUV = '<b class="marque marque--nouveau">Nouvel écran</b> · '


def f_C1(s, w):
    a = s.index('<section class="ecran" id="N5.13-proposer-depuis-le-stock-bas-formule-legere">')
    b = s.index('<section class="ecran" id="N5.13-proposer-depuis-le-stock-bas-vide">')
    s = s[:a] + s[b:]
    return rep(s, 'La section « Stock » de la fiche en modification.', 'La section du stock de la fiche en modification.', 1, w)


def f_C2(s, w):
    return rep(s, 'Il demande la formule Complète et un compte Stripe connecté, et ne se choisit pas à la caisse.',
               'Il est dans le forfait, demande un compte Stripe connecté et ne se choisit pas à la caisse.', 1, w)


def f_C3(s, w):
    s = bande_rep(s, 'là où la formule l’a, depuis la page « TVA »', 'avec « TVA en temps réel », depuis la page « TVA »', 1, w)
    m = re.search(r'Inscrite depuis le 01/04/2027(?:(?!</section>).)*?</section>', s, re.S)
    assert m, w
    i = m.end() - len('</section>')
    return s[:i] + '<p class="phrase-grise">Avec « TVA en temps réel », cette page s’ouvre aussi depuis la page « TVA ».</p>' + s[i:]


def f_C4(s, w):
    s = rep(s, '<p>Votre entreprise n’est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient dans la Complète.</p>',
            '<p>Votre entreprise n’est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient avec « Comptabilité ».</p>', 1, w)
    s = rep(s, '<a class="bouton bouton--principal" href="#">Changer votre formule et vos options</a>',
            '<a class="bouton bouton--principal" href="#">Ajouter cette fonction</a> <a class="bouton bouton--secondaire" href="#">Changer vos fonctions et vos options</a>', 1, w)
    s = bande_li(s, 'page de la comptabilité d’EI Atelier Lemoine', NOUV + 'page de la comptabilité d’EI Atelier Lemoine, sans « Comptabilité », régime réel enregistré pour le 01/01/2028 ; état “réel à venir, sans Comptabilité” (regime-micro-et-reel.md l. 29).', w)
    s = bande_li(s, 'la tenue de l’exercice d’EI Atelier Lemoine, dans l’Essentielle', '<b>Ajout</b> · nouvel écran : la tenue de l’exercice d’EI Atelier Lemoine, sans « Comptabilité », après l’enregistrement du réel simplifié au 01/01/2028 : le message de la règle, « Ajouter cette fonction » et « Changer vos fonctions et vos options » ; chaque exercice est « Tenue hors de PILIQI », sans choix ; à 390 px : une colonne (regime-micro-et-reel.md l. 26 et l. 29 ; comptabilite.md l. 13).', w)
    s = bande_li(s, 'le bloc « Exercice 2027 »', '<b>Retiré</b> · le bloc « Exercice 2027 » (tenue dans PILIQI), les deux boutons « Changer la tenue », « Depuis le 02/12/2027 Choisie par S. Haddad » et le bloc « Mois de l’exercice 2027 » : sans « Comptabilité », la tenue ne se choisit pas et rien ne se fige (comptabilite.md l. 13).', w)
    s = bande_li(s, 'en haut, le bandeau', '<b>Ajout</b> · en haut, le bandeau « Votre entreprise n’est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient avec « Comptabilité ». » avec « Ajouter cette fonction » et « Changer vos fonctions et vos options » ; dans le bloc « Exercice 2028 », « Réel simplifié (BIC) à partir du 01/01/2028 » et la pastille « À venir » ; dessous, « Livre des recettes et registre des achats jusqu’au 31/12/2027 » avec le lien « Livre des recettes » (regime-micro-et-reel.md l. 29 et l. 30).', w)
    s = bande_li(s, 'textes de cet état', '<b>Ajout</b> · textes de cet état : « Votre entreprise n’est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient avec « Comptabilité ». » ; « Ajouter cette fonction » ; « Changer vos fonctions et vos options » ; « Tenue hors de PILIQI » ; « Réel simplifié (BIC) à partir du 01/01/2028 » ; « À venir » ; « Livre des recettes et registre des achats jusqu’au 31/12/2027 » (regime-micro-et-reel.md l. 29 ; comptabilite.md l. 13).', w)
    return s


def f_C5(s, w):
    return bande_rep(s, 'état illustratif dans la Complète (QM217)', 'état illustratif avec « Comptabilité » (QM217)', 1, w)


MSG_OLD = 'Votre entreprise passe au régime réel : la loi lui demande une comptabilité. Dans PILIQI, la Complète la tient avec votre comptable. Choisissez la formule qui vous convient.'
MSG = 'Votre entreprise passe au régime réel : la loi lui demande une comptabilité. Dans PILIQI, « Comptabilité » la tient, et « Votre comptable » la partage avec votre comptable. Ajoutez les fonctions qui vous conviennent.'


def f_C6(s, w):
    s = rep(s, '<p class="carte-afaire__texte">' + MSG_OLD + '</p>', '<p class="carte-afaire__texte">' + MSG + '</p>', 1, w)
    s = rep(s, '<a class="bouton bouton--principal bouton--petit" href="#">Changer votre formule et vos options</a>',
            '<a class="bouton bouton--principal bouton--petit" href="#">Changer vos fonctions et vos options</a>', 1, w)
    s, k = re.subn(r'<title>[^<]*rappel des formules[^<]*</title>', lambda m: m.group(0).replace('rappel des formules', 'rappel des fonctions'), s)
    print('C6 titre', k, re.search(r'<title>[^<]*</title>', s).group(0))
    s = bande_li(s, 'formule Essentielle, régime réel', NOUV + '“À faire” de l’espace de la société d’EI Atelier Lemoine, sans « Comptabilité », régime réel enregistré pour le 01/01/2028 : message « Important » qui rappelle les fonctions ; état “réel à venir, sans Comptabilité” (regime-micro-et-reel.md l. 29).', w)
    s = bande_li(s, 'lu par son propriétaire R. Lemoine', '<b>Ajout</b> · nouvel écran : l’« À faire » de l’espace de la société d’EI Atelier Lemoine, lu par son propriétaire R. Lemoine le lendemain de l’enregistrement du régime réel pour le 01/01/2028 ; le message ne dit aucun montant ; aucune entrée dans la cloche ; à 390 px : une colonne (regime-micro-et-reel.md l. 20, l. 26 et l. 29).', w)
    s = bande_li(s, 'en tête de la liste, l’entrée marquée', '<b>Ajout</b> · en tête de la liste, l’entrée marquée « Important » : « ' + MSG + ' », avec les boutons « Changer vos fonctions et vos options » et « J’ai compris » (regime-micro-et-reel.md l. 29).', w)
    s = bande_li(s, 'le message reste jusqu’au passage', '<b>Ajout</b> · le message reste jusqu’à l’ajout de « Comptabilité » ou jusqu’à ce que le propriétaire choisisse « J’ai compris », ce choix gardé au journal d’audit de la société ; avec « Comptabilité » il ne s’affiche pas : l’écran montre donc la société sans elle (regime-micro-et-reel.md l. 29).', w)
    s = bande_li(s, 'textes de cet état', '<b>Ajout</b> · textes de cet état : « Important » ; « ' + MSG + ' » ; « Changer vos fonctions et vos options » ; « J’ai compris » ; « ATELIER LEMOINE » (regime-micro-et-reel.md l. 29).', w)
    s = bande_li(s, 'message : remarque de l', '<b>Ajout</b> · message : remarque de l’éditeur sur S067-4 ; place, texte et « J’ai compris » : décision de Claude, option recommandée, S067-4 (regime-micro-et-reel.md l. 29).', w)
    a = ASIDE.search(s).group(0)
    s = bande_rep(s, '(comptabilite.md, « Régime micro, alertes » ; comptabilite.md, « Régime réel, avant la date d\'effet »)', '(regime-micro-et-reel.md l. 20 et l. 29)', 1, w)
    return s


def f_C7(s, w):
    s = bande_rep(s, 'comptabilite.md l. 96', 'regime-micro-et-reel.md l. 29', 2, w)
    return bande_rep(s, 'jusqu’au passage à la Complète', 'jusqu’à l’ajout de « Comptabilité »', 1, w)


def f_C8(s, w):
    s = rep(s, 'N11.15 · Passage au réel, rappel des formules', 'N11.15 · Passage au réel, rappel des fonctions', 1, w)
    s = rep(s, 'le message de la règle, « Changer votre formule et vos options », l’exercice 2028', 'le message de la règle, « Ajouter cette fonction » et « Changer vos fonctions et vos options », l’exercice 2028', 1, w)
    s = rep(s, 'N11.15 · Passage au réel — Le rappel des formules dans l’“À faire”.', 'N11.15 · Passage au réel — Le rappel des fonctions dans l’“À faire”.', 1, w)
    s = rep(s, '« À faire » · passage au réel, rappel des formules', '« À faire » · passage au réel, rappel des fonctions', '+', w)
    s = rep(s, '(formule Essentielle), le lendemain', '(sans « Comptabilité »), le lendemain', 1, w)
    s = rep(s, MSG_OLD.replace('', ''), MSG, 1, w)
    s = rep(s, 'avec « Changer votre formule et vos options » et « J’ai compris »', 'avec « Changer vos fonctions et vos options » et « J’ai compris »', 1, w)
    return s


def f_E54(s, w):
    s = bande_rep(s, 'api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16', '+', w)
    s = bande_rep(s, 'achats-et-stock.md l. 117', 'achats-et-stock.md l. 113', '+', w)
    return bande_rep(s, 'abonnements-formules.md l. 36 (le bon de commande est dans chaque formule)', 'abonnements-formules.md l. 20 (le bon de commande est dans le forfait)', 1, w)


ET = 'abonnements-formules.md l. 36 (Étendue et Complète ; SAS Mobile Express est dans la Complète, donnees-fixes-des-images.md l. 188)'
ET2 = 'abonnements-formules.md l. 20 (la remise de fidélité est dans le forfait)'


def f_C12(s, w):
    s = bande_rep(s, 'dans les formules qui l’ont', 'dans le forfait', 1, w)
    s = bande_rep(s, ET, ET2, 1, w)
    return bande_rep(s, 'abonnements-formules.md l. 36', 'abonnements-formules.md l. 20', '+', w)


def f_C13(s, w):
    s = bande_rep(s, ET, ET2, 1, w)
    return s


def f_C14(s, w):
    return bande_rep(s, 'le mode s’offre dans la Complète, compte Stripe connecté, à qui peut créer le lien', 'le mode s’offre, le paiement par lien étant dans le forfait, avec un compte Stripe connecté, à qui peut créer le lien', 1, w)


def f_C15(s, w):
    s = bande_li(s, 'dans la Complète, sans compte Stripe connecté', '<b>Ajout</b> · E6.11 · sans compte Stripe connecté, le mode « Paiement en ligne » se montre grisé, avec la phrase qui dit pourquoi ; le paiement par lien est dans le forfait (integrations-et-paiement-en-ligne.md l. 34, QW17-6 ; abonnements-formules.md l. 26).', w)
    return bande_rep(s, 'la société a la Complète et n’a pas encore connecté son compte Stripe', 'la société n’a pas encore connecté son compte Stripe', 1, w)


def f_C16(s, w):
    s = bande_rep(s, 'là où la formule a la page « TVA »', 'avec « TVA en temps réel »', 1, w)
    m = re.search(r'<a\b(?:"[^"]*"|\'[^\']*\'|[^\'">])*>(?:(?!</a>).)*?Guichet unique \(OSS\)</a>', s, re.S)
    assert m, w
    # la phrase se place après le bloc de boutons qui porte le lien
    k = s.index('</p>', m.end()) + len('</p>')
    return s[:k] + '<p class="phrase-grise" style="margin:10px 0 0">Avec « TVA en temps réel », la page « TVA » mène au guichet unique.</p>' + s[k:]


def f_C17(s, w):
    return rep(s, 'ne sert qu’à connecter le compte de votre société et à y agir pour elle.',
               'ne sert qu’à connecter le compte de votre société, à y agir pour elle et à recevoir, sans aucune donnée du payeur, la commission que Stripe retient pour PILIQI sur chaque paiement.', 1, w)


def f_C18(s, w):
    s = rep(s, '<span class="apercu__raison">En attente de la clôture du 30/11/2027</span>', '<span class="apercu__raison">Échéance le 10/12</span>', 1, w)
    s = bande_li(s, 'Une période dont un jour', '<b class="marque marque--nouveau">Nouveau</b> · <b>N9.6</b> · Une période pas encore partie : « Pas encore transmise · échéance le 10/12 » ; sa transmission se fait d’elle-même et la ligne ne nomme aucun établissement (facture-electronique.md l. 107).', w)
    s = bande_li(s, '« À transmettre » → « Pas encore transmise »', '<b>Changé</b> · « À transmettre » → « Pas encore transmise », en bleu au lieu de l’orange, rien n’étant à faire : la période se transmet d’elle-même ; son échéance du 10/12 se dit sous la pastille (facture-electronique.md l. 101 et l. 107, QW18-1 ; ecrans.md l. 65).', w)
    s = bande_rep(s, 'chaque journée close se dépose à la plateforme avec le régime de TVA daté de la société', 'chaque journée, une fois finie à minuit, se dépose à la plateforme d’après les ventes et les encaissements du jour, avec le régime de TVA daté de la société', 1, w)
    s = bande_rep(s, 'une journée close après la transmission de sa période fait rectifier toute la période', 'une journée corrigée après la transmission de sa période fait rectifier toute la période', 1, w)
    return s


def f_C19(s, w):
    s = rep(s, 'retard, attente de la clôture, détail', 'retard, période pas encore transmise, détail', 1, w)
    s = rep(s, '« E-reporting », en attente de la clôture', '« E-reporting », période pas encore transmise', '+', w)
    s = rep(s, 'Une période dont un jour n’est pas clos : « Pas encore transmise », en bleu, avec « En attente de la clôture du 30/11 dans un établissement. » ; la ligne ne nomme pas l’établissement dont la clôture manque.',
            'Une période pas encore partie : « Pas encore transmise », en bleu, avec « Échéance le 10/12 » ; sa transmission se fait d’elle-même.', 1, w)
    return s


F = {'WBi-C1': f_C1, 'WBi-C2': f_C2, 'WBi-C3': f_C3, 'WBi-C4': f_C4, 'WBi-C5': f_C5, 'WBi-C6': f_C6, 'WBi-C7': f_C7,
     'WBi-C8': f_C8, 'WBi-C9': f_E54, 'WBi-C10': f_E54, 'WBi-C11': f_E54, 'WBi-C12': f_C12, 'WBi-C13': f_C13,
     'WBi-C14': f_C14, 'WBi-C15': f_C15, 'WBi-C16': f_C16, 'WBi-C17': f_C17, 'WBi-C18': f_C18, 'WBi-C19': f_C19}
PB = W + 'travail/vague-b-dessin/'
res = {}
for e in LOT['pages_a_corriger']:
    c = e['chemin'].replace(EC, '')
    src = PB + 'avant/WBi/' + c.replace('/', '__')
    s = open(src, encoding='utf-8').read()
    s = F[e['id']](s, e['id'])
    if e['sorte'] != 'index':
        s = strip_marks(s)
        for l in e['ligne_changee_proposee']:
            s = bande_add(s, l)
    res[EC + c] = s
for p, s in res.items():
    open(p, 'w', encoding='utf-8').write(s)
print('ecrites', len(res))
