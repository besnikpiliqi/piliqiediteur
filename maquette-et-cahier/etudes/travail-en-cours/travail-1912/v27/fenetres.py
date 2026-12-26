"""Six fenêtres à montrer : la page du fond, plus sa fenêtre. Sortie dans v27/essai, hors de la maquette jusqu'à l'accord."""
import re
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-1d/'
OUT='/tmp/claude-0/s/776445562285/scratchpad/v27/essai/'
def svg(p,s=20): return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'%(s,s,p)
PLUS='<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>'; ROLE='<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.6-3.6 3.4-5.5 7-5.5s6.400 1.900 7 5.500"/>'
OTER='<circle cx="12" cy="12" r="9"/><path d="M8 12h8"/>'; CLE='<circle cx="8" cy="15" r="4"/><path d="m11 12 8-8M16 7l2.500 2.500"/>'; OK='<circle cx="12" cy="12" r="9"/><path d="m10 8.500 5 3.500-5 3.500Z"/>'; INFO='<circle cx="12" cy="12" r="9"/><path d="M12 11v5.250M12 7.750h.01" stroke-width="2"/>'; X='<path d="M6 18 18 6M6 6l12 12"/>'
def info(t): return '<div class="alerte alerte--info" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>'%(svg(INFO),t)
def fen(role,ic,titre,sous,corps,bouton,cls='bouton--principal',icls=''):
    return ('<div class="voile voile--centre"><section class="fenetre" role="%s" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete"><span class="fenetre__icone%s">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div><button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div><div class="fenetre__corps" style="display:grid;gap:14px">%s</div><div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton %s" href="#">%s</a></div></section></div>'
        %(role,icls,svg(ic),titre,sous,svg(X),corps,cls,bouton))
def choix(i,l,opts,aide=''):
    return '<div class="champ"><label class="champ__libelle" for="%s">%s</label><select class="champ__saisie" id="%s">%s</select>%s</div>'%(i,l,i,''.join('<option%s>%s</option>'%(' selected' if o[0]=='*' else '',o.lstrip('*')) for o in opts),'<p class="champ__aide">%s</p>'%aide if aide else '')
FOYER='images-module-18-N18.7-foyer-fiscal-equipe'; CLES='images-module-26-N26.21-profil-cles-de-securite'; CPT='images-module-21-E21.2-comptes-suspendus-et-retires'
P=[
('N18.7-fenetre-ajouter-un-membre-au-foyer',FOYER,'Foyer fiscal · ajouter un membre',fen('dialog',PLUS,'Ajouter un membre','Foyer fiscal de J. Masson',
  choix('mb','Membre du cabinet',['*Paul R.','Sarah V.','Marc L.','L. Garnier'])+choix('rl','Rôle dans ce foyer',['*Chef de mission','Collaborateur comptable','Assistant','Consultation'],'Le foyer a déjà un signataire : Claire D.')+info('Ce rôle ne vaut que pour ce foyer fiscal.'),'Ajouter à l’équipe')),
('N18.7-fenetre-changer-le-role-dans-le-foyer',FOYER,'Foyer fiscal · changer un rôle',fen('dialog',ROLE,'Changer le rôle','Inès B. · Foyer fiscal de J. Masson',
  '<p class="fenetre__texte">Rôle aujourd’hui : <b>Collaboratrice comptable</b></p>'+choix('rl','Nouveau rôle',['Chef de mission','Assistante','*Consultation'],'Consultation : lire, sans rien changer.')+info('Ses rôles dans les autres dossiers ne changent pas.'),'Enregistrer le rôle')),
('N18.7-fenetre-retirer-un-membre-du-foyer',FOYER,'Foyer fiscal · retirer un membre',fen('alertdialog',OTER,'Retirer Inès B. ?','Foyer fiscal de J. Masson',
  '<p class="fenetre__texte">Inès B. n’aura plus accès à ce foyer fiscal dès maintenant.</p>'+info('Ses rôles dans les autres dossiers ne changent pas. L’historique du foyer garde ses gestes.'),'Retirer','bouton--danger')),
('N26.21-fenetre-retirer-une-cle-de-securite',CLES,'Votre profil · retirer une clé de sécurité',None),
('E21.2-fenetre-reintegrer-un-compte',CPT,'Comptes · réintégrer un compte',fen('dialog',OK,'Réintégrer B. Lemaire','Vendeur · Paris 11e · Oberkampf',
  '<p class="fenetre__texte">B. Lemaire pourra de nouveau se connecter, avec son rôle et son établissement d’avant.</p>'+info('Son compte reprend une place dans les comptes de votre abonnement.'),'Réintégrer')),
('E21.2-fenetre-reactiver-un-compte',CPT,'Comptes · réactiver un compte',fen('dialog',OK,'Réactiver E. Caron','Observateur · Vincennes · Château',
  '<p class="fenetre__texte">E. Caron pourra de nouveau se connecter. Ses sessions d’avant ne reviennent pas : la personne se reconnecte.</p>'+info('Son compte garde son rôle, ses autorisations et tout son historique.'),'Réactiver')),
]
import sys
base=open(EC+CLES+'.html').read(); i=base.find('Retirer</'); print(re.sub(r'<svg.*?</svg>','',re.sub(r'<[^>]+>',' ',base[i-3000:i+1500]))[-1500:] if '--lire' in sys.argv else '')
CL=fen('alertdialog',CLE,'Retirer cette clé ?','@CLE@','<p class="fenetre__texte">Elle n’ouvrira plus votre espace dès maintenant, et ne revient pas : une clé retirée s’ajoute de nouveau comme une clé neuve.</p>'+info('Pour confirmer, touchez votre autre clé quand votre ordinateur le demande.'),'Retirer la clé','bouton--danger')
for n,b,t,f in P:
    s=open(EC+b+'.html').read(); f=f or CL.replace('@CLE@','Clé du bureau')
    s=re.sub(r'<title>.*?</title>','<title>%s</title>'%t,s,count=1)
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    k=s.rfind('</main></div>'); assert k>0; k+=len('</main></div>')
    s=s[:k]+f+s[k:]
    open(OUT+n+'.html','w').write(s); print(n,len(s))
