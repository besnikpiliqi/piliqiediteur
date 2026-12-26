import sys; sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20p')
from lib import *

DOS = 'images-module-03'
CH = 'charges-et-tva.md'
CS = 'connexion-et-securite.md'
TV = 'tva-exigible-et-regimes.md'
TT = 'territoires-et-ventes-hors-de-france.md'
NB = '\u202f'


def base(chemin, voile=True):
    s = preparer_fenetre(nettoyer(lire(chemin)))
    if voile and '<div class="voile' in s:
        s = sans_voile(s)
    return s


def bandeau_main(s, texte):
    m = re.search(r'<main[^>]*>', s)
    assert m
    return s[:m.end()] + '<div style="margin:0 0 16px">' + alerte('ok', texte) + '</div>' + s[m.end():]


def modale(titre_, corps, boutons, w='w2'):
    b = ''.join('<button class="fi-btn%s" type="button">%s</button>' % (' gray' if g else '', l) for l, g in boutons)
    return ('<div class="voile voile--centre voile--maquette"><div aria-label="%s" aria-modal="true" class="mod fi-mod %s" role="dialog">'
            '<div class="mh"><h2>%s</h2><button aria-label="Fermer" class="ib" data-a="mclose" type="button"></button></div>'
            '<div class="mb">%s</div><div class="mf">%s</div></div></div>') % (titre_, w, titre_, corps, b)


# ------------------------------------------------------------------ E025 crédit de TVA de départ
E35 = 'images-module-1d/images-module-03-E3.5-menu-de-la-societe-version-des-regles.html'


def e025():
    s = base(E35)
    s = titre(s, 'Indiquer mon crédit de TVA', 'PILIQI · module 3 · image proposée de la fenêtre où le propriétaire indique le crédit de TVA de départ de sa société.')
    corps = ('<p class="fi-desc">Indiquez le crédit de TVA de l’une de vos déclarations déposées, depuis le trimestre d’arrivée (1er trimestre 2027), une fois ce trimestre terminé.</p>'
             '<div class="fi-form"><label class="fi-fld full"><span class="lb">Déclaration</span><span class="fi-in"><select name="declaration">'
             '<option>1er trimestre 2027</option><option>2e trimestre 2027</option><option selected>3e trimestre 2027</option></select></span></label>'
             '<label class="fi-fld full"><span class="lb">Solde de la déclaration (€)</span><span class="fi-in"><input inputmode="decimal" name="solde" type="text" value="-250,00"></span>'
             '<span class="hp">Négatif pour un crédit, 0,00 sans crédit. Un montant positif est refusé.</span></label>'
             '<div class="alerte alerte--info" role="status"><div class="alerte__texte"><p>Votre comptable le vérifiera : il sera « à vérifier par votre comptable ». Si vous changez ce montant, il devra le vérifier de nouveau.</p></div></div></div>')
    s = avant_fin_app(s, modale('Indiquer mon crédit de TVA', corps, [('Enregistrer', False), ('Annuler', True)]))
    s = bande(s, [
        nouvel('Saisie du crédit de TVA de départ par le propriétaire', 'fenêtre ouverte par « Saisir » dans l’« À faire » de N. Lebrun, propriétaire de SAS Lebrun Mobile : la déclaration choisie et son solde', CH + ' l. 106'),
        ajout('la société indique le crédit de l’une de ses déclarations déposées, pour une période de son choix depuis celle de son arrivée, une fois cette période terminée : son solde, négatif pour un crédit, 0 € sans crédit ; un solde positif est refusé', CH + ' l. 106 ; ' + CH + ' l. 107'),
        ajout('saisi par le propriétaire, il est « à vérifier par votre comptable » quand la société en a un ; il repasse à vérifier quand le propriétaire le change', CH + ' l. 114'),
        donnees('SAS Lebrun Mobile, trimestrielle (CA3), arrivée le 12/01/2027 : 1er, 2e et 3e trimestres 2027 terminés ; −250,00 € est un exemple, comme dans la fenêtre du cabinet.')])
    ecrire(DOS, 'N3.5-saisie-ou-modification-credit-tva-depart-societe', s)
    liens('N3.5-saisie-ou-modification-credit-tva-depart-societe', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Enregistrer', '3:N3.5-saisie-ou-modification-credit-tva-depart-societe-apres')])


def e025_apres():
    s = base(E35)
    s = titre(s, 'Crédit de TVA de départ indiqué', 'PILIQI · module 3 · image proposée du tableau de bord de la société après l’indication du crédit de TVA de départ.')
    s = rep_re(s, r'<section class="fi-sec pg-sec-ic"><div class="sh2"><div class="tt"><h3>(?:(?!</h3>).)*? À faire</h3>.*?</section>', '')
    li1 = re.search(r'<li>(?:(?!</li>).)*?Saisir le code du courrier recommandé(?:(?!</li>).)*?</li>', s, re.S).group(0)
    neuf = li1.replace('data-r=\'{"v":"s","t":"verif"}\'', 'data-a="chcredgo"').replace('data-a="go" data-a="chcredgo"', 'data-a="chcredgo"')
    neuf = neuf.replace('Saisir le code du courrier recommandé', 'Votre TVA avant PILIQI : avez-vous un crédit de TVA ?').replace('Validée le 12/01/2027.', 'Crédit indiqué : −250,00 € (3e trimestre 2027), à vérifier par votre comptable.')
    s = rep_re(s, r'<li>(?:(?!</li>).)*?Votre TVA avant PILIQI : avez-vous un crédit de TVA \?(?:(?!</li>).)*?</li>', neuf)
    s = rep_re(s, r'<div class="piliqi-credit__message piliqi-credit__message--warning" data-message-de-la-tva="a_saisir" role="status">.*?</div></div>',
               '<div class="piliqi-credit__message piliqi-credit__message--info" data-message-de-la-tva="a_verifier" role="status"><p class="piliqi-credit__titre">Votre crédit de TVA de départ est à vérifier par votre comptable</p><p>Vous avez indiqué −250,00 € pour votre déclaration du 3e trimestre 2027. Tant que votre comptable ne l’a pas confirmé, la TVA à payer reste une estimation.</p><div class="piliqi-credit__actions"><button class="fi-btn sm" data-a="chcredgo" type="button">Modifier mon crédit de TVA</button></div></div>')
    s = rep(s, '4' + NB + '215,48 €</div><div class="pa"><span class="fi-badge warning">Crédit de TVA de départ à indiquer</span></div>', '3' + NB + '965,48 €</div><div class="pa"><span class="fi-badge info">Crédit de TVA de départ à vérifier</span></div>')
    s = rep(s, 'TVA du trimestre 4' + NB + '215,48 € − crédit reporté 0,00 € (non déclaré).', 'TVA du trimestre 4' + NB + '215,48 € − crédit reporté 250,00 €.')
    s = rep(s, 'estimation avec les charges à valider : 4' + NB + '178,48 € à payer', 'estimation avec les charges à valider : 3' + NB + '928,48 € à payer')
    s = bandeau_main(s, 'Votre crédit de TVA de départ est enregistré : il est à vérifier par votre comptable.')
    s = bande(s, [
        nouvel('Tableau de bord après l’indication du crédit de TVA de départ', 'la ligne « Saisir » a quitté l’« À faire » ; l’étape « Votre TVA avant PILIQI » est faite ; la TVA à payer reprend le crédit reporté de 250,00 €', CH + ' l. 114'),
        ajout('le crédit de départ est le crédit reporté de la période qui suit celle de la déclaration indiquée ; il se montre à qui peut l’indiquer', CH + ' l. 95 ; ' + CH + ' l. 108'),
        donnees('4 215,48 € moins 250,00 € = 3 965,48 € ; 4 178,48 € moins 250,00 € = 3 928,48 € ; l’état « à vérifier par votre comptable » se lit à chaque affichage.')])
    ecrire(DOS, 'N3.5-saisie-ou-modification-credit-tva-depart-societe-apres', s)
    liens('N3.5-saisie-ou-modification-credit-tva-depart-societe-apres', [('Modifier mon crédit de TVA', '3:N3.5-saisie-ou-modification-credit-tva-depart-societe')])


# ------------------------------------------------------------------ E123 TGCA
TG = 'images-module-03/N3.6-tgca-de-saint-martin.html'


def ligne(nom, detail, bulle=''):
    return ('<div class="reglage-ligne"><span class="reglage-ligne__textes"><span class="reglage-ligne__nom">%s%s</span><span class="reglage-ligne__detail">%s</span></span></div>' % (nom, bulle, detail))


def e123():
    s = base(TG)
    s = titre(s, 'Changer le numéro ou l’état de la TGCA', 'PILIQI · module 3 · image proposée de la fenêtre qui change le numéro d’identification TGCA ou l’état de la TGCA d’une société.')
    corps = ('<div class="fenetre__corps"><div class="fenetre__corps-liste">'
             '<div class="champ"><label class="champ__libelle" for="tgca-num">Numéro d’identification TGCA</label>'
             '<input class="champ__saisie" id="tgca-num" name="tgca-num" type="text" value="97 000 0123 456" inputmode="numeric"><p class="champ__aide">Actuel : 97 000 0123 456 · depuis le 01/01/2027.</p></div>'
             '<section class="bloc"><h3 class="bloc__titre">État de la TGCA</h3><div class="lignes-choix">'
             '<label class="choix" for="et-m"><input type="radio" name="et" id="et-m" value="et-m"><span class="choix__marque" aria-hidden="true"></span><span class="choix__corps"><span class="choix__nom">Mensuel</span></span></label>'
             '<label class="choix" for="et-t"><input type="radio" name="et" id="et-t" value="et-t" checked><span class="choix__marque" aria-hidden="true"></span><span class="choix__corps"><span class="choix__nom">Trimestriel</span><span class="choix__detail">Permis quand la TGCA de l’année est inférieure à 2 000 €.</span></span></label></div>'
             '<div class="deux-champs"><div class="champ"><label class="champ__libelle" for="tgca-date">Date d’effet</label><input class="champ__saisie champ__saisie--date" id="tgca-date" name="tgca-date" type="text" value="01/01/2028" inputmode="numeric" aria-describedby="tgca-date-aide"><p class="champ__aide" id="tgca-date-aide">Premier jour d’un mois. Actuel : trimestriel depuis le 01/01/2027.</p></div></div></section>'
             '<div class="confirmation"><div class="confirmation__corps"><div class="champ"><label class="champ__libelle" for="confirmation">Code de votre application d’authentification</label>'
             '<input class="champ__saisie champ__saisie--chiffres" id="confirmation" name="confirmation" type="text" value="" inputmode="numeric" placeholder="000 000" aria-describedby="confirmation-aide"><p class="champ__aide" id="confirmation-aide">Confirmez l’enregistrement avec le code à 6 chiffres, même sur un appareil de confiance.</p></div></div></div>'
             '</div></div>')
    s = avant_fin_app(s, fenetre('Changer le numéro ou l’état', 'TGCA de Saint-Martin · SAS Maison Ferrand · SIREN 007 788 995', icone('document'), '', corps,
        [('Annuler', 'secondaire', ''), ('Enregistrer', 'principal', icone('coche', 18))], role='dialog', large=640))
    s = bande(s, [
        nouvel('Changer le numéro de la TGCA ou son état', 'fenêtre ouverte par « Changer » dans « TGCA de Saint-Martin » par C. Ferrand, propriétaire de SAS Maison Ferrand : le numéro d’identification et l’état mensuel ou trimestriel, avec le code de double authentification', TT + ' l. 32'),
        ajout('l’état de la TGCA est mensuel, ou trimestriel au choix quand la TGCA de l’année est inférieure à 2 000 € ; réglage daté, en ajout seul', TT + ' l. 32'),
        ajout('enregistrer un réglage fiscal commun, la TGCA comprise, demande un code de la double authentification, même sur un appareil de confiance', TV + ' l. 74 ; ' + CS + ' l. 40'),
        donnees('numéro 97 000 0123 456 et état trimestriel depuis le 01/01/2027, comme la fenêtre « TGCA de Saint-Martin » ; la date d’effet 01/01/2028 est un exemple.')])
    ecrire(DOS, 'N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri', s)
    liens('N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Enregistrer', '3:N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri-apres')])


def e123_apres():
    s = base(TG)
    s = titre(s, 'État de la TGCA changé', 'PILIQI · module 3 · image proposée de la fenêtre « TGCA de Saint-Martin » après le changement de l’état de la TGCA.')
    v = lire(TG)
    i = v.find('<div class="voile'); j = v.rfind('</div></div></body></html>')
    fen = nettoyer(v[i:j + len('</div>')])
    fen = rep(fen, '<b>Trimestriel</b> · Depuis le 01/01/2027', '<b>Mensuel</b> · À partir du 01/01/2028 <small>(trimestriel depuis le 01/01/2027)</small>')
    fen = rep(fen, '<div class="fenetre__corps">', '<div class="fenetre__corps">' + alerte('ok', 'L’état de la TGCA est changé : mensuel à partir du 01/01/2028.'))
    s = avant_fin_app(s, fen)
    s = bande(s, [
        nouvel('TGCA de Saint-Martin après le changement d’état', 'la ligne « État de la TGCA » dit « Mensuel » à partir du 01/01/2028 ; l’état d’avant reste lisible', TT + ' l. 32'),
        ajout('l’état de la TGCA est un réglage daté, en ajout seul : le précédent se garde', TT + ' l. 32')])
    ecrire(DOS, 'N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri-apres', s)
    liens('N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri-apres', [('Changer', 'depart')])


# ------------------------------------------------------------------ E184 documents à vérifier, vue du cabinet
E34 = 'images-module-03/E3.4-veille-du-cabinet-versions.html'


def e184():
    s = base(E34)
    s = titre(s, 'Documents à vérifier · cabinet', 'PILIQI · module 3 · image proposée de la liste des documents à vérifier d’une loi rétroactive, vue du cabinet, dans les dossiers que le compte lit.')
    lis = ''.join('<li><span>%s</span><span>%s</span><span>%s</span><span class="num">%s</span></li>' % x for x in
                  [('F-2026-0007', '12/01/2026', 'Montreuil', '126,50 €'), ('F-2026-0011', '30/01/2026', 'Montreuil', '63,25 €'), ('F-2026-0016', '14/02/2026', 'Vincennes', '211,00 €')])
    corps = ('<div class="fenetre__corps">'
             + alerte('attention', 'La loi du 19/02/2026 a changé le taux de certains services de gestion des déchets à 5,5 % à partir du 01/01/2026. 3 documents émis avant sa publication portent l’ancienne valeur.')
             + '<h3 class="carte__titre" style="margin:14px 0 6px"><span class="code13">0633</span> SAS Lebrun Mobile · SIREN 004 459 954</h3>'
             '<ul class="liste-docs" style="--cols:4"><li class="liste-docs__tete"><span>Numéro</span><span>Date</span><span>Établissement</span><span class="num">Montant TTC</span></li>' + lis + '</ul>'
             '<p class="etat-ligne"><span>Rien n’a été recalculé.</span><details class="bulle-i"><summary class="bulle-i__bouton" aria-label="À propos de la vérification">i</summary><div class="bulle-i__texte" role="note">Rien n’a été recalculé. Un avoir et une nouvelle facture corrigent un document, si le client le juge utile.</div></details></p></div>')
    s = avant_fin_app(s, fenetre('Documents à vérifier', 'Cabinet Exemple · vos dossiers', icone('document'), '', corps,
        [('Fermer', 'secondaire', '')], role='dialog', large=700))
    s = css_si_absent(s, '.liste-docs{', '.liste-docs{list-style:none;margin:0;padding:0;display:grid;gap:0}\n.liste-docs li{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;padding:10px 0;border-top:1px solid var(--ring,rgba(0,0,0,.08));font-size:14px}\n.liste-docs__tete{font-weight:600;color:var(--tx2)}\n.liste-docs .num{text-align:right}')
    s = bande(s, [
        nouvel('Documents à vérifier d’une loi rétroactive, vue du cabinet', 'fenêtre ouverte par « Voir les documents à vérifier » sur la version 2026.2 de « Veille et mises à jour », pour Claire D., propriétaire du cabinet', 'developpement.md l. 54'),
        ajout('les documents émis entre la date d’effet d’une loi et sa mise en ligne qui portent la valeur changée se listent pour vérification, sans rien recalculer ; le cabinet ne les lit que dans les dossiers que son compte lit', 'developpement.md l. 54 ; equipe-du-cabinet.md l. 47'),
        donnees('le dossier 0633 SAS Lebrun Mobile et ses trois documents sont ceux de la liste de la société (« Documents à vérifier ») ; le cabinet n’y lit pas le nom du client final de chaque facture.')])
    ecrire(DOS, 'N3.4-documents-verifier-dossier-vue-cabinet', s)
    liens('N3.4-documents-verifier-dossier-vue-cabinet', [('Fermer', 'depart')])


# ------------------------------------------------------------------ E222 « La société », établissement de Corse
CORSE = 'images-module-1d/images-module-03-E3.6-taux-corse.html'
E33 = 'images-module-03/E3.3-la-societe-depuis-debits-type-et-activite.html'


def e222():
    s = nettoyer(lire(CORSE))
    s = titre(s, 'La société · Ajaccio', 'PILIQI · module 3 · image proposée de la page « La société » d’un établissement de Corse, lue par son responsable.')
    s = rep(s, '<button class="ni on" data-a="go" data-r=\'{"v":"m","g":"MTR","t":"produits"}\'>', '<button class="ni" data-a="go" data-r=\'{"v":"m","g":"MTR","t":"produits"}\'>')
    s = rep(s, '<button class="ni" data-a="go" data-r=\'{"v":"m","g":"MTR","t":"societe"}\'>', '<button class="ni on" data-a="go" data-r=\'{"v":"m","g":"MTR","t":"societe"}\'>')
    m = nettoyer(lire(E33))
    main = re.search(r'<main.*?</main>', m, re.S).group(0)
    inner = re.search(r'<main[^>]*>(.*)</main>', main, re.S).group(1)
    s = main_remplace(s, inner)
    s = bande(s, [
        nouvel('La société, vue du responsable d’un établissement de Corse', 'la page « La société » de H. Perrin, responsable de Ajaccio · Cours Napoléon : identité et réglages fiscaux de la société en lecture seule', 'inscription-et-verification.md l. 74'),
        ajout('la page « La société » d’un établissement montre le libellé du type d’activité et, à part, le code d’activité de l’établissement lu au répertoire Sirene, avec son libellé, et ses activités cochées', 'inscription-et-verification.md l. 74'),
        ajout('en lecture seule : seul le propriétaire de la société change l’identité et les réglages fiscaux', 'tva-exigible-et-regimes.md l. 74'),
        donnees('la Corse est dans le territoire de la TVA de la métropole : le régime de TVA se lit comme ailleurs ; MOBILE EXPRESS, son identité, son code d’activité 95.10Y et ses activités sont ceux de la page de Montreuil, pris en exemple pour l’établissement d’Ajaccio.')])
    ecrire(DOS, 'N3.6-societe-etablissement-corse-ajaccio', s)


if __name__ == '__main__':
    for f in (e025, e025_apres, e123, e123_apres, e184, e222):
        f(); print(f.__name__, 'ok')
