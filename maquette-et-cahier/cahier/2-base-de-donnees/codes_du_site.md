# codes_du_site

- Niveau : Site (globale)
- Partie : commun/veille-et-mises-a-jour
- Reprend : nouvelle
- Rôle : les codes publics que PILIQI lit : codes d'activité des deux nomenclatures, codes de la facture électronique et de l'e-reporting.
- Règles : tables-de-la-base.md:30, outillage.md:49, outillage.md:50, outillage.md:51, outillage.md:54, outillage.md:55, outillage.md:58, facture-electronique.md:90, activites-et-limites.md:18, activites-et-limites.md:46, activites-et-limites.md:56, inscription-et-verification.md:67
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| liste | liste(naf_rev2, naf_2025, vatex, cadre_facturation, type_document, categorie_ereporting, motif_refus, motif_rejet) | non | — | liste à laquelle le code appartient |
| code | texte(1,40) | non | — | code tel que sa source l'écrit |
| libelle | texte(1,500) | non | — | libellé |
| version | texte(1,60) | non | — | version de la source : nomenclature de l'INSEE ou spécifications externes |
| source | texte(1,300) | non | — | texte ou fichier publié d'où vient la ligne |
| lu_le | jour | non | — | date de la lecture de la source |
| debut | jour | non | — | premier jour de validité |
| fin | jour | oui | — | dernier jour de validité |
| codes_naf_2025 | liste de texte | oui | — | codes de la NAF 2025 qui correspondent à un code de la NAF rév. 2 |
| activites_proposees | liste de texte | oui | — | activités qu'un code de la NAF 2025 propose à un établissement |
| avertissement | texte(1,500) | oui | — | limite connue que ce code fait dire à la création d'un établissement |
| motif_piliqi | texte(1,60) | oui | — | clé du motif d'exonération de PILIQI qui mène à ce code VATEX |
| retransmission_permise | booléen | non | false | ce motif de refus permet de retransmettre la même facture |

- Unique : (liste, code, debut)
- Contrôle : `codes_du_site_dates` : `fin IS NULL OR fin >= debut` — la fin suit le début
- Contrôle : `codes_du_site_correspondance_naf` : `(liste = 'naf_rev2') = (codes_naf_2025 IS NOT NULL)` — tout code de la NAF rév. 2 a sa correspondance
- Contrôle : `codes_du_site_activites_de_la_naf_2025` : `liste = 'naf_2025' OR num_nonnulls(activites_proposees, avertissement) = 0` — les activités se lisent par la NAF 2025
- Contrôle : `codes_du_site_activites_connues` : `activites_proposees IS NULL OR activites_proposees <@ ARRAY['revente_articles', 'objets_occasion', 'restauration', 'hebergement', 'chantiers', 'location']` — les six activités
- Contrôle : `codes_du_site_motif_d_un_vatex` : `motif_piliqi IS NULL OR liste = 'vatex'` — un motif mène à un code VATEX
- Contrôle : `codes_du_site_retransmission_d_un_refus` : `NOT retransmission_permise OR liste = 'motif_refus'` — seul un refus se retransmet
- Index : (motif_piliqi, debut DESC) où `motif_piliqi IS NOT NULL` — code VATEX d'une ligne exonérée, à l'émission d'une facture
