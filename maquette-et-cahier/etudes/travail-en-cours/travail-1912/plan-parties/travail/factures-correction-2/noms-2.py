"""Met à jour sortie/etablissement/factures.noms.tsv : lecteur aligné sur TableDeTotaux, noms fournis à
etablissement/tableau-de-bord, signature fixée de factures_chercher_par_nom. Copie d'avant : avant-tour/factures.noms.tsv."""
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'
lignes = open(f'{P}/factures.noms.tsv', encoding='utf-8').read().rstrip('\n').split('\n')
T = '\t'


def rang(nom):
    for i, l in enumerate(lignes):
        if l.split(T)[0] == nom:
            return i
    raise KeyError(nom)


lignes[rang('AjouterAuxTotauxDesVentes')] = T.join([
    'AjouterAuxTotauxDesVentes', 'action',
    "(document émis, avoir ou événement de la répartition des encaissements) : appelle TableDeTotaux::ajouter(cle, montants) de chacune des quatre tables de totaux des ventes, "
    "INSERT … ON CONFLICT … DO UPDATE dans la transaction du geste, depuis les montants enregistrés ; tables inscrites au RegistreDesTotaux",
    'etablissement/factures', 'L21', 'fixé', 'vitesse-et-tables-de-totaux.md:22 à :27'])
lignes[rang('LireLesTotauxDesVentes')] = T.join([
    'LireLesTotauxDesVentes', 'lecture',
    "(table, portee, debut, fin) : TableDeTotaux::lirePeriode(portee, debut, fin) d'une des quatre tables de totaux des ventes, portée de l'établissement ou d'un vendeur, "
    "dans la portée de la session, par l'unique de la table",
    'etablissement/factures', 'L21', 'fixé', 'vitesse-et-tables-de-totaux.md:94'])
nouvelles = [
    ['totaux_ventes_jour', 'table de totaux',
     "(etablissement_id, jour, vendeur_id) unique ; HT et TTC nets, nombres de tickets, factures et avoirs, parts du HT, coût de sortie ; lue par LireLesTotauxDesVentes",
     'etablissement/factures', 'L21', 'fixé', 'factures.donnees-2.md, totaux_ventes_jour ; vitesse-et-tables-de-totaux.md:22'],
    ['totaux_ventes_taux_jour', 'table de totaux',
     "une ligne par établissement, jour, territoire, taux et nature (biens, services, marge, oss, exonere, autoliquide, hors_champ) ; lue par LireLesTotauxDesVentes",
     'etablissement/factures', 'L21', 'fixé', 'factures.donnees-2.md, totaux_ventes_taux_jour ; vitesse-et-tables-de-totaux.md:24'],
    ['totaux_produits_jour', 'table de totaux',
     "une ligne par établissement, jour et produit (quantités et HT) ; lue par LireLesTotauxDesVentes",
     'etablissement/factures', 'L21', 'fixé', 'factures.donnees-2.md, totaux_produits_jour ; vitesse-et-tables-de-totaux.md:27'],
    ['totaux_clients_jour', 'table de totaux',
     "une ligne par établissement, jour et client (HT et TTC) ; lue par LireLesTotauxDesVentes",
     'etablissement/factures', 'L21', 'fixé', 'factures.donnees-2.md, totaux_clients_jour ; vitesse-et-tables-de-totaux.md:27'],
    ['DernieresVentes', 'lecture',
     "(portee : établissement, ou vendeur sans facture.view_toutes) : six derniers documents émis (date_emission IS NOT NULL, jamais un brouillon), "
     "ORDER BY date_emission DESC, id DESC LIMIT 6, par factures_liste_idx ou factures_vendeur_idx, sans tri (essayé)",
     'etablissement/factures', 'L21', 'fixé', 'factures.donnees-3.md, « Lectures fournies à d’autres parties » ; tableau-de-bord.md:30'],
    ['FacturesAEncaisser', 'lecture',
     "(portee : établissement, ou vendeur sans facture.view_toutes) : cinq premières factures émises encore dues (restant_du > 0), "
     "ORDER BY date_echeance, id LIMIT 5, par factures_a_encaisser_idx ou factures_a_encaisser_vendeur_idx, sans tri (essayé)",
     'etablissement/factures', 'L22', 'fixé', 'factures.donnees-3.md, « Lectures fournies à d’autres parties » ; tableau-de-bord.md:34-36'],
    ['PreuvesEtVisasASuivre', 'lecture',
     "(etablissement) : états de preuve « À fournir » ou « Incomplète » par échéance (etats_preuve_facture, proposée) et bordereaux dont le visa approche, "
     "sans visa ni annulation, ORDER BY visa_au_plus_tard_le, id, par bordereaux_detaxe_a_viser_idx, sans tri (essayé)",
     'etablissement/factures', 'L21', 'fixé', 'factures.donnees-3.md, « Lectures fournies à d’autres parties » ; territoires-et-ventes-hors-de-france.md:97'],
    ['factures_chercher_par_nom', 'fonction de la base',
     "(p_texte text) RETURNS SETOF bigint, SECURITY DEFINER, propriétaire piliqi_migrations : id des factures de l'établissement du contexte dont le nom du client contient le texte, "
     "3 caractères au moins, \\ % _ échappés, par factures_recherche_trgm_idx ; relus sous la sécurité des lignes",
     'etablissement/factures', 'L21', 'fixé', 'factures.donnees-3.md, fonctions de lecture hors portée ; tables-de-la-base.md:106'],
]
i = rang('FactureEmise')
for n in reversed(nouvelles):
    assert len(n) == 7
    lignes.insert(i, T.join(n))
open(f'{P}/factures.noms.tsv', 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
print(len(lignes) - 1, 'noms')
