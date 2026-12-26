import json,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/etudes/travail-en-cours/maquette-cliquable/moteur')
from commun import meme_compte, norm
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/'
reste=json.load(open(W+'reste-A.json'))

ECR={
 'RT':"Écran « Régime de TVA » de l’administration de la société de Cabinet Exemple, vu par Claire D., propriétaire (espace de la société du cabinet) : le choix du régime (réel normal ou franchise en base) avant toute opération réelle, avec le menu de la société d’un cabinet.",
 'CT':"Écran « Votre TVA avant PILIQI » de l’administration de la société de Cabinet Exemple, vu par Claire D., propriétaire : la question « Avez-vous un crédit de TVA ? », la saisie du montant (négatif, ou 0 €) et le bouton « Répondre », avec le menu de la société d’un cabinet.",
 'ETAB':"Page « Établissements » de l’administration de la société de Cabinet Exemple, vue par Claire D., propriétaire : les établissements du cabinet (un SIRET chacun) avec leur état, et le geste d’en créer un, avec le menu de la société d’un cabinet.",
 'PAIE':"Fenêtre « Paiement du rachat » RB-NTE-2027-0412 ouverte depuis le suivi des pièces, en lecture seule : montant 210,00 €, mode (espèces), date, référence, caisse CA-ESP-NTE et sa clôture, l’état « À traiter » avec « Marquer traitée » et « Poser une question » (cabinet-hors-des-etablissements.md l. 20).",
 'CA3':"Page « TVA » de la société lue par l’expert-comptable déclaré (Jean P., Cabinet Voisin) après « Noter la CA3 » : la CA3 notée avec sa date de dépôt, le montant payé et le crédit à reporter, « CA3 notée par Jean P., expert-comptable déclaré », avec son menu (declaration-de-tva.md l. 52).",
 'TEMPS':"Page « Mon temps » vue par Claire D., propriétaire du cabinet : sa saisie du temps passé par dossier et sa semaine, même écran que « Mon temps · saisie et semaine » d’Inès B. (N17.4), avec le menu du propriétaire du cabinet (equipe-du-cabinet.md l. 43).",
}
D={}  # n -> dict
def aff(n,r): D[n]=dict(decision='affichage',raison=r)
def pg(n,c,r): D[n]=dict(decision='page',cible=c,raison=r)
def ho(n,c,r): D[n]=dict(decision='hors',cible_hors=c,raison=r)
def ad(n,k,r): D[n]=dict(decision='a_dessiner',ecran=ECR[k],raison=r)
def la(n,r): D[n]=dict(decision='laisser',raison=r)

# partie 13
for n in (0,1,4,6): ad(n,'RT',"« Choisir le régime de TVA » ouvre l’administration de la société du cabinet (passage permis à la propriétaire, ecrans.md l. 103) ; son écran « Régime de TVA » n’est dessiné pour aucun compte du cabinet (seule la société Lebrun, N3.1, l’a).")
for n in (2,5,7): ad(n,'CT',"« Votre TVA avant PILIQI » mène à l’écran du crédit de TVA de départ de l’administration de la société du cabinet, qu’aucune page ne montre pour la propriétaire du cabinet (declaration-de-tva.md l. 19).")
ad(3,'CT',"« Répondre » à la question « avez-vous un crédit de TVA ? » se fait dans l’administration de la société du cabinet : cet écran n’est dessiné pour aucun compte du cabinet.")
aff(8,"Le bloc « Cabinet Exemple · SIREN » en haut du menu ramène à l’accueil, qui est cette page même (« Accueil » est l’entrée active) : aucun changement d’écran.")
ad(9,'ETAB',"« Gérer dans l’administration » ouvre la page « Établissements » de l’administration de la société du cabinet (passage permis, ecrans.md l. 103) ; seule le tableau de bord N25.2 de cette administration est dessiné, pas cette page.")
for n in (10,11): ho(n,'16:N16.4-fenetre-affecter-operation-cote-cabinet',"« Affecter » sur une opération à affecter ouvre la fenêtre « Affecter une opération » du même compte (Inès B.), dessinée en partie 16 ; la page proposée par le moteur (F16.12) est celle d’un propriétaire de société.")
# partie 14 IB
aff(12,"« Traitées 3 » est l’onglet d’état du suivi des pièces : il filtre la liste sans changer d’écran.")
pg(13,'R14.1-fenetre-encaissements',"Le numéro d’une carte « Encaissement » ouvre la fenêtre des encaissements du jour, en lecture (comme pour le ticket TK-NTE de la page jumelle du suivi) ; même compte, cabinet-hors-des-etablissements.md l. 20 et l. 26.")
for n in (14,15): pg(n,'R14.1-fenetre-facture-d-achat',"Le numéro d’une carte « Facture d’achat » du suivi ouvre la fenêtre de la facture d’achat, en lecture, avec « Marquer traitée » et « Poser une question » ; même compte.")
for n in (16,17,18): pg(n,'R14.1-ticket-ouvert',"Le numéro d’un ticket de la liste d’une clôture ouvre le ticket en lecture (lignes, mode de paiement, PDF) : même page que pour TK-PAR-2027-008971 de la même liste ; même compte (Claire D.).")
for n in (19,20,21): pg(n,'R14.1-journal-encaissements',"La tuile d’un mode de paiement du « Mois par mois » mène au journal « Encaissements », qui se filtre par mode (Espèces, Carte bancaire, Virement, Chèque) ; la fenêtre dessinée ne montre que la carte bancaire ; cabinet-hors-des-etablissements.md l. 26 ; même compte.")
aff(22,"« Traitées 0 » est l’onglet d’état du suivi des pièces : il filtre la liste sans changer d’écran.")
aff(23,"« Traitées 0 » est l’onglet d’état du suivi des pièces : il filtre la liste sans changer d’écran.")
for n in (24,25,26): ho(n,'17:N17.12-apercu-piece-charge',"Le numéro d’une carte « Charge » du suivi ouvre la pièce de la charge, lue en lecture ; l’assistante lit encore la pièce d’une charge (charges-et-tva.md l. 20) ; l’écran n’est dessiné que pour l’expert-comptable déclaré (même côté : cabinet), au plus proche.")
aff(27,"« Traitées 2 » est l’onglet d’état du suivi des pièces : il filtre la liste sans changer d’écran.")
ad(28,'PAIE',"La carte « Paiement du rachat » RB-NTE-2027-0412 s’ouvre comme une pièce d’achat (cabinet-hors-des-etablissements.md l. 20) ; la fenêtre « Rachat » ne montre pas le paiement et aucune page ne montre cette fenêtre.")
for n in (29,31,33,35): aff(n,"« Traitées 2 » est l’onglet d’état du suivi des pièces derrière la fenêtre : il filtre la liste sans changer d’écran.")
for n in (30,32,34,36): ad(n,'PAIE',"La carte « Paiement du rachat » RB-NTE-2027-0412 du suivi derrière la fenêtre s’ouvre comme une pièce d’achat (cabinet-hors-des-etablissements.md l. 20) ; aucune page ne montre ce paiement.")
ho(37,'17:N17.12-apercu-piece-charge',"« FE-27-4410.xml » dans la fenêtre d’une case de charges ouvre la pièce de la charge (même geste que « Voir la pièce » des charges) ; l’écran est dessiné pour l’expert-comptable déclaré (même côté : cabinet), au plus proche ; la page du moteur (10:N10.1…) est celle d’une société.")
ho(38,'17:N17.12-suppression-charge-confirmation',"« Supprimer » une charge « à valider » ouvre la confirmation de suppression (charges-et-tva.md l. 46), dessinée pour l’expert-comptable déclaré (même côté : cabinet), au plus proche ; la page du moteur (10:N10.1…) est celle d’une société.")
# JP menu E14.1
for n in (39,42,45): la(n,"L’expert-comptable déclaré n’a pas d’entrée « Factures reçues » (ecrans.md l. 99) : le menu de cette page garde l’ancien libellé que N14.1 a retiré ; il faut corriger le menu, non relier l’entrée.")
for n in (40,43,46): ho(n,'18:N18.5-expert-comptable-remunerations',"« Paie » est l’ancien nom de l’entrée que l’expert-comptable déclaré ouvre « Rémunérations » (cabinets.md l. 84) : page « Rémunérations » du même compte (Jean P.).")
for n in (41,44,47): ho(n,'18:N18.6-expert-comptable-associes-et-reglages',"« Juridique » est l’ancien nom de l’entrée que l’expert-comptable déclaré ouvre « Associés et dividendes » (cabinets.md l. 84) : page « Associés et dividendes » du même compte (Jean P.).")
ad(48,'CA3',"« Noter la CA3 » enregistre la CA3 déposée ; l’état d’après (CA3 notée par l’expert-comptable déclaré) n’est dessiné que pour le propriétaire de la société (E17.1, côté société), jamais pour Jean P. ; un lien du cabinet vers la société est interdit.")
# JP journaux
pg(49,'N14.1-ventes-et-achats-piece-ouverte',"Le numéro d’un rachat du journal « Achats » ouvre la fenêtre du rachat avec son bon et le fil des questions : page du même compte (Jean P.), cabinet-hors-des-etablissements.md l. 20.")
pg(50,'R14.1-fenetre-piece-en-question',"Le numéro de F-2027-0988 ouvre la fenêtre de la facture d’achat qui porte une question au client ; dessinée pour Inès B. (même côté : cabinet), au plus proche.")
pg(51,'N14.1-ventes-et-achats-piece-ouverte',"Le numéro d’un rachat du journal « Achats » ouvre la fenêtre du rachat avec son bon et le fil des questions : page du même compte (Jean P.).")
pg(52,'N14.1-ventes-et-achats-piece-ouverte',"RB-NTE-2027-0415 est le rachat que cette page du même compte (Jean P.) montre ouvert, avec le bon et le fil des questions.")
for n in (53,54): pg(n,'R14.1-fenetre-facture-d-achat',"Le numéro d’une facture du dépôt-vente ouvre la fenêtre de la facture d’achat (contrat de dépôt lu avec la pièce, cabinet-hors-des-etablissements.md l. 20) ; même cible que sur le journal « Achats » d’Inès B. (cabinet, au plus proche).")
pg(55,'R14.1-fenetre-facture-d-achat',"Le numéro d’un avoir fournisseur ouvre la fenêtre de la pièce d’achat ; même cible que sur le journal « Achats » d’Inès B. (cabinet, au plus proche).")
pg(56,'R14.1-fenetre-facture-d-achat-piece-manquante',"Le numéro de F-2027-1011 ouvre la fenêtre de la facture d’achat sans fichier (« Pièce jointe manquante ») ; dessinée pour Inès B. (même côté : cabinet), au plus proche.")
# JP suivi
aff(57,"« Traitées 2 » est l’onglet d’état du suivi des pièces : il filtre la liste sans changer d’écran.")
pg(58,'R14.1-fenetre-encaissements',"Le numéro d’une carte « Encaissement » ouvre la fenêtre des encaissements, en lecture ; dessinée pour Inès B. (même côté : cabinet), au plus proche.")
pg(59,'R14.1-fenetre-facture-d-achat',"Le numéro d’une facture du dépôt-vente ouvre la fenêtre de la facture d’achat ; dessinée pour Inès B. (cabinet, au plus proche).")
pg(60,'N14.1-ventes-et-achats-piece-ouverte',"RB-NTE-2027-0415 est le rachat que la page « pièce ouverte » du même compte (Jean P.) montre, avec le bon et le fil des questions.")
pg(61,'R14.1-fenetre-piece-en-question',"Le numéro de F-2027-0988 (réponse reçue le 02/12) ouvre la fenêtre de la pièce en question ; dessinée pour Inès B. (cabinet, au plus proche).")
pg(62,'N14.1-ventes-et-achats-piece-ouverte',"Le numéro d’un rachat ouvre la fenêtre du rachat avec son bon et le fil des questions : page du même compte (Jean P.).")
ad(63,'PAIE',"La carte « Paiement du rachat » RB-NTE-2027-0412 s’ouvre comme une pièce d’achat (cabinet-hors-des-etablissements.md l. 20) ; aucune page ne montre ce paiement (la fenêtre « Rachat » ne le montre pas).")
# partie 15 LF
for n in (64,65,66,67,68,69,70,72): aff(n,"Onglet de la vue miroir « Le dossier vu par le cabinet », lue par l’administrateur : un onglet de la même page, comme sur la page jumelle de R. Lambert (F15.7-098-administrateur) ; comptes-et-equipe.md l. 66.")
ho(71,'17:N17.17-revision-vue-par-la-societe',"L’onglet « Contrôles » de la vue miroir montre la révision lue par la société (méthodes-du-cabinet.md l. 55) : page dessinée pour le propriétaire d’une autre société, même côté, au plus proche.")
# partie 16
aff(73,"« Descendre » change l’ordre des règles dans la liste (même geste que sur « Règles du dossier ») : affichage seul.")
aff(74,"« Désactiver » sur la liste des règles du dossier : même geste que sur la page « Règles du dossier » (geste d’affichage de la liste).")
for n in (75,82): pg(n,'N16.3-liste-apres-validation-lot-propositions-pretes',"« Valider les 4 propositions prêtes » valide le lot (methodes-du-cabinet.md l. 30) ; même cible que le même bouton de la banque d’Inès B. (R16.4), au plus proche ; la page montrée est celle des pièces, la banque après lot n’est pas dessinée.")
for n in (76,77,83,84): pg(n,'N16.4-banque-apres-validation-proposition-affectation',"« Valider » une proposition d’affectation passe l’opération en « Affectées » : page de la banque après validation, dessinée pour Inès B. (même côté : cabinet), au plus proche.")
for n in (78,79,85,86): pg(n,'N16.4-operation-classee-attente-compte-4711-cote-cabin',"« Classer » sort une opération du compte d’attente 4711 (comptabilite-cloture-banque-et-tresorerie.md l. 40) : page dessinée pour Inès B. (même côté : cabinet), au plus proche.")
for n in (80,81,87,88): pg(n,'F16.17-banque-etat-de-rapprochement',"« Ouvrir » un état arrêté mène à l’état de rapprochement de la banque du dossier, dessiné pour Inès B. (même côté : cabinet), au plus proche.")
pg(89,'N16.7-fenetre-ajouter-subdivision-plan-standard',"« Ajouter une subdivision » ouvre la fenêtre du même nom du plan standard du cabinet (même compte).")
pg(90,'N16.7-fenetre-designer-compte-plan-standard',"« Désigner un compte » ouvre la même fenêtre que « Désigner un autre compte » des autres lignes du plan standard (même compte).")
for n in (91,92,94,95,97,99,100): pg(n,'N16.7-cycles-de-revision-apres',"« Désactiver » le dernier cycle de la liste : même résultat que pour les autres cycles (cycle désactivé avec « Réactiver »), methodes-du-cabinet.md l. 33 à 36 ; même compte.")
for n in (93,96,98): ho(n,'13:N13.6-portefeuille-proprietaire',"L’entrée « Portefeuille » du menu de Claire D. mène à son portefeuille, comme sur les autres pages de ce compte (N16.7-cycles-de-revision).")
# partie 17
pg(101,'R17.1-tva-teletransmise',"« Télétransmettre » (chef de mission, après l’accord du client, declaration-de-tva.md l. 27) mène à l’état « CA3 télétransmise et accusée » du même compte (Paul R.).")
for n in (102,103,104): ad(n,'TEMPS',"L’entrée « Mon temps » du menu de la propriétaire du cabinet n’a pas d’écran à son nom : « Mon temps » n’est dessiné que pour Inès B. (membre du cabinet), et une entrée de menu ne mène qu’à un compte de la même sorte.")
pg(105,'N17.1-saisie-ou-modification-credit-tva-societe-son-pr',"« Modifier » dans le tableau du crédit de TVA de départ ouvre la même saisie que « Modifier » de l’en-tête (page voisine, J. Morel, même côté : société, au plus proche).")
for n in (106,108): pg(n,'N17.4-modification-credit-tva-depart-expert-comptable',"« Modifier » sur la ligne du crédit de départ ouvre la fenêtre « modifier le crédit de départ » de l’expert-comptable déclaré, avec motif obligatoire (prorata-et-credit-de-tva.md l. 43) ; même compte (Jean P.).")
ad(107,'CA3',"« Noter la CA3 » enregistre la CA3 déposée ; l’état d’après n’est dessiné que pour le propriétaire de la société (E17.1) : un lien d’un compte de cabinet vers un compte de société est interdit.")
aff(109,"« Page suivante » feuillette l’aperçu de la plaquette dans la fenêtre : affichage seul, comme « Page précédente ».")
pg(110,'N17.3-livrables-composer-et-attestation',"« Enregistrer la composition » enregistre la plaquette : la page des livrables montre alors « Composée · projet » (production-comptable-du-cabinet.md l. 37) ; même compte.")
for n in (111,112): aff(n,"« Télécharger » un livrable d’un dossier non lié : téléchargement d’un fichier (bulle « Fichier téléchargé »), aucun écran de PILIQI ; production-comptable-du-cabinet.md l. 36.")
for n in (113,114): ho(n,'16:R16.4-banque-tenue-par-mon-cabinet',"Le rapprochement et le compte d’attente se corrigent dans « Banque » : même cible que « Corriger » des contrôles d’Inès B. ; page d’un compte du même côté (cabinet), au plus proche ; la page du moteur (11:N11.7…) est celle d’une société.")
# partie 20
for n in (115,116,117,118,119,120): ho(n,'16:R16.4-banque-tenue-par-mon-cabinet',"Après une réponse du client, « Catégoriser l’opération » et « Rapprocher la banque » mènent à l’onglet « Banque » du dossier (même cible que sur « Échanges du dossier », partie 15) ; page d’un compte du même côté (cabinet), au plus proche.")
# partie 23
ho(121,'07:E7.2-devis-envoyer-par-e-mail-apercu-et-copie',"« Renvoyer par e-mail » un devis ouvre la fenêtre « Envoyer par e-mail » du devis (objet, aperçu, copie), dessinée pour le même compte (H. Perrin).")
aff(122,"Le bloc de l’établissement en haut du menu ramène au tableau de bord, ici la page « À faire de l’établissement » elle-même (entrée « Tableau de bord » active) : aucun changement d’écran.")
aff(123,"Le bloc de l’établissement en haut du menu ramène au tableau de bord, ici la page « À faire de l’établissement » elle-même (entrée « Tableau de bord » active) : aucun changement d’écran.")
ho(124,'14:R14.1-zip-du-mois',"« Préparer le ZIP du mois » ouvre la fenêtre de préparation du ZIP (F14.4) ; dessinée pour Paul R. (même côté : cabinet), au plus proche, comme sur les autres journaux.")
ho(125,'14:R14.1-export',"« Exporter » ouvre la fenêtre d’export du journal (CSV ou XLSX) ; dessinée pour Paul R. (même côté : cabinet), au plus proche, comme sur les autres journaux.")
for n in (126,127,128): ho(n,'14:R14.1-ticket-ouvert',"Le numéro d’un ticket de la liste d’une clôture ouvre le ticket en lecture ; même cible que TK-PAR-2027-008971 de la même liste (page jumelle de la partie 14, même compte).")
ho(129,'16:N16.3-liste-apres-validation-lot-propositions-pretes',"« Valider les 5 propositions prêtes » valide le lot (methodes-du-cabinet.md l. 30) ; même cible que le même bouton de la banque d’Inès B. (R16.4), même compte ; la page montrée est celle des pièces.")
for n in (130,132,133,134): ho(n,'16:R16.3-pieces-tenue-par-mon-cabinet',"« Voir la pièce » d’une opération dont la pièce est reçue mène aux pièces du dossier, comme sur la banque d’Inès B. (R16.4) ; même compte.")
ho(131,'15:N15.2-nouvelle-demande',"« Demander au client » ouvre la fenêtre « Nouvelle demande au client » (partie 15), dessinée pour Claire D. (même côté : cabinet), au plus proche ; même cible que sur la banque d’Inès B.")

assert sorted(D)==list(range(len(reste))),(len(D),len(reste))
out=[]
for n,x in enumerate(reste):
    d=D[n]
    o={'partie':x['partie'],'page':x['page'],'index':x['i'],'libelle':x['libelle'],'decision':d['decision']}
    if 'cible' in d: o['cible']=d['cible']
    if 'cible_hors' in d: o['cible_hors']=d['cible_hors']
    if d['decision'] in('page','hors'):
        mm=x['partie'] if d['decision']=='page' else d['cible_hors'].split(':')[0]
        cible=d['cible'] if d['decision']=='page' else d['cible_hors'].split(':',1)[1]
        a=I.P(x['partie']).pages[x['page']]['compte']
        b=I.P(mm).pages[cible]['compte']
        o['au_plus_proche']=not meme_compte(a,b)
    if 'ecran' in d: o['ecran']=d['ecran']
    o['raison']=d['raison']
    out.append(o)
json.dump(out,open(W+'propositions-A.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
import collections
print(collections.Counter(o['decision'] for o in out))
