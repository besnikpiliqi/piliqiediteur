import os, sys, json
racine = sys.argv[1]
fort = ['trop retenu','trop_retenu','trop-retenu','application_fee','fr_','QW30','vous seront rendus','commissions_mois','commissions_paiement_en_ligne','ommission','0,22','0,217','0,24 €','retenue par Stripe','retenu par Stripe','Stripe retient','Stripe retenant','W30-','remboursement de PILIQI','remboursements de PILIQI','remboursement partiel']
second = ['hors taxes', 'forfait propre', 'tarifs_propres', 'Encaissée', 'avoir de PILIQI', 'avoirs de PILIQI', 'facture de PILIQI', 'factures de PILIQI', 'prix unitaire', 'tarifs_abonnement', 'factures_editeur', 'alerte de l\'éditeur', 'alertes de l\'éditeur', 'À traiter']
fichiers = ['.claude/rules/' + n for n in sorted(os.listdir(os.path.join(racine, '.claude/rules'))) if n.endswith('.md')] + ['CLAUDE.md', '.claude/feuille-de-route.md']
for f in fichiers:
    for i, l in enumerate(open(os.path.join(racine, f), encoding='utf-8').read().split('\n'), 1):
        if any(x in l for x in fort):
            continue
        t = [x for x in second if x in l]
        if t:
            print(f.replace('.claude/rules/', ''), i, len(l), t, '|', l[:150])
