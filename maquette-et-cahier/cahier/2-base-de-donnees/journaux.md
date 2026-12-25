# journaux

- Niveau : Société
- Partie : societe/tenue-de-l-exercice
- Reprend : nouvelle
- Rôle : un journal de la société, d'un établissement ou d'un compte bancaire ; son verrou garde la suite des numéros de ses écritures.
- Règles : comptabilite.md:32,59,67,72, isolation-espace-de-la-societe.md:54, vitesse-et-tables-de-totaux.md:69, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (libelle)
- Formulaire : aucune
- Conservation : dix ans depuis la clôture du dernier exercice qui l'emploie
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| code | texte(2,20) | non | — | code du FEC : « VT-MTR », « CA-ESP-MTR », « BQ01 », « OD » |
| libelle | texte(1,255) | non | — | libellé du FEC, avec le nom de l'établissement ou du compte bancaire |
| sorte | liste(ventes, achats, caisse, charges, banque, tva, operations_diverses, inventaire, a_nouveaux) | non | — | `VT`, `AC`, `CA-…`, `CH`, `BQ…`, `TV`, `OD`, `IN`, `AN` |
| mode | liste(especes, carte_bancaire, cheque, virement, titres_restaurant, depot_garantie, paiement_en_ligne) | oui | — | mode d'un journal de caisse : `ESP`, `CB`, `CHQ`, `VIR` (prélèvements compris), `TR`, `DG`, `EL` |
| journal_etablissement_id | → etablissements | oui | — | établissement d'un journal de ventes, d'achats ou de caisse ; vide pour un journal de la société |
| compte_bancaire_id | → comptes_bancaires_societe | oui | — | compte d'un journal de banque |

- Unique : (societe_id, code)
- Unique : `journaux_un_par_sorte` : (societe_id, journal_etablissement_id, sorte, mode) nuls égaux où `sorte <> 'banque'`
- Unique : (societe_id, compte_bancaire_id)
- Contrôle : `journaux_de_leur_sorte` : `(sorte IN ('ventes', 'achats', 'caisse')) = (journal_etablissement_id IS NOT NULL) AND (sorte = 'caisse') = (mode IS NOT NULL) AND (sorte = 'banque') = (compte_bancaire_id IS NOT NULL)`
- Contrôle : `journaux_code_lisible` : `code ~ '^[A-Z0-9]+(-[A-Z0-9]+)*$'`
- Figé : toujours : code, sorte, mode, journal_etablissement_id, compte_bancaire_id
- Déclencheur : `journaux_20_compte_de_banque` : refuse le journal d'un compte bancaire qui n'a pas encore son compte du plan
- Déclencheur : `journaux_20_libelle_fige` : refuse de changer le libellé d'un journal qui porte une écriture d'un exercice clos
