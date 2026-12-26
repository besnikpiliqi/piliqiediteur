import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a')
from lib import *
DEP='images-module-1d/images-module-04-E4.13-101-comptes-portee-et-autorisations-de-societe.html'
DOS='images-module-04'
CAS='comptes-et-equipe.md'
P_USER=svg('M15.75 6a3.75 3.75 0 1 1-7.5 0 3.75 3.75 0 0 1 7.5 0ZM4.501 20.118a7.5 7.5 0 0 1 14.998 0A17.933 17.933 0 0 1 12 21.75c-2.676 0-5.216-.584-7.499-1.632Z',22)
P_ATT=svg('M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.008v.008H12v-.008Z',22)
P_CLE=svg('M15.75 5.25a3 3 0 0 1 3 3m3 0a6 6 0 0 1-7.029 5.912c-.563-.097-1.159.026-1.563.43L10.5 17.25H8.25v2.25H6v2.25H2.25v-2.818c0-.597.237-1.17.659-1.591l6.499-6.499c.404-.404.527-1 .43-1.563A6 6 0 1 1 21.75 8.25Z',22)
def tete(titre,sous,ico=P_USER,cls=''):
    return ('<div class="fenetre__tete"><span class="fenetre__icone%s">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div></div>')%(cls,ico,titre,sous)
def alerte(cls,txt,ico=None):
    ic=svg('m11.25 11.25.041-.02a.75.75 0 0 1 1.063.852l-.708 2.836a.75.75 0 0 0 1.063.853l.041-.021M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9-3.75h.008v.008H12V8.25Z',20) if cls=='info' else svg('M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.008v.008H12v-.008Z',20)
    return '<div class="alerte alerte--%s" role="alert">%s<div class="alerte__texte"><p>%s</p></div></div>'%(cls,ic,txt)
def pied(annuler,principal,cls='bouton--principal'):
    return '<div class="fenetre__pied"><button class="bouton bouton--secondaire" type="button">%s</button><button class="bouton %s" type="button">%s</button></div>'%(annuler,cls,principal)
def fenetre(tete_,corps,pied_):
    return '<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre" role="dialog">'+tete_+'<div class="fenetre__corps" style="display:grid;gap:16px;margin-top:22px">'+corps+'</div>'+pied_+'</section></div>'
def construire(nom,titre,voile,bl,main_fn=None):
    s=nouvelle(DEP,titre)
    s=nettoie(s); s=marques(s)
    assert s.find('</main></div>')>0
    if main_fn: s=main_fn(s)
    i=s.find('</main></div>')+len('</main></div>')
    if voile: s=s[:i]+voile+'</div></body></html>'
    else: s=s[:i]+'</div></body></html>'
    s=bande(s,bl)
    return ecrire(DOS,nom,s)

# ---------- E223 changer de rôle
N1='N4.13-changement-role-administrateur-fontaine-fenetre'
def e223():
    corps=(alerte('info','Il garde son compte, son identifiant et son historique ; seuls son rôle et ses autorisations changent.')
      +'<fieldset class="choix-motif"><legend class="champ__libelle">Nouveau rôle</legend>'
       '<label class="choix-motif__option"><input checked name="role" type="radio" value="responsable"><span>Responsable de son établissement</span></label>'
       '<label class="choix-motif__option"><input name="role" type="radio" value="vendeur"><span>Vendeur</span></label>'
       '<label class="choix-motif__option"><input name="role" type="radio" value="observateur"><span>Observateur</span></label></fieldset>'
      +'<div class="champ"><label class="champ__libelle" for="etab-role">Établissement de son identifiant</label>'
       '<select class="champ__saisie" id="etab-role"><option>Paris 11e · Oberkampf</option><option>Montreuil · Croix-de-Chavaux</option><option>Vincennes · Château</option></select>'
       '<p class="champ__aide">Vous le choisissez cette fois parmi les établissements ouverts ; il ne change plus ensuite.</p></div>')
    v=fenetre(tete('Changer de rôle','L. Fontaine · Administrateur'),corps,pied('Annuler','Changer de rôle'))
    bl=[nouveau('Changer de rôle','la fenêtre qui s’ouvre depuis « Changer de rôle » sur la fiche de L. Fontaine, administrateur, vue par le propriétaire (%s l. 76)'%CAS)+'.',
     '<b>Ajout</b> · les passages d’un administrateur vers responsable, vendeur ou observateur : seuls ceux que le propriétaire a le droit de faire (%s l. 77 à l. 79).'%CAS,
     '<b>Ajout</b> · l’établissement de son identifiant, choisi par le propriétaire parmi les établissements ouverts la première fois et définitif ensuite (%s l. 77).'%CAS,
     '<b>Ajout</b> · le rappel : le compte garde son identifiant et son historique, seuls son rôle et ses autorisations changent (%s l. 76).'%CAS]
    construire(N1,'Comptes · changer de rôle',v,bl)
    liens(N1,('Annuler','depart'),('Changer de rôle','depart'))

# ---------- E224 transmettre la propriété
N2='N4.13-transmission-propriete-societe-administrateur-fo'
def e224():
    corps=('<dl class="fi-il" style="--cols:1"><div><dt>Administrateur qui devient propriétaire</dt><dd>L. Fontaine · l.fontaine@mobile-express.example</dd></div></dl>'
      +alerte('info','Un lien part à cette adresse, valable 24 heures. La propriété ne passe que quand L. Fontaine le suit, connecté à son compte, et confirme en redonnant son mot de passe ; jusque-là rien ne change et vous pouvez annuler.')
      +alerte('attention','Vous devenez administrateur, avec toutes les autorisations d’établissement sauf celles de vente et toutes celles de la société. Vous gardez votre identifiant et ne vous connectez plus qu’avec lui. La proposition attend que toutes vos caisses personnelles soient fermées ; chaque « Je vends moi-même ici » se décoche alors.')
      +'<div class="champ champ--large"><label class="champ__libelle" for="mdp-tr">Votre mot de passe</label><div class="champ__rangee"><input class="champ__saisie" id="mdp-tr" name="mdp" type="password" value="••••••••••" autocomplete="current-password"><button type="button" class="champ__oeil" aria-label="Afficher le mot de passe">'+svg('M2.036 12.322a1.012 1.012 0 0 1 0-.639C3.423 7.51 7.36 4.5 12 4.5c4.638 0 8.573 3.007 9.963 7.178.07.207.07.431 0 .639C20.577 16.49 16.64 19.5 12 19.5c-4.638 0-8.573-3.007-9.963-7.178ZM15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z',19)+'</button></div></div>')
    v=fenetre(tete('Transmettre la propriété','SAS Mobile Express',P_CLE),corps,pied('Annuler','Envoyer la proposition'))
    bl=[nouveau('Transmettre la propriété','la fenêtre qui s’ouvre depuis « Transmettre la propriété » sur la fiche de L. Fontaine, administrateur actif ; le propriétaire redonne son mot de passe (%s l. 102 à l. 107)'%CAS)+'.',
     '<b>Ajout</b> · le lien envoyé à l’adresse de l’administrateur, valable 24 heures : la propriété ne passe que quand il le suit et confirme avec son mot de passe, le propriétaire pouvant annuler jusque-là (%s l. 104).'%CAS,
     '<b>Ajout</b> · ce que devient l’ancien propriétaire : administrateur, avec toutes les autorisations d’établissement sauf celles de vente et toutes celles de la société, qui garde son identifiant (%s l. 107).'%CAS,
     '<b>Ajout</b> · la proposition attend que les caisses personnelles du propriétaire soient fermées, chaque « Je vends moi-même ici » se décochant au passage (%s l. 103).'%CAS,
     '<b>Ajout</b> · le champ « Votre mot de passe » : le propriétaire le redonne pour envoyer la proposition (%s l. 102 et l. 106).'%CAS]
    construire(N2,'Comptes · transmettre la propriété',v,bl)
    liens(N2,('Annuler','depart'),('Envoyer la proposition','2:T9-transmission-en-attente'))

# ---------- E225 suspendre
N3='N4.13-suspension-compte-administrateur-fontaine-confir'
def e225():
    corps=alerte('attention','Ses sessions se ferment aussitôt et ne reviennent pas à sa réactivation : la personne se reconnecte. Un compte que vous suspendez n’est réactivé, ni retiré de la société, que par vous.')
    v=fenetre(tete('Suspendre','L. Fontaine',P_ATT,' fenetre__icone--attention'),corps,pied('Annuler','Suspendre'))
    bl=[nouveau('Suspendre un compte','la confirmation qui s’ouvre depuis « Suspendre » sur la fiche de L. Fontaine, administrateur (%s l. 86)'%CAS)+'.',
     '<b>Ajout</b> · la suspension ferme aussitôt toutes les sessions du compte, qui ne reviennent pas à sa réactivation (%s l. 86).'%CAS,
     '<b>Ajout</b> · un compte suspendu par le propriétaire n’est réactivé que par lui, et ne se retire de la société que par lui (%s l. 86).'%CAS]
    construire(N3,'Comptes · suspendre un compte',v,bl)
    liens(N3,('Annuler','depart'),('Suspendre','depart'))

# ---------- E226 retirer
N4='N4.13-retrait-compte-administrateur-fontaine-societe-c'
def e226():
    corps=alerte('attention','Ses sessions se ferment aussitôt et ne reviennent pas à sa réintégration : la personne se reconnecte. Le compte garde son rôle ; seul le propriétaire le réintègre.')
    v=fenetre(tete('Retirer de la société','L. Fontaine',P_ATT,' fenetre__icone--attention'),corps,pied('Annuler','Retirer de la société','bouton--danger'))
    bl=[nouveau('Retirer un compte de la société','la confirmation qui s’ouvre depuis « Retirer de la société » sur la fiche de L. Fontaine, administrateur (%s l. 86 et l. 87)'%CAS)+'.',
     '<b>Ajout</b> · le retrait ferme aussitôt toutes les sessions du compte, qui ne reviennent pas à sa réintégration (%s l. 86).'%CAS,
     '<b>Ajout</b> · un compte retiré garde son rôle ; un compte retiré par le propriétaire n’est réintégré que par lui (%s l. 86 et l. 87).'%CAS]
    construire(N4,'Comptes · retirer un compte de la société',v,bl)
    liens(N4,('Annuler','depart'),('Retirer de la société','depart'))

# ---------- E227 fiche après enregistrement
N5='N4.13-fiche-administrateur-apres-enregistrement-sa-por'
def e227():
    def m(s):
        a=s.find('<main'); b=s.find('</main>')+7
        mm=s[a:b]
        ban='<div class="fi-banner info" role="status"><span class="i">'+svg(ICO_OK,18)+'</span><div>La portée et les autorisations de société de L. Fontaine sont enregistrées.</div></div>'
        k=mm.find('<div class="fi-stack">'); assert k>0
        mm=mm[:k]+ban+mm[k:]
        old='<li>Accès : redonner l’accès aux vendeurs et aux observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son identifiant)</li>'
        assert mm.count(old)==1
        mm=mm.replace(old,old+'<li>Fournisseurs de la société : créer, modifier, archiver et restaurer les fiches des fournisseurs, avec leur compte bancaire et leurs documents ; voir les achats et les avoirs des établissements de sa portée</li>')
        return s[:a]+mm+s[b:]
    bl=[nouveau('Fiche d’un administrateur','la fiche de L. Fontaine après « Enregistrer » dans « Modifier sa portée et ses autorisations de société » : la case « Gérer les fournisseurs de la société » cochée s’y lit (%s l. 37 et l. 95)'%CAS)+'.',
     '<b>Ajout</b> · la ligne « Fournisseurs de la société » dans « Autorisations de société » : créer, modifier, archiver et restaurer les fiches, avec leur compte bancaire et leurs documents, et voir les achats et les avoirs de sa portée (catalogue.md l. 89).',
     '<b>Ajout</b> · le message qui confirme l’enregistrement, la portée « Tous les établissements, présents et futurs » restant lue dans la table (%s l. 37 et l. 95).'%CAS]
    construire(N5,'Comptes · fiche après enregistrement',None,bl,m)
    liens(N5)

if __name__=='__main__':
    e223();e224();e225();e226();e227()
