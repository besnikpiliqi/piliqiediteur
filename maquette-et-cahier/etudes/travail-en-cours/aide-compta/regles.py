import sys
B='/home/user/piliqiediteur/.claude/rules/'
DC=' (décision de Claude, option recommandée).'
AP=[
('commun/cloture-et-comptes-annuels.md','CCB31','  - ',[
 "[CCB65] Les écritures d'inventaire en `408`, `418`, `486` et `487` s'extournent au premier jour de l'exercice suivant (PCG, art. 1214-40, 1214-41 et 1214-48), ou au premier jour du premier mois ouvert quand ce mois est figé ; à la clôture, PILIQI propose ces extournes, que qui tient la comptabilité valide ; le stock, les amortissements et les dépréciations ne s'extournent jamais"+DC,
 "[CCB66] Travail d'inventaire « Impôt sur les sociétés » : `695` au débit, `444` au crédit (PCG, art. 1214-44), proposé d'après la dernière estimation enregistrée, corrigé si besoin et validé en dernier ; « Sans objet » quand aucun impôt n'est dû ; il n'existe pas pour une entreprise individuelle"+DC,
 "[CCB67] Entreprise individuelle : à la clôture, `108` se solde en `101` ; le résultat, `120` ou `129`, passe en `101` à l'ouverture de l'exercice suivant (PCG, art. 1211-10)."]),
('commun/cloture-et-comptes-annuels.md','CCB32','  - ',[
 "[CCB68] À la déclaration contrôlée, sans option pour les créances acquises, seules les dotations aux amortissements se proposent ; le stock, `408`, `418`, `486` et `487` ne se proposent pas"+DC]),
('commun/cloture-et-comptes-annuels.md','CCB19','    - ',[
 "[CCB71] « Noter une formalité » (dépôt des comptes) et « Noter un dépôt » (comptes déposés au greffe) écrivent le même dépôt : noté une fois, il arrête le rappel et se voit sur les deux pages"+DC]),
('commun/banque-et-rapprochement.md','CCB35','  - ',[
 "[CCB69] Le premier relevé importé crée le compte bancaire, son journal et son compte `512`, d'après l'IBAN du fichier CAMT.053, OFX ou CFONB 120, que la personne saisit pour un CSV"+DC]),
('commun/banque-et-rapprochement.md','CCB38','    - ',[
 "[CCB70] « Vers : Compte » classe une opération sans document sur un compte du plan, au brouillard : `5112` remise de chèques, `5116` virement déjà encaissé, `5117` titres, `530` dépôt ou retrait d'espèces, `58` virement entre deux comptes de la société ; une part peut être négative ; `4711` se refuse, « Mettre en attente » y menant"+DC]),
('commun/ecritures-comptables.md','CPT49','  - ',[
 "[CPT80] ligne « Immobilisation » d'une charge validée : au débit, le compte du bien (`205` logiciel, `2154` matériel industriel, `2181` agencements, `2182` véhicule, `2183` matériel de bureau et informatique, `2184` mobilier) au HT et à la TVA non déductible, et la TVA déductible en `44562` ; au crédit, `404` du fournisseur, que son paiement solde comme `401` (PCG, art. 1214-40)"+DC[:-1]+' ;']),
('societe/charges.md','CHT38','      - ',[
 "[CHT96] Valider une ligne « Immobilisation » demande le compte du bien, sa date de mise en service et sa durée"+DC]),
('societe/charges.md','CHT52','    - ',[
 "[CHT97] Le propriétaire et l'administrateur notent leurs frais par « Ajouter une charge » et leurs trajets par « Ajouter un trajet », dans « Charges » filtrée sur « Indemnités kilométriques »"+DC]),
]
for f,ap,pre,R in AP:
    p=B+f; L=open(p,encoding='utf-8').read().split('\n')
    i=[k for k,l in enumerate(L) if '['+ap+']' in l]; assert len(i)==1,(ap,i)
    i=i[0]; ind=L[i][:len(L[i])-len(L[i].lstrip())]
    print(f,ap,repr(ind),repr(L[i+1][:60]))
    if '--ecrit' in sys.argv:
        for k,r in enumerate(R):
            assert r[:8] not in '\n'.join(L)
            L.insert(i+1+k,pre+r)
        s='\n'.join(L)
        if f.endswith('ecritures-comptables.md'):
            a="la TVA déductible en `44566`, la part non déductible dans la charge, `401` ou `4216` (note de frais) au crédit"
            assert s.count(a)==1
            b="[CPT49] charge validée : "; assert s.count(b)==1; s=s.replace(b,"[CPT49] charge validée, hors une ligne « Immobilisation » : ")
        open(p,'w',encoding='utf-8').write(s)
