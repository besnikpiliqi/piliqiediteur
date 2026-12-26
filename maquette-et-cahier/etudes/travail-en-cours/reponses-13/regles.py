import sys,re,pathlib
B=pathlib.Path('/home/user/piliqiediteur')
R=B/'.claude/rules'
txt={}
err=[]
def f(p):
    p=(R/p) if not str(p).startswith('/') else pathlib.Path(p)
    if p not in txt: txt[p]=p.read_text(encoding='utf-8')
    return p
def rem(p,a,b,n=1):
    p=f(p); c=txt[p].count(a)
    if c!=n: err.append(f'{p.name}: {c} fois « {a[:90]} »'); return
    txt[p]=txt[p].replace(a,b)
def ligne(p,code,neuf):
    """remplace la ligne entière d'une règle (retrait gardé), ou l'efface si neuf est None"""
    p=f(p); L=txt[p].split('\n'); i=[k for k,l in enumerate(L) if re.match(r'\s*(- )?\['+code+r'\] ',l)]
    if len(i)!=1: err.append(f'{p.name}: {code} trouvé {len(i)} fois'); return
    k=i[0]
    if neuf is None: del L[k]
    else:
        tete=re.match(r'\s*(- )?\['+code+r'\] ',L[k]).group(0); L[k]=tete+neuf
    txt[p]='\n'.join(L)
def ote(p,debut):
    p=f(p); L=txt[p].split('\n'); i=[k for k,l in enumerate(L) if l.startswith(debut)]
    if len(i)!=1: err.append(f'{p.name}: ligne « {debut[:60]} » trouvée {len(i)} fois'); return
    del L[i[0]]; txt[p]='\n'.join(L)
def apres(p,code,neuf):
    p=f(p); L=txt[p].split('\n'); i=[k for k,l in enumerate(L) if re.match(r'\s*(- )?\['+code+r'\] ',l)]
    if len(i)!=1: err.append(f'{p.name}: {code} trouvé {len(i)} fois'); return
    L.insert(i[0]+1,neuf); txt[p]='\n'.join(L)

# --- Graphiques
T='etablissement/tableau-de-bord.md'
rem(T,"les lisent dans les tables de totaux, pour la seule période affichée, jamais en relisant tous les documents","les lisent dans les tables de totaux, jamais en relisant tous les documents")
rem(T,"retirer ou ajouter une carte se fait dans le navigateur, sans appel au serveur ;","retirer ou ajouter une carte se fait dans le navigateur, sans appel au serveur (décision de l'éditeur) ; les meilleurs produits, clients et fournisseurs arrivent déjà classés, pour chaque période du menu et chaque choix du filtre, jamais avec les totaux de tous les autres (décision de Claude) ;")
rem('commun/vitesse-et-tables-de-totaux.md',"ne lit que ses sources, pour la seule période affichée (décision de Claude)","ne lit que ses sources, pour les seules périodes de son menu, en une seule lecture (TDB87) (décision de Claude)")
# --- B1
rem('etablissement/paiements.md',"(part déjà déduite : décision de Claude, option recommandée)","(part déjà déduite : décision de l'éditeur)")
# --- B2
A='societe/abonnement.md'
rem(A,"un débit réussi au-delà du reste dû s'enregistre en entier : l'excédent s'impute sur la prochaine facture de la société, ou l'éditeur le rembourse quand il n'en vient plus (décision de Claude, option recommandée).","un paiement réussi au-delà du reste dû s'enregistre en entier et son excédent se rembourse tout de suite, sans jamais s'imputer sur une autre facture (31,20 € reçus pour 15,60 € dus : 15,60 € remboursés) (décision de l'éditeur) : d'office chez Stripe pour un prélèvement ou une carte, par un virement de l'éditeur, qu'un opérateur note, pour un virement reçu ; « Factures de PILIQI » montre les deux mouvements (décision de Claude).")
E='commun/espace-de-l-editeur.md'
rem(E,"Un seul opérateur suffit pour noter un virement reçu,","Un seul opérateur suffit pour noter un virement reçu ou celui qui rend l'excédent d'un paiement (ABO61),")
rem(E,"remboursement d'un crédit,","remboursement du crédit d'un avoir,")
rem('editeur/abonnements.md',"ou excédent d'une facture payée en trop, imputé ou remboursé ;","imputé ou remboursé, ou excédent d'un paiement, toujours remboursé ;")
rem('editeur/abonnements.md',"Prépare le remboursement d’un crédit de la société ;","Prépare le remboursement du crédit d’un avoir ;")
# --- B3
H='cabinet/honoraires-a-facturer.md'
ligne(H,'PRO41',"Prix TTC des honoraires : la lettre de mission et « Ajouter des honoraires » écrivent leurs prix TTC, taux horaire compris ; chaque ligne que propose « Honoraires à facturer » est d'une seule unité, au PU TTC de ce prix (le forfait de la période, la provision, le travail en plus, l'honoraire complémentaire ou, au temps passé, les heures × le taux horaire de la lettre, arrondis une fois au centime le plus proche, un demi-centime exact au centime supérieur, sa désignation disant les heures et le taux), puis elle se calcule comme toute vente, depuis son TTC (voir « Prix et TVA des ventes ») : deux forfaits de 25,00 € font une facture de 50,00 € TTC (décision de l'éditeur ; temps passé : décision de Claude, option recommandée).")
rem('commun/dossiers-du-cabinet.md',"les honoraires, en montants hors taxe (forfait,","les honoraires, en prix TTC (décision de l'éditeur) (forfait,")
# --- C1
rem(H,'  - "database/migrations/*_create_repartitions_provisions_table.php"\n','')
ote(H,"| Noter la répartition |"); ote(H,"| Envoyer par e-mail | WC9"); ote(H,"| WC9 |"); ote(H,"- « Répartir la provision »"); ote(H,"- `repartitions_provisions`")
ligne(H,'PRO42',"Fin du lien et honoraires (une seule dernière facture, puis plus rien : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : après la fin du lien, le cabinet émet une seule dernière facture d'honoraires pour le dossier, pour le travail d'avant la fin ; elle se fait depuis « Honoraires à facturer », avec les lignes choisies parmi celles à facturer, à préciser ou mises de côté, ou se tape, chaque ligne étant d'une période commencée au plus tard le jour de la fin ; un brouillon d'avant la fin s'émet comme dernière facture ou se supprime ; elle déduit d'office les provisions non imputées du dossier dans son établissement, au plus de son montant, et part, se note payée et se relance comme toute facture ; à son émission, les lignes qu'elle ne reprend pas passent « Close », et aucune facture, aucun acompte, aucune provision ni aucune ligne ne naît ni ne s'émet plus pour le dossier : « La dernière facture de ce client est déjà émise. » ; annulée en entier par un avoir, elle se refait, comme toute facture ; ce qui reste d'une provision se rend au client par un avoir d'acompte (voir « Prix et TVA des ventes », « Acomptes »), dont le crédit, comme tout crédit du client, s'impute sur ses factures encore dues ou se rembourse, le remboursement noté (voir « Paiements et avoirs, demandes répétées ») ; le reste dû d'une facture d'acompte impayée s'annule par un avoir d'acompte ; tant qu'il reste une provision, une facture d'acompte impayée ou un crédit, l'« À faire » du propriétaire du cabinet dit « [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. » ; les factures déjà émises restent corrigeables par avoir, payables et relançables ; quand le lien prend fin par le départ ou la révocation du cabinet, sa société est en lecture seule : tant qu'elle l'est, rien ne s'émet ni ne se note, aucune entrée de l'« À faire » ne se lit et ce qui reste se règle hors de PILIQI (voir « Cabinets d'expertise comptable, suite », « Départ d'un cabinet ») ; de même, tant qu'un établissement du cabinet est fermé, ce qui y reste sort de l'« À faire », sans jamais être noté réglé, et y revient à sa réouverture.")
rem(H,"Un cabinet qui prélève ses honoraires le fait hors de PILIQI, par sa banque : PILIQI note le paiement reçu au mode « prélèvement » (voir « Paiements et avoirs, demandes répétées ») ;","Un cabinet se fait payer ses honoraires par sa banque, hors de PILIQI, ou par le lien de paiement de son propre compte Stripe (décision de l'éditeur) : PILIQI note un prélèvement de sa banque au mode « prélèvement » (voir « Paiements et avoirs, demandes répétées ») ;")
C='commun/cabinets-et-liens.regles-2.md'
rem(C,"ne naît pour un client hors de PILIQI (décision de l'éditeur).","ne naît pour un client hors de PILIQI ; après la fin d'un lien, une seule dernière facture (voir « Production comptable du cabinet », « Fin du lien et honoraires ») (décision de l'éditeur).")
rem(C,"son dossier au lien terminé, sa fiche et ses factures déjà émises (voir","son dossier au lien terminé, sa fiche, ses factures déjà émises et sa dernière facture (voir")
rem(C,"à la fin du lien, un brouillon de facture du dossier ne s'émet plus et se supprime seulement (décision de Claude, option recommandée).","après la fin du lien, la garde ne laisse naître et s'émettre que la dernière facture du dossier (dernière facture : décision de l'éditeur ; le reste : décision de Claude, option recommandée).")
rem(C,"demandent la lettre signée des deux côtés dans PILIQI (décision de Claude, option recommandée, QW30-10).","demandent la lettre signée des deux côtés dans PILIQI (décision de l'éditeur).")
rem(C,"sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de la part rendue ; sur un crédit, son imputation et son remboursement noté ; tant que cet établissement","sur une provision non imputée, l'avoir d'acompte ; sur un crédit, son imputation et son remboursement noté ; et la dernière facture du dossier ; tant que cet établissement")
rem(C,"toute garde qui lit que le cabinet est actif ou que sa société est en lecture seule, déclencheur de la répartition compris, lit cette date ; ce qui reste alors se règle hors de PILIQI, sans note de répartition ni « À faire »","toute garde qui lit que le cabinet est actif ou que sa société est en lecture seule lit cette date ; ce qui reste alors se règle hors de PILIQI, sans dernière facture ni « À faire »")
rem(C,"émission refusée après la fin du lien d'un brouillon fait pendant le lien, qui se supprime seulement ;","après la fin du lien, une seule dernière facture permise, née alors ou d'un brouillon fait pendant le lien, la seconde refusée avec son message, une facture d'acompte, un reçu d'acompte et une ligne d'une période commencée le lendemain de la fin refusés, celle du jour de la fin permise, la dernière facture annulée en entier par un avoir refaite une fois, celle annulée en partie jamais ;")
ligne(C,'CBS61',"la provision non imputée à la fin du lien : déduite de la dernière facture, au plus de son montant, le reste rendu par un avoir d'acompte ; provision rendue en entier sans dernière facture ; facture d'acompte impayée annulée par un avoir d'acompte, et acompte payé en partie dont seule la part encaissée se déduit ou se rend, après l'avoir de son reste dû ; crédit imputé ou remboursé ; « À faire » fermé quand il ne reste rien, ouvert tant qu'il reste un centime, sans ce qui reste dans un établissement du cabinet fermé, qui y revient à sa réouverture ;")
rem(C,"la note de la répartition sur un dossier au lien déjà terminé,","la dernière facture d'un dossier au lien déjà terminé,")
rem(C,"avec une provision non imputée, sans note ni « À faire »,","avec une provision non imputée, sans dernière facture ni « À faire »,")
rem(C,"après la radiation, la note de la répartition, l'avoir d'acompte et","après la radiation, la dernière facture, l'avoir d'acompte et")
rem(C,"reliaison qui ramène le montant à régler et son « À faire » à la seule part rendue déjà notée, jusqu'à son avoir d'acompte, la provision dont la répartition restait à noter imputée sur une facture du nouveau lien ou constatée par un avoir d'acompte, la part gardée jamais imputée ;","reliaison qui remet le montant à régler à zéro et ferme son « À faire », la provision non imputée déduite d'une facture du nouveau lien ou rendue par un avoir d'acompte, puis une nouvelle fin du lien qui permet une nouvelle dernière facture ;")
rem(C,"fin du lien et émission d'un brouillon déjà fait, fin du lien et note de la répartition,","fin du lien et émission d'un brouillon déjà fait, deux dernières factures du même dossier en même temps, dont une seule passe,")
rem(C,"note de la répartition et avoir d'acompte du même acompte,","dernière facture et avoir d'acompte de la même provision,")
rem(C,"deux « Depuis un dossier » du même dossier dans le même établissement, deux notes de la même répartition, en même temps ;","deux « Depuis un dossier » du même dossier dans le même établissement, en même temps ;")
rem(C,"de la répartition d'une provision, notée depuis sa facture ou son reçu d'acompte,","de la dernière facture d'un dossier au lien terminé,")
D='commun/dossiers-du-cabinet.md'
rem(D,"à la reliaison, le montant à régler depuis la fin du lien revient à la seule part rendue déjà notée, qui reste dans l'« À faire » jusqu'à son avoir d'acompte, comptée une seule fois si le lien prend fin de nouveau, et l'« À faire » se ferme pour le reste : la provision dont la répartition restait à noter s'impute sur une facture du nouveau lien ou se constate par un avoir d'acompte, et une part gardée ne s'impute jamais (voir « Tables de la base, suite ») ;","à la reliaison, le montant à régler depuis la fin du lien revient à zéro et son « À faire » se ferme : la provision non imputée se déduit d'une facture du nouveau lien ou se rend par un avoir d'acompte (voir « Tables de la base, suite ») ;")
rem(D,"aucune nouvelle fiche ni facture sans dossier lié (voir « Cabinets d'expertise comptable, suite », « Seulement ses clients liés »)","aucune nouvelle fiche ni facture sans dossier lié, hors la dernière facture après la fin du lien (voir « Cabinets d'expertise comptable, suite », « Seulement ses clients liés »)")
rem(D,"en lecture seule, gardé dix ans, sans plus aucune facture (décision de l'éditeur) ;","en lecture seule, gardé dix ans, avec une seule dernière facture (décision de l'éditeur) ;")
rem(D,"s'y refusent tout geste de révision, toute ligne d'« Honoraires à facturer », facture, émission d'un brouillon de facture, qui se supprime seulement, provision, dépôt,","s'y refusent tout geste de révision, toute nouvelle ligne d'« Honoraires à facturer », toute autre facture, provision, dépôt,")
rem(D,"sur une provision non imputée, la note de sa répartition et l'avoir d'acompte de sa part rendue, et, sur un crédit, son imputation et son remboursement noté ;","sur une provision non imputée, l'avoir d'acompte, sur un crédit, son imputation et son remboursement noté, et la dernière facture ;")
rem('commun/documents-de-vente.md',"à la fin du lien, la provision non imputée se répartit entre une part rendue et une part gardée (voir","à la fin du lien, la provision non imputée se déduit de la dernière facture et le reste se rend par un avoir d'acompte (voir")
rem('commun/encaissements.md',"à la fin du lien, la provision non imputée se répartit (voir","à la fin du lien, la provision non imputée se déduit de la dernière facture et le reste se rend (voir")
rem('commun/demandes-repetees.md',"la note de la répartition d'une provision non imputée à la fin du lien, l'avoir d'acompte de sa part rendue portant le jeton de son émission, « Quitter PILIQI » et son annulation (répartition et départ : décision de Claude, option recommandée) ;","« Quitter PILIQI » et son annulation (décision de Claude, option recommandée) ;")
rem('commun/organisation.md',"la fenêtre de la répartition d'une provision non imputée,","la dernière facture d'un dossier au lien terminé,")
B2='commun/tables-de-la-base.md'
rem(B2,"à la fin du lien, un brouillon du dossier se supprime seulement ; restent permis l'avoir, avoir d'acompte de la part rendue compris, le paiement, le lien de paiement, la relance, l'imputation et le remboursement noté d'un crédit, et la note de la répartition d'une provision non imputée (décision","après la fin du lien, la garde ne laisse passer que la dernière facture du dossier (TBS28) ; restent permis l'avoir, avoir d'acompte compris, le paiement, le lien de paiement, la relance, l'imputation et le remboursement noté d'un crédit (décision")
rem(B2,"le passage « Close » de ses honoraires à facturer dans la transaction de la fin du lien,","ses honoraires à facturer jusqu'à la dernière facture, qui rend « Close » ceux qu'elle ne reprend pas,")
ligne(B2,'TBS23',None)
p=f(B2)
m=re.search(r"\[TBS24\] .*",txt[p]).group(0)
n=m
for a,b in [
 ("un index partiel (etablissement_id, client_id) des seuls acomptes dont le reste non imputé dépasse la part gardée notée, nulle tant que rien n'est noté ;","un index partiel (etablissement_id, client_id) des seuls acomptes au reste non imputé non nul, part encaissée d'un acompte qu'aucune facture ne déduit et qu'aucun avoir ne rend ;"),
 ("le reste non imputé des acomptes hors la part gardée notée, part rendue comprise jusqu'à son avoir d'acompte, le reste dû","le reste non imputé des acomptes, le reste dû"),
 ("pour un dossier lié, ses seules parts rendues notées qui attendent leur avoir d'acompte ; chacun compté","pour un dossier lié, zéro ; compté"),
 (", sans l'ajouter à ce qu'elle porte déjà",""),
 ("(note de la répartition, avoir,","(dernière facture, avoir,"),
 ("la reliaison la ramène aux parts rendues notées qui attendent leur avoir d'acompte, lues fiche par fiche sur l'index partiel ci-dessus ;","la reliaison la remet à zéro ;")]:
    if n.count(a)!=1: err.append('TBS24: '+str(n.count(a))+' « '+a[:70])
    n=n.replace(a,b)
txt[p]=txt[p].replace(m,n)
rem(B2,"la table de la répartition sans `UPDATE` ni `DELETE` ;","une seconde dernière facture du même lien refusée ;")
rem(B2,"la reliaison avec une part rendue notée, comptée jusqu'à son avoir d'acompte, puis une seconde fin du lien avant cet avoir, la part comptée une seule fois, sans écart à la nuit, et sortie à l'avoir d'acompte ;","la reliaison, qui remet le montant à régler à zéro, puis une seconde fin du lien, la provision comptée une seule fois, sans écart à la nuit ;")
apres(B2,'TBS27',"- [TBS28] Dernière facture d'un dossier au lien terminé (une seule : décision de l'éditeur ; le reste : décision de Claude) : elle porte la référence de ce lien, par la clé composée (societe_id, dernier_lien_id) → liens_cabinet (cabinet_id, id), posée à sa naissance ou à l'émission d'un brouillon d'avant la fin, et figée à l'émission ; une contrainte nommée n'y admet qu'une facture ordinaire ; un index unique partiel (societe_id, dernier_lien_id) des factures qui n'en refont pas une autre n'en laisse naître qu'une par lien, celle qui la refait suivant la règle de toute facture refaite ; la garde verrouille le dossier, relit que ce lien est le sien et a pris fin, et que la société du cabinet et l'établissement ne sont pas en lecture seule.")
# --- C3
rem(D,"se rattache au dossier d'un client lié (voir « Autres missions du cabinet ») (décision de Claude, option recommandée, QW30-9).","se rattache au dossier d'un client lié (voir « Autres missions du cabinet ») (décision de l'éditeur).")
rem('societe/remunerations.md',"ne se lit jamais depuis une société (voir « Autres missions du cabinet ») (décision de Claude, option recommandée).","ne se lit jamais depuis une société (voir « Autres missions du cabinet ») (décision de l'éditeur).")
rem('cabinet/foyer-fiscal.md',"(décision de Claude ; ce que tient son dossier et son rattachement : décision de Claude, option recommandée, QW30-9)","(dossier gardé, rattaché à celui d'un client lié, jamais lu par la société et sans aucune facture : décision de l'éditeur ; le reste : décision de Claude)")
# --- C4
M='cabinet/controles.md'
ligne(M,'MET54',"Quand la lettre de mission signée du dossier prévoit la présentation des comptes, la clôture définitive de l'exercice attend la révision visée au niveau 3, que le signataire ou le propriétaire de la société la fasse (décision de l'éditeur) : le signataire lit « La clôture attend la révision visée au niveau 3. », le propriétaire « La clôture attend que votre comptable ait terminé. », sans rien apprendre de la révision ; ailleurs, sans comptable, avec un expert-comptable déclaré et après la fin du lien, la révision ne bloque rien (décision de Claude, d'après la pratique des cabinets et NP 2300, § 16).")
rem(M,"La société ne lit rien de la révision, outil interne du cabinet ;","La société ne lit rien de la révision, outil interne du cabinet, sa clôture disant seulement qu'elle attend le comptable (MET54) ;")
rem('societe/cloture-de-l-exercice.md',"| Clôturer l’exercice | N11.10 | Clôt l’exercice et génère les à-nouveaux de l’exercice suivant ; refusé tant que `4711` n’est pas soldé. | `exercices`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour` | CCB29, CCB40, CCB46 |","| Clôturer l’exercice | N11.10 | Clôt l’exercice et génère les à-nouveaux de l’exercice suivant ; refusé tant que `4711` n’est pas soldé et, avec un cabinet lié chargé de la présentation des comptes, tant qu’il n’a pas terminé. | `exercices`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour` | CCB29, CCB40, CCB46, MET54 |")
rem('societe/tenue-de-l-exercice.md',"avec la double authentification pour la clôture et le FEC ;","avec la double authentification pour la clôture et le FEC, la clôture du propriétaire attendant que son cabinet lié ait terminé quand il présente les comptes (MET54) ;")
apres('commun/isolation-cabinets.md','ISC30',"    - [ISC85] à la clôture d'un exercice par le propriétaire d'une société au cabinet lié, une fonction de la base lit dans le contexte de ce cabinet, par le lien actif, si la lettre de mission signée prévoit la présentation des comptes et si la révision de cet exercice est visée au niveau 3, et ne rend que « oui » ou « non » : la clôture peut se faire, ou elle attend (MET54) (décision de Claude) ;")
# --- D1
Q='etablissement/equipe-de-l-etablissement.md'
rem(Q,"un responsable ne coche jamais au-delà des siennes.","un responsable ne coche jamais au-delà des siennes (décision de l'éditeur).")
rem(Q,"sauf ce que ces règles permettent à un administrateur.","sauf ce que ces règles permettent à un administrateur (responsable limité à son établissement : décision de l'éditeur).")
# --- D2
rem(E,"annulation d'une cession si l'éditeur la garde (Q25.10, ouverte),","annulation d'une cession (décision de l'éditeur, ADM99),")
apres(E,'ADM34',"  - [ADM99] Annulation d'une cession faite par erreur (décision de l'éditeur : deux opérateurs, tant que rien n'a été fait ensuite dans cet établissement ; le reste : décision de Claude) : elle se prépare sur la demande écrite du propriétaire, une fois la sortie du stock finie, pour une société ni résiliée ni révoquée, et se refuse dès qu'un document, un paiement ou un mouvement de stock de l'établissement est postérieur à la cession (« Une opération a été faite depuis la cession : elle ne s'annule plus. »). L'établissement retrouve son état d'avant : ouvert, par une nouvelle période d'activité qui commence ce jour-là, comme à une réouverture, ou fermé avec son ancienne raison ; son stock revient produit par produit, par des mouvements contraires de mêmes quantités et de mêmes coûts, et son adresse de réception des factures électroniques s'inscrit de nouveau s'il est ouvert ou fermé temporairement ; les clôtures et les archives faites à la cession restent telles quelles, et les jours entre la cession et son annulation ne se facturent pas. Le propriétaire le lit par e-mail et au journal de sa société.")
ligne(E,'ADM14',re.search(r"\[ADM14\] .*",txt[f(E)]).group(0).split("marqué « Question ouverte ». ",1)[-1].replace("Ailleurs :","Aucun outil extérieur n'administre ni ne surveille PILIQI, qui se surveille seul (décision de l'éditeur ; voir « Outillage »). Ailleurs :",1))
rem(E,"(accord préalable Q25.7, étape 13,","(outils extérieurs, étape 13,")
rem('commun/lecture-seule-et-fermeture.md',"Un établissement cédé ne se rouvre jamais.","La société ne rouvre jamais un établissement cédé ; seuls deux opérateurs de l'éditeur annulent une cession faite par erreur (ADM99).")
rem('commun/documents-de-vente.md',"un établissement fermé, en lecture seule, ou cédé, qui ne se rouvre jamais, ne change plus la sienne","un établissement fermé, en lecture seule, ou cédé ne change plus la sienne")
rem('commun/facture-electronique.md',"se retire le jour de la cession ou de cette lecture ;","se retire le jour de la cession ou de cette lecture, et s'inscrit de nouveau si la cession s'annule (ADM99) ;")
rem('editeur/a-traiter.md',"- L’annulation d’une cession (Q25.10, ADM30) a son écran N25.8 sans action à son nom dans `gestes_a_deux`.\n","")
# --- E1, E2
rem(A,"Le code de l'abonnement attend l'accord écrit de l'éditeur sur la plateforme agréée de ses factures (Q24.5), ouverte (voir « Outillage ») : d'ici là, ses écrans se dessinent seulement dans la maquette, et les décisions de Claude sur l'abonnement ne valent qu'avec cet accord (décision de l'éditeur, précisée par Claude, option recommandée) ; les fonctions de la société et leur garde n'en font pas partie et se codent dès le début du code (voir","La plateforme agréée des factures de l'éditeur est SUPER PDP, par un compte au nom de l'entreprise PILIQI, séparé de ceux des sociétés (décision de l'éditeur) ; les fonctions de la société et leur garde se codent dès le début du code (voir")
rem(A,"il a nommé Stripe comme prestataire d'encaissement, la plateforme agréée de ses factures restant à nommer (Q24.5).","il a nommé Stripe comme prestataire d'encaissement et SUPER PDP comme plateforme agréée de ses factures (décision de l'éditeur).")
rem(A,"se déposent sur la plateforme agréée de l'éditeur (Q24.5, ouverte), par un compte à son nom, distinct de ceux des sociétés,","se déposent sur SUPER PDP, par un compte au nom de l'entreprise PILIQI, séparé de ceux des sociétés (décision de l'éditeur),")
O='commun/outillage.md'
rem(O,"acceptés, SUPER PDP (plateforme agréée) et Stripe","acceptés, SUPER PDP (plateforme agréée des sociétés et, par un compte au nom de l'entreprise PILIQI, séparé des leurs, des propres factures de l'éditeur (décision de l'éditeur)) et Stripe")
rem(O,"les connecteurs vers d'autres outils et la lecture automatique des pièces (OCR), qui restent hors de PILIQI,","les connecteurs vers d'autres outils, la lecture automatique des pièces (OCR) et les outils extérieurs d'administration et de surveillance (OUT29), qui restent hors de PILIQI,")
rem(O,"l'authentification unique (SSO), les outils de l'éditeur (Q25.7, ci-dessous) et la plateforme agréée des propres factures de l'éditeur (Q24.5) (voir « Abonnements ») ;","l'authentification unique (SSO) ;")
rem(O,"les plateformes agréées autres que SUPER PDP, l'auth","les plateformes agréées autres que SUPER PDP et l'auth")
ligne(O,'OUT29',"PILIQI se surveille seul : aucun outil extérieur d'administration, de surveillance, de journaux ou de statistiques de l'éditeur (supervision, collecte de journaux, statistiques de fréquentation, bastion, réseau privé virtuel) (décision de l'éditeur ; voir « Administration de l'éditeur »).")
rem('commun/fonctions-de-la-societe.md',"se codent dès le début du code, sans attendre l'accord sur la plateforme des factures de l'éditeur (Q24.5) : chaque","se codent dès le début du code : chaque")
FR=B/'.claude/feuille-de-route.md'
rem(FR,"Attend l'accord écrit de l'éditeur sur la plateforme agréée de ses factures (Q24.5), ouverte (« Abonnements ») : ses écrans se dessinent dans la maquette, son code ne s'écrit qu'après l'accord (décision de Claude, option recommandée), hors les fonctions de la société et leur garde, qui se codent dès le début du code.","Ses factures se déposent sur SUPER PDP, par un compte au nom de l'entreprise PILIQI (décision de l'éditeur). Les fonctions de la société et leur garde se codent dès le début du code.")
rem(FR,"Attend la réponse écrite de l'éditeur sur les outils extérieurs d'administration, de surveillance, de journaux ou de statistiques (Q25.7, ouverte, « Outillage ») et sur l'annulation d'une cession (Q25.10, ouverte, « Administration de l'éditeur ») : ses écrans se dessinent dans la maquette ; le code de l'espace de l'éditeur ne s'écrit qu'après la réponse à Q25.7, et l'annulation d'une cession qu'après la réponse à Q25.10 (décision de Claude, option recommandée).","Aucun outil extérieur ne sert à cette étape (décision de l'éditeur).")
CL=B/'CLAUDE.md'
rem(CL,"un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » : aucun dossier, aucune fiche ni aucune facture ne naît pour un client hors de PILIQI (CBS15, `commun/dossiers-du-cabinet`).","un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés par « Votre comptable » : aucun dossier, aucune fiche ni aucune facture ne naît pour un client hors de PILIQI, hors une seule dernière facture après la fin du lien (CBS15, PRO42, `commun/dossiers-du-cabinet`).")
rem(CL,"| Espace de l'éditeur : accord préalable, opérateurs,","| Espace de l'éditeur : opérateurs,")
if err: print('\n'.join(err)); sys.exit(1)
if '--ecrit' in sys.argv:
    for p,t in txt.items(): p.write_text(t,encoding='utf-8')
print(len(txt),'fichiers', 'écrits' if '--ecrit' in sys.argv else 'prêts')
for p,t in txt.items():
    if len(t)>38000: print(len(t),p.name)
