import sys; sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20p')
from lib import *

DOS = 'images-module-1'
DEP = 'images-module-1/B-equipe.html'
CE = 'comptes-et-equipe.md'
CS = 'connexion-et-securite.md'
F = {}

def base_equipe():
    s = lire(DEP)
    s = nettoyer(s)
    s = fermer_menus(s)
    return preparer_fenetre(s)

# ------------------------------------------------------------------ E015 retirer
def fen_retirer():
    corps = ('<p class="fenetre__texte" id="texte-fenetre">Retirer un compte de son établissement le retire de la société : D. Roux ne se connecte plus.</p>'
        + alerte('attention', 'Toutes ses sessions se ferment aussitôt. Elles ne reviennent pas à sa réintégration : la personne se reconnecte.')
        + alerte('info', 'Son compte garde son rôle, son établissement et tout son historique. Retiré par vous, il ne se réintègre que par vous.'))
    return fenetre('Retirer de la société', 'D. Roux · Vendeur · 91836240', icone('retirer'), 'danger', corps,
        [('Annuler', 'secondaire', ''), ('Retirer de la société', 'principal', icone('retirer', 18))], role='alertdialog', texte_id=True)

def e015():
    s = base_equipe()
    s = titre(s, 'Retirer de la société', 'PILIQI · module 1 · image proposée de la confirmation « Retirer de la société », ouverte depuis le menu « ⋯ » d’un compte de l’équipe.')
    s = avant_fin_app(s, fen_retirer())
    s = bande(s, [
        nouvel('Retirer de la société', 'confirmation ouverte par le geste du menu « ⋯ » de D. Roux, avant le retrait du compte', CE + ' l. 75'),
        ajout('retirer un compte de son établissement le retire de la société ; la personne ne se connecte plus', CE + ' l. 75'),
        ajout('le retrait ferme aussitôt toutes les sessions du compte, qui ne reviennent pas à sa réintégration', CE + ' l. 86'),
        ajout('un compte retiré garde son rôle et son établissement ; retiré par le propriétaire, il ne se réintègre que par lui', CE + ' l. 86 ; ' + CE + ' l. 87'),
        donnees('D. Roux, vendeur de Lyon · Les Halles, identifiant 91836240, comme la liste de l’équipe.')])
    ecrire(DOS, 'N1-retirer-compte-societe-confirmation', s)
    liens('N1-retirer-compte-societe-confirmation', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Retirer de la société', '1:N1-retirer-compte-societe-confirmation-apres')])

def e015_apres():
    s = base_equipe()
    s = titre(s, 'Compte retiré de la société', 'PILIQI · module 1 · image proposée de l’équipe après le retrait de D. Roux.')
    a = article(s, 'D. Roux')
    x = a.group(0)
    x = rep(x, '<article class="carte-membre"', '<article class="carte-membre carte-membre--suspendu"')
    x = rep(x, '<span class="pastille pastille--ok"><span class="pastille__point"></span>Actif</span>', '<span class="pastille pastille--neutre"><span class="pastille__point"></span>Retiré</span>')
    x = rep_re(x, r'\s*<p class="carte-membre__alerte">.*?</p>', '')
    x = rep_re(x, r'<details class="menu-gestes">.*?</details>', '')
    s = s.replace(a.group(0), x)
    s = rep(s, 'Lyon · Les Halles · 3 comptes', 'Lyon · Les Halles · 3 comptes')
    s = rep(s, '<span class="filtre__point filtre__point--attention"></span>À surveiller <span class="filtre__nombre">1</span>', '<span class="filtre__point filtre__point--attention"></span>À surveiller <span class="filtre__nombre">0</span>')
    s = bandeau_ok(s, 'Le compte est retiré : il ne se connecte plus.')
    s = bande(s, [
        nouvel('Équipe après le retrait', 'D. Roux passe à « Retiré », sans mot de passe ni appareil à surveiller, et ne se connecte plus', CE + ' l. 86'),
        ajout('le compte retiré garde son rôle et son établissement ; son empreinte de mot de passe, son secret et ses appareils de confiance sont effacés au retrait, d’où la fin de l’alerte « Mot de passe : encore son identifiant »', CE + ' l. 87 ; emails-audit-fichiers.md l. 122'),
        ajout('message de confirmation du geste : « Le compte est retiré : il ne se connecte plus. »', CE + ' l. 86')])
    ecrire(DOS, 'N1-retirer-compte-societe-confirmation-apres', s)

# ------------------------------------------------------------------ E019 suspendre
def e019():
    s = base_equipe()
    s = titre(s, 'Suspendre un compte', 'PILIQI · module 1 · image proposée de la confirmation « Suspendre », ouverte depuis le menu « ⋯ » d’un compte de l’équipe.')
    corps = ('<p class="fenetre__texte" id="texte-fenetre">D. Roux ne pourra plus se connecter jusqu’à sa réactivation. Toutes ses sessions se ferment aussitôt.</p>'
        + alerte('info', 'Son compte garde son rôle, ses autorisations et tout son historique. Suspendu par vous, il ne se réactive que par vous.'))
    s = avant_fin_app(s, fenetre('Suspendre', 'D. Roux · Vendeur · 91836240', icone('suspendre'), 'attention', corps,
        [('Annuler', 'secondaire', ''), ('Suspendre', 'principal', icone('suspendre', 18))], role='alertdialog', texte_id=True))
    s = bande(s, [
        nouvel('Suspendre un compte', 'confirmation ouverte par le geste « Suspendre » du menu « ⋯ » de D. Roux', CE + ' l. 86'),
        ajout('la suspension ferme aussitôt toutes les sessions du compte, qui ne reviennent pas à sa réactivation', CE + ' l. 86'),
        ajout('un compte suspendu par le propriétaire n’est réactivé que par lui', CE + ' l. 86'),
        donnees('D. Roux, vendeur de Lyon · Les Halles, identifiant 91836240, comme la liste de l’équipe.')])
    ecrire(DOS, 'N1-suspendre-compte-etablissement-confirmation', s)
    liens('N1-suspendre-compte-etablissement-confirmation', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Suspendre', '1:N1-suspendre-compte-etablissement-confirmation-apres')])

def e019_apres():
    s = base_equipe()
    s = titre(s, 'Compte suspendu', 'PILIQI · module 1 · image proposée de l’équipe après la suspension de D. Roux.')
    a = article(s, 'D. Roux'); x = a.group(0)
    x = rep(x, '<article class="carte-membre"', '<article class="carte-membre carte-membre--suspendu"')
    x = rep(x, '<span class="pastille pastille--ok"><span class="pastille__point"></span>Actif</span>', '<span class="pastille pastille--danger"><span class="pastille__point"></span>Suspendu</span>')
    menu = ('<details class="menu-gestes"><summary class="menu-gestes__bouton" aria-label="Autres gestes : D. Roux" aria-haspopup="menu">%s</summary><div class="menu-gestes__liste" role="menu">'
            '<button type="button" class="menu-gestes__geste" role="menuitem">%sRéactiver</button><div class="menu-gestes__separateur" role="separator"></div>'
            '<button type="button" class="menu-gestes__geste menu-gestes__geste--danger" role="menuitem">%sRetirer de la société</button></div></details>') % (
            svg('<path d="M5.5 12h.01M12 12h.01M18.5 12h.01" stroke-width="3.2"/>', 18), icone('reactiver', 18), icone('retirer', 18))
    x = rep_re(x, r'<details class="menu-gestes">.*?</details>', menu)
    s = s.replace(a.group(0), x)
    s = bandeau_ok(s, 'Le compte est suspendu : il ne se connecte plus jusqu’à sa réactivation.')
    s = bande(s, [
        nouvel('Équipe après la suspension', 'D. Roux passe à « Suspendu » ; son menu « ⋯ » ne propose plus que « Réactiver » et « Retirer de la société »', CE + ' l. 86'),
        ajout('le compte suspendu garde son rôle et ses autorisations ; il n’est ni retiré ni réintégré', CE + ' l. 86'),
        ajout('message de confirmation du geste : « Le compte est suspendu : il ne se connecte plus jusqu’à sa réactivation. »', CE + ' l. 86')])
    ecrire(DOS, 'N1-suspendre-compte-etablissement-confirmation-apres', s)
    liens('N1-suspendre-compte-etablissement-confirmation-apres', [('Réactiver', '1:N1-reactiver-compte-suspendu-confirmation'), ('Retirer de la société', '1:N1-retirer-compte-societe-confirmation')])

# ------------------------------------------------------------------ E037 nommer responsable
def e037():
    s = base_equipe()
    s = titre(s, 'Nommer responsable', 'PILIQI · module 1 · image proposée de la confirmation « Nommer responsable », ouverte depuis le menu « ⋯ » d’un vendeur ou d’un observateur.')
    corps = ('<p class="fenetre__texte" id="texte-fenetre">D. Roux devient responsable de Lyon · Les Halles. Il garde son compte, son identifiant et son historique ; seuls son rôle et ses autorisations changent.</p>'
        + alerte('info', 'Un responsable a tous les droits de l’établissement, sans case, sauf le téléchargement des documents par période et les graphiques du tableau de bord, que vous seul lui cochez. Le changement s’inscrit au journal d’audit avec l’ancien et le nouveau rôle.'))
    s = avant_fin_app(s, fenetre('Nommer responsable', 'D. Roux · Vendeur · 91836240', icone('nommer'), 'ok', corps,
        [('Annuler', 'secondaire', ''), ('Nommer responsable', 'principal', icone('nommer', 18))], role='alertdialog', texte_id=True))
    s = bande(s, [
        nouvel('Nommer responsable', 'confirmation ouverte par le geste « Nommer responsable » du menu « ⋯ » de D. Roux', CE + ' l. 76'),
        ajout('un vendeur ou un observateur devient responsable de son établissement ; il garde son compte, son identifiant et son historique', CE + ' l. 76 ; ' + CE + ' l. 77'),
        ajout('le responsable a tous les droits de l’établissement, sans case, sauf deux que le propriétaire seul lui coche', CE + ' l. 50'),
        ajout('le changement de rôle s’inscrit au journal d’audit avec l’ancien et le nouveau rôle', CE + ' l. 85'),
        donnees('D. Roux, vendeur de Lyon · Les Halles, identifiant 91836240, comme la liste de l’équipe.')])
    ecrire(DOS, 'N1-nommer-responsable-vendeur-ou-observateur-confir', s)
    liens('N1-nommer-responsable-vendeur-ou-observateur-confir', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Nommer responsable', '1:N1-nommer-responsable-vendeur-ou-observateur-confir-apres')])

def e037_apres():
    s = base_equipe()
    s = titre(s, 'Responsable nommé', 'PILIQI · module 1 · image proposée de l’équipe après la nomination de D. Roux comme responsable.')
    a = article(s, 'D. Roux'); x = a.group(0)
    x = rep(x, 'avatar--vendeur', 'avatar--responsable')
    x = rep(x, 'etiquette-role--vendeur">Vendeur', 'etiquette-role--responsable">Responsable')
    x = rep_re(x, r'<div class="carte-membre__autorisations">.*?</div>', '<div class="carte-membre__autorisations"><p class="carte-membre__compte"><span>Autorisations</span><b>Tous les droits ici</b></p><p class="carte-membre__en-plus">%sTélécharger les documents</p></div>' % icone('plus', 14))
    # le responsable n'a plus l'entrée « Nommer responsable »
    x = rep_re(x, r'<button type="button" class="menu-gestes__geste" role="menuitem">(?:(?!</button>).)*?Nommer responsable</button>', '')
    s = s.replace(a.group(0), x)
    # ordre : responsables d'abord (par nom)
    a2 = article(s, 'D. Roux').group(0); s = s.replace(a2, '')
    mj = article(s, 'M. Joseph'); s = s.replace(mj.group(0), a2 + mj.group(0))
    s = rep(s, 'Responsables <span class="filtre__nombre">1</span>', 'Responsables <span class="filtre__nombre">2</span>')
    s = rep(s, 'Vendeurs <span class="filtre__nombre">1</span>', 'Vendeurs <span class="filtre__nombre">0</span>')
    s = bandeau_ok(s, 'Le compte est nommé responsable de l’établissement.')
    s = bande(s, [
        nouvel('Équipe après la nomination', 'D. Roux devient responsable : étiquette « Responsable », « Tous les droits ici », rangé avec les responsables', CE + ' l. 50 ; ' + CE + ' l. 76'),
        ajout('son identifiant et son historique ne changent pas ; la nomination s’inscrit au journal d’audit', CE + ' l. 76 ; ' + CE + ' l. 85'),
        ajout('message de confirmation du geste : « Le compte est nommé responsable de l’établissement. »', CE + ' l. 50'),
        ajout('un responsable n’a plus « Nommer responsable » dans son menu « ⋯ »', CE + ' l. 76')])
    ecrire(DOS, 'N1-nommer-responsable-vendeur-ou-observateur-confir-apres', s)

# ------------------------------------------------------------------ E075 créer un compte
def tuile(cle, nom, detail, ic, coche):
    return ('<label class="tuile-choix tuile-choix--%s"><input class="sr" type="radio" name="role"%s><span class="tuile-choix__icone">%s</span><span class="tuile-choix__nom">%s</span>'
            '<span class="tuile-choix__detail">%s</span><span class="tuile-choix__radio" aria-hidden="true"></span></label>') % (cle, ' checked' if coche else '', icone(ic, 20), nom, detail)

def e075():
    s = base_equipe()
    s = titre(s, 'Créer un compte', 'PILIQI · module 1 · image proposée du formulaire « Créer un compte » de l’équipe d’un établissement.')
    corps = ('<p class="fenetre__texte">Le compte ne vaut que pour cet établissement, qu’il ne quitte jamais.</p>'
        '<div class="champ"><label class="champ__libelle" for="champ-nom-compte">Nom complet</label><input class="champ__saisie" id="champ-nom-compte" type="text" value="L. Marchand" autocomplete="off"></div>'
        '<div class="tuiles-choix" role="radiogroup" aria-label="Rôle" style="grid-template-columns:minmax(0,1fr)">'
        + tuile('vendeur', 'Vendeur', 'Vend et encaisse · 17 précochées', 'caddie', True)
        + tuile('observateur', 'Observateur', 'Consulte · 8 précochées', 'oeil', False)
        + tuile('responsable', 'Responsable', 'Tous les droits ici', 'bouclier', False)
        + '</div>'
        + alerte('info', 'PILIQI tire au hasard l’identifiant de 8 chiffres du compte, qui ne change jamais, même quand son rôle change. Son premier mot de passe est cet identifiant, que vous lui remettez en main propre : il n’est jamais envoyé par e-mail. À sa première connexion, depuis un poste reconnu de Lyon · Les Halles, la personne choisit le sien.'))
    s = avant_fin_app(s, fenetre('Créer un compte', 'Lyon · Les Halles', icone('utilisateur-plus'), '', corps,
        [('Annuler', 'secondaire', ''), ('Créer le compte', 'principal', icone('coche', 18))]))
    s = bande(s, [
        nouvel('Créer un compte', 'formulaire ouvert par « Créer un compte » : nom, rôle, et ce que PILIQI donne au compte (identifiant, premier mot de passe)', CE + ' l. 53 ; ' + CS + ' l. 15 ; ' + CS + ' l. 68'),
        ajout('le propriétaire crée les comptes de responsable, de vendeur et d’observateur de l’établissement ; pour un vendeur ou un observateur, le rôle n’est qu’un modèle qui précoche des autorisations', CE + ' l. 49 ; ' + CE + ' l. 53 ; ' + CE + ' l. 55'),
        ajout('l’identifiant de 8 chiffres est tiré au hasard par PILIQI et ne change jamais', CS + ' l. 15'),
        ajout('le premier mot de passe est l’identifiant, remis en main propre, jamais envoyé par e-mail ; la personne choisit le sien à sa première connexion, depuis un poste reconnu', CS + ' l. 68 ; ' + CS + ' l. 70'),
        donnees('le nom « L. Marchand » est inventé ; les nombres de cases précochées (17 et 8) sont ceux de la fenêtre « Rôle et autorisations ».')])
    ecrire(DOS, 'N1-creer-compte-dans-etablissement-role-identifiant', s)
    liens('N1-creer-compte-dans-etablissement-role-identifiant', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Créer le compte', '1:N1-creer-compte-dans-etablissement-role-identifiant-apres'),
        ('Nom complet', 'affichage'), ('Vendeur', 'affichage'), ('Observateur', 'affichage'), ('Responsable', 'affichage')])

def e075_apres():
    s = base_equipe()
    s = titre(s, 'Compte créé', 'PILIQI · module 1 · image proposée de l’équipe après la création du compte de L. Marchand.')
    a = article(s, 'D. Roux'); x = a.group(0)
    y = x.replace('aria-label="D. Roux"', 'aria-label="L. Marchand"').replace('>DR<', '>LM<').replace('>D. Roux<', '>L. Marchand<')
    y = y.replace('Autres gestes : D. Roux', 'Autres gestes : L. Marchand').replace('>91836240<', '>57320486<')
    y = rep(y, 'Dernière connexion le 29/11/2027 à 10:02', 'Jamais connecté')
    assert 'D. Roux' not in y
    s = s.replace(a.group(0), a.group(0) + y)
    s = rep(s, 'Lyon · Les Halles · 3 comptes', 'Lyon · Les Halles · 4 comptes')
    s = rep(s, 'Tout <span class="filtre__nombre">3</span>', 'Tout <span class="filtre__nombre">4</span>')
    s = rep(s, 'Vendeurs <span class="filtre__nombre">1</span>', 'Vendeurs <span class="filtre__nombre">2</span>')
    s = rep(s, 'À surveiller <span class="filtre__nombre">1</span>', 'À surveiller <span class="filtre__nombre">2</span>')
    s = bandeau_ok(s, 'Vendeur L. Marchand créé. Son identifiant est 57320486 ; c’est aussi son premier mot de passe, à lui remettre en main propre.')
    s = bande(s, [
        nouvel('Équipe après la création', 'le compte de L. Marchand est dans la liste, avec son identifiant, « Jamais connecté » et l’alerte « Mot de passe : encore son identifiant »', CS + ' l. 68'),
        ajout('message de confirmation : l’identifiant du compte, qui est aussi son premier mot de passe, à remettre en main propre', CS + ' l. 68 ; ' + CS + ' l. 15'),
        ajout('tant que le mot de passe est encore l’identifiant, le compte se range dans « À surveiller »', CS + ' l. 70'),
        donnees('L. Marchand et son identifiant 57320486 sont inventés.')])
    ecrire(DOS, 'N1-creer-compte-dans-etablissement-role-identifiant-apres', s)
    liens('N1-creer-compte-dans-etablissement-role-identifiant-apres', [('Rôle et autorisations', '1:B-autorisations-vendeur'), ('Nommer responsable', '1:N1-nommer-responsable-vendeur-ou-observateur-confir'), ('Redonner l’accès', '1b:N1.3-equipe-redonner-l-acces'), ('Suspendre', '1:N1-suspendre-compte-etablissement-confirmation'), ('Retirer de la société', '1:N1-retirer-compte-societe-confirmation')])

# ------------------------------------------------------------------ E252 réactiver
def base_occ():
    s = lire('images-module-1/B-autorisations-vendeur-occasion.html')
    s = nettoyer(s); s = fermer_menus(s); s = sans_voile(s)
    return preparer_fenetre(s)

def e252():
    s = base_occ()
    s = titre(s, 'Réactiver un compte', 'PILIQI · module 1 · image proposée de la confirmation « Réactiver », ouverte depuis le menu « ⋯ » d’un compte suspendu.')
    corps = ('<p class="fenetre__texte" id="texte-fenetre">E. Caron pourra de nouveau se connecter. Ses sessions d’avant ne reviennent pas : la personne se reconnecte.</p>'
        + alerte('info', 'Son compte garde son rôle, ses autorisations et tout son historique. Suspendu par vous, il ne se réactive que par vous.'))
    s = avant_fin_app(s, fenetre('Réactiver', 'E. Caron · Observateur · 62905318', icone('reactiver'), 'ok', corps,
        [('Annuler', 'secondaire', ''), ('Réactiver', 'principal', icone('reactiver', 18))], role='alertdialog', texte_id=True))
    s = bande(s, [
        nouvel('Réactiver un compte', 'confirmation ouverte par le geste « Réactiver » du menu « ⋯ » d’un compte suspendu (E. Caron)', CE + ' l. 86'),
        ajout('la réactivation ne rouvre pas les sessions fermées par la suspension : la personne se reconnecte', CE + ' l. 86'),
        ajout('un compte suspendu par le propriétaire n’est réactivé que par lui', CE + ' l. 86'),
        donnees('E. Caron, observateur de Vincennes · Château, identifiant 62905318, comme la liste de l’équipe.')])
    ecrire(DOS, 'N1-reactiver-compte-suspendu-confirmation', s)
    liens('N1-reactiver-compte-suspendu-confirmation', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Réactiver', '1:N1-reactiver-compte-suspendu-confirmation-apres')])

def e252_apres():
    s = base_occ()
    s = titre(s, 'Compte réactivé', 'PILIQI · module 1 · image proposée de l’équipe après la réactivation d’E. Caron.')
    a = article(s, 'E. Caron'); x = a.group(0)
    x = rep(x, 'carte-membre carte-membre--suspendu', 'carte-membre')
    x = rep(x, '<span class="pastille pastille--danger"><span class="pastille__point"></span>Suspendu</span>', '<span class="pastille pastille--ok"><span class="pastille__point"></span>Actif</span>')
    t = article(s, 'T. Girard').group(0)
    menu_t = re.search(r'<details class="menu-gestes">.*?</details>', t, re.S).group(0).replace('T. Girard', 'E. Caron')
    x = rep_re(x, r'<details class="menu-gestes">.*?</details>', menu_t)
    s = s.replace(a.group(0), x)
    s = rep(s, 'À surveiller <span class="filtre__nombre">1</span>', 'À surveiller <span class="filtre__nombre">0</span>')
    s = bandeau_ok(s, 'Le compte est réactivé.')
    s = bande(s, [
        nouvel('Équipe après la réactivation', 'E. Caron repasse à « Actif » ; son menu « ⋯ » retrouve les gestes d’un compte actif ; plus aucun compte à surveiller', CE + ' l. 86'),
        ajout('message de confirmation du geste : « Le compte est réactivé. »', CE + ' l. 86'),
        ajout('la personne se reconnecte : ses sessions d’avant ne reviennent pas', CE + ' l. 86')])
    ecrire(DOS, 'N1-reactiver-compte-suspendu-confirmation-apres', s)
    liens('N1-reactiver-compte-suspendu-confirmation-apres', [('Nommer responsable', '1:N1-nommer-responsable-vendeur-ou-observateur-confir'), ('Redonner l’accès', '1b:N1.3-equipe-redonner-l-acces'), ('Suspendre', '1:N1-suspendre-compte-etablissement-confirmation'), ('Retirer de la société', '1:N1-retirer-compte-societe-confirmation')])

if __name__ == '__main__':
    for f in [e015, e015_apres, e019, e019_apres, e037, e037_apres, e075, e075_apres, e252, e252_apres]:
        f(); print('ok', f.__name__)
