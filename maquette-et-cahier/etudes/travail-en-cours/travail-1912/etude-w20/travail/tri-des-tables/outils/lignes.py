import re,os,glob
R='/home/user/piliqiediteur/.claude/rules/'
files=sorted(glob.glob(R+'*.md'))
txt={os.path.basename(f):open(f).read().splitlines() for f in files}
C={
'annuites':r"amortissement",
'autorisations_societe':r"coche les autorisations|autorisations? de (la )?société",
'codes_confirmation':r"code du courrier",
'banque':r"relevés? bancaires?|opérations? bancaires?|compte bancaire de la société",
'decisions':r"décision(s)? (signée )?des associés",
'demande_inscription':r"demande d'inscription",
'demandes_personnes':r"demande d'une personne",
'cycle_pdp':r"cycle de vie|statuts? (de la|du) (facture|plateforme)",
'zone':r"zone de contrôle",
'journal_audit':r"journal d'audit (de la société|garde|se garde|chaîn)",
'lignes_charge':r"ligne(s)? (de la|d'une) charge|par taux",
'moyen_abo':r"moyen de paiement de l'abonnement",
'pieces_charge':r"pièce (de la|d'une) charge",
'pj_fourn':r"documents? de la fiche|fiche (d'un|du) fournisseur",
'regime_tva':r"régime de TVA (daté|en vigueur)|date d'effet du régime",
'rib':r"IBAN",
'sous_traitants':r"sous-traitants? ultérieur",
'taux_tva':r"taux de TVA (de chaque|par) territoire|taux (de chaque|des) territoires?",
'types_charge':r"types? de charge (de la société|propres?)",
'verif':r"revérification",
'violation':r"violation",
'transmission_prop':r"transmission de la propriété",
'immobilisations':r"immobilisation",
'sessions':r"sessions? (et appareils|du compte)",
'dsn':r"\bDSN\b",
'livraison_pdp':r"transmission(s)? (à|par) la plateforme|transmet(tre)? (à|par) (la plateforme|SUPER PDP)",
'actions_editeur':r"gestes de l'éditeur",
'abonnement':r"une seule ligne en cours|abonnement en cours",
'periodes':r"périodes? d'activité",
'paiement_en_ligne':r"comptes_paiement_en_ligne",
'liasse':r"liasse",
'piece_interne':r"pièce interne",
}
for k,p in C.items():
    hits=[]
    for f,L in txt.items():
        for i,l in enumerate(L,1):
            if re.search(p,l,re.I): hits.append(f"{f}:{i}")
    print(k,len(hits),' '.join(hits[:6]))
