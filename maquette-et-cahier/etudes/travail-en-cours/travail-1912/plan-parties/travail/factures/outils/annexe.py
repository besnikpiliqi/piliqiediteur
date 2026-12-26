import json,re,collections,sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
T=P+'travail/factures/'
E=json.load(open(P+'donnees/parties/etablissement/factures.ecrans.json',encoding='utf-8'))
inv=json.load(open(T+'inventaire.json',encoding='utf-8'))
FAM=collections.OrderedDict()
for l in open(T+'outils/familles.txt',encoding='utf-8'):
    f=[x.strip() for x in l.rstrip('\n').split(' ¦ ')]
    FAM[f[0]]=f[1:]
CLIENTS={'Atelier Mobile Bruxelles SRL','SAS Nettoyage Pro Est','Association Les Amis du Quartier','Mairie de Montreuil','Commune de Val-des-Roches','M. Hamon','Mme Dubreuil','M. et Mme Le Bihan','Mme Sophie Le Goff','Restaurant d’entreprise Les Quatre Vents','M. Paul Girard','J. Peeters'}
def code(c,b):
    l=b['lib'].strip(); cib=b['cible']; src=b['src']
    if b['autre']: return 'AUTRE'
    if l=='(sans libellé)': return 'D1'
    if re.match(r'^(Tout|Factures|Tickets|Tous|Actifs|Suspendus|Arrêtés)\d+$',l) or l in ('Tout','Tickets') or (l=='Factures' and c=='N7.5' and src=='ajout'): return 'L2'
    if l.startswith('À émettre ('): return 'G6'
    if re.match(r'^(Ventes|À émettre|À encaisser|En retard)',l): return 'L1'
    if '↕' in l: return 'L3'
    if l=='Colonnes': return 'L4'
    if re.match(r'^\d+$',l) or l=='Suivant': return 'L5'
    if l=='i' or l.startswith('i [') or l.startswith('En savoir plus'): return 'D2'
    if l=='Sélectionnez une option': return 'D3'
    if l=='Annuler' and b['sorte']=='mène à': return 'D4'
    if l in ('Annuler','Fermer'): return 'D5'
    if l=='Imprimer un bon de livraison': return 'D6'
    if l=='Imprimer': return 'D7'
    if l=='Télécharger le PDF': return 'D8'
    if l=='Réimprimer': return 'D9'
    if l=='Aperçu': return 'D10'
    if l=='Factures': return 'G1'
    if l.startswith('Nouvelle facture'): return 'G2'
    if l.startswith('Voir <n°>') or l.startswith('Voir TK') or l.startswith('Voir FAC') or l=='<n°>' or l.startswith('FAC-'): return 'G3'
    if l=='Voir le brouillon': return 'G4'
    if l=='Modèles répétés': return 'G5'
    if l=='Chercher un client': return 'C1'
    if l=='Nouveau client' or (l=='Créer' and ('E4.2' in cib or (c=='E4.4' and 'E4.10' in cib))): return 'C2'
    if l in CLIENTS: return 'C3'
    if l in ('Ajouter un produit','Ajouter un service'): return 'C4'
    if l in ('Ajouter un débours','Déplacer','Supprimer','Vente sans fiche nominative'): return 'C5'
    if l=='Ajouter une nuitée': return 'C6'
    if l=='Créer': return 'W1'
    if l=='Créer & Ajouter un autre': return 'W2'
    if l=='Transformer en facture': return 'T1'
    if l in ('Nouveau modèle','Créer le modèle'): return 'M1'
    if l in ('Suspendre','Reprendre','Arrêter'): return 'M2'
    if l=='Émettre la sélection': return 'M3'
    if l=='Noter une preuve' or (l=='Noter' and c=='N7.4'): return 'P1'
    if l=='Annuler la preuve': return 'P2'
    if l.startswith('Télécharger'): return 'P3'
    if l=='Noter le bordereau': return 'X1'
    if l=='Noter le visa': return 'X2'
    if l=='Noter l’annulation' or (l=='Noter' and c=='N7.6'): return 'X3'
    if l=='Rembourser la détaxe' or (l=='Rembourser' and c=='N7.6'): return 'X4'
    if l=='Régulariser la vente': return 'Y1'
    if l=='Émettre l’avoir et la facture': return 'Y2'
    if l.startswith('Encaisser la retenue'): return 'H2'
    if l.startswith('Encaisser'): return 'R1'
    if l=='Contre-passer': return 'R2'
    if l.startswith('Envoyer') or l.startswith('Relancer') and not l.startswith('Relancer la transmission'): return 'R3'
    if l=='Voir le message envoyé': return 'R4'
    if l=='Avoir': return 'R5'
    if l=='Noter le remboursement' or l=='Rembourser': return 'R6'
    if l=='Lien de paiement': return 'K1'
    if l in ('Créer le lien','Nouveau lien','Créer un nouveau lien'): return 'K2'
    if l=='Retirer le lien': return 'K3'
    if l=='Copier le lien': return 'K4'
    if l.startswith('Payer'): return 'K5'
    if l=='Signaler un départ sans paiement': return 'H1'
    if l=='Relancer la transmission': return 'E1'
    if l.startswith('Redéposer'): return 'E2'
    if l=='Retransmettre': return 'E3'
    if l=='Annuler et refaire': return 'E4'
    return None
AUTRE_PARTIE={'E12.6':'etablissement/caisse, etablissement/factures-d-achat, etablissement/produits, commun/a-faire','N23.3':'etablissement/lien-de-paiement (page publique, notice des traceurs, pages du site)','N7.3':'etablissement/devis (e-mail d’un devis)'}
INFO={
'C8.2':('Créer Facture : taux réduit des travaux sans certification (moins de 1 000 € TTC, travaux d’urgence)','vente'),
'C9.1':('Fiche d’une facture rejetée (213) ou refusée (210) : « Annuler et refaire », fenêtre avec code de double authentification','voir'),
'E12.6':('Facture d’un établissement « Objets d’occasion » : avertissement à 10 000 €, mode « Reprise », reprise déjà utilisée','vente'),
'E21.4':('Créer Facture : soins sans fiche nominative','vente'),
'E23.1':('Fiche d’une facture et son paiement en ligne : lien créé, nouveau lien, refus (compte non branché, facture soldée), paiement en attente, reçu, contesté, trop-perçu, remboursement à noter, messages envoyés','voir'),
'E23.2':('E-mail d’une facture avec « Payer en ligne », vu par le client','client'),
'E23.3':('Fenêtres « Envoyer par e-mail » et « Relancer » avec « Joindre le lien de paiement en ligne »','envoyer'),
'E26.5':('Liste des factures au téléphone, en cartes','voir'),
'E4.10':('Créer Facture : adresse, livraison, référence, entité publique, VIES indisponible ou non valide, adresse manquante (refus)','vente'),
'E4.4':('Créer Facture : fenêtre de création rapide d’un client','vente'),
'E6.15':('Créer Facture : ligne de débours, ligne exonérée et son motif','vente'),
'E6.2':('Liste des factures : lecture seule (établissement fermé, sans « Nouvelle facture »), vide, nature et recherche par numéro, puces « Transformé » et « Chèque impayé »','voir'),
'E6.3':('Fiches : encaisser (refus des espèces, titres-restaurant et date), acomptes déduits, garantie légale, ticket à transformer et réimprimer','voir'),
'E6.9':('Créer Facture : acomptes à déduire, référence et adresses, remise sur le total','vente'),
'E7.6':('Fiche d’une facture : encaisser (intervention urgente, refus sept jours), envoyer (premier envoi, client qui préfère le papier), devis signé hors de l’établissement, envois','voir'),
'E7.8':('Créer Facture : livraison intracommunautaire enlevée par le client','vente'),
'E8.3':('Créer Facture selon l’activité : certification manquante (refus), situation de chantier, meublé, réservation non honorée, restauration, sans attestation (refus), séjour','vente'),
'E8.4':('Fiches selon l’activité : chantier, retenue échue, séjour, séjour signalé, ticket de séjour','voir'),
'E9.3':('Liste avec « Transmission » et fiches : déposée, non transmise (incident), refusée par la conversion, refusée par le client, erreur de routage, rejetée','voir'),
'E9.5':('Créer Facture : circuit lu du client (plateforme agréée, e-reporting, entité publique, société non connectée)','vente'),
'F12.9':('Aperçu du PDF d’une facture','voir'),
'F6.10':('Fiche d’un ticket sans « Avoir » (sans l’autorisation)','voir'),
'F6.12':('Liste des factures sans encadré « Proposé »','voir'),
'F6.16':('Fiche d’une facture : numéro du reçu de paiement','voir'),
'F6.7':('Créer Facture : phrase sur l’acompte','vente'),
'F7.1':('Créer Facture : natures et mentions','vente'),
'F7.2':('Créer Facture : pays ou territoire','vente'),
'F7.7':('Fiche d’une facture : nature de l’opération','voir'),
'F9.1':('Fiche d’une facture : circuit réglementaire','voir'),
'N23.1':('Fiche d’une facture : lien de paiement retiré','voir'),
'N23.13':('Contre-passer un paiement en ligne d’un compte Stripe débranché : fiche, fenêtre, après','voir'),
'N23.3':('Fiche d’une facture après la relance','voir'),
'N26.20':('Liste des factures vue par un administrateur','voir'),
'N26.5':('Modèles de factures répétées au téléphone','vente'),
'N6.1':('Transformer en facture : nominal, client professionnel, et les refus (adresse manquante, déjà transformée, détaxe, repris par un avoir, ticket dû)','vente et avoir'),
'N6.13':('Liste des modèles répétés : vendeur, vide, remplie','vente'),
'N6.14':('Modèle répété : nouveau, refus du prix, suspendu, arrêter et après','vente'),
'N6.15':('« À émettre » : remplie, vide, refus du prix fixé','voir'),
'N7.12':('Imprimer un bon de livraison : rempli, sans bien, refus de quantité','voir'),
'N7.13':('Bon de livraison imprimé (aucun bouton)','voir'),
'N7.14':('Vente à distance dans l’Union : refusée (seuil dépassé sans guichet unique), au taux du pays, fiche','vente'),
'N7.3':('Aperçu de l’e-mail d’une facture','envoyer'),
'N7.4':('Preuves d’exonération : noter, refus (date future, déjà notée), export, établie par le client, à fournir, en retard, prouvée, intracommunautaire incomplète ou prouvée, lecture seule, annuler, modèle de déclaration','justifier'),
'N7.5':('Liste des factures vue par un observateur (sans « Nouvelle facture »)','voir'),
'N7.6':('Détaxe d’un ticket : aucun bordereau, avoir émis, bordereau noté, déjà noté, sous le seuil, annulation, visa, remboursement, sans visa dans le délai, société suspendue, visa hors délai, visa noté','justifier'),
'N7.7':('Régulariser une vente sans preuve de sortie : nominal, TVA en plus, preuve notée entre-temps, déjà régularisée','vente et avoir'),
'N9.7':('Redéposer (code de routage, code vide refusé) et Retransmettre','voir'),
}
out=[]; cov=collections.Counter(); manq=[]
tot=0; autres=0; ajouts=0
for ec in E['ecrans']:
    c=ec['code']; L=inv[c]
    pages=[re.sub(r'^(images-module-\d+-)?[A-Z]+\d+\.\d+-','',p['chemin'].split('/')[-1][:-5]) for p in ec['pages']]
    d=collections.OrderedDict()
    oth=[]
    for b in L:
        k=code(c,b)
        if k is None: manq.append((c,b['lib'])); continue
        tot+=1
        if b['src']=='ajout': ajouts+=1
        if k=='AUTRE': autres+=1; oth.append(b['lib'][:40]); continue
        cov[k]+=1
        lab=re.sub(r'\d[\d  ,.]*\s?€','…',b['lib'])
        lab=re.sub(r'(TK|FAC)-[A-Z]+-\d{4}-\d+','<n°>',lab)
        lab=re.split(r'(?<=[a-zé])(?=[A-Z0-9][a-zé])|(?<=Encaisser)(?=[A-ZR])|(?<=e-mail)(?=L)|(?<=Relancer)(?=L)',lab)[0][:40]
        if k=='L1': lab=re.match(r'^(Ventes|À émettre|À encaisser|En retard)',lab).group(1)
        if k=='L2': lab=re.sub(r'\d+$','',lab)
        if k=='G2': lab='Nouvelle facture'
        if k=='C3': lab='nom d’un client proposé'
        if k=='D1': d.setdefault(k,[]); continue
        if b['src']=='ajout': lab+='*'
        if b['zone']=='fenêtre': lab+=' (fenêtre)'
        d.setdefault(k,[]).append(lab)
    titre,qui=INFO[c]
    gal='' if ec['galerie']==c else f' (galerie {ec["galerie"]})'
    s=f'### {c}{gal} · {titre}\n\n- Vu par : {qui}. Pages ({len(pages)}) : {", ".join(pages)}.\n'
    parts=[]
    for k,v in d.items():
        cnt=collections.Counter(v)
        lv=', '.join(x if n==1 else f'{x} ×{n}' for x,n in cnt.items())
        parts.append(k if k=='D1' else f'{k} : {lv}')
    s+=f'- Boutons ({len(L)}) : '+' ; '.join(parts)
    if oth: s+=f' ; pages d’une autre partie ({len(oth)}) : {", ".join(oth)}, décrits dans {AUTRE_PARTIE[c]}'
    s+='.\n'
    out.append(s)
print('total',tot,'autres',autres,'ajouts',ajouts,'non classés',len(manq),manq[:20],file=sys.stderr)
unused=[k for k in FAM if cov[k]==0]
print('familles sans bouton',unused,file=sys.stderr)
json.dump({'tot':tot,'autres':autres,'ajouts':ajouts,'cov':cov},open(T+'compte.json','w'))
open(T+'ecrans-sections.md','w',encoding='utf-8').write('\n'.join(out))
# table des familles
rows=['| Code | Bouton | Ce qu’il fait | Droit | Enregistrement | Jeton | Audit | Nombre |','|---|---|---|---|---|---|---|---|']
for k,f in FAM.items():
    rows.append(f'| {k} | {f[0]} | {f[1]} | {f[2]} | {f[3]} | {f[4]} | {f[5]} | {cov[k]} |')
open(T+'familles-table.md','w',encoding='utf-8').write('\n'.join(rows)+'\n')
print(len('\n'.join(out)), len('\n'.join(rows)),file=sys.stderr)
