import sys; sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20p')
from lib import *
DOS = 'images-module-2'
CS = 'connexion-et-securite.md'
P6 = 'images-module-1d/images-module-2-P6-profil-codes-de-secours.html'
P4 = 'images-module-1d/images-module-2-P4-profil-mot-de-passe.html'
P5 = 'images-module-1d/images-module-2-P5-profil-2fa-activer.html'
P10 = 'images-module-1d/images-module-2-P10-profil-expert-comptable.html'
D5 = 'images-module-1d/images-module-2-D5-2fa-obligatoire.html'

def voile_de(chemin):
    s = lire(chemin)
    i = s.find('<div class="voile')
    j = s.rfind('</div></div></body></html>')
    return s[i:j + len('</div>')]

def sans_marques(s): return nettoyer(s)

# ------------------------------------------------------------------ E172
def e172():
    s = nettoyer(lire(P6)); s = sans_voile(s); s = css_si_absent(s, '.alerte--ok{', CSS_ALERTE_OK)
    s = titre(s, 'Appareil de confiance retiré', 'PILIQI · module 2 · image proposée du profil après le retrait d’un appareil de confiance.')
    m = re.search(r'Appareils de confiance</h2></div><ul class="liste-postes">.*?</ul>', s, re.S)
    assert m
    s = s.replace(m.group(0), 'Appareils de confiance</h2></div><p class="pub-note">Aucun appareil de confiance : le code de la double authentification sera redemandé à la prochaine connexion depuis cet appareil.</p>')
    s = bandeau_ok(s, 'L’appareil de confiance est retiré.')
    s = bande(s, [
        nouvel('Profil après le retrait d’un appareil de confiance', 'la ligne « Ordinateur personnel · Firefox » a disparu de la liste « Appareils de confiance »', CS + ' l. 47'),
        ajout('l’appareil de confiance se retire à tout moment depuis le profil ; le code se redemande ensuite à la connexion depuis cet appareil', CS + ' l. 47'),
        donnees('C. Ferrand, propriétaire de SAS Maison Ferrand, comme les pages du profil ; la page ne garde que « Postes reconnus » en lecture.')])
    ecrire(DOS, 'N2-profil-apres-retrait-appareil-confiance-ligne-di', s)

# ------------------------------------------------------------------ E212 Justificatifs
def e212():
    s = nettoyer(lire(P10))
    s = css_si_absent(s, '.alerte--ok{', CSS_ALERTE_OK)
    s = emprunter_bloc(s, 'images-module-19/N19.4-don-valide-attestation-attendue.html', '.apercu{overflow-x:auto', '.apercu__ligne--grise td{')
    s = titre(s, 'Justificatifs · expert-comptable', 'PILIQI · module 2 · image proposée de l’écran « Justificatifs » de l’expert-comptable déclaré de la société.')
    # menu : « Justificatifs » allumé
    m = re.search(r'<button class="ni" data-a="go" type="button">(?:(?!</button>).)*?<span class="nl">Justificatifs</span></button>', s, re.S)
    assert m
    s = s.replace(m.group(0), m.group(0).replace('class="ni"', 'class="ni on"', 1))
    cols = [('Fichier', 0), ('Dépôt', 0), ('État', 0), ('Télécharger', 0)]
    def etat(t, n): return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>' % (t, n)
    dl = '<a class="bouton bouton--secondaire bouton--petit" href="#">%sTélécharger</a>' % icone('document', 16).replace(P['document'], '<path d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3"/>')
    rows = [('<b>loyer-novembre-2027.pdf</b>', 'Hors d’une demande · déposé par C. Ferrand le 02/11/2027', etat('ok', 'Utilisé'), dl),
            ('<b>electricite-lyon-EL-1127.pdf</b>', 'Hors d’une demande · déposé par C. Ferrand le 03/11/2027', etat('attention', 'Nouveau'), dl),
            ('<b>releve-banque-octobre-2027.pdf</b>', 'Demande de documents du 05/11/2027 · déposé par C. Ferrand le 08/11/2027', etat('ok', 'Utilisé'), dl),
            ('<b>assurance-rhone-AR-4410.pdf</b>', 'Hors d’une demande · déposé par C. Ferrand le 27/11/2027', etat('attention', 'Nouveau'), dl)]
    th = ''.join('<th class="">%s</th>' % c for c, _ in cols)
    tr = ''.join('<tr class="">' + ''.join('<td class="" data-l="%s">%s</td>' % (c, v) for (c, _), v in zip(cols, r)) + '</tr>' for r in rows)
    champs = ('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:12px;max-width:520px">'
              '<div class="champ"><label class="champ__libelle" for="exo">Exercice</label><select class="champ__saisie" id="exo" name="exo"><option selected>Exercice 2027</option><option>Exercice 2026</option></select></div>'
              '<div class="champ"><label class="champ__libelle" for="mois">Mois</label><select class="champ__saisie" id="mois" name="mois"><option selected>novembre 2027</option><option>octobre 2027</option></select></div></div>')
    contenu = ('<div class="page-m1"><header class="entete-page"><div class="entete-page__titres"><div class="entete-page__titre"><h1 class="titre-nu">Justificatifs</h1></div>'
               '<p class="entete-page__sous-titre">SAS Maison Ferrand · les dépôts de la société que vous lisez, mois par mois ; leurs gestes se font depuis « Pièces »</p></div></header>'
               + champs + '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">%sDépôts de novembre 2027</h2></div>' % icone('document', 20)
               + '<div style="overflow-x:auto;max-width:100%%"><div class="apercu"><table class="apercu__table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></div>' % (th, tr)
               + '<p class="pub-note" style="margin-top:12px">Lecture seule : chaque fichier se télécharge en pièce jointe. Pour comptabiliser un dépôt, le joindre ou le classer, ouvrez « Pièces ».</p></section></div>')
    s = main_remplace(s, contenu)
    s = bande(s, [
        nouvel('Justificatifs de l’expert-comptable déclaré', 'la liste en lecture, par mois, des dépôts de la société que S. Marchetti lit, avec leur état « Nouveau » ou « Utilisé »', 'cabinet-hors-des-etablissements.md l. 38'),
        ajout('sa page « Justificatifs » liste les dépôts d’une demande qu’il lit et, sous le partage « justificatifs déposés », ceux faits hors d’une demande ; un dépôt retiré quitte la liste ; chaque fichier se télécharge en pièce jointe', 'cabinet-hors-des-etablissements.md l. 38 ; isolation-cabinets.md l. 28'),
        ajout('lecture seule : leurs gestes se font depuis « Pièces », sans aucun bouton qui écrit ici', 'cabinet-hors-des-etablissements.md l. 38'),
        donnees('quatre dépôts de novembre 2027 de C. Ferrand, propriétaire de SAS Maison Ferrand ; les noms des fichiers sont inventés.')])
    ecrire(DOS, 'N2-ecran-justificatifs-expert-comptable-declare-s-m', s)
    liens('N2-ecran-justificatifs-expert-comptable-declare-s-m', [('Télécharger', 'affichage'), ('Exercice', 'affichage'), ('Mois', 'affichage')])

# ------------------------------------------------------------------ E213 mot de passe
def e213():
    s = nettoyer(lire(P10)); s = preparer_fenetre(s)
    s = titre(s, 'Changer le mot de passe · expert-comptable', 'PILIQI · module 2 · image proposée de la fenêtre « Changer le mot de passe » de l’expert-comptable déclaré.')
    v = nettoyer(voile_de(P4))
    v = rep(v, 'champ__saisie champ__saisie--erreur', 'champ__saisie')
    v = rep(v, ' aria-invalid="true" aria-describedby="actuel-erreur"', '')
    v = rep_re(v, r'<p class="champ__erreur".*?</p>', '')
    v = rep_re(v, r'<div class="alerte alerte--info".*?</p></div></div>', alerte('info', 'Vos autres sessions se ferment à l’enregistrement ; un e-mail d’alerte part à votre adresse professionnelle.'))
    s = avant_fin_app(s, v)
    s = bande(s, [
        nouvel('Changer le mot de passe', 'fenêtre ouverte depuis le profil de S. Marchetti, expert-comptable de la société', CS + ' l. 53'),
        ajout('chacun change lui-même son mot de passe dans son profil, en donnant son mot de passe actuel', CS + ' l. 53'),
        ajout('un e-mail d’alerte de sécurité part à la personne, à son adresse, quand son mot de passe change', CS + ' l. 48'),
        donnees('S. Marchetti, expert-comptable de SAS Maison Ferrand, identifiant 58 204 917 ; les mots de passe tapés sont inventés.')])
    ecrire(DOS, 'N2-fenetre-changer-mot-passe-expert-comptable-decla', s)
    liens('N2-fenetre-changer-mot-passe-expert-comptable-decla', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Changer le mot de passe', '2:N2-fenetre-changer-mot-passe-expert-comptable-decla-apres')])
    # le libellé du bouton dans la fenêtre est aussi celui du bouton de la page : on garde les deux, le second ouvre la page d'après

def e213_apres():
    s = nettoyer(lire(P10)); s = css_si_absent(s, '.alerte--ok{', CSS_ALERTE_OK)
    s = titre(s, 'Mot de passe changé · expert-comptable', 'PILIQI · module 2 · image proposée du profil de l’expert-comptable après le changement de son mot de passe.')
    s = rep(s, 'Modifié le 12/10/2027.', 'Modifié le 03/12/2027.')
    s = bandeau_ok(s, 'Votre mot de passe est changé. Vos autres sessions sont fermées.')
    s = bande(s, [
        nouvel('Profil après le changement de mot de passe', 'la date « Modifié le » passe au 03/12/2027 ; les autres sessions du compte sont fermées', CS + ' l. 53'),
        ajout('un e-mail d’alerte de sécurité part à la personne quand son mot de passe change', CS + ' l. 48'),
        donnees('03/12/2027 est le jour des autres images du profil.')])
    ecrire(DOS, 'N2-fenetre-changer-mot-passe-expert-comptable-decla-apres', s)

# ------------------------------------------------------------------ 2FA fenêtre de mise en service
def fenetre_2fa(compte):
    v = nettoyer(voile_de(P5))
    v = rep(v, 'Compte C. Ferrand', 'Compte %s' % compte)
    v = rep_re(v, r'<div class="alerte alerte--info" role="alert">.*?</p></div></div>', '')
    mdp = ('<div class="champ champ--large"><label class="champ__libelle" for="actuel">%sMot de passe actuel</label>'
           '<div class="champ__rangee"><input class="champ__saisie" id="actuel" name="actuel" type="password" value="••••••••" autocomplete="current-password"></div></div>') % icone('cadenas', 16)
    v = rep(v, '<div class="fenetre__pied">', mdp + '<div class="fenetre__pied">')
    return v

def codes_secours():
    v = nettoyer(voile_de(P6))
    return v

def e214():
    s = nettoyer(lire(P10)); s = preparer_fenetre(s)
    s = titre(s, 'Double authentification · expert-comptable', 'PILIQI · module 2 · image proposée de la fenêtre de mise en service de la double authentification de l’expert-comptable déclaré.')
    s = avant_fin_app(s, fenetre_2fa('S. Marchetti'))
    s = bande(s, [
        nouvel('Mettre en service la double authentification', 'fenêtre ouverte depuis le profil de S. Marchetti, expert-comptable de la société : application, QR code, premier code', CS + ' l. 36'),
        ajout('la mise en service demande le mot de passe actuel, avec le premier code de l’application', CS + ' l. 36'),
        ajout('codes à six chiffres valables 30 secondes (TOTP) ; proposée aux comptes d’une société, hors le propriétaire et les administrateurs, pour qui elle est obligatoire', CS + ' l. 33'),
        donnees('la clé et le QR code sont de démonstration : ils ne relient aucun compte.')])
    ecrire(DOS, 'N2-fenetre-mettre-service-double-authentification-e', s)
    liens('N2-fenetre-mettre-service-double-authentification-e', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Activer', '2:N2-fenetre-mettre-service-double-authentification-e-apres')])

def e214_apres():
    s = nettoyer(lire(P10)); s = preparer_fenetre(s)
    s = titre(s, 'Codes de secours · expert-comptable', 'PILIQI · module 2 · image proposée des dix codes de secours montrés après la mise en service de la double authentification de l’expert-comptable.')
    s = avant_fin_app(s, codes_secours())
    s = bande(s, [
        nouvel('Codes de secours après la mise en service', 'les dix codes de secours, montrés une seule fois, avec « J’ai gardé ces codes en lieu sûr » avant « Terminer »', CS + ' l. 33'),
        ajout('dix codes de secours à usage unique, montrés une seule fois ; un lot n’est en service qu’après « Terminer »', CS + ' l. 33 ; ' + CS + ' l. 37'),
        donnees('les codes sont de démonstration.')])
    ecrire(DOS, 'N2-fenetre-mettre-service-double-authentification-e-apres', s)
    liens('N2-fenetre-mettre-service-double-authentification-e-apres', [('Terminer', '2:P7-profil-2fa-en-service'), ('Fermer', '2:P7-profil-2fa-en-service'), ('Copier', 'affichage'), ('Imprimer', 'affichage'), ('Télécharger', 'affichage'), ('J’ai gardé ces codes en lieu sûr.', 'affichage')])

# ------------------------------------------------------------------ E328 membre du cabinet
def e328():
    s = nettoyer(lire(D5)); s = preparer_fenetre(s)
    s = titre(s, 'Double authentification · membre du cabinet', 'PILIQI · module 2 · image proposée de la fenêtre de mise en service de la double authentification d’un membre du cabinet.')
    s = avant_fin_app(s, fenetre_2fa('L. Garnier'))
    s = bande(s, [
        nouvel('Mise en service de la double authentification d’un membre du cabinet', 'fenêtre ouverte par « Activer la double authentification » à la première connexion de L. Garnier : application, QR code, premier code', CS + ' l. 34'),
        ajout('tout compte d’un cabinet met la double authentification en service à sa première connexion, sur l’écran de mise en service qui passe avant toute autre page', CS + ' l. 34'),
        ajout('la mise en service demande le mot de passe actuel, avec le premier code de l’application', CS + ' l. 36'),
        donnees('la clé et le QR code sont de démonstration : ils ne relient aucun compte.')])
    ecrire(DOS, 'N2-mise-service-double-authentification-membre-cabi', s)
    liens('N2-mise-service-double-authentification-membre-cabi', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Activer', '2:N2-mise-service-double-authentification-membre-cabi-apres')])

def e328_apres():
    s = nettoyer(lire(D5)); s = preparer_fenetre(s)
    s = titre(s, 'Codes de secours · membre du cabinet', 'PILIQI · module 2 · image proposée des dix codes de secours d’un membre du cabinet après la mise en service de la double authentification.')
    s = avant_fin_app(s, codes_secours())
    s = bande(s, [
        nouvel('Codes de secours d’un membre du cabinet', 'les dix codes de secours, montrés une seule fois, après la mise en service ; « Terminer » mène au rappel du secret professionnel', CS + ' l. 35'),
        ajout('juste après la mise en service, le membre d’un cabinet voit une fois le rappel du secret professionnel et de la discrétion', CS + ' l. 35'),
        ajout('dix codes de secours à usage unique, montrés une seule fois ; un lot n’est en service qu’après « Terminer »', CS + ' l. 33 ; ' + CS + ' l. 37'),
        donnees('les codes sont de démonstration.')])
    ecrire(DOS, 'N2-mise-service-double-authentification-membre-cabi-apres', s)
    liens('N2-mise-service-double-authentification-membre-cabi-apres', [('Terminer', '13:Q13.4-rappel-du-secret-professionnel'), ('Fermer', '13:Q13.4-rappel-du-secret-professionnel'), ('Copier', 'affichage'), ('Imprimer', 'affichage'), ('Télécharger', 'affichage'), ('J’ai gardé ces codes en lieu sûr.', 'affichage')])

if __name__ == '__main__':
    for f in [e172, e212, e213, e213_apres, e214, e214_apres, e328, e328_apres]:
        f(); print('ok', f.__name__)
