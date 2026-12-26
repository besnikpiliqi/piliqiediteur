p="/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/releve-plan-et-tables.md"
s=open(p).read()
def r(old,new,n=1):
    global s
    assert s.count(old)==n,(old,s.count(old))
    s=s.replace(old,new)

# en-tete des tables
r("tests de chaque contrainte, déclencheur et politique.\n",
"""tests de chaque contrainte, déclencheur et politique.

Toute table Société ou Établissement (T-05 à T-11) : sécurité au niveau des lignes activée et forcée, une politique nommée par geste permis (lecture, ajout, modification, suppression) ; rôle des migrations : tout ; rôle de PILIQI : lecture, ajout et la seule modification dite à la table, jamais de suppression ; rôle de la vérification de l'isolation : lecture. Modèle avec le trait de son niveau.
""")

# T-05
a=s.index("- **T-05 `reglages_abonnement`**"); b=s.index("- **T-06 `fonctions_societe`**")
s=s[:a]+"""- **T-05 `reglages_abonnement`** (niveau Société, `BelongsToSociete`) : deux suites datées, une par réglage, le paiement et le nombre de factures en plus n'ayant pas les mêmes dates d'effet.
  - Colonnes : `societe_id`, `sorte` (`paiement` ou `factures_en_plus`), `paiement` (`mensuel` ou `annuel`), `factures_en_plus` (30 à 480, multiple de 10, ou 0), `de` et `a` (instants `timestamptz` ; `a` nul tant qu'en cours), `annulee_le`, `decide_par`, `decide_par_nom`. Contrainte : la colonne de la `sorte` est remplie, l'autre est nulle.
  - Unicités : (uuid), (societe_id, id), (societe_id, sorte) où `a IS NULL AND annulee_le IS NULL`. Clés : `societe_id` → `societes (id)` ; (societe_id, decide_par) → `users (societe_id, id)`.
  - Index : (societe_id, sorte, de), (societe_id, decide_par). Déclencheurs : sans chevauchement par société et par sorte, les lignes annulées ignorées ; tout figé sauf `a` et `annulee_le` ; sans suppression.
  - Des instants permettent deux hausses le même jour ; la facture prend le plus haut nombre du mois.
  - Avant la validation de la société, les choix se changent librement : `de` reste nul, la ligne se modifie ou se marque annulée, et la validation pose `de` (Claude). Même règle pour T-06.
  - PILIQI : lecture, ajout, modification de `de` (à la validation), `a` et `annulee_le`.
"""+s[b:]

r("`retrait_demande_par_nom`, `prise_par`, `prise_par_nom`. Jours au calendrier du siège.",
  "`retrait_demande_par_nom`, `prise_par`, `prise_par_nom`, `annulee_le` (choix retiré avant la validation). Jours au calendrier du siège ; `du` nul jusqu'à la validation.")
r("(societe_id, fonction) où `au IS NULL`. Clés : société ;","(societe_id, fonction) où `au IS NULL AND annulee_le IS NULL`. Clés : société ;")
r("(par société et fonction ; déclencheur nommé, `btree_gist` n'étant prévu nulle part)","(par société et fonction, les lignes annulées ignorées ; déclencheur nommé, `btree_gist` n'étant prévu nulle part)")
r("tout figé sauf `au` et les trois colonnes de retrait ; sans suppression.","tout figé sauf `au`, `annulee_le`, les trois colonnes de retrait et, à la validation, `du` ; sans suppression.")
r("Aucun cabinet ne lit la table : la condition « Votre comptable » se juge côté serveur.",
  "Le cabinet lié doit aussi savoir quelles fonctions son client a (section 2, F-01, F-02, F-07, F-08) : sous la sécurité au niveau des lignes, une requête dans le contexte du cabinet ne voit rien sans une lecture permise par le lien actif, limitée aux fonctions en vigueur du client, à nommer dans `isolation-cabinets.md` (Claude).")

# T-07 / T-08 / T-10
r("`retrait_annonce_le`, `geste_id` (geste à deux).","`retrait_annonce_le`, `geste_uuid` (geste à deux).")
r("`tarif_id` ; `geste_id` → `gestes_a_deux (id)`.","`tarif_id`. Pas de clé vers `gestes_a_deux` : un geste s'efface à son terme, et une clé bloquerait cet effacement ; seul son uuid est gardé.")
r("Colonnes : `societe_id`, `abonnement_id`, `du`, `au`,","Unicité (societe_id, id) visée par la facture de l'année. Colonnes : `societe_id`, `abonnement_id`, `du`, `au`,")
r("contrôle de chaque nuit (L91), qui exclut avoirs et factures d'acompte.",
  "contrôle de chaque nuit (L91). Ne comptent pas, à l'écriture comme au contrôle : les avoirs émis ou reçus, les factures d'acompte, la facture qui remplace une facture annulée par un avoir, les tickets, les devis, les reçus, les factures de PILIQI, et toute facture d'un jour où la société est suspendue ou résiliée ou qui ne compte pas ; sans ces exclusions, le contrôle signalerait de faux écarts.")

# T-13 / T-14
r("  - nouvelles colonnes : `fonction` (obligatoire si l'objet est `fonction`), `quantite`, `prix_unitaire_ht_centimes`, `remise_centiemes` ;",
  "  - nouvelles colonnes : `fonction` (obligatoire si l'objet est `fonction`), `quantite`, `prix_unitaire_ht_centimes`, `remise_centiemes`, `jours_base` (jours du mois ou de l'année payée), `sorte` de la facture (copiée, clé composée (societe_id, facture_id, sorte) vers la facture) ;")
r("  - un même objet peut avoir plusieurs lignes dans le mois (périodes différentes) : `jours_comptes` reste borné par ligne.",
  """  - un même objet peut avoir plusieurs lignes dans le mois (périodes différentes) ;
  - la contrainte actuelle `jours_comptes BETWEEN 1 AND jours_du_mois` est à remplacer : elle refuse la facture de l'année et celle d'une hausse (jours restants sur jours de l'année payée), et les factures au-delà n'ont pas de jours ; la base du calcul dépend de l'objet et de la sorte : `jours_comptes` et `jours_base` nuls pour `factures_au_dela`, sinon `jours_comptes` entre 1 et `jours_base` ;
  - index de `tarif_id`, de (societe_id, tarif_propre_id) et de (societe_id, etablissement_id).""")
r("Ajouter `sorte` (`mensuelle`, `annuelle`, `hausse`) et limiter l'unicité à `mensuelle` (Claude).",
  "Ajouter `sorte` (`mensuelle`, `annuelle`, `hausse`), `annee_payee_id` (composée avec `societe_id`) et `jeton` ; unicités : (societe_id, mois) pour la seule `mensuelle`, (societe_id, annee_payee_id) pour `annuelle`, sans quoi la tâche pourrait en créer deux, et le jeton du geste pour `hausse` ; unicité (societe_id, id, sorte) visée par les lignes (Claude).")

# section 4
r("- **L-33 Plan lui-même.**","""- **L-34 L53 à L66 (production comptable du cabinet).** Le dossier du cabinet reste sa propre comptabilité. Chez un client lié, tout geste sur la comptabilité, la CA3 ou les charges de la société demande en plus la fonction du client (« Comptabilité », « TVA en temps réel », « Charges ») : avant, un lien voulait dire Complète, donc tout ; ce n'est plus vrai (Q-06).
- **L-33 Plan lui-même.**""")

# section 5
r("- **P-11 cabinet/dossiers, cabinet/inviter-le-client** : « En attente » liée à « Votre comptable ».",
  "- **P-11 cabinet/dossiers, cabinet/inviter-le-client** : « En attente » liée à « Votre comptable ».\n- **P-33 cabinet/ecritures, cabinet/banque, cabinet/comptes, cabinet/controles, cabinet/declaration et les autres onglets d'un dossier** : chez un client lié, gestes selon les fonctions du client (L-34).")
r("- **P-32 etablissement/clotures-de-caisse, caisse-securisee, e-reporting** : restent sans caisse au comptoir (texte à vérifier).",
  """- **P-32 etablissement/clotures-de-caisse, caisse-securisee, e-reporting** : restent sans caisse au comptoir (texte à vérifier).
- **P-34 acces/inscription** (L09) : N24.11, forfait, fonctions, factures en plus et paiement au lieu d'une formule.
- **P-35 commun/isolation-cabinets et commun/cabinet-hors-des-etablissements** : lecture des fonctions du client par le lien.
- **P-36 commun/ecrans-et-gestes** : menus et palette filtrés par les fonctions prises et la caisse.
- **P-37 commun/calcul-des-ventes et commun/tresorerie-et-impots** : « dans les formules qui l'ont » devient « Stock et fidélité » et « Trésorerie ».
- **P-38 commun/conservation** : les nouvelles tables de l'abonnement à la liste de conservation et d'effacement.
- **P-39 commun/organisation** : `nouveau-piliqi.md` décrit L83 par les quatre formules.
- **P-40 societe/guichet-unique-oss** : forfait (règle : dans chaque formule) ; son lien depuis la page « TVA » seulement avec « TVA en temps réel ».""")

# E
r("réécrire avec les règles ; le plan les reprend ensuite.".replace("réécrire","à réécrire"),
  "à réécrire avec les règles ; le plan les reprend ensuite.") if False else None
r("- **E-18** Règles des deux fichiers d'abonnement et renvois « Complète » dans les autres thèmes (comptabilité, cabinets, paiement en ligne, charges, TVA, stock, devis, écrans, isolation, vitesse, administration)",
  "- **E-18** Règles des deux fichiers d'abonnement et renvois aux formules dans les autres thèmes (comptabilité, cabinets, paiement en ligne, charges, TVA, stock, devis, écrans, isolation, vitesse, administration, `facture-electronique.md` pour « Importer en charge », `activites-et-limites.md` pour les devis, les charges et le paiement par lien, `guichet-unique-oss.md` pour « dans chaque formule »)")
r("## 7. Questions à l'éditeur",
  "- **E-19** Page : on peut choisir 30 factures en tout, soit 10 en plus ; réponse de l'éditeur du 19/12 (S097-30) : le nombre choisi s'ajoute aux 20, et les règles gardent 30 en plus au minimum, soit 50 en tout. La règle reste ; la page est à corriger.\n\n## 7. Questions à l'éditeur")
a=s.index("- **Q-06**"); b=s.index("- **Q-07**")
s=s[:a]+"- **Q-06** Chez un client lié qui n'a pas « Comptabilité », « TVA en temps réel » ou « Charges », que peut faire son cabinet ? Option : il tient son propre dossier comme pour tout client ; seuls les gestes sur la comptabilité, la CA3 ou les charges de la société demandent la fonction du client (Claude).\n"+s[b:]
r("- **Q-10** OSS, « Impôts et taxes »","- **Q-10** « Impôts et taxes »")

# X
r("## 8. Vérifiés et écartés\n","""## 8. Vérifiés et écartés

Gardes déjà dites par les règles pour les lots sans garde nouvelle (L-11, L-16) : devis en ligne (L-13), « Importer en charge » (L-18), paiement par lien (L-28) et guichet unique dans chaque formule (P-40). Le reste des lignes lues (mentions des factures, prix et TVA, hébergement, livre de police, ventes hors de France) emploie « formule » ou « forfait » dans un autre sens, ou n'en parle pas.

""")
r("- **X-09**","""- **X-10** acces/connexion (e-mail au changement du moyen de paiement), commun/developpement-et-securite (effacement des factures de PILIQI), commun/outillage (compte Stripe de l'éditeur) : rien ne change.
- **X-11** commun/hebergement (chambre et petit-déjeuner à prix unique), commun/methodes-du-cabinet (écritures d'abonnement) : autre sens du mot.
- **X-09**""")
open(p,"w").write(s)
