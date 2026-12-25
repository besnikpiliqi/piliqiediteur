# adresses_ip_editeur

- Niveau : Éditeur
- Partie : editeur/connexion
- Reprend : nouvelle
- Rôle : une adresse IP, ou une plage, d'où l'espace de l'éditeur s'ouvre ; toute autre adresse reçoit « Page introuvable. » ; avant toute session, la liste en vigueur se lit par sa fonction de la base, à chaque demande.
- Règles : administration-de-l-editeur.md:29,30,72, tables-de-la-base.md:31, demandes-repetees.md:30
- Droits : ajouter, modifier (retiree_le, retrait_geste_id)
- Formulaire : aucune — l'adresse et son libellé se saisissent dans `gestes_a_deux`
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| adresse | texte(2,43) | non | — | adresse IPv4 ou IPv6, ou plage (« 198.51.100.0/24 »), écrite sous sa forme la plus courte |
| libelle | texte(1,100) | non | — | lieu ou réseau de cette adresse |
| ajout_geste_id | → gestes_a_deux | oui | — | geste à deux qui l'a ajoutée ; vide pour celle qu'écrit la commande du serveur qui invite les deux premiers opérateurs |
| retiree_le | instant | oui | — | instant du retrait ; elle n'ouvre plus l'espace |
| retrait_geste_id | → gestes_a_deux | oui | — | geste à deux qui l'a retirée |

- Unique : `adresses_ip_editeur_une_en_vigueur` : (adresse) où `retiree_le IS NULL`
- Contrôle : `adresses_ip_editeur_forme` : `CASE WHEN adresse ~ '^[0-9a-f.:]+(/[0-9]{1,3})?$' THEN adresse = abbrev(adresse::cidr::inet) ELSE false END` — une adresse ou une plage que PostgreSQL lit
- Contrôle : `adresses_ip_editeur_libelle_ecrit` : `libelle ~ '\S'` — jamais des espaces seuls
- Contrôle : `adresses_ip_editeur_retrait_entier` : `(retiree_le IS NULL) = (retrait_geste_id IS NULL)` — un retrait a son geste
- Figé : toujours : adresse, libelle, ajout_geste_id — une adresse ne se corrige pas, elle se retire
- Figé : quand `retiree_le IS NOT NULL` : toute la ligne — une adresse retirée s'ajoute de nouveau par une autre ligne
- Déclencheur : `adresses_ip_editeur_20_geste_approuve` : refuse un ajout ou un retrait sans un geste à deux « adresses_ip » fait dans la même transaction et qui porte cette adresse, hors la commande du serveur qui invite les deux premiers opérateurs
