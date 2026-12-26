import sys; sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20p')
from lib import *

DOS = 'images-module-26b'
F1610 = 'images-module-26b/F16.10-echanges-dossier-non-relie.html'
DOSSIERS = 'images-module-26b/F26.22-R13.3-dossiers-proprietaire.html'
ACCUEIL = 'images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html'
NC2 = 'images-module-1d/NC2-comptes-administration-du-cabinet.html'
CAB = 'cabinets.md'
EQ = 'equipe-du-cabinet.md'


def base(chemin):
    return preparer_fenetre(nettoyer(lire(chemin)))


# ------------------------------------------------------------------ E179 refus de la demande de lien
def e179():
    s = base(F1610)
    s = titre(s, 'Refuser la demande de lien', 'PILIQI · module 16 · image proposée de la confirmation « Refuser la demande de lien », ouverte depuis le dossier du Dr A. K.')
    corps = ('<div class="fenetre__corps">'
             '<p class="fenetre__texte" id="texte-fenetre">Le dossier 0388 reste non lié : rien n’arrive au cabinet depuis l’espace PILIQI du Dr A. K.</p>'
             + alerte('info', 'Le Dr A. K. ne pourra vous demander un lien de nouveau que 7 × 24 heures après ce refus, soit à partir du 10/12/2027.')
             + '</div>')
    s = avant_fin_app(s, fenetre('Refuser la demande de lien', 'Dr A. K., médecin · SIREN 003 344 553 · demande reçue le 01/12/2027', icone('retirer'), 'attention', corps,
        [('Annuler', 'secondaire', ''), ('Refuser la demande', 'principal', icone('fermer', 18))], role='alertdialog', texte_id=True))
    s = bande(s, [
        nouvel('Refus de la demande de lien du Dr A. K.', 'confirmation ouverte par « Refuser » sur le dossier non lié 0388, avant le refus', CAB + ' l. 43'),
        ajout('seul le propriétaire du cabinet refuse une demande reçue', CAB + ' l. 43'),
        ajout('après le refus d’une demande de lien, la même partie ne la renouvelle que 7 × 24 heures plus tard, comptées en instants UTC : la fenêtre dit la date du 10/12/2027', CAB + ' l. 96'),
        donnees('Dr A. K., médecin, SIREN 003 344 553, demande reçue le 01/12/2027, comme l’accueil et la liste des dossiers ; le jour de l’image est le 03/12/2027.')])
    ecrire(DOS, 'N16.10-refus-demande-lien-dr-k', s)
    liens('N16.10-refus-demande-lien-dr-k', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Refuser la demande', '26b:N16.10-refus-demande-lien-dr-k-apres')])


def e179_apres():
    s = base(F1610)
    s = titre(s, 'Demande de lien refusée', 'PILIQI · module 16 · image proposée du dossier du Dr A. K. après le refus de sa demande de lien.')
    s = rep(s, '<span class="pastille pastille--attention"><span class="pastille__point"></span>Demande reçue</span>',
            '<span class="pastille pastille--danger"><span class="pastille__point"></span>Demande refusée</span>')
    s = rep(s, '</svg>Le Dr A. K. demande à relier son espace PILIQI</h2>', '</svg>La demande de lien du Dr A. K. est refusée</h2>')
    s = rep_re(s, r'<div class="carte15"><p>Demande de lien reçue.*?</div></div></section>',
               '<div class="carte15"><p>Demande de lien reçue le 01/12/2027 et refusée le 03/12/2027. Le dossier reste non lié : rien n’arrive au cabinet. Le Dr A. K. pourra vous demander un lien de nouveau à partir du 10/12/2027.</p></div></section>')
    s = bandeau_ok(s, 'La demande de lien est refusée.')
    s = bande(s, [
        nouvel('Dossier du Dr A. K. après le refus de sa demande', 'la pastille passe à « Demande refusée », les gestes « Accepter » et « Refuser » ont disparu, la date du nouveau délai est dite', CAB + ' l. 43'),
        ajout('après le refus d’une demande de lien, une partie ne la renouvelle que 7 × 24 heures plus tard', CAB + ' l. 96'),
        donnees('refus le 03/12/2027, jour de l’image ; 03/12/2027 + 7 jours = 10/12/2027.')])
    ecrire(DOS, 'N16.10-refus-demande-lien-dr-k-apres', s)


# ------------------------------------------------------------------ E180 administration de la société du cabinet, « Comptes »
def e180():
    s = nettoyer(lire(NC2))
    s = titre(s, 'Comptes · administration du cabinet', 'PILIQI · module 26b · image proposée de la page « Comptes » de l’administration de la société du cabinet, que seul son propriétaire ouvre.')
    s = bande(s, [
        nouvel('Administration de la société du cabinet, page « Comptes »', 'la page que « Ouvrir l’administration de la société » ouvre à Claire D., propriétaire : elle ne liste que les membres du cabinet', 'ecrans.md l. 100'),
        ajout('« Comptes » n’y liste que les membres du cabinet, sans autre geste que « Transmettre la propriété » ; leurs comptes se gèrent dans « Membres et équipes », dans l’espace du cabinet', 'ecrans.md l. 100 ; comptes-et-equipe.md l. 72'),
        ajout('le menu est celui du propriétaire d’une société, sans « Cabinet comptable » ni « Mon cabinet », sans « Vérification », « Identité », « Journal d’audit », « Données personnelles », « Abonnement » ni « Assistance de PILIQI »', 'ecrans.md l. 100'),
        donnees('Cabinet Exemple, SIREN 009 900 119, cinq membres du cabinet avec leur identifiant à 8 chiffres, comme la liste « Membres et équipes ».')])
    ecrire(DOS, 'N26.22-administration-societe-cabinet-page-comptes', s)
    liens('N26.22-administration-societe-cabinet-page-comptes', [('Membres et équipes', 'affichage'), ('Transmettre la propriété', '2:T8-transmission-proposer')])


# ------------------------------------------------------------------ E181 retrait d'une invitation
def e181():
    s = base(DOSSIERS)
    s = titre(s, 'Retirer une invitation', 'PILIQI · module 26b · image proposée de la confirmation « Retirer l’invitation », ouverte depuis « Invitations et demandes ».')
    corps = ('<div class="fenetre__corps">'
             '<p class="fenetre__texte" id="texte-fenetre">L’invitation envoyée le 28/11/2027 à SARL Boulangerie des Quais sort de la liste « Invitations envoyées ». Le dossier 0719 reste dans vos dossiers, non lié.</p>'
             + alerte('info', 'Seul le propriétaire du cabinet retire une invitation ou une demande de rattachement envoyée.')
             + '</div>')
    s = avant_fin_app(s, fenetre('Retirer l’invitation', 'SARL Boulangerie des Quais · SIREN 004 981 270', icone('retirer'), 'attention', corps,
        [('Annuler', 'secondaire', ''), ('Retirer l’invitation', 'principal', icone('retirer', 18))], role='alertdialog', texte_id=True))
    s = bande(s, [
        nouvel('Retrait d’une invitation envoyée', 'confirmation ouverte par le premier « Retirer » de « Invitations envoyées », pour SARL Boulangerie des Quais', CAB + ' l. 43'),
        ajout('seul le propriétaire du cabinet retire une invitation ou une demande de rattachement', CAB + ' l. 43'),
        donnees('SARL Boulangerie des Quais, SIREN 004 981 270, envoyée le 28/11/2027, dossier 0719, comme la liste des dossiers ; les deux autres « Retirer » (Garage Dubois et la demande à Cabinet Voisin) ouvriraient la même fenêtre à leur nom.')])
    ecrire(DOS, 'N26.22-retrait-invitation-ou-demande-rattachement-envoy', s)
    liens('N26.22-retrait-invitation-ou-demande-rattachement-envoy', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Retirer l’invitation', '26b:N26.22-retrait-invitation-ou-demande-rattachement-envoy-apres')])


def e181_apres():
    s = base(DOSSIERS)
    s = titre(s, 'Invitation retirée', 'PILIQI · module 26b · image proposée des dossiers et des invitations après le retrait d’une invitation.')
    s = rep(s, '<small>SIREN <span class="nombre-fixe">004 981 270</span><br>Invitation envoyée le 28/11/2027 · expire le 05/12/2027</small>',
            '<small>SIREN <span class="nombre-fixe">004 981 270</span><br>Invitation retirée le 03/12/2027</small>')
    s = rep(s, '<span class="pastille pastille--info"><span class="pastille__point"></span>Invitation envoyée</span>',
            '<span class="pastille pastille--neutre"><span class="pastille__point"></span>Non lié</span>')
    s = rep_re(s, r'<li>(?:(?!</li>).)*?<b>SARL Boulangerie des Quais</b> · jusqu’au(?:(?!</li>).)*?</li>', '')
    s = rep(s, '<button class="filtre">Non liés<span class="filtre__nombre">1</span></button>', '<button class="filtre">Non liés<span class="filtre__nombre">2</span></button>')
    s = rep(s, '<button class="filtre">Invitations envoyées<span class="filtre__nombre">1</span></button>', '<button class="filtre">Invitations envoyées<span class="filtre__nombre">0</span></button>')
    s = bandeau_ok(s, 'L’invitation est retirée.')
    s = bande(s, [
        nouvel('Dossiers après le retrait d’une invitation', 'l’invitation de SARL Boulangerie des Quais a quitté « Invitations envoyées » ; son dossier 0719 passe à « Non lié »', CAB + ' l. 43'),
        donnees('retrait le 03/12/2027, jour de l’image ; les filtres suivent : « Non liés » 2, « Invitations envoyées » 0.')])
    ecrire(DOS, 'N26.22-retrait-invitation-ou-demande-rattachement-envoy-apres', s)


# ------------------------------------------------------------------ E221 noter la date de fin de la relation
def e221():
    s = base(ACCUEIL)
    s = titre(s, 'Noter la date de fin de relation', 'PILIQI · module 26b · image proposée de la fenêtre « Noter la date » de fin de la relation avec un client, ouverte depuis l’« À faire » du propriétaire.')
    champ = ('<div class="champ"><label class="champ__libelle" for="fin-relation">Date de fin de la relation</label>'
             '<input class="champ__saisie" id="fin-relation" name="fin-relation" type="text" inputmode="numeric" value="30/11/2027" autocomplete="off">'
             '<p class="champ__aide">Le lien a pris fin le 30/11/2027 à l’initiative du client.</p></div>')
    corps = ('<div class="fenetre__corps">'
             '<p class="fenetre__texte" id="texte-fenetre">La vigilance du dossier se garde cinq ans après la date que vous notez, puis s’efface.</p>'
             + champ + '</div>')
    s = avant_fin_app(s, fenetre('Noter la date de fin de la relation', 'Café Rivoli · SIREN 009 663 345', icone('document'), '', corps,
        [('Annuler', 'secondaire', ''), ('Noter la date', 'principal', icone('coche', 18))], role='dialog', texte_id=True))
    s = bande(s, [
        nouvel('Noter la date de fin de la relation avec un client', 'fenêtre ouverte par « Noter la date » dans l’« À faire » de Claire D., propriétaire, après la fin du lien avec Café Rivoli', EQ + ' l. 76'),
        ajout('la fin de la relation est la date que le propriétaire ou le signataire note dans le dossier ; la vigilance se garde cinq ans après cette date, puis s’efface', EQ + ' l. 76'),
        ajout('l’« À faire » du propriétaire demande cette date à la fin d’un lien', EQ + ' l. 76'),
        donnees('Café Rivoli, SIREN 009 663 345, lien terminé le 30/11/2027 à l’initiative du client, comme l’« À faire » ; la date proposée est celle de la fin du lien.')])
    ecrire(DOS, 'N26.22-noter-date-fin-relation-avec-client', s)
    liens('N26.22-noter-date-fin-relation-avec-client', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Noter la date', '26b:N26.22-noter-date-fin-relation-avec-client-apres')])


def e221_apres():
    s = base(ACCUEIL)
    s = titre(s, 'Date de fin de relation notée', 'PILIQI · module 26b · image proposée de l’accueil du cabinet après la date de fin de relation notée.')
    s = rep_re(s, r'<li>(?:(?!</li>).)*?<span>Le lien avec <b>Café Rivoli</b>(?:(?!</li>).)*?</li>', '')
    s = rep(s, '<button class="filtre filtre--actif">Tout<span class="filtre__nombre">44</span></button>', '<button class="filtre filtre--actif">Tout<span class="filtre__nombre">43</span></button>')
    s = rep(s, '<button class="filtre">Pour information<span class="filtre__nombre">14</span></button>', '<button class="filtre">Pour information<span class="filtre__nombre">13</span></button>')
    s = rep(s, '<span class="on">Tous les dossiers<small>44</small></span>', '<span class="on">Tous les dossiers<small>43</small></span>')
    s = rep(s, '<span>Café Rivoli<small>1</small></span>', '<span>Café Rivoli<small>0</small></span>')
    s = rep(s, '<span class="chiffre__valeur">44</span><span class="chiffre__detail">8 urgentes</span>', '<span class="chiffre__valeur">43</span><span class="chiffre__detail">8 urgentes</span>')
    s = rep(s, '<span class="verif-compte">44</span>', '<span class="verif-compte">43</span>')
    s = bandeau_ok(s, 'La date de fin de la relation est notée : 30/11/2027.')
    s = bande(s, [
        nouvel('Accueil du cabinet après la date de fin de relation notée', 'la ligne « Le lien avec Café Rivoli a pris fin » a quitté l’« À faire » ; les compteurs baissent d’une ligne', EQ + ' l. 76'),
        ajout('la date notée part de la vigilance : cinq ans après elle, la vigilance du dossier s’efface', EQ + ' l. 76'),
        donnees('« À faire » 44 devient 43, « Pour information » 14 devient 13, « Café Rivoli » 1 devient 0 ; « 8 urgentes » ne change pas.')])
    ecrire(DOS, 'N26.22-noter-date-fin-relation-avec-client-apres', s)


# ------------------------------------------------------------------ E411 revue annuelle de la vigilance
def e411():
    s = base(ACCUEIL)
    s = titre(s, 'Revue de la vigilance', 'PILIQI · module 26b · image proposée de la revue annuelle de la vigilance d’un dossier, ouverte depuis « Mes signatures ».')
    dl = ('<dl class="donnees13"><div><dt>Dossier</dt><dd><span class="code13">0427</span> SAS Atelier Morel</dd></div>'
          '<div><dt>Signataire</dt><dd>Claire D.</dd></div></dl>')
    radios = ('<fieldset class="choix-groupe"><legend class="choix-groupe__legende">Décision</legend>'
              '<label class="choix" for="rv-1"><input type="radio" name="rv" id="rv-1" value="garder" checked><span class="choix__marque" aria-hidden="true"></span><span class="choix__corps"><span class="choix__nom">Garder la mission</span></span></label>'
              '<label class="choix" for="rv-2"><input type="radio" name="rv" id="rv-2" value="ne-pas-garder"><span class="choix__marque" aria-hidden="true"></span><span class="choix__corps"><span class="choix__nom">Ne pas garder la mission</span></span></label></fieldset>')
    corps = ('<div class="fenetre__corps"><div class="fenetre__corps-liste">' + dl + radios
             + '<p class="petit13">Pour une personne politiquement exposée ou un pays listé, garder la mission demande en plus l’accord du responsable du dispositif ou du propriétaire. La date de la prochaine revue se calcule avec le délai que les réglages du cabinet fixent pour le niveau de risque du dossier.</p>'
             + '</div></div>')
    s = avant_fin_app(s, fenetre('Revue de la vigilance', 'Dossier 0427 · SAS Atelier Morel', icone('bouclier'), '', corps,
        [('Annuler', 'secondaire', ''), ('Enregistrer la revue', 'principal', icone('coche', 18))], role='dialog'))
    s = bande(s, [
        nouvel('Revue annuelle de la vigilance d’un dossier', 'fenêtre ouverte par « Ouvrir » sur la ligne « 1 vigilance à revoir » de « Mes signatures », pour le dossier 0427', EQ + ' l. 51'),
        ajout('la vigilance d’un dossier se revoit ; chaque revue date la suivante, selon le délai de revue de son niveau de risque que le cabinet a fixé, sans délai proposé par PILIQI', EQ + ' l. 51'),
        ajout('la revue porte la décision de garder la mission, qui demande l’accord du responsable du dispositif ou du propriétaire pour une personne politiquement exposée ou un pays listé', EQ + ' l. 30'),
        ajout('la vigilance ne se lit que par son signataire, le responsable du dispositif et le propriétaire : Claire D. est les deux', EQ + ' l. 49'),
        donnees('le dossier 0427, « à revoir une fois par an », comme la ligne de « Mes signatures » ; aucun champ de plus que les règles ne demandent.')])
    ecrire(DOS, 'N26.22-revue-annuelle-vigilance-dossier', s)
    liens('N26.22-revue-annuelle-vigilance-dossier', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Enregistrer la revue', '26b:N26.22-revue-annuelle-vigilance-dossier-apres')])


def e411_apres():
    s = base(ACCUEIL)
    s = titre(s, 'Revue de la vigilance enregistrée', 'PILIQI · module 26b · image proposée de l’accueil du cabinet après l’enregistrement d’une revue de vigilance.')
    s = rep_re(s, r'<li>(?:(?!</li>).)*?<span><b>1 vigilance</b> à revoir</span>(?:(?!</li>).)*?</li>', '')
    s = bandeau_ok(s, 'La revue est enregistrée.')
    s = bande(s, [
        nouvel('Accueil du cabinet après la revue de la vigilance', 'la ligne « 1 vigilance à revoir » a quitté « Mes signatures » ; il reste deux lignes', EQ + ' l. 51'),
        ajout('chaque revue date la suivante : une revue passée sa date est « échue » et entre à l’« À faire » du signataire et du responsable du dispositif', EQ + ' l. 51')])
    ecrire(DOS, 'N26.22-revue-annuelle-vigilance-dossier-apres', s)


if __name__ == '__main__':
    for f in (e179, e179_apres, e180, e181, e181_apres, e221, e221_apres, e411, e411_apres):
        f(); print(f.__name__, 'ok')
