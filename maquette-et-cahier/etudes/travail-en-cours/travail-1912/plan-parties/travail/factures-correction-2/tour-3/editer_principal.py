import pathlib, sys
S = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement')

def rep(nom, old, new, n=1):
    p = S / nom
    t = p.read_text(encoding='utf-8')
    c = t.count(old)
    if c != n:
        sys.exit(f'{nom}: {c} occurrence(s) au lieu de {n} pour : {old[:90]!r}')
    p.write_text(t.replace(old, new), encoding='utf-8')

def ligne(nom, debut, new):
    p = S / nom
    lignes = p.read_text(encoding='utf-8').split('\n')
    idx = [i for i, l in enumerate(lignes) if l.startswith(debut)]
    if len(idx) != 1:
        sys.exit(f'{nom}: {len(idx)} ligne(s) commençant par {debut[:80]!r}')
    lignes[idx[0]] = new
    p.write_text('\n'.join(lignes), encoding='utf-8')

F = 'factures.md'
ligne(F, "- « Paiement par lien » (`abonnements-formules.md`:26) : « Lien de paiement » (K1)",
      "- « Paiement par lien » (`abonnements-formules.md`:26) garde « Lien de paiement » (K1) et ses gestes par `GardeDesFonctions` de societe/fonctions-et-options (`:31`, `:55`) ; messages, cabinet, « Devis en ligne » et forfait : `factures.ecrans.md`, « Fonctions et forfait » ; décision de l'éditeur à écrire dans les règles : section 9, point 21.")
rep(F, "- `GardeDesFonctions` · garde · pris à societe/fonctions-et-options\n",
       "- `GardeDesFonctions` · garde · pris à societe/fonctions-et-options\n- `TvaDeLaPeriode` · lecture · pris à societe/tva\n")
rep(F, "- `sans_casse_ni_accents` · fonction de la base · pris à commun/tables-de-la-base\n",
       "- `sans_casse_ni_accents` · fonction de la base · pris à commun/tables-de-la-base\n- `fuseau_du_territoire` · fonction de la base · pris à commun/tables-de-la-base\n")
rep(F, "écrite par `NoterUnePreuve`, lue par `PreuvesEtVisasASuivre`",
       "écrite par `AjouterPreuveOperationAction` et l'annulation d'une preuve, lue par `PreuvesEtVisasASuivre`")
rep(F, "\n\nFichiers gardés et adaptés, un à un : `factures.donnees-4.md`, « Code existant repris ». Rien n'existe pour les modèles répétés, le bon de livraison, la réservation non honorée, le compte des factures, `tickets_bordereau_detaxe` ni les quatre tables de totaux : tout s'écrit neuf.",
       "\n\nFichiers gardés et adaptés, un à un, et ce qui s'écrit neuf : `factures.donnees-4.md`, « Code existant repris ».")
ligne(F, "21. Trou : décision de l'éditeur, pas encore dans les règles",
      "21. Trou : décision de l'éditeur, pas encore dans les règles : le paiement par un lien Stripe sort des fonctions payantes et entre dans le forfait, à 0,20 € HT par transaction pour tous (clients d'un cabinet hors de PILIQI compris), commissions montrées dans l'espace de l'éditeur ; `abonnements-formules.md`:26 et :31 font encore de « Paiement par lien » une fonction. Proposition : le plan suit les règles en vigueur jusqu'à leur changement ; alors K1 perd la garde `GardeDesFonctions` et son message, sans montant de commission dans l'établissement, comptée par etablissement/lien-de-paiement ou etablissement/paiement-en-ligne.\n"
      "22. Question : onglets Tous, Actifs, Suspendus, Arrêtés des modèles répétés : N26.5 (390 pixels) les montre, N6.13 (1280 pixels) non, et aucune règle ne les fixe (`ecrans.md`:36 ne dit que les cartes au téléphone). (a), appliquée en attendant : ces quatre onglets aux deux largeurs, la liste lue par `(etablissement_id, etat, prochaine_date, id)` ; (b) : aucun onglet. Écarts N26.5 et N6.13 de `factures.ecrans-2.md`.\n"
      "23. Trou : le client comptoir est une fiche (`catalogue.md`:61–64), mais aucune règle ne dit s'il entre dans `totaux_clients_jour` (`vitesse-et-tables-de-totaux.md`:27), qui sert au cumul d'un client identifié (`catalogue.md`:83). Proposition, appliquée et essayée : il n'y entre jamais (`AjouterAuxTotauxDesVentes` saute sa fiche), ses ventes comptant dans les autres totaux.")
rep(F, "`factures.ecrans.md` (écrans en bref, droits, 59 familles de boutons : effet, droit, écriture, jeton, journal d'audit)",
       "`factures.ecrans.md` (écrans en bref, fonctions et forfait, droits, 59 familles de boutons : effet, droit, écriture, jeton, journal d'audit)")
rep(F, "`factures.donnees-4.md` (essai du SQL, tests des actions",
       "`factures.donnees-4.md` (écarts avec cahier/2, essai du SQL, tests des actions")
print('principal : fait')
