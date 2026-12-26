import re,sys
B='/home/user/piliqiediteur/.claude/rules/'
ecrire='--ecrit' in sys.argv
F={}
def lire(f):
    if f not in F: F[f]=open(B+f,encoding='utf-8').read()
    return F[f]
bad=[]
def rem(f,a,b,n=1):
    s=lire(f)
    if s.count(a)!=n: bad.append((f,s.count(a),a[:80])); return
    F[f]=s.replace(a,b)
def fin(f,code,ajout):
    """ajoute avant la mention finale (décision…) ou avant le point final, à la fin de la règle"""
    s=lire(f); m=re.search(r'^( *- \['+code+r'\] .*)$',s,re.M)
    if not m: bad.append((f,'absent',code)); return
    F[f]=s[:m.end()]+ajout+s[m.end():]
def dansregle(f,code,a,b):
    s=lire(f); m=re.search(r'^( *- \['+code+r'\] .*)$',s,re.M)
    if not m or m.group(1).count(a)!=1: bad.append((f,code,'x%s'%(m.group(1).count(a) if m else 'absent'),a[:60])); return
    F[f]=s[:m.start()]+m.group(1).replace(a,b)+s[m.end():]
def apres(f,code,ligne):
    s=lire(f); m=re.search(r'^( *)- \['+code+r'\] .*$',s,re.M)
    if not m: bad.append((f,'absent',code)); return
    F[f]=s[:m.end()]+'\n'+m.group(1)+ligne+s[m.end():]
# --- premier paiement sans code
dansregle('acces/inscription.md','INS93',"Une inscription close faute de code, ou refusée par l'éditeur, rend en entier le premier paiement, par un avoir, sur le moyen qui l'a payé (décision de l'éditeur).",
 "Le premier paiement ne se rembourse pas quand le code n'est pas saisi, quelle qu'en soit la raison : la société écrit à l'éditeur, qui suit son courrier avec elle. L'écran qui paie, la page « Vérification », la page « Inscription close » et leurs e-mails le disent (décision de l'éditeur). Une inscription que l'éditeur refuse lui-même rend ce paiement en entier, par un avoir, sur le moyen qui l'a payé (C. civ., art. 1229 et 1352).")
dansregle('site-public/conditions-generales.md','AFO53',"le paiement à l'année d'avance et non remboursé,","le paiement à l'année d'avance et non remboursé, le premier paiement non remboursé quand le code du courrier n'est pas saisi,")
# --- tables complétées
dansregle('cabinet/foyer-fiscal.md','MIS47',"datées par le calendrier fiscal ;","datées par le calendrier fiscal ; une échéance se note faite, avec sa pièce, ou sans objet, avec un motif ;")
dansregle('commun/documents-de-vente.md','DOC43',"Un devis peut noter une date prévue, qu'il imprime","Un devis peut noter une date prévue, ou une période (« du … au … ») pour une prestation de plusieurs jours, qu'il imprime")
dansregle('etablissement/inventaire-d-ouverture.md','ACS37',"et s'inscrit au journal d'audit.","et s'inscrit au journal d'audit ; il porte la date du comptage, jamais à venir, et une note facultative.")
fin('etablissement/inventaire-d-ouverture.md','ACS41'," Sa date de comptage est le jour de l'import, modifiable jusqu'à la validation.")
dansregle('commun/livre-de-police.md','LDP24',"se note avec son récépissé, pièce du livre,","se note avec le commissariat ou la mairie qui l'a reçue et son récépissé, pièce du livre, dont le numéro se saisit quand il en a un,")
fin('cabinet/conseil-et-is.md','MIS43'," Pendant l'exercice, le résultat des mois tenus se complète d'une part estimée des mois restants et des amortissements pas encore comptés.")
fin('cabinet/conseil-et-is.md','MIS45'," Un comptable peut y joindre un message à la société.")
fin('commun/cabinets-et-liens.regles-2.md','CBS37'," Le motif se garde au cabinet, qui seul le lit.")
dansregle('cabinet/echanges.md','ECH17',"« Reçue » quand un dépôt y répond","« Reçue » quand un texte ou un dépôt y répond")
fin('etablissement/relances.md','EAF18'," Une facture dont le chèque est revenu impayé et une facture à une entité publique ont chacune leur texte, à la place de celui du délai.")
dansregle('etablissement/avoirs-fournisseur.md','ACS49',"dans la limite de ce qui reste retournable et en stock ;","dans la limite de ce qui reste retournable et en stock, et de son montant HT restant ;")
dansregle('etablissement/avoirs-fournisseur.md','ACS51',"il porte la date du retour, qui date son mouvement de stock ;","il porte la date du retour, qui date son mouvement de stock, ou la sienne sans retour ;")
s=lire('etablissement/avoirs-fournisseur.md'); m=re.search(r'^( *)- \[ACS53\] (.*)\.$',s,re.M)
F['etablissement/avoirs-fournisseur.md']=s[:m.start()]+m.group(1)+'- [ACS53] '+m.group(2)+' ;\n'+m.group(1)+"- [ACS116] « Avoir sans retour » (rabais, ristourne, escompte) : chaque ligne rend un montant HT, au plus le HT restant de sa ligne d'achat, sans quantité ; rien ne sort du stock ; il baisse le coût de ce qui reste en stock, la part des marchandises déjà vendues étant un rabais obtenu ; un retour fait après lui se compte rabais déduit ; il ne vise ni un achat du dépôt-vente ni une ligne « Lot d'occasion » (décision de Claude, option recommandée)."+s[m.end():]
dansregle('etablissement/factures-d-achat.md','PTA27',"remboursement obtenu,","remboursement obtenu, avec sa date,")
dansregle('commun/banque-et-rapprochement.md','CCB36',"une recette sans document de PILIQI (Assurance maladie, plateformes) se marque","une recette sans document de PILIQI se marque avec son origine (Assurance maladie, plateforme de réservation, autre)")
dansregle('etablissement/produits.md','CAT52',"a un nom unique dans l'établissement sans tenir compte de la casse ni des accents,","a un nom unique dans l'établissement sans tenir compte de la casse ni des accents, une référence et une catégorie facultatives,")
fin('etablissement/services.md','CAT56'," Un service de nuitée peut désigner son hébergement ; la case « Moyen de transport » d'un service se reprend sur le contrat de location.")
dansregle('commun/facture-electronique.md','FEL110',"ajoutées hors du document signé,","ajoutées hors du document signé, code de routage compris,")
dansregle('societe/credit-de-tva-et-prorata.md','PRR33',"est accordée, sans être versée (","est accordée, sans être versée, et se note à part (")
dansregle('societe/comptes.md','CEQ102',"le propriétaire en est prévenu et la proposition tombe.","le propriétaire en est prévenu et la proposition tombe, notée refusée avec son instant.")
dansregle('etablissement/caisse.md','CAC27',"repris, il relit les fiches ;","repris, il relit les fiches, hors un prix saisi à la main et le choix « TVA sur le prix total », gardés tels que saisis ;")
dansregle('etablissement/taxe-de-sejour.md','HCL46',"un avoir compte dans la sienne, en négatif ;","un avoir compte dans la sienne, en négatif ; la facture qui remplace un ticket compte avec le séjour de ce ticket ;")
dansregle('etablissement/sejours-en-cours.md','HCL58',"Le ticket Z compte à part les séjours en cours et leur total provisoire,","Le ticket Z compte à part les séjours en cours, sans celui d'une facture au brouillon, et leur total provisoire,")
dansregle('etablissement/factures.md','DOC25',"et se supprime en entier d'un seul geste.","et se supprime en entier, avec ses lignes et son séjour, d'un seul geste.")
# HCL116
s=lire('commun/hebergement.md'); m=re.search(r'^( *)- \[HCL52\] .*$',s,re.M)
F['commun/hebergement.md']=s[:m.end()]+'\n'+m.group(1)+"- [HCL116] Une facture faite sans séjour ouvert porte sa section « Séjour », entière ou absente : hébergement, personnes, arrivée, départ, exonérés par motif, numéro de déclaration. Ce séjour naît, change et se supprime avec son brouillon, ne compte pas parmi les séjours en cours, et se ferme à l'émission (décision de Claude, option recommandée)."+s[m.end():]
# mise en place
s=lire('commun/dossiers-du-cabinet.md'); m=re.search(r'^( *)- \[EQC59\] .*$',s,re.M)
F['commun/dossiers-du-cabinet.md']=s[:m.end()]+'\n'+m.group(1)+"- [EQC88] « Mise en place » d'un dossier : cocher « Accès à l'espace professionnel » ou « Mandat SEPA pour les honoraires » note le jour où le client l'a donné ; décocher l'efface (décision de Claude, option recommandée)."+s[m.end():]
# boutons
f='etablissement/factures.md'
L=lire(f).split('\n'); n=0
for i,l in enumerate(L):
    if l.startswith(('| Créer |','| Créer & Ajouter un autre |','| Supprimer (brouillon) |','| Enregistrer le brouillon |')) and '`factures`, `lignes_facture` |' in l:
        L[i]=l.replace('`factures`, `lignes_facture` |','`factures`, `lignes_facture`, `sejours` |'); n+=1
    elif l.startswith(('| Émettre la sélection |','| Émettre |','| Émettre et encaisser |')):
        L[i]=l.replace('`factures`, `lignes_facture`,','`factures`, `lignes_facture`, `sejours`, `lignes_sejour`,',1); n+=1
    elif l.startswith('| Annuler et refaire |'):
        c=l.split(' | '); print('AER',c[3][-160:]); c[3]=c[3]+', `sejours`' if '`sejours`' not in c[3] else c[3]; L[i]=' | '.join(c); n+=1
F[f]='\n'.join(L); print('boutons factures',n)
rem('cabinet/foyer-fiscal.md',"| Noter l’échéance | N18.7 | Note une échéance du foyer. | `echeances_foyer` | MIS47 |","| Noter l’échéance | N18.7 | Note une échéance du foyer, faite avec sa pièce ou sans objet avec son motif. | `echeances_foyer`, `pieces_dossier`, `place_documents` | MIS47, PLD25 |")
rem('cabinet/inviter-le-client.md',"| Envoyer l’invitation | R13.3 |","| Cocher (mandats et accès) | F9.4 | Note le jour où le client donne l’accès à son espace professionnel ou le mandat SEPA des honoraires. | `dossiers_cabinet` | EQC88 |\n| Envoyer l’invitation | R13.3 |")
for x in bad: print('MANQUE',x)
if ecrire and not bad:
    for f,s in F.items(): open(B+f,'w',encoding='utf-8').write(s)
    print('écrit',len(F))
for f,s in F.items():
    if len(s)>39500: print(f,len(s))
