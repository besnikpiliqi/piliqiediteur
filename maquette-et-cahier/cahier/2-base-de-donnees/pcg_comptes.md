# pcg_comptes

- Niveau : Site (globale)
- Partie : societe/grand-livre-et-balance
- Reprend : nouvelle
- Rôle : la liste datée des comptes de PILIQI : le plan comptable général et ses subdivisions de PILIQI.
- Règles : comptabilite.md:40,65-70, comptabilite-cloture-banque-et-tresorerie.md:55-56, outillage.md:55
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| numero | texte(1,12) | non | — | numéro du compte, chiffres seulement |
| parent_numero | texte(1,11) | oui | — | compte parent, par lequel il commence ; vide pour une classe |
| intitule | texte(1,255) | non | — | intitulé en vigueur entre ces dates |
| origine | liste(pcg, piliqi) | non | — | compte du plan comptable général, ou subdivision de PILIQI |
| compte_de_tiers | booléen | non | false | chaque ligne y porte un compte auxiliaire |
| lettrable | booléen | non | false | ses lignes se lettrent : comptes de tiers, compte d'attente et valeurs à encaisser |
| debut | jour | non | — | premier jour où la ligne vaut |
| fin | jour | oui | — | dernier jour où elle vaut |
| source | texte(1,300) | non | — | règlement de l'ANC, ou règle de PILIQI pour ses subdivisions |
| lu_le | jour | non | — | date de la lecture de la source |

- Unique : (numero, debut)
- Contrôle : `pcg_comptes_numero_en_chiffres` : `numero ~ '^[0-9]{1,12}$'`
- Contrôle : `pcg_comptes_prolonge_son_parent` : `parent_numero IS NULL OR (char_length(parent_numero) < char_length(numero) AND starts_with(numero, parent_numero))`
- Contrôle : `pcg_comptes_dates` : `fin IS NULL OR fin >= debut`
- Contrôle : `pcg_comptes_tiers_lettrable` : `lettrable OR NOT compte_de_tiers`
- Sans chevauchement : (numero) de debut à fin — un compte a un seul intitulé à chaque date
