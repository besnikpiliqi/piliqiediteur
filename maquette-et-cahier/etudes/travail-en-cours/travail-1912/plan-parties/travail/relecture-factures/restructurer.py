import json

R = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/relecture-factures'
v1 = {c['id']: c for c in json.load(open(f'{R}/constats-v1.json', encoding='utf-8'))}

def c(i, g, s, k, p, x):
    return {"id": i, "gravite": g, "section": s, "constat": k, "preuve": p, "correction": x}

L = []

# F01 : assembleur, exclusion de .relecture.md, sans la remarque des sous-titres
f = dict(v1['F01'])
f['constat'] = f['constat'].replace(" Le fichier principal ne nomme que factures.donnees.md (factures.md:93), et sa section 4 n'a pas les trois sous-titres de CONSIGNES.", " Le fichier principal ne nomme que factures.donnees.md (factures.md:93).")
f['constat'] += " De plus, les fichiers de relecture (`factures.relecture.md`), écrits dans le même dossier, seraient eux aussi pris pour des parties."
f['correction'] = f['correction'].replace("remplacer `r'\\.(ecrans|donnees)\\.md$'` par `r'\\.(ecrans|donnees)(-\\d+)?\\.md$'`", "remplacer `r'\\.(ecrans|donnees)\\.md$'` par `r'\\.(ecrans|donnees)(-\\d+)?\\.md$|\\.relecture\\.md$'`")
assert "relecture" in f['correction']
L.append(f)

# F02 : lectures d'un cabinet lié
f = dict(v1['F02'])
f['correction'] += " Les politiques permissives d'un même rôle s'additionnant (OR), chacune de ces fonctions filtre elle-même la société, le lien et les colonnes, même si une autre politique du rôle des migrations sur `factures` est large (voir F05)."
L.append(f)

# F03 : compte des factures, deux cas
L.append(c("F03", "important", "4. Données : compte des factures (`totaux_factures_jour`, `factures_compter_emission`)",
    "La fiche compte toute ligne `nature_document = 'facture'` qui reçoit un numéro. Elle compte donc deux sortes de factures que la règle exclut parce qu'elles remplacent une facture annulée par un avoir. (1) La facture rectificative de la procédure exceptionnelle de l'éditeur (`facture_rectifiee_id`, « procédure de régularisation ») : le lien existe, mais la condition l'ignore. (2) La facture de Y2 « Émettre l'avoir et la facture », qui régularise une vente sans preuve de sortie, et la nouvelle facture de E4 « Annuler et refaire » : elles n'ont aucune colonne qui les relie à la facture annulée. Le point ouvert 10 ne demande ce lien que pour E4. La partie dit pourtant que ces factures ne comptent pas (factures.md:74 ; tests « régularisation 0 » et « Annuler et refaire 0 », :137 ; « non comptée », ecrans.md:92). Comme le compte ne baisse jamais (`totaux_factures_jour_croissant`), l'erreur est définitive et se facture 0,30 € HT au-delà du nombre du mois. donnees-2:188 écrit « Ne se comptent pas encore », alors que le SQL de la fiche les compte.",
    "abonnements-formules.md:39 ; societe-et-etablissements.md:101, :103 et paiements-et-avoirs.md:67 (facture rectificative de la procédure de l'éditeur) ; factures.donnees.md:83 ; travail/essai-factures.sql:952 à :962 (condition sans lien) ; factures.ecrans.md:75 (Y2), :92 (E4) ; factures.md:74, :137, :161 (point 10) ; factures.donnees-2.md:184, :188 ; essai rejoué C6 : seule `facture_rectifiee_id`, aucune colonne pour Y2 ou E4 (travail/relecture-factures/complements.sortie.txt)",
    "Dans la fiche `factures` (factures.donnees.md, après la ligne :83), ajouter la colonne `facture_remplacee_id bigint` (nul ; action seule ; « facture annulée par un avoir que celle-ci remplace : « Annuler et refaire » (E4) ou régularisation d'une vente sans preuve de sortie (Y2) »). Elle porte `factures_remplacee_fk (etablissement_id, facture_remplacee_id) → factures (etablissement_id, id) ON DELETE RESTRICT`, l'unique `factures_remplacee_unique (etablissement_id, facture_remplacee_id)` et le contrôle `factures_remplacee_autre CHECK (facture_remplacee_id IS NULL OR facture_remplacee_id <> id)`. Dans factures.md:161 (point 10), remplacer « la facture remplacée après « Annuler et refaire » » par « la facture remplacée (E4, Y2) » (−15 caractères). Dans la règle d'écriture du compte (donnees-2:184, qui va à la partie propriétaire selon F04), remplacer « seules les `nature_document = 'facture'` (ni acompte, ni ticket, ni reçu) » par « seules les `nature_document = 'facture'` sans `facture_rectifiee_id` ni `facture_remplacee_id` (ni acompte, ni ticket, ni reçu, ni facture qui remplace une facture annulée par un avoir) ». Remplacer donnees-2:188 par « La facture rectificative (`facture_rectifiee_id`) et la facture de E4 ou de Y2 (`facture_remplacee_id`) ne se comptent pas ; les jours non comptés s'excluent à la lecture par la tâche de facturation (`abonnements.md:92`). » Ajouter aux tests de la fiche une facture rectificative, une régularisation et un « Annuler et refaire » non comptés."))

# F04 : qui écrit et qui lit le compte (option a du point 1), fusion de l'ancien F05
L.append(c("F04", "important", "4. Données : écriture et lecture du compte des factures (point ouvert 1)",
    "Le point ouvert 1 recommande l'option (a) : la table va à societe/fonctions-et-options et « écrite par son action dans la transaction d'émission ». C'est aussi ce que disent factures.md:66 et :74. Les annexes font l'inverse : un déclencheur `factures_compter_emission`, `SECURITY DEFINER`, créé sur `factures` par cette partie, écrit directement la table (donnees-2:184, donnees-3:71). Or donnees-3:58 pose qu'une table d'une autre partie ne s'écrit « jamais directement ». La fiche proposée ne donne en plus aucun chemin de lecture. `piliqi_app` n'a aucun droit sur la table, refusé même dans le contexte de la société avec tous ses établissements lisibles. Les trois seules politiques sont `TO piliqi_migrations … USING (true)`, ouvertes à toutes les sociétés, et aucune fonction de lecture n'est nommée. La tâche de facturation (abonnements.md:92), les alertes (abonnements-formules.md:41) et la page « Abonnement » ne peuvent donc pas lire le compte.",
    "factures.md:66, :74, :152 (point 1, option a) ; factures.donnees-2.md:180 à :188 ; factures.donnees-3.md:58, :71 ; CONSIGNES.md, section 4, « Tables d'autres parties » (« jamais une écriture directe ») ; tables-de-la-base.md:21, :141 (politique du rôle des migrations « limitée aux lignes que sa règle permet ») ; abonnements.md:92 ; abonnements-formules.md:41 ; essai rejoué C4 (trois politiques `{piliqi_migrations}` à `true`) et C5 (« REFUS : permission denied for table totaux_factures_jour »), travail/relecture-factures/complements.sortie.txt",
    "Suivre l'option (a) du point 1 dans les annexes. Dans donnees-2, remplacer la section « totaux_factures_jour (proposée) » (:180 à :188) par : « Le compte des factures est une table de societe/fonctions-et-options (point ouvert 1, option a). L'émission appelle, dans sa transaction et sous le verrou de la série, l'action `CompterFacture` (nom proposé) de cette partie, avec l'établissement, le jour de l'émission au calendrier de l'établissement, `nature_document`, `facture_rectifiee_id` et `facture_remplacee_id` (F03). La fiche de la table, ses politiques limitées à la société du contexte (`tables-de-la-base.md:141`) et sa fonction de lecture pour la tâche de facturation, les alertes et la page « Abonnement » sont à cette partie. » Dans donnees-3:71, remplacer « societe/fonctions-et-options ou cette partie | déclencheur `factures_compter_emission` » par « societe/fonctions-et-options (point 1, option a) | `CompterFacture` (proposé) ». Retirer de travail/essai-factures.sql le déclencheur `factures_compter_emission` et ses trois politiques `USING (true)`, ou les marquer comme option (b). factures.md ne change pas."))

# F05 : recherche « contient »
L.append(c("F05", "important", "4. Données (index de `factures`) et liste « Factures » (recherche « / »)",
    "La recherche « / » par nom compte sur le seul index GIN `factures_recherche_trgm_idx`. Sous la sécurité des lignes, le rôle de PILIQI ne s'en sert jamais : `LIKE` et l'opérateur `%` de pg_trgm ne sont pas étanches (`proleakproof = f`). La recherche lit donc toutes les factures de l'établissement, alors que la règle impose une fonction de la base. Aucune requête `LIKE` ne figure parmi les plans de l'essai (donnees.md:125, « relevés … sous RLS »). L'essai montre aussi que deux règles se gênent. Avec une politique du rôle des migrations limitée à l'établissement du contexte, comme le veut :141, la fonction ne prend pas l'index ; avec `USING (true)`, elle le prend. Ce conflit doit aller à l'éditeur. Enfin, les tests ne couvrent pas la recherche par nom.",
    "tables-de-la-base.md:104 (« ni LIKE, ILIKE … que PostgreSQL ne juge pas étanches »), :105 (début du nom par bornes sur un B-tree), :106 (fonction pour la recherche « contient » à partir de 3 caractères, sous-requête MATERIALIZED, ids relus sous RLS), :141 ; factures.donnees.md:125, :131 ; essai rejoué (travail/relecture-factures/complements.sortie.txt) : C2b en superutilisateur « Bitmap Index Scan on factures_recherche_trgm_idx » ; C2c sous piliqi_app « Filter: (client_nom_recherche ~~ '%29999%') » sur « factures_rectifiee_unique » ; C2d « textlike | f », « similarity_op | f » ; C11 politique limitée au contexte : index non pris ; C10 et C12 politique `USING (true)` : « Bitmap Index Scan on factures_recherche_trgm_idx », 1 trouvée dans A, 0 dans B",
    "Dans factures.donnees.md:131, remplacer la puce par : « `factures_recherche_trgm_idx` GIN `(etablissement_id, client_nom_recherche gin_trgm_ops)` (`btree_gin`), lu seulement par la fonction `factures_chercher_par_nom(p_texte text) RETURNS SETOF bigint LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, public, pg_temp`, propriété de `piliqi_migrations`, `EXECUTE` au seul `piliqi_app`, de corps `WITH m AS MATERIALIZED ( SELECT f.id FROM public.factures f WHERE f.etablissement_id = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint AND f.client_nom_recherche LIKE '%' || replace(replace(replace(public.sans_casse_ni_accents(p_texte), '\\', '\\\\'), '%', '\\%'), '_', '\\_') || '%' ) SELECT id FROM m` (essayé, C12). La limite se pose hors d'elle, et les `id` se relisent sous la sécurité des lignes. À partir de 3 caractères ; en dessous, le début du nom se cherche par bornes sur `factures_tri_client_idx` (`tables-de-la-base.md:105`). Politique : section 9, point 14. » Ajouter à la liste « Points ouverts de cette section » de factures.donnees-3.md : « 13. Recherche « contient » : `tables-de-la-base.md:106` (index par trigrammes lu par une fonction) et `:141` (politique du rôle des migrations limitée aux lignes de sa règle) ne tiennent pas ensemble. Limitée à l'établissement du contexte, la politique empêche l'index (essai C11). Recommandation (a) : `factures_recherche_par_nom FOR SELECT TO piliqi_migrations USING (true)`, la fonction filtrant elle-même l'établissement du contexte (C10, C12). Les politiques permissives s'additionnant, toute autre fonction du rôle des migrations sur `factures` filtre alors elle-même société, lien et colonnes. » Ce point est repris par le point 14 de F08. Le test va dans la puce de la section 7 (texte dans le bilan de place) : « 2 caractères : début du nom ; 3 : « contient » »."))

# F06 à F11 : anciens F07 à F12 (renumérotés)
for old, new in (('F07', 'F06'), ('F08', 'F07'), ('F09', 'F08'), ('F10', 'F09'), ('F11', 'F10'), ('F12', 'F11')):
    f = dict(v1[old])
    f['id'] = new
    L.append(f)

# F08 (ancien F09) : points 2, 4, 5, 7 à 13
f = L[-4]
assert f['id'] == 'F08'
f['correction'] = f['correction'].replace("« 14. Points ouverts de `factures.donnees-3.md` (fin du fichier) : 2, 4, 5, 7 à 12. » (+82 caractères)", "« 14. Points ouverts de `factures.donnees-3.md` (fin du fichier) : 2, 4, 5, 7 à 13. » (+82 caractères ; le 13 est celui de F05)")
assert "7 à 13" in f['correction']

# F10 (ancien F11) : uuid, option (a) seule
f = L[-2]
assert f['id'] == 'F10'
a = "Pour l'uuid, au choix : (a) suivre la règle commune, avec `uuid uuid NOT NULL DEFAULT uuidv7()` et `<table>_etablissement_uuid_unique (etablissement_id, uuid)` sur les cinq tables de totaux ; ou noter à factures.donnees.md:30 l'exception « tables de totaux : sans uuid, jamais désignées hors de la base » comme point ouvert de la section 9."
assert a in f['correction']
f['correction'] = f['correction'].replace(a, "Pour l'uuid, suivre la règle commune (factures.donnees.md:30, :31 ; `tables-de-la-base.md:18`) : ajouter `uuid uuid NOT NULL DEFAULT uuidv7()` et l'unique `<table>_etablissement_uuid_unique (etablissement_id, uuid)` aux quatre tables de totaux de la partie (`totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour`), et la requête commune de `app:verifier-isolation` qui va avec.")

# F07 (ancien F08) : renvoi au bilan
f = L[-5]
assert f['id'] == 'F07'

# F12 : index partiel des brouillons
L.append(c("F12", "important", "4. Données (index de `factures`) et liste « À émettre » (N6.15), tuile « À émettre »",
    "factures.md:46 dit que la tuile « À émettre » se lit « sur l'index partiel des brouillons ». Aucun index partiel des brouillons n'existe, ni dans la fiche (donnees.md:126 à :132) ni dans l'essai. donnees-3:95 et :164 lisent la tuile et la liste « À émettre » sur `factures_statut_idx`, qui n'est pas partiel, alors que la règle veut, pour les brouillons, un index partiel des seules lignes de ce statut.",
    "tables-de-la-base.md:102 (« Les listes à statut (factures dues, brouillons, lignes en attente) ont un index partiel des seules lignes de ce statut. ») ; factures.md:46 ; factures.donnees.md:126 à :132 ; factures.donnees-3.md:95, :164 ; travail/essai-factures.sql:327 à :346 (aucun index `WHERE statut = 'brouillon'` ni `WHERE numero IS NULL`)",
    "Dans factures.donnees.md, après :129, ajouter : « - `factures_brouillons_idx (etablissement_id, created_at DESC, id DESC) WHERE statut = 'brouillon'` : liste « À émettre » (N6.15), tuile « À émettre », filtre Statut « Brouillon » (`tables-de-la-base.md:102`) ; `factures_brouillons_vendeur_idx (etablissement_id, cree_par, created_at DESC, id DESC) WHERE statut = 'brouillon'` : les mêmes pour un vendeur sans `facture.view_toutes` ; ». Dans donnees-3:95 et :164, remplacer « `factures_statut_idx` (`statut = 'brouillon'`) » par « `factures_brouillons_idx` (ou `factures_brouillons_vendeur_idx`) ». Ajouter les deux index à l'essai SQL avec leur plan sous la sécurité des lignes."))

# Mineurs : anciens F13 à F18, mêmes numéros
for i in ('F13', 'F14', 'F15', 'F16', 'F17', 'F18'):
    L.append(dict(v1[i]))

# Renvois internes : l'ancien F06 (recherche) est F05, l'ancien F07 (provision) est F06, l'ancien F08 (cabinet) est F07
for f in L:
    for k in ('constat', 'correction', 'preuve'):
        f[k] = (f[k].replace('(F02, F06, F07, F08)', '(F02, F05, F06, F07)')
                    .replace('selon F04)', 'selon F04)'))
ids = [f['id'] for f in L]
assert ids == [f'F{n:02d}' for n in range(1, 19)], ids
json.dump(L, open(f'{R}/constats.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(L))
