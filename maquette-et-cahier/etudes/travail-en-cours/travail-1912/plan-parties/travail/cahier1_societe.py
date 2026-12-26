import re
p='1-cahier-des-charges.md'; L=open(p,encoding='utf-8').read().split('\n'); ko=[]
def ligne(debut,neuf):
    k=[i for i,l in enumerate(L) if l.startswith(debut)]
    if len(k)!=1: ko.append((len(k),debut)); return
    if neuf is None: del L[k[0]]
    else: L[k[0]]=neuf
VU="les pages de la société (« Tenue de l'exercice », « Écritures », « Banque », « TVA », « Rémunérations », « Associés et dividendes »)"
ligne('| Espace société | Les utilisateurs',"| Espace société | Les utilisateurs de la société cliente | Son activité, ses documents et sa comptabilité, lus sur ses propres pages, les mêmes avec ou sans comptable ; « Mon expert-comptable » pour le lien et ce qui est partagé, « Échanges » pour les messages, les demandes et les dépôts (M18) |")
ligne('- **Dossier autonome**',None)
ligne('Deux sortes de dossiers dans l',"Un dossier de l'espace cabinet naît avec le lien d'une société de PILIQI, et de lui seul :")
ligne('- **Dossier lié** :',"- **Dossier lié** : la société a un espace PILIQI et a accepté le lien. Ses documents remontent seuls au cabinet ; les livrables du cabinet apparaissent dans son espace.\n- **Dossier au lien terminé** : le lien a pris fin ; le cabinet lit le dossier selon les règles de 4.3.")
ligne('1. Le cabinet invite la société (SIREN',"1. Le cabinet invite la société (SIREN et e-mail du dirigeant), ou la société invite son cabinet depuis « Mon expert-comptable ».")
ligne('- RG-LI-08 : dossier autonome',None)
ligne("L'espace cabinet ajoute six entrées","L'espace cabinet a son propre menu ; l'espace société a deux pages pour son comptable, « Mon expert-comptable » et « Échanges ».")
i=[k for k,l in enumerate(L) if l.startswith('Espace société, menu « Mon cabinet »')][0]; j=[k for k,l in enumerate(L) if l.startswith('### 4.5')][0]
L[i:j]=["Espace société :","","1. Mon expert-comptable : le comptable, la lettre de mission à signer, les cases, les établissements ouverts et ce qui est partagé, la fin du lien (E-M18-02).","2. Échanges : fils, demandes, questions et dépôts (E-M18-01).","3. Le travail du comptable se lit sur "+VU+", les mêmes avec ou sans comptable.","4. Documents remis : déclarations et accusés, liasse, plaquette, attestations et rapports de mission.",""]
ligne('- Bandeau de dossier en tête',"- Bandeau de dossier en tête : nom de la société, exercice, état du lien (lié ou terminé), utilisateur.")
ligne('| E-M18-01 Mon cabinet, côté société |',"| E-M18-01 Échanges, côté société | 18 | Dans l'application PILIQI de la société : question du cabinet avec réponse directe, pièce demandée, bouton photo. |")
ligne('| « Mon cabinet » côté société |',"| « Mon expert-comptable » et « Échanges » côté société | Le lien, ce qui est partagé, les messages, les demandes et les dépôts ; le travail du comptable se lit sur les pages de la société. La société n'agit que là où on lui demande quelque chose : répondre, déposer, signer, donner son accord, partager sa banque | EF-M18-12, EF-M18-13 |")
ligne('| Dr A. K. | Médecin, BNC |',"| Dr A. K. | Médecin, BNC | Dossier lié ; TVA exonérée ; déclaration 2035 |")
ligne("La société cliente n'a pas d'outil à part","La société cliente n'a pas d'outil à part : elle retrouve le travail du comptable sur ses propres pages, échange avec lui dans « Échanges », et ses documents remontent seuls au cabinet.")
ligne('- E-M18-01 Mon cabinet, côté société',"- E-M18-01 Échanges, côté société : fils, demandes, questions et dépôts ; la lettre de mission à signer.")
ligne('- E-M18-05 Comptabilité, côté société',"- E-M18-05 Comptabilité, côté société : "+VU+", les mêmes avec ou sans comptable ; un document demandé se dépose dans « Échanges ».")
ligne('| EF-M18-04 |',"| EF-M18-04 | Recevoir les questions du cabinet dans « Échanges » et y répondre par texte ou pièce jointe ; notification et relance. | P1 | Le client reçoit les questions du cabinet et y répond. |")
ligne('| EF-M18-11 |',"| EF-M18-11 | Droits côté société : qui voit « Mon expert-comptable » et « Échanges », qui répond, qui signe, qui gère le lien. | P2 | Dans l'entreprise, on choisit qui peut voir, répondre ou signer. |")
ligne('| EF-M18-12 |',"| EF-M18-12 | Lire la comptabilité tenue par le comptable sur les pages de la société, les mêmes avec ou sans comptable : écritures (brouillards compris), banque, lettrage, déclarations en préparation, clôture ; jamais le temps passé, les honoraires, la vigilance, les méthodes ni la révision du cabinet. | P1 | Le client lit sa comptabilité chez lui, à jour. |")
ligne('| EF-M18-13 |',"| EF-M18-13 | Déposer dans « Échanges » un document demandé (ligne de banque en attente, pièce manquante, question, écriture) ; il se rattache seul à la demande, qui passe à « reçu ». | P1 | Le client dépose le document demandé, qui se range seul. |")
ligne('- RG-M18-01 :',"- RG-M18-01 : la société lit sa comptabilité, écritures en brouillard (marquées « en cours ») comprises, sur ses propres pages.")
ligne('- RG-M18-04 :',"- RG-M18-04 : aucun dossier n'existe avant que la société ait accepté le lien.")
ligne('| Dossier autonome | Dossier d',"| Dossier au lien terminé | Dossier dont le lien a pris fin, lu selon les règles de 4.3 |")
t='\n'.join(L); t=t.replace("TVA et « Mon cabinet » sont réservés au propriétaire","TVA, « Mon expert-comptable » et « Échanges » sont réservés au propriétaire")
open(p,'w',encoding='utf-8').write(t); print('introuvables',ko)
for x in re.finditer(r"Mon cabinet|autonome|rejoint l'espace société",t): print(t[:x.start()].count('\n')+1,t[max(0,x.start()-90):x.end()+90].replace('\n',' '))
D='8-reprise-du-code-existant/'
for f,a,z in [('app-filament.md',"le propriétaire n'y vend que là où « Je vends moi-même ici » est cochée","le propriétaire y vend d'office dans chaque établissement de sa société"),
 ('app-domain-facturation.md',"L21 : refuse l'émission au nom du propriétaire hors des établissements où « Je vends moi-même ici » était cochée","L21 : permet l'émission au nom du propriétaire dans chaque établissement de sa société"),
 ('app-domain-facturation.md',"L22 : refuse l'encaissement au nom du propriétaire hors des établissements où « Je vends moi-même ici » était cochée","L22 : permet l'encaissement au nom du propriétaire dans chaque établissement de sa société"),
 ('app-domain-tenancy.md',"L03 : ajoute le contrôle des ventes et encaissements du propriétaire hors des établissements où « Je vends moi-même ici » était cochée (dès L21)","L21 : contrôle qu'aucune vente ni aucun encaissement n'est au nom d'un compte d'un cabinet ou d'un expert-comptable déclaré"),
 ('app-domain-caisse-charges-tableau.md',"L20 : ajoute le changement des activités d'un établissement et de la case « Je vends moi-même ici » (TA)","L20 : ajoute le changement des activités d'un établissement (TA)")]:
    u=open(D+f,encoding='utf-8').read(); assert u.count(a)==1,(f,u.count(a)); open(D+f,'w',encoding='utf-8').write(u.replace(a,z))
