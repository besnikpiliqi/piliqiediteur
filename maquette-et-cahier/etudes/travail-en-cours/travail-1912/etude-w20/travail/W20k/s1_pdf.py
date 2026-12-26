import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20k')
from lib import *
PIED_FERMER=btn_sec('Fermer')
def tbl(entetes,rows,foot=None,cls='resp',nums=()):
    h='<thead><tr>'+''.join('<th%s>%s</th>'%(' class="num"' if i in nums else '',e) for i,e in enumerate(entetes))+'</tr></thead>'
    b='<tbody>'+''.join('<tr>'+''.join('<td%s data-l="%s">%s</td>'%(' class="num"' if i in nums else '',entetes[i],c) for i,c in enumerate(r))+'</tr>' for r in rows)+'</tbody>'
    f=''
    if foot: f='<tfoot><tr>'+''.join('<td%s data-l="%s">%s</td>'%(' class="num"' if i in nums else '',entetes[i],c) for i,c in enumerate(foot))+'</tr></tfoot>'
    return '<table class="%s">%s%s%s</table>'%(cls,h,b,f)
def lignes(pairs):
    return '<table class="resp"><tbody>'+''.join('<tr><td data-l="Rubrique"><b>%s</b></td><td data-l="Valeur">%s</td></tr>'%p for p in pairs)+'</tbody></table>'
def fabrique(nom,depart,t_titre,titre_fen,sous,art,bande_lis,id_,titre_gal,sorte,ce,regles,liens_extra=(),dossier='images-module-06',compte=CPT_HP,base=None):
    s=fiche_base(depart,t_titre) if base is None else base
    s=papier(s)
    s=inserer_fenetre(s,fenetre(titre_fen,sous,art,PIED_FERMER,large=True,extra='w20-lecture'))
    s=bande(s,bande_lis)
    ecrire(dossier,nom,s)
    liens(nom,('Fermer','depart'),*liens_extra)
    enreg(id_,dossier,nom,titre_gal,compte,sorte,ce,regles)
    return s
EMP='9c41e7a2b05d38f1c6a4e90b7d2f5183a64c0e9d71b8f3a25c6e04d9b1a7f832'
SIG='5be0d1a937c24f68e1b30a9c7d5f2e84b6a1c093e7d58f20b4a6c1e9d3f70825'
ENT_SOC='<b>SAS Mobile Express</b>Montreuil · Croix-de-Chavaux (MTR)<br>SIREN 005 569 900 · SIRET 005 569 900 00029'

# ================= E106 : PDF de la clôture du mois =================
def e106():
    nom='N6.5-pdf-cloture-mois-ou-exercice-clm-cle'
    art=('<article class="w20-papier" aria-label="Clôture du mois CLM-MTR-2027-000009">'
     '<div class="ent"><div>'+ENT_SOC+'</div><div style="text-align:right"><b>Clôture du mois</b>CLM-MTR-2027-000009</div></div>'
     '<h3>Clôture</h3>'+lignes([('Numéro','CLM-MTR-2027-000009'),('Période','01/11/2027 au 30/11/2027'),('Produite le','01/12/2027 à 00:00'),('Première clôture du jour','Z-MTR-2027-000227'),('Dernière clôture du jour','Z-MTR-2027-000256'),('Précédente','CLM-MTR-2027-000008'),('État','Signée')])+
     '<h3>Totaux de la période · ventes aux particuliers</h3>'+tbl(['Rubrique','TTC','HT','TVA'],[
        ['Tickets et factures à 20 %','41 280,00 €','34 400,00 €','6 880,00 €'],['Avoirs à 20 %','− 429,90 €','− 358,25 €','− 71,65 €']],
        foot=['Net','40 850,10 €','34 041,75 €','6 808,35 €'],nums=(1,2,3))+
     '<h3>Pour information</h3>'+tbl(['Rubrique','TTC','HT','TVA'],[['Factures aux professionnels (6)','9 840,00 €','8 200,00 €','1 640,00 €']],nums=(1,2,3))+
     '<h3>Encaissements par mode</h3>'+tbl(['Mode de paiement','Montant'],[['Carte bancaire','21 904,10 €'],['Espèces','9 180,50 €'],['Chèque','5 604,30 €'],['Virement','4 161,20 €']],foot=['Total','40 850,10 €'],nums=(1,))+
     '<h3>Grands totaux à la fin de la période</h3>'+lignes([('Ventes TTC, avoirs en moins','398 245,60 €'),('Ventes en valeur absolue, avoirs en plus','401 120,40 €'),('Crédits d’avoir utilisés','1 437,40 €')])+
     '<p><small>Perpétuels : ils comptent depuis la première vente de l’établissement et ne sont jamais remis à zéro. 30 tickets Z comptés, de Z-MTR-2027-000227 à Z-MTR-2027-000256.</small></p>'
     '<h3>Empreinte et signature</h3><p><small>Empreinte SHA-256 : '+EMP+'<br>Signature Ed25519 : '+SIG+'</small></p>'
     '<div class="pied">Clôture écrite une seule fois, signée, chaînée à la clôture précédente CLM-MTR-2027-000008 · elle ne se modifie ni ne se supprime · conservée dix ans.</div></article>')
    fabrique(nom,'images-module-06/N6.5-fiche-d-un-mois.html','PDF de la clôture du mois CLM-MTR-2027-000009',
      'Clôture du mois · CLM-MTR-2027-000009','Fichier PDF téléchargé : cloture-CLM-MTR-2027-000009.pdf',art,[
      li_nouveau('PDF de la clôture du mois','le fichier PDF que donne « Télécharger le PDF » de la fiche de la clôture CLM-MTR-2027-000009, lu dans une fenêtre : numéro, période, totaux par taux, encaissements, grands totaux, empreinte et signature','caisse-et-clotures.md l. 64 et l. 98'),
      li_ajout('le PDF reproduit le document tel qu’il a été produit : numéro de la série « CLM » (« CLE » pour un exercice), période, première et dernière clôture du jour, clôture précédente, état (caisse-et-clotures.md l. 64 et l. 65 ; caisse-et-clotures.md l. 98).'),
      li_ajout('la clôture additionne les montants de ses clôtures du jour sans rien recalculer et garde les grands totaux perpétuels à sa fin, factures aux professionnels à titre d’information (caisse-et-clotures.md l. 51 et l. 66 ; caisse-et-clotures.md l. 68).'),
      li_ajout('l’empreinte SHA-256 et la signature Ed25519 de la clôture, écrite une seule fois, chaînée à la précédente (caisse-et-clotures.md l. 64).')],
      'E106','Clôture du mois · PDF','aperçu','Le PDF de la clôture du mois CLM-MTR-2027-000009 (CLE pour un exercice) lu dans une fenêtre : période, totaux, encaissements, grands totaux, empreinte, signature.','caisse-et-clotures.md l. 64 ; caisse-et-clotures.md l. 98')

# ================= E108 : PDF du ticket Z =================
def e108():
    nom='N6.7-pdf-ticket-z-journee'
    art=('<article class="w20-papier" aria-label="Ticket Z Z-MTR-2027-000258">'
     '<div class="ent"><div>'+ENT_SOC+'</div><div style="text-align:right"><b>Ticket Z</b>Z-MTR-2027-000258</div></div>'
     '<h3>Clôture</h3>'+lignes([('Numéro','Z-MTR-2027-000258'),('Journée clôturée','02/12/2027'),('Clôturée le','03/12/2027 à 00:00'),('Déclenchée par','Automatique (planifiée à minuit)'),('Clôture précédente','Z-MTR-2027-000257')])+
     '<h3>Ventes et avoirs</h3>'+tbl(['Rubrique','Nombre','Total HT','TVA','Total TTC'],[
        ['Tickets','23','2 180,67 €','436,14 €','2 616,81 €'],['Factures','2','83,25 €','16,65 €','99,90 €'],['Avoirs','1','− 49,17 €','− 9,83 €','− 59,00 €']],
        foot=['Total de la journée','26','2 214,75 €','442,96 €','2 657,71 €'],nums=(1,2,3,4))+
     '<h3>Ventes aux particuliers, par taux</h3>'+tbl(['Taux','Nombre','HT','TVA','TTC'],[
        ['Taux de 20 %','25','2 263,92 €','452,79 €','2 716,71 €'],['Taux de 5,5 %','0','0,00 €','0,00 €','0,00 €'],['Avoirs à 20 %','0','0,00 €','0,00 €','0,00 €']],
        foot=['Net des particuliers','25','2 263,92 €','452,79 €','2 716,71 €'],nums=(1,2,3,4))+
     '<h3>Lignes sur la marge</h3>'+tbl(['Rubrique','Nombre','Marge','TVA sur la marge','TTC'],[['Occasions (smartphones)','0','0,00 €','0,00 €','0,00 €']],nums=(1,2,3,4))+
     '<h3>Acomptes et hors vente</h3>'+lignes([('Acomptes reçus, comptés à leur encaissement','0 · 0,00 € TTC'),('Débours','0,00 €'),('Taxe de séjour','0,00 €'),('Dépôts de garantie reçus','0,00 €')])+
     '<h3>Pour information</h3>'+tbl(['Rubrique','Nombre','HT','TVA','TTC'],[['Factures aux professionnels','0','0,00 €','0,00 €','0,00 €'],['Avoirs aux professionnels','1','− 49,17 €','− 9,83 €','− 59,00 €']],nums=(1,2,3,4))+
     '<h3>Encaissements</h3>'+tbl(['Mode de paiement','Paiements','Contre-passations','Montant encaissé'],[['Carte bancaire','16','0','1 663,09 €'],['Espèces','4','0','574,74 €'],['Chèque','4','0','424,88 €']],foot=['Total','24','0','2 662,71 €'],nums=(1,2,3))+
     '<p>Crédit d’avoir utilisé : 59,00 €</p>'
     '<h3>Grands totaux</h3>'+lignes([('Grand total perpétuel réel','403 881,23 €'),('Grand total perpétuel absolu','408 074,03 €')])+
     '<p><small>Cumulés depuis la première vente de l’établissement, jamais remis à zéro : le réel retranche les avoirs, l’absolu les ajoute en valeur absolue.</small></p>'
     '<h3>Empreinte et signature</h3><p><small>Empreinte SHA-256 : 9c41e7a2b05d38f1c6a4e90b7d2f5183e07a3b95d1c248f60a7b3e9d5c1f8402<br>Signature Ed25519 : 5be0d1a937c24f68e1b30a9c7d5f2e84c8a31d6b7e9024f5a1b8d3c6e07f4a92</small></p>'
     '<div class="pied">Ticket Z écrit en une seule fois, numéroté, signé : il ne se modifie ni ne se supprime · conservé dix ans.</div></article>')
    fabrique(nom,'images-module-1d/images-module-06-E6.7-fiche-cloture-contenu.html','PDF du ticket Z Z-MTR-2027-000258',
      'Ticket Z · Z-MTR-2027-000258','Fichier PDF téléchargé : ticket-Z-MTR-2027-000258.pdf',art,[
      li_nouveau('PDF du ticket Z','le fichier PDF que donne « Télécharger le PDF » de la fiche de la clôture du jour Z-MTR-2027-000258, lu dans une fenêtre : journée, ventes et avoirs, taux, encaissements, grands totaux, empreinte et signature','caisse-et-clotures.md l. 75 et l. 98'),
      li_ajout('le PDF reproduit le contenu de la clôture du jour, calculé une seule fois : ventes aux particuliers et avoirs par taux et leur net, lignes sur la marge, acomptes, hors vente, factures aux professionnels à titre d’information, encaissements par mode, crédit d’avoir utilisé (caisse-et-clotures.md l. 51 ; caisse-et-clotures.md l. 98).'),
      li_ajout('les grands totaux perpétuels, réel et absolu, cumulés depuis la première vente de l’établissement et jamais remis à zéro (caisse-et-clotures.md l. 68).'),
      li_ajout('un ticket Z s’écrit en une seule fois, numéroté, signé, et ne se modifie ni ne se supprime ; le numéro est celui de la série « Z » (caisse-et-clotures.md l. 65 ; caisse-et-clotures.md l. 76 et l. 77).')],
      'E108','Ticket Z · PDF','aperçu','Le PDF du ticket Z Z-MTR-2027-000258 de la journée du 02/12/2027 lu dans une fenêtre : ventes, avoirs, encaissements, grands totaux, empreinte, signature.','caisse-et-clotures.md l. 51 ; caisse-et-clotures.md l. 75 ; caisse-et-clotures.md l. 98')

LOI='L’obligation de la caisse sécurisée est celle de l’art. L. 216-40 du CIBS (ancien art. 286, I, 3° bis du CGI) ; la preuve par l’attestation est celle des art. 286, I, 3° bis et 1770 duodecies du CGI, dans leur rédaction issue de la loi n° 2026-103 du 19/02/2026 et, pour l’art. 286, de la loi n° 2026-534 du 25/06/2026.'
def bloc_attestation(volet2):
    return ('<h3>Établissement</h3>'+lignes([('Société','SAS Mobile Express · SIREN 005 569 900'),('Établissement','Montreuil · Croix-de-Chavaux'),('SIRET','005 569 900 00029'),('Version de PILIQI','1.4.0 (version majeure 1)'),('Date d’acquisition','15/01/2027, jour de la validation de la société'),('Établie le','15/01/2027')])+
     '<h3>Volet 1 · attestation de l’éditeur</h3>'
     '<p>L’éditeur de PILIQI, par son représentant légal, atteste que la caisse sécurisée de PILIQI, dans sa version majeure 1, satisfait aux conditions d’inaltérabilité, de sécurisation, de conservation et d’archivage des données d’encaissement.</p>'
     '<p><small>'+LOI+'</small></p>'
     '<p><small>L’attestation ne couvre que ce qui est enregistré dans PILIQI : un autre outil qui encaisse lui-même des particuliers a ses propres obligations (CGI, art. 286, I, 3° bis ; BOI-TVA-DECLA-30-10-30, § 40 et 280).</small></p>'
     '<div class="sig"><div>Pour l’éditeur<br>Le représentant légal de l’éditeur<br><small>Modèle signé pour la version majeure 1</small></div></div>'+volet2)

# ================= E149 : PDF de l'attestation =================
def e149():
    nom='N6.7-pdf-attestation-editeur-etablissement'
    v2=('<h3>Volet 2 · signature du représentant légal de la société</h3>'+lignes([('Signataire','S. Haddad, représentant légal de SAS Mobile Express'),('État','À signer')])+
        '<div class="sig"><div>Date<br><span class="trait"></span></div><div>Signature du représentant légal<br><span class="trait"></span></div></div>')
    art=('<article class="w20-papier" aria-label="Attestation de la caisse sécurisée">'
     '<div class="ent"><div><b>Attestation de la caisse sécurisée</b>Attestation individuelle de l’éditeur</div><div style="text-align:right"><b>PILIQI</b>Version 1.4.0</div></div>'
     +bloc_attestation(v2)+
     '<div class="pied">Attestation délivrée par établissement et par version majeure de PILIQI, valable pour ses versions mineures · PILIQI dit « caisse sécurisée », jamais « certifiée ».</div></article>')
    fabrique(nom,'images-module-06/N6.7-attestation-a-signer.html','PDF de l’attestation de l’éditeur',
      'Attestation de la caisse sécurisée','Fichier PDF téléchargé : attestation-caisse-securisee-MTR-1.4.0.pdf',art,[
      li_nouveau('PDF de l’attestation de l’éditeur','le fichier PDF que donne « Télécharger l’attestation (PDF) » de l’écran de l’attestation, lu dans une fenêtre : l’établissement, son SIRET, la version de PILIQI, la date d’acquisition, le volet 1 de l’éditeur et le volet 2 encore à signer','caisse-et-clotures.md l. 114 à l. 118'),
      li_ajout('une attestation individuelle par établissement et par version majeure, établie au nom du représentant légal de l’éditeur, qui en signe le modèle ; la date d’acquisition est celle de la validation de la société (caisse-et-clotures.md l. 114).'),
      li_ajout('l’attestation dit « caisse sécurisée », jamais « certifiée », et ne couvre que ce qui est enregistré dans PILIQI (caisse-et-clotures.md l. 115 et l. 116).'),
      li_ajout('l’obligation et la preuve citent l’art. L. 216-40 du CIBS et les art. 286, I, 3° bis et 1770 duodecies du CGI dans leur rédaction en vigueur (caisse-et-clotures.md l. 117).'),
      li_ajout('le volet 2, à signer par le représentant légal de la société, dans l’application ou à la main (caisse-et-clotures.md l. 118).')],
      'E149','Attestation de l’éditeur · PDF','aperçu','Le PDF de l’attestation individuelle de l’éditeur pour Montreuil · Croix-de-Chavaux, volet 2 à signer, lu dans une fenêtre.','caisse-et-clotures.md l. 114 à l. 118')

# ================= E229 : PDF du volet 2 signé =================
def e229():
    nom='N6.7-pdf-volet-2-signe-attestation'
    art=('<article class="w20-papier" aria-label="Attestation de la caisse sécurisée, volet 2 signé">'
     '<div class="ent"><div><b>Attestation de la caisse sécurisée</b>Volet 2 · signé</div><div style="text-align:right"><b>PILIQI</b>Version 1.4.0</div></div>'
     '<h3>Établissement</h3>'+lignes([('Société','SAS Mobile Express · SIREN 005 569 900'),('Établissement','Montreuil · Croix-de-Chavaux'),('SIRET','005 569 900 00029'),('Version de PILIQI','1.4.0 (version majeure 1)'),('Attestation de l’éditeur établie le','15/01/2027')])+
     '<h3>Volet 2 · signature du représentant légal de la société</h3>'+lignes([('Signataire','S. Haddad, représentant légal de SAS Mobile Express'),('Signé le','15/01/2027 à 10:42'),('Manière de signer','Dans l’application, avec le code du courrier recommandé envoyé au nom du représentant légal'),('État','Signé')])+
     '<p><small>'+LOI+'</small></p>'
     '<div class="pied">Volet 2 signé, à conserver avec l’attestation de l’éditeur (volet 1) de la version majeure 1 de PILIQI.</div></article>')
    fabrique(nom,'images-module-06/N6.7-attestation-signee.html','PDF du volet 2 signé de l’attestation',
      'Volet 2 signé · attestation de la caisse sécurisée','Fichier PDF téléchargé : attestation-volet-2-signe-MTR-1.4.0.pdf',art,[
      li_nouveau('PDF du volet 2 signé','le fichier PDF que donne « Télécharger le volet 2 signé » de l’écran de l’attestation, lu dans une fenêtre : l’établissement, la version, le signataire, la date et l’heure de la signature','caisse-et-clotures.md l. 118'),
      li_ajout('le volet 2 est signé par le représentant légal de la société, dans l’application par le propriétaire qui a validé la société en saisissant le code du courrier recommandé (caisse-et-clotures.md l. 118).'),
      li_ajout('les mêmes références de loi que l’attestation de l’éditeur (caisse-et-clotures.md l. 117).')],
      'E229','Volet 2 signé · PDF','aperçu','Le PDF du volet 2 signé de l’attestation (signataire S. Haddad, le 15/01/2027 à 10:42) lu dans une fenêtre.','caisse-et-clotures.md l. 117 et l. 118')

# ================= E230 : PDF du reçu de paiement =================
def e230():
    nom='N6.5-pdf-recu-paiement-serie-rp'
    art=('<article class="w20-papier" aria-label="Reçu de paiement RP-MTR-2027-000001">'
     '<div class="ent"><div>'+ENT_SOC+'</div><div style="text-align:right"><b>Reçu de paiement</b>RP-MTR-2027-000001</div></div>'
     '<p><span class="filigrane">Ce reçu n’est pas une facture</span></p>'
     '<h3>Paiement</h3>'+lignes([('Reçu le','27/11/2027'),('Client','SAS Nettoyage Pro Est'),('Mode','Virement'),('Montant','118,04 €'),('Référence','VIR 20271127-685'),('Enregistré par','H. Perrin')])+
     '<h3>Documents réglés</h3>'+tbl(['Document','Montant imputé'],[['FAC-MTR-2027-000394','118,04 €']],foot=['Total','118,04 €'],nums=(1,))+
     '<div class="pied">Reçu de paiement de la série « RP » : il ne modifie jamais le document réglé.</div></article>')
    fabrique(nom,'images-module-1d/images-module-06-E6.5-fiche-paiement-recu.html','PDF du reçu de paiement RP-MTR-2027-000001',
      'Reçu de paiement · RP-MTR-2027-000001','Fichier PDF téléchargé : recu-RP-MTR-2027-000001.pdf',art,[
      li_nouveau('PDF du reçu de paiement','le fichier PDF que donne « Télécharger le reçu (PDF) » de la fiche d’un paiement, lu dans une fenêtre : numéro de la série « RP », date, client, mode, montant, référence et documents réglés','documents-de-vente.md l. 106'),
      li_ajout('chaque encaissement donne un reçu de paiement en PDF, numéroté sur la série « RP » de l’établissement ; il n’est pas une facture et ne modifie jamais le document (documents-de-vente.md l. 32 ; documents-de-vente.md l. 106).'),
      li_ajout('la mention « Ce reçu n’est pas une facture » (documents-de-vente.md l. 106).')],
      'E230','Reçu de paiement · PDF','aperçu','Le PDF du reçu de paiement RP-MTR-2027-000001 (virement de 118,04 € de SAS Nettoyage Pro Est) lu dans une fenêtre.','documents-de-vente.md l. 32 ; documents-de-vente.md l. 106')

# ================= E187 : fichier de l'archive signée =================
def e187():
    nom='N6.6-fichier-archive-signee-exercice-clos'
    art=('<article class="w20-papier" aria-label="Archive signée CLE-MTR-2027-000001">'
     '<div class="ent"><div>'+ENT_SOC+'</div><div style="text-align:right"><b>Archive signée de la caisse</b>CLE-MTR-2027-000001</div></div>'
     '<h3>Archive</h3>'+lignes([('Exercice','CLE-MTR-2027-000001'),('Période','20/03/2027 au 31/12/2027'),('Produite le','01/01/2028 à 00:00'),('Taille','18,4 Mo'),('Conservée jusqu’au','31/12/2037'),('Vérification','Intègre')])+
     '<h3>Ce que le fichier contient</h3><ul>'
     '<li>le registre signé de la période : tickets, factures, avoirs, paiements, clôtures et événements, dans l’ordre de leurs horodatages ;</li>'
     '<li>les clôtures du jour, de Z-MTR-2027-000001 à Z-MTR-2027-000287 ;</li>'
     '<li>les 10 clôtures du mois, de CLM-MTR-2027-000001 à CLM-MTR-2027-000010 ;</li>'
     '<li>la clôture de l’exercice CLE-MTR-2027-000001 et ses grands totaux perpétuels.</li></ul>'
     '<h3>Empreinte et signature</h3><p><small>Empreinte SHA-256 : '+EMP+'<br>Signature Ed25519 : '+SIG+'</small></p>'
     '<div class="pied">Le format de l’administration n’est pas encore publié : PILIQI remet son archive signée, dans son format · les données de la caisse se conservent dix ans, sans aucune purge.</div></article>')
    fabrique(nom,'images-module-06/N6.6-archives-de-la-caisse.html','Archive signée de l’exercice CLE-MTR-2027-000001',
      'Archive signée · CLE-MTR-2027-000001','Fichier téléchargé : archive-caisse-CLE-MTR-2027-000001 · 18,4 Mo',art,[
      li_nouveau('Fichier de l’archive signée','le contenu du fichier que donne « Télécharger » de la page des archives pour l’exercice clos CLE-MTR-2027-000001, lu dans une fenêtre : période, contenu, empreinte, signature, conservation','caisse-et-clotures.md l. 66 et l. 67'),
      li_ajout('l’exercice clos donne une archive signée, conservée dix ans, sans aucune purge (caisse-et-clotures.md l. 66 ; conservation-et-effacements.md l. 16).'),
      li_ajout('le format de l’administration n’est pas encore publié : PILIQI remet son archive signée, dans son format (caisse-et-clotures.md l. 67).')],
      'E187','Archive signée · fichier','aperçu','Le fichier de l’archive signée de l’exercice CLE-MTR-2027-000001 : période, contenu, empreinte, signature, conservation.','caisse-et-clotures.md l. 66 ; caisse-et-clotures.md l. 67')

# ================= E228 : PDF de l'état du stock =================
def e228():
    nom='N5.12-fichier-pdf-etat-stock-date-telecharge-piece-joi'
    s=nettoyer(lire('images-module-1d/images-module-05-E5.12-pdf-etat-du-stock.html'))
    s=titre(s,'Fichier PDF de l’état du stock au 30/11/2027'); s=marques(s); s=papier(s)
    art=('<article class="w20-papier" aria-label="État du stock au 30/11/2027">'
     '<div class="ent"><div><b>SAS Mobile Express</b>Montreuil · Croix-de-Chavaux (MTR)</div><div style="text-align:right"><b>État du stock</b>au 30/11/2027</div></div>'
     '<h2>État du stock au 30/11/2027</h2><p><small>Chaque produit suivi en stock de l’établissement, au coût moyen. Quantités du grand livre, sans comptage.</small></p>'
     +tbl(['Référence','Nom','Quantité','Coût moyen','Valeur HT','Dernière vente'],[
      ['BAT-EXT10','Batterie externe 10 000 mAh','32','11,40 €','364,80 €','29/11/2027'],['CAB-USBC1','Câble USB-C 1 m','120','3,10 €','372,00 €','30/11/2027'],
      ['CHG-USBC20','Chargeur USB-C 20 W','45','8,90 €','400,50 €','28/11/2027'],['COQ-IP15','Coque silicone iPhone 15','64','5,40 €','345,60 €','27/11/2027'],
      ['ECO-BT','Écouteurs Bluetooth','18','21,30 €','383,40 €','22/11/2027'],['FILM-A15','Film de protection écran','150','1,85 €','277,50 €','26/11/2027']],nums=(2,3,4))+
     '<div class="pied">État établi le 03/12/2027 par H. Perrin · page 1 sur 4 · le total de l’établissement suit le dernier produit, page 4.</div></article>')
    fen=fenetre('État du stock au 30/11/2027 · fichier PDF','Fichier téléchargé : etat-du-stock-MTR-2027-11-30.pdf · 4 pages',art,PIED_FERMER,large=True,extra='w20-lecture')
    s=remplacer_fenetre(s,fen)
    s=bande(s,[
      li_nouveau('Fichier PDF de l’état du stock','le fichier que donne « Télécharger le PDF » de la fenêtre « État du stock à une date », lu dans une fenêtre : il se télécharge en pièce jointe, et son contenu est l’aperçu','achats-et-stock.md l. 83'),
      li_ajout('chaque produit suivi en stock de l’établissement : référence, nom, quantité, coût moyen, valeur HT et date de sa dernière vente, puis le total de l’établissement en dernière page (achats-et-stock.md l. 83).'),
      li_ajout('« Quantités du grand livre, sans comptage » : l’établissement n’a pas de fiche de comptage validée à cette date (achats-et-stock.md l. 83).')])
    ecrire('images-module-05',nom,s)
    liens(nom,('Fermer','depart'))
    enreg('E228','images-module-05',nom,'État du stock · fichier PDF',CPT_HP,'aperçu','Le fichier PDF de l’état du stock au 30/11/2027 (première page), lu dans une fenêtre à la place de l’aperçu.','achats-et-stock.md l. 83')

if __name__=='__main__':
    for f in (e106,e108,e149,e229,e230,e187,e228): f(); print(f.__name__)
