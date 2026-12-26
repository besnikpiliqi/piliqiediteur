import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/plan/'
def ligne(pid,nom):
    for l in open(P+pid+'.md',encoding='utf-8').read().split('\n'):
        c=re.split(r'(?<!\\)\|',l)
        if len(c)==7 and c[1].strip()==nom: return c
    raise SystemExit(('absente',pid,nom))
R={}
def r(pid,b,e,q,t,g): R.setdefault(pid,[]).append((b,e,q,t,g))
def comme(pid,b,e,q,de,nom):
    c=ligne(de,nom); r(pid,b,e,q,c[4].strip(),c[5].strip())
S={'etablissement/avoirs':['Envoyer'],'etablissement/devis':['Modifier'],'etablissement/livre-de-police':['Inscrire la suite du lot','Imprimer les étiquettes'],'etablissement/produits':['Imprimer l’étiquette'],'etablissement/paiement-en-ligne':['Brancher le compte de Mobile Express · Montreuil · Croix-de-Chavaux'],'societe/associes-et-dividendes':['Déposer une décision signée'],'societe/credit-de-tva-et-prorata':['Choisir le régime de TVA'],'societe/tva':['Ajouter cette fonction']}
r('etablissement/factures','Relancer la transmission','E9.3','Redépose tout de suite une facture qu’un incident a arrêtée, sous la même référence.','`transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`','`facture-electronique.md:111`')
comme('etablissement/paiement-en-ligne','Envoyer par e-mail','E23.6','Envoie la facture au client, avec le lien de paiement quand il est joint.','etablissement/factures','Envoyer par e-mail')
r('etablissement/paiement-en-ligne','Continuer vers Stripe','N23.6','Garde l’accord sur la commission et ouvre chez Stripe la connexion du compte de l’établissement.','`connexions_stripe_en_cours`','`integrations-et-paiement-en-ligne.md:17`')
comme('etablissement/retenues-a-encaisser','Enregistrer l’encaissement','N8.6','Dans la fenêtre d’« Encaisser », enregistre l’encaissement de la retenue, avec son reçu.','etablissement/retenues-a-encaisser','Encaisser')
comme('etablissement/sejours-en-cours','Ajouter à la note','N8.11','Dans la fenêtre d’« Ajouter », inscrit la ligne sur la note du séjour.','etablissement/sejours-en-cours','Ajouter')
r('etablissement/taxe-de-sejour','Ajouter','C8.7, N8.1','Dans la fenêtre, enregistre l’hébergement et ses prestations, ou le tarif voté.','`hebergements`, `tarifs_taxe_sejour`','`hebergement-chantiers-location.md:25`, `hebergement-chantiers-location.md:38`')
r('etablissement/avoirs-fournisseur','Joindre la pièce','E20.3','Joint la note du fournisseur à l’avoir, une fois les contrôles du fichier passés.','`fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents`','achats-et-stock.md:30, emails-audit-fichiers.md:102')
r('etablissement/caisse','Envoyer par e-mail','N6.2','Envoie le ticket retrouvé à l’adresse du client.','`envois_documents`','emails-audit-fichiers.md:25, emails-audit-fichiers.md:26')
r('etablissement/factures-d-achat','Ajouter une copie lisible','E20.2, N20.2','Ajoute une copie lisible à la pièce d’un achat validé, l’original gardé.','`fichiers_en_controle`, `pieces_fournisseur`, `place_documents`','achats-et-stock.md:30, achats-et-stock.md:31')
comme('etablissement/factures-d-achat','Émettre l’avoir','F5.8','Émet l’avoir sur cet achat ; sans numéro de note, il attend la note du fournisseur.','etablissement/avoirs-fournisseur','Émettre l’avoir')
r('etablissement/factures-d-achat','Je n’ai pas ce document','N15.5','Répond à la question du comptable que le document manque.','`questions_pieces`','echanges-cabinet-client.md:26')
for b,q in [('Envoyer 3 fichiers','Envoie les fichiers au contrôle, puis les joint à la pièce.'),('Envoyer 1 fichier','Envoie le fichier au contrôle, puis le joint à la pièce.'),('Ajouter 1 fichier','Ajoute la page oubliée à la pièce validée.'),('Joindre 3 fichiers','Joint les documents, avec leur libellé, à côté de la pièce.')]: comme('etablissement/factures-d-achat',b,'N20.1',q,'etablissement/factures-d-achat','Envoyer (fichiers joints)')
r('etablissement/livre-de-police','Joindre le récépissé','E12.1, N12.1','Joint le fichier du récépissé à la déclaration préalable de la société.','`declarations_prealables`, `fichiers_en_controle_societe`','livre-de-police-et-occasion.md:16')
r('etablissement/livre-de-police','Changer','E12.1, N12.1','Saisit un nouveau récépissé, l’ancien restant dans l’historique.','`declarations_prealables`, `fichiers_en_controle_societe`','livre-de-police-et-occasion.md:16')
r('etablissement/livre-de-police','Modifier','E12.1, N12.1','Note l’ancien livre papier, une seule fois, avec sa clôture et le lieu où il est rangé.','`livres_police`','livre-de-police-et-occasion.md:17')
r('societe/charges','Ajouter le type','E9.7','Dans la fenêtre, crée le type de la société sous un type de PILIQI.','`types_de_charge_de_la_societe`','charges-et-tva.md:31')
r('societe/charges','Archiver','E9.7','Dans la fenêtre, archive un type qui sert.','`types_de_charge_de_la_societe`','charges-et-tva.md:31')
r('societe/charges','Choisir un autre fichier','N10.9','Envoie au contrôle un autre fichier pour la carte grise refusée.','`fichiers_en_controle_societe`','charges-et-tva.md:51')
comme('societe/credit-de-tva-et-prorata','Enregistrer la correction','N10.3','Dans la fenêtre de « Corriger avec un motif », enregistre le prorata corrigé.','societe/credit-de-tva-et-prorata','Corriger avec un motif')
comme('societe/parametres-fiscaux','Changer le rythme','E3.1, N3.12','Ouvre la fenêtre du rythme de la CA3, qui l’enregistre avec sa date d’effet.','societe/parametres-fiscaux','Enregistrer (rythme de la CA3)')
r('societe/parametres-fiscaux','Confirmer la date','E3.1, N3.12','Confirme le mois de fin d’exercice.','`societes`','societe-et-etablissements.md:72')
n=0
for pid in sorted(set(R)|set(S)):
    f=P+pid+'.md'; s=open(f,encoding='utf-8').read(); i=s.index('\n### Sans effet\n') if '\n### Sans effet\n' in s else None
    a=s.index('## Boutons qui enregistrent'); fin=min(x for x in [s.find('\n### Sans effet',a),s.find('\n## ',a+5)] if x>0)
    deja=s[a:fin]
    add=[f'| {b} | {e} | {q} | {t} | {g} |' for b,e,q,t,g in R.get(pid,[]) if f'\n| {b} |' not in deja]
    s=s[:fin].rstrip('\n')+('\n'+'\n'.join(add) if add else '')+'\n'+s[fin:]; n+=len(add)
    if pid in S:
        m='\n### Sans effet\n\n'; new=[f'- {b}' for b in S[pid] if f'\n- {b}\n' not in s]
        if m in s: s=s.replace(m,m+''.join(x+'\n' for x in new),1)
        else:
            a=s.index('## Boutons qui enregistrent'); k=s.find('\n## ',a+5); s=s[:k].rstrip('\n')+'\n\n### Sans effet\n\n'+'\n'.join(new)+'\n'+s[k:]
        n+=len(new)
    open(f,'w',encoding='utf-8').write(s)
print(n)
