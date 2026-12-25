# exports_personnes

- Niveau : Société
- Partie : societe/donnees-personnelles
- Reprend : nouvelle
- Rôle : l'export des données d'une personne, pour sa demande, ou des pièces de paie d'un salarié nommé, préparé en arrière-plan.
- Règles : donnees-personnelles.md:28,33,35,58-60, missions-du-cabinet.md:26, vitesse-et-tables-de-totaux.md:80, demandes-repetees.md:30, conservation-et-effacements.md:42, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajouter, modifier (etat, chemin, taille, empreinte, motif_echec, pret_le, efface_le, salarie_nom)
- Auteurs : prepare_par
- Formulaire : salarie_nom, avec_livre_police
- Conservation : le fichier et le nom du salarié s'effacent au septième jour, ou dès qu'un droit de qui l'a préparé est retiré ; la ligne reste

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(personne, paie_salarie) | non | — | données d'une personne, ou pièces de paie d'un salarié |
| demande_id | → demandes_personnes | oui | — | demande que l'export sert |
| etablissements | liste de uuid | non | '{}' | établissements choisis |
| clients | liste de uuid | non | '{}' | fiches clients choisies |
| fournisseurs | liste de uuid | non | '{}' | fiches de fournisseurs dont elle est le contact |
| salarie_nom | texte(1,255) | oui | — | nom du salarié, tel qu'il figure sur ses pièces |
| avec_livre_police | booléen | non | false | avec ses lignes du livre de police, pour qui le lit |
| etat | liste(en_preparation, pret, echec, efface) | non | en_preparation | état |
| chemin | texte(1,255) | oui | — | clé du ZIP dans le stockage |
| taille | grand(1,9223372036854775807) | oui | — | octets |
| empreinte | texte(64,64) | oui | — | SHA-256 du ZIP |
| motif_echec | texte(1,255) | oui | — | cause d'un échec, sans donnée d'une personne |
| prepare_par_nom | texte(1,255) | non | — | nom de qui l'a préparé, à cet instant |
| pret_le | instant | oui | — | instant où il a été prêt |
| efface_le | instant | oui | — | effacement du fichier |

- Contrôle : `exports_personnes_de_sa_nature` : `CASE nature WHEN 'personne' THEN demande_id IS NOT NULL AND prepare_par_cabinet_id IS NULL ELSE cardinality(etablissements) >= 1 AND cardinality(clients) + cardinality(fournisseurs) = 0 AND NOT avec_livre_police AND (salarie_nom IS NOT NULL OR etat = 'efface') END`
- Contrôle : `exports_personnes_fichier_entier` : `num_nonnulls(chemin, taille, empreinte) = CASE etat WHEN 'pret' THEN 3 ELSE 0 END AND (etat <> 'pret' OR pret_le IS NOT NULL) AND (empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$')`
- Contrôle : `exports_personnes_etat_date` : `(etat = 'efface') = (efface_le IS NOT NULL) AND (etat <> 'efface' OR salarie_nom IS NULL) AND (etat = 'echec') = (motif_echec IS NOT NULL)`
- Index : (societe_id, pret_le) où `etat = 'pret'` — tâche qui efface les exports au septième jour
- Index : (societe_id, prepare_par_id, created_at DESC, id DESC) — exports d'un compte de la société
- Index : (societe_id, lien_id) où `lien_id IS NOT NULL AND etat IN ('en_preparation', 'pret')` — exports que rend caducs le retrait d'un droit du comptable
- Figé : toujours : nature, demande_id, etablissements, clients, fournisseurs, avec_livre_police, prepare_par_nom
- Déclencheur : `exports_personnes_20_etats_suivis` : refuse un retour d'un export échoué ou effacé, un nom de salarié changé autrement que vidé à l'effacement, et toute suppression
- Déclencheur : `exports_personnes_20_auteur_permis` : refuse l'export de la paie d'un salarié par un compte qui ne la lit pas ou un comptable sans le partage « paie », et un établissement hors de ce qu'il ouvre
