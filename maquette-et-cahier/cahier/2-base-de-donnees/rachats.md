# rachats

- Niveau : Établissement
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : inscription au livre de police, au moment où la ligne se crée : achat, reprise, échange, don ou dépôt d'un à vingt objets, avec l'identité de la personne qui vend ou qui dépose ; elle ne change jamais, hors l'effacement de cette identité.
- Règles : livre-de-police-et-occasion.md:18-22,25-37,41,42,43,45-50,54,58-65,82, conservation-et-effacements.md:35,36, vitesse-et-tables-de-totaux.md:95
- Droits : ajout seul
- Formulaire : nature, premier_rachat_id, ligne_achat_id, vendeur_qualite, vendeur_denomination, vendeur_siege, vendeur_nom, vendeur_prenoms, vendeur_domicile, representant_qualite, piece_nature, piece_numero, piece_delivree_le, piece_autorite, majeur, consentant_nom, consentant_prenoms, consentant_qualite, consentant_piece_nature, consentant_piece_numero, consentant_piece_delivree_le, consentant_piece_autorite, mesure_protection, provenance, prix, estimation, lot_heterogene, mode_reglement, titulaire_compte
- Conservation : dix ans, sans effacement ; l'identité s'efface dix ans après l'inscription, le jour anniversaire

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| livre_id | → livres_police | non | — | livre de l'établissement |
| nature | liste(achat, reprise, echange, don, depot) | non | achat | nature de l'opération |
| premier_rachat_id | → rachats | oui | — | première inscription du lot dont celle-ci est la suite |
| ligne_achat_id | → lignes_achat | oui | — | ligne « Lot d'occasion » de la facture d'un entrepreneur individuel ou d'une personne morale, son fournisseur |
| vendeur_qualite | liste(particulier, entrepreneur_individuel, personne_morale) | non | — | qualité de la personne qui vend ou qui dépose |
| vendeur_denomination | texte(1,255) | oui | — | dénomination d'une personne morale |
| vendeur_siege | texte(1,500) | oui | — | siège d'une personne morale |
| vendeur_nom | texte(1,150) | oui | — | nom de la personne, ou du représentant présent d'une personne morale |
| vendeur_prenoms | texte(1,150) | oui | — | ses prénoms |
| vendeur_domicile | texte(1,500) | oui | — | son domicile |
| representant_qualite | texte(1,100) | oui | — | qualité du représentant d'une personne morale |
| piece_nature | liste(carte_identite, passeport, titre_sejour, permis_conduire) | oui | — | nature de la pièce d'identité produite |
| piece_numero | texte(1,50) | oui | — | son numéro |
| piece_delivree_le | jour | oui | — | sa date de délivrance |
| piece_autorite | texte(1,150) | oui | — | autorité qui l'a établie |
| majeur | booléen | oui | — | « La personne qui vend est majeure, ou mineure émancipée » ; vide pour un professionnel qui ne dépose pas |
| consentant_nom | texte(1,150) | oui | — | nom du père, de la mère ou du tuteur qui consent pour un mineur |
| consentant_prenoms | texte(1,150) | oui | — | ses prénoms |
| consentant_qualite | liste(pere, mere, tuteur) | oui | — | sa qualité |
| consentant_piece_nature | liste(carte_identite, passeport, titre_sejour, permis_conduire) | oui | — | nature de sa pièce d'identité |
| consentant_piece_numero | texte(1,50) | oui | — | son numéro |
| consentant_piece_delivree_le | jour | oui | — | sa date de délivrance |
| consentant_piece_autorite | texte(1,150) | oui | — | autorité qui l'a établie |
| titulaire_compte | texte(1,255) | oui | — | titulaire du compte crédité, exigé pour un achat pour la matière payé par virement |
| vendeur_cle | calculé texte : `public.sans_casse_ni_accents(coalesce(vendeur_denomination || ' ', '') || coalesce(vendeur_nom || ' ', '') || coalesce(vendeur_prenoms, ''))` | non | — | nom cherché, sans casse ni accents |
| empreinte_identite | texte(64) | oui | — | empreinte SHA-256 de l'identité, à part de la chaîne, effacée avec elle |
| identite_effacee_le | instant | oui | — | effacement de l'identité, de celle de qui consent et du titulaire du compte |
| mesure_protection | texte(1,500) | oui | — | « Mesure de protection (code du patrimoine) » |
| provenance | texte(1,500) | oui | — | provenance déclarée par la personne qui vend |
| prix | centimes(0,99999999999) | non | 0 | prix de l'inscription, reprise comprise ; 0 pour un don, un échange sans vente de PILIQI et un dépôt |
| prix_ht | centimes(0,99999999999) | oui | — | sa part du HT d'un lot facturé avec TVA ; vide sinon |
| estimation | centimes(1,99999999999) | oui | — | valeur vénale du lot d'un échange ou d'un don, quand elle n'est pas donnée objet par objet |
| lot_heterogene | booléen | non | false | lot dont la nature des objets était inconnue à l'achat : un objet peut y prendre un prix d'achat réputé à sa vente |
| mode_reglement | liste(especes, cheque, virement, reprise) | oui | — | mode de règlement convenu ; les règlements faits se notent dans les paiements ; vide sans prix |
| inscrit_par_id | → users | non | — | compte qui a inscrit |
| rang | entier(1,2147483647) | non | — | rang dans la chaîne du livre |
| empreinte | texte(64) | non | — | empreinte SHA-256 de ce qui reste après l'effacement et de l'empreinte précédente du livre |

- Unique : (etablissement_id, livre_id, rang)
- Contrôle : `rachats_personne_morale` : `num_nonnulls(vendeur_denomination, vendeur_siege) = CASE WHEN vendeur_qualite = 'personne_morale' THEN 2 ELSE 0 END`
- Contrôle : `rachats_identite_entiere_ou_effacee` : `num_nonnulls(vendeur_nom, vendeur_prenoms, vendeur_domicile, piece_nature, piece_numero, piece_delivree_le, piece_autorite, empreinte_identite) = CASE WHEN identite_effacee_le IS NULL THEN 8 ELSE 0 END AND (representant_qualite IS NOT NULL) = (vendeur_qualite = 'personne_morale' AND identite_effacee_le IS NULL) AND (identite_effacee_le IS NULL OR titulaire_compte IS NULL)`
- Contrôle : `rachats_majorite_dite` : `(majeur IS NOT NULL) = (vendeur_qualite = 'particulier' OR nature = 'depot')`
- Contrôle : `rachats_consentement_pour_un_mineur` : `num_nonnulls(consentant_nom, consentant_prenoms, consentant_qualite, consentant_piece_nature, consentant_piece_numero, consentant_piece_delivree_le, consentant_piece_autorite) = CASE WHEN majeur IS FALSE AND identite_effacee_le IS NULL THEN 7 ELSE 0 END`
- Contrôle : `rachats_prix_de_sa_nature` : `CASE WHEN nature IN ('achat', 'reprise') THEN prix > 0 WHEN nature = 'echange' THEN true ELSE prix = 0 END`
- Contrôle : `rachats_facture_d_un_professionnel` : `(ligne_achat_id IS NOT NULL) = (vendeur_qualite <> 'particulier' AND prix > 0) AND (prix_ht IS NULL OR (ligne_achat_id IS NOT NULL AND prix_ht <= prix))`
- Contrôle : `rachats_mode_de_sa_nature` : `(mode_reglement IS NOT NULL) = (prix > 0) AND (mode_reglement IS NOT DISTINCT FROM 'reprise') = (nature IN ('reprise', 'echange') AND prix > 0) AND (titulaire_compte IS NULL OR mode_reglement IS NOT DISTINCT FROM 'virement')`
- Contrôle : `rachats_especes_plafonnees` : `mode_reglement IS DISTINCT FROM 'especes' OR prix <= 100000` — 1 000,00 € au plus, tout le lot compté par le déclencheur
- Contrôle : `rachats_estimation_du_lot` : `estimation IS NULL OR nature IN ('echange', 'don')`
- Contrôle : `rachats_lot_heterogene_achete` : `NOT lot_heterogene OR nature = 'achat'`
- Contrôle : `rachats_suite_d_un_autre` : `premier_rachat_id IS NULL OR premier_rachat_id <> id`
- Contrôle : `rachats_empreintes_forme` : `empreinte ~ '^[0-9a-f]{64}$' AND (empreinte_identite IS NULL OR empreinte_identite ~ '^[0-9a-f]{64}$')`
- Index : (etablissement_id, created_at DESC, id DESC) — lignes d'une période, présentation du livre, « Bon manquant » avec l'index des bons
- Index : (etablissement_id, created_at) où `identite_effacee_le IS NULL` — tâche qui efface l'identité au bout de dix ans
- Index : (etablissement_id, vendeur_cle) trigrammes — recherche par nom, pour qui lit le livre entier
- Déclencheur : `rachats_20_livre_ouvert` : refuse une ligne dans un livre clos, et un rang ou une empreinte qui ne suit pas la tête de la chaîne du livre, sous son verrou
- Déclencheur : `rachats_20_suite_du_lot` : refuse la suite d'une inscription qui est elle-même une suite, d'une autre personne ou d'un autre mode de règlement
- Déclencheur : `rachats_20_lot_du_professionnel` : refuse une ligne d'achat qui n'est pas un « Lot d'occasion » d'une facture validée, et un prix ou un HT au-delà de ce qui reste à inscrire de ce lot, avoirs fournisseur déduits, sous le verrou de la ligne
- Déclencheur : `rachats_20_especes_de_tout_le_lot` : refuse les espèces quand le total du lot, suites comprises, ou le TTC de la facture du professionnel dépasse 1 000,00 €
- Déclencheur : `rachats_90_inscription_complete` : différé à la fin de la transaction, refuse une inscription sans objet, dont les parts n'égalent pas le prix et le HT hors les objets d'un lot hétérogène, dont l'estimation exigée manque, un dépôt sans contrat, ou un achat pour la matière dont le prix ne se règle ni par chèque ni par virement, ou par un virement sans titulaire du compte
