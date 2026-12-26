import sys,pathlib,re
T=pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/tables'); txt={}; err=[]
def g(n):
    if n not in txt: txt[n]=(T/f'{n}.md').read_text(encoding='utf-8')
def rem(n,a,b):
    g(n); c=txt[n].count(a)
    if c!=1: err.append(f'{n}: {c} fois « {a[:80]} »'); return
    txt[n]=txt[n].replace(a,b)
def ote(n,debut):
    g(n); L=txt[n].split('\n'); i=[k for k,l in enumerate(L) if l.startswith(debut)]
    if len(i)!=1: err.append(f'{n}: ligne « {debut[:70]} » {len(i)} fois'); return
    del L[i[0]]; txt[n]='\n'.join(L)
def apres(n,debut,neuf):
    g(n); L=txt[n].split('\n'); i=[k for k,l in enumerate(L) if l.startswith(debut)]
    if len(i)!=1: err.append(f'{n}: après « {debut[:70]} » {len(i)} fois'); return
    L.insert(i[0]+1,neuf); txt[n]='\n'.join(L)
# factures
F='factures'
rem(F,'TBS15, TBS23-25,','TBS15, TBS24, TBS25, TBS28, PRO42,')
rem(F,'acompte_non_impute, provision_repartie_le, provision_gardee, remise_du_ticket','acompte_non_impute, dernier_lien_id, remise_du_ticket')
ote(F,'| provision_repartie_le |'); ote(F,'| provision_gardee |')
apres(F,'| lettre_mission_id |','| dernier_lien_id | → liens_cabinet | oui | — | dans un établissement d\'un cabinet, lien terminé dont cette facture est la dernière ; vide partout ailleurs |')
rem(F,'contre_passation_le, provision_repartie_le, ticket_imprime_le','contre_passation_le, ticket_imprime_le')
ote(F,'- Contrôle : `factures_provision_repartie`'); ote(F,'- Figé : quand `provision_repartie_le IS NOT NULL`'); ote(F,'- Déclencheur : `factures_20_provision_repartie`')
rem(F,'où `acompte_non_impute > provision_gardee`','où `acompte_non_impute > 0`')
apres(F,'- Unique : `factures_situation_une_seule_fois`','- Unique : `factures_une_derniere_par_lien` : (societe_id, dernier_lien_id) où `dernier_lien_id IS NOT NULL AND facture_rectifiee_id IS NULL` — une seule dernière facture après la fin d\'un lien')
apres(F,'- Unique : `factures_une_derniere_par_lien`','- Clé : (societe_id, dernier_lien_id) → liens_cabinet (cabinet_id, id)')
apres(F,'- Contrôle : `factures_refaite_ou_transformee`','- Contrôle : `factures_derniere_ordinaire` : `dernier_lien_id IS NULL OR sorte = \'facture\'` — la dernière facture d\'un lien est une facture ordinaire')
rem(F,'échéance_loyer, lettre_mission_id,' if False else 'echeance_loyer, lettre_mission_id, preparation_modele_repete_id, client_statut','echeance_loyer, lettre_mission_id, dernier_lien_id, preparation_modele_repete_id, client_statut')
rem(F,"refuse à la naissance et à l'émission une facture dont le dossier du client n'a pas de lien actif, verrouillé en partage","refuse à la naissance et à l'émission une facture dont le dossier du client n'a pas de lien actif, verrouillé en partage, hors la dernière facture de ce dossier : le dossier verrouillé, son dernier lien est celui qu'elle nomme et a pris fin, et chacune de ses lignes est d'une période commencée au plus tard ce jour-là")
# reçus
P='recus_paiement'
rem(P,'reste_du, provision_repartie_le, provision_gardee, pdf_chemin','reste_du, pdf_chemin')
for d in ('| provision_repartie_le |','| provision_gardee |','- Contrôle : `recus_paiement_repartition_d_une_provision`','- Figé : quand `provision_repartie_le IS NOT NULL`','- Déclencheur : `recus_paiement_20_provision_repartie`'): ote(P,d)
rem(P,'où `acompte_non_impute > provision_gardee`','où `acompte_non_impute > 0`')
# dossiers
D='dossiers_cabinet'
rem(D,"provisions et crédits qui restent à régler depuis la fin du lien ; dossier lié : parts rendues notées qui attendent leur avoir d'acompte","provisions, factures d'acompte impayées et crédits qui restent à régler depuis la fin du lien ; 0 pour un dossier lié")
apres(D,'- Contrôle : `dossiers_cabinet_pas_le_cabinet`',"- Contrôle : `dossiers_cabinet_a_regler_apres_la_fin` : `etat = 'lien_termine' OR a_regler = 0` — rien à régler tant que le dossier est lié")
# honoraires TTC
for n in ('honoraires_dossier','honoraires_a_facturer'):
    g(n); txt[n]=txt[n].replace('montant_ht','montant_ttc')
rem('honoraires_dossier','fixe une lettre de mission, hors taxe :','fixe une lettre de mission, au prix TTC :')
rem('honoraires_dossier','montant hors taxe de chaque période','prix TTC de chaque période')
rem('honoraires_dossier','taux horaire hors taxe','taux horaire TTC')
N='honoraires_a_facturer'
rem(N,'montant hors taxe ; vide « À préciser »','prix TTC, PU TTC de la ligne de la facture ; vide « À préciser »')
rem(N,'temps passé : taux de la lettre','temps passé : taux horaire TTC de la lettre')
rem(N,'ou « Close » à la fin du lien','ou « Close » quand la dernière facture après la fin du lien ne la reprend pas')
rem(N,"« Close » hors de la fin du lien,","« Close » hors de l'émission de la dernière facture après la fin du lien,")
rem(N,"au lien terminé, refuse toute écriture autre que le passage « Close »","au lien terminé, refuse toute nouvelle ligne, et, une fois la dernière facture émise, tout changement ; d'ici là, une ligne se précise, se met de côté, se remet à facturer, s'émet sur cette facture ou passe « Close » à son émission")
# paiements éditeur
E='paiements_factures_editeur'
rem(E,"crédit d'un avoir, ou excédent d'une facture payée en trop, imputé ou remboursé ;","crédit d'un avoir, imputé ou remboursé, ou excédent d'un paiement, toujours remboursé ;")
rem(E,"ou facture payée en trop dont l'excédent s'impute sur la suivante |","")
g(E); txt[E]=txt[E].replace("sur la facture qu'il corrige ou sur une suivante, \n","sur la facture qu'il corrige ou sur une suivante |\n")
rem(E,"une imputation ou un remboursement au-delà du crédit de l'avoir ou de l'excédent de la facture payée en trop,","une imputation au-delà du crédit de l'avoir, un remboursement au-delà de ce crédit ou de l'excédent de la facture payée en trop,")
rem(E,"tout autre mouvement ailleurs que sur une facture,","l'imputation d'autre chose que le crédit d'un avoir, tout autre mouvement ailleurs que sur une facture,")
rem('factures_editeur',"négatif de l'excédent encore à imputer ou à rembourser quand","négatif de l'excédent encore à rembourser quand")
# gestes à deux
G='gestes_a_deux'
rem(G,'liberation_siret, retrait_ticket_z,','liberation_siret, annulation_cession, retrait_ticket_z,')
rem(G,'ADM26,30-35,38,63,65,72,','ADM26,30-35,38,63,65,72,99,')
rem(G,"AND (etablissement_id IS NULL OR societe_id IS NOT NULL)` — un geste sur une société la nomme","AND (etablissement_id IS NULL OR societe_id IS NOT NULL) AND (action <> 'annulation_cession' OR etablissement_id IS NOT NULL)` — un geste sur une société la nomme, l'annulation d'une cession nomme aussi l'établissement")
# périodes
A='periodes_activite'
rem(A,'SOC25, SOC107,','SOC25, SOC107, ADM99,')
rem(A,'cession_terminee_le, valeur_stock_cede_ht)\n','cession_terminee_le, valeur_stock_cede_ht, raison_avant_cession, cession_annulee_le)\n')
apres(A,'| valeur_stock_cede_ht |',"| raison_avant_cession | liste(temporaire, cessation) | oui | — | raison de la fermeture que la cession a remplacée ; vide quand l'établissement était ouvert |")
apres(A,'| raison_avant_cession |',"| cession_annulee_le | instant | oui | — | annulation de la cession par deux opérateurs de l'éditeur |")
rem(A,"où `motif_fin = 'cession'`\n","où `motif_fin = 'cession' AND cession_annulee_le IS NULL`\n")
apres(A,'- Contrôle : `periodes_activite_cession_terminee`',"- Contrôle : `periodes_activite_cession_annulee` : `(raison_avant_cession IS NULL OR motif_fin = 'cession') AND (cession_annulee_le IS NULL OR (cession_terminee_le IS NOT NULL AND cession_annulee_le >= cession_terminee_le))` — seule une cession finie s'annule")
rem(A,": motif_fin, fermee_par_id, fermee_par_nom — une cession est définitive",": motif_fin, raison_avant_cession, fermee_par_id, fermee_par_nom — la société ne revient pas sur une cession")
rem(A,"- Figé : quand `cession_terminee_le IS NOT NULL` : toute la ligne — une cession terminée ne change plus","- Figé : quand `cession_terminee_le IS NOT NULL` : cession_terminee_le, valeur_stock_cede_ht — une cession terminée garde sa valeur\n- Figé : quand `cession_annulee_le IS NOT NULL` : toute la ligne")
rem(A,"et toute période après une cession","et toute période après une cession qui n'est pas annulée")
apres(A,'- Déclencheur : `periodes_activite_20_motif_vers_cession`',"- Déclencheur : `periodes_activite_20_annulation_permise` : refuse d'annuler une cession sans le geste à deux `annulation_cession` fait dans la même transaction, ou quand un document, un paiement ou un mouvement de stock de l'établissement est postérieur à la fin de la cession")
rem('etablissements',"refuse de rouvrir un établissement cédé et de changer son motif de fermeture","refuse de rouvrir un établissement cédé et de changer son motif de fermeture, hors l'annulation de la cession, dans la transaction qui l'écrit sur sa période d'activité")
rem('etablissements',"hors sa réouverture, son passage à la cession,","hors sa réouverture, son passage à la cession, l'annulation de celle-ci,")
S='mouvements_stock'
rem(S,'comptage, casse, cession) |','comptage, casse, cession, annulation_cession) |')
rem(S,'période de l\'établissement close par sa cession |','période de l\'établissement close par sa cession, pour la sortie du stock ou son retour |')
rem(S,'- Unique : (etablissement_id, periode_activite_id, produit_id)\n','- Unique : (etablissement_id, periode_activite_id, produit_id, sorte)\n')
rem(S,'ACS50,54-65,76,78,82-88,92,100,101,','ACS50,54-65,76,78,82-88,92,100,101, ADM99,')
apres(S,'- Déclencheur : `mouvements_stock_20_justifie`',"- Déclencheur : `mouvements_stock_20_retour_de_cession` : refuse un retour de cession qui n'est pas l'exact contraire, en quantité, en coût et en valeur, de la sortie du même produit par la même cession, et tout retour hors de la transaction qui annule la cession")
X='exercices'
rem(X,"le geste du cabinet lié lit d'abord, dans le contexte du cabinet, la lettre de mission signée et le visa de niveau 3, et refuse lui-même la clôture qui attend ce visa","la clôture d'une société au cabinet lié, par le cabinet ou par le propriétaire, lit d'abord, dans le contexte du cabinet, la lettre de mission signée et le visa de niveau 3, et refuse elle-même la clôture qui attend ce visa")
if err: print('\n'.join(err)); sys.exit(1)
if '--ecrit' in sys.argv:
    for n,t in txt.items(): (T/f'{n}.md').write_text(t,encoding='utf-8')
print(len(txt),'fiches')
