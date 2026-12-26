"""Lignes du plan pour les boutons relevés dans la maquette cliquable : python3 -I travail/boutons_v24.py"""
import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/plan/'
lire=lambda p:open(P+p+'.md',encoding='utf-8').read()
def ecrire(p,t): open(P+p+'.md','w',encoding='utf-8').write(t)
def ligne(p,b,n=0): return [l for l in lire(p).split('\n') if l.startswith('| '+b+' |')][n]
def ajoute(p,l):
    t=lire(p).split('\n')
    if any(x.startswith('| '+l.split('|')[1].strip()+' |') for x in t): return
    i=next(k for k,x in enumerate(t) if x.startswith('| Bouton |'))+2
    while t[i].startswith('| '): i+=1
    t.insert(i,l); ecrire(p,'\n'.join(t))
def copie(p,source,bouton,nouveau,ecrans,n=0,quoi=None):
    c=[x.strip() for x in ligne(source,bouton,n).split('|')]; c[1]=nouveau; c[2]=ecrans
    if quoi: c[3]=quoi
    ajoute(p,'| '+' | '.join(c[1:6])+' |')
def sans(p,*noms):
    t=lire(p)
    if '### Sans effet' not in t: t=re.sub(r'(\n## (?:Tâches|Écrans)\n)',r'\n### Sans effet\n\n\1',t,count=1)
    a,b=t.split('### Sans effet\n',1); i=b.index('\n## '); liste=[x for x in b[:i].split('\n') if x]
    liste+=['- '+n for n in noms if '- '+n not in liste]; ecrire(p,a+'### Sans effet\n\n'+'\n'.join(liste)+'\n'+b[i:])
copie('cabinet/accueil','societe/declaration-ca3','Noter la CA3','Noter la CA3','N14.3')
sans('cabinet/accueil','Inviter un client','Faire vérifier votre inscription à l’Ordre')
for p in ('cabinet/dossiers','cabinet/echanges','commun/cloche','commun/coquille-des-ecrans','commun/menu-du-compte','editeur/maintenances'): sans(p,'Inviter un client')
sans('cabinet/echeancier','Donner mon accord','Poser une question','Indiquer mon crédit de TVA')
sans('cabinet/foyer-fiscal','Rattacher à un autre dossier'); sans('cabinet/honoraires-a-facturer','Ajouter des honoraires','Télécharger le PDF')
copie('cabinet/honoraires-a-facturer','etablissement/avoirs','Envoyer par e-mail','Envoyer par e-mail','WC9',quoi='Envoie la facture au client.')
sans('cabinet/identification-du-client','Inviter un client','Mettre fin au lien')
i='cabinet/inviter-le-client'; sans(i,'Inviter un client','Retirer','Se connecter','Continuer')
copie(i,'cabinet/dossiers','Accepter','Accepter','R13.3, WC12'); copie(i,'cabinet/dossiers','Refuser','Refuser','R13.3, WC12')
copie(i,'societe/cabinet-comptable','Refuser l’invitation','Refuser l’invitation','WC12'); copie(i,'societe/cabinet-comptable','Désigner ce cabinet','Désigner ce cabinet','WC12')
copie(i,'societe/fonctions-et-options','Ajouter « Votre comptable »','Ajouter « Votre comptable »','WC12')
copie(i,'cabinet/dossiers','Accepter','Accepter en ajustant','WC12',quoi='Le propriétaire de la société accepte la demande du cabinet, avec les établissements et les autorisations qu’il choisit : le lien et le dossier naissent.')
sans('cabinet/juridique','Modifier les réglages'); sans('cabinet/mission','Télécharger','Déposer une ancienne lettre papier')
q='cabinet/paie-et-dsn'; copie(q,q,'Envoyer les variables de décembre','Envoyer les variables de décembre par l’échange « Paie »','E18.1')
copie(q,'cabinet/controles','Viser la révision au niveau 3','Viser la révision','R18.1'); copie(q,'cabinet/conseil-et-is','Remettre au client','Remettre au client','R18.1')
sans(q,'Noter la fin de la relation','Composer la plaquette')
v='cabinet/verification'; sans(v,'Télécharger l’export complet','Réactiver','Télécharger le PDF')
copie(v,'societe/donnees-personnelles','Enregistrer mon choix','Enregistrer mon choix','VC6'); copie(v,'societe/abonnement','Réactiver','Réactiver l’abonnement','WC13',quoi='Avec la double authentification, réactive le cabinet le jour même ; refusé tant que son départ est en cours.')
sans('etablissement/clients',*['Modifier '+x for x in ('SAS Atelier Morel','SARL Café Rivoli','SARL Hôtel des Tilleuls','SAS Lebrun Mobile','SAS Maison Ferrand','SAS Mobile Express','SARL Troc Multimédia')])
ajoute('etablissement/clients','| Créer la fiche | WC3 | Crée, dans l’établissement d’un cabinet, la fiche du client d’un dossier au lien en cours, avec son identité légale. | `clients`, `etablissements_facturation_dossier` | cabinets.md:26, cabinets-suite.md:18 |')
sans('etablissement/prix-de-vente','Retirer le palier 1')
for p in ('conditions-generales','cookies-et-traceurs','mentions-legales','politique-de-confidentialite'): sans('site-public/'+p,'Inscrire ma société')
ajoute('societe/abonnement','| Annuler le départ | N24.1 | Annule le départ du cabinet avant sa date d’effet : les liens continuent, et chaque client lié est prévenu. | `abonnements` | cabinets-suite.md:52 |')
sans('societe/associes-et-dividendes','Programmer l’approbation des comptes 2027','Noter une formalité')
copie('societe/cabinet-comptable','societe/cabinet-comptable','Retirer','Retirer Yann G.','N13.2'); sans('societe/cabinet-comptable','Télécharger')
sans('societe/comptabilite','Changer la tenue','Télécharger les écritures de gestion','Télécharger le FEC'); sans('societe/vue-d-ensemble','Répondre','Écrire un message')
