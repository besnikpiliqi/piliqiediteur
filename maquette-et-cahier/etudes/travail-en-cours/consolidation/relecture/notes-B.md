# Notes du rédacteur du groupe B (integrations-et-paiement-en-ligne.md, api-et-webhooks.md, developpement.md, outillage.md, ecrans.md, nouveau-piliqi.md, organisation-du-travail.md, demonstration.md, feuille-de-route.md ; CLAUDE.md copié sans changement)

Originaux : consolidation/orig-B/ (feuille-de-route.md vient de /home/user/piliqiediteur/.claude/feuille-de-route.md ; CLAUDE.md de /home/user/piliqiediteur/CLAUDE.md) ; scripts : consolidation/scripts-B/.
55 lignes réécrites, 66 supprimées (dont 50 dans api-et-webhooks.md, réduit à une ligne : « L'API publique… ne se font pas »), 6 ajoutées. Les lignes du tableau de CLAUDE.md (S250, S251, S271) sont laissées à l'orchestrateur : ne touche pas CLAUDE.md.

Questions à l'éditeur écrites en option a : S256 (Filament 5, Livewire 4 et Pest 5 dès L01, puis seulement les versions correctives des failles, dans un commit à part), S257 (Stripe branché par clé restreinte, une adresse de notifications par compte), S264 (page de l'état du service sur une petite instance Scaleway dans une autre zone de fr-par).

Choix du rédacteur (à juger) :
1. S247 appliqué à integrations-et-paiement-en-ligne.md (ligne du devis « Intervention urgente demandée par le client », code de la consommation, L. 221-10, 4°), et non à paiements-et-avoirs.md, cible fausse de la synthèse.
2. S250 : retire aussi les sous-lignes de l'API de developpement.md (anc. l. 104 à 106) et la phrase de l'API d'integrations (anc. l. 57).
3. S254 : appliqué aussi à ecrans.md anc. l. 15 et 18, que nomme son option a.
4. S256 : écrit dans outillage.md anc. l. 70 (aucune mise à jour) et 71 (faille sans réparation), et dans organisation-du-travail.md anc. l. 17 ; anc. l. 72 (dernières versions à la mise en production) inchangée.
5. S255 : outillage.md anc. l. 28 réécrite d'après G5-44, anc. l. 30 (« Le 15/12/2026, l'éditeur accepte Stripe… ») fondue dedans.
6. S264 : écrit comme suite d'outillage.md anc. l. 80.
7. Bloc « Le compte Stripe » : S252 supprimait integrations anc. l. 29 à 35 ; S257 et S258 remplaçaient anc. l. 30 et 31 ; un seul bloc garde ce qui vaut encore (branchement par clé, nom vérifié, identifiant Stripe unique dans la société, secrets chiffrés, « Couper le compte », paiement dans l'établissement, notification protégée par son événement).
8. S243 et S257 (form-action) : S257 choisit la clé restreinte, donc connect.stripe.com n'entre pas dans form-action ; seul SUPER PDP y est, la ligne dit pourquoi.
9. Étape 11 de la feuille de route : « les autres services extérieurs restent hors de PILIQI tant que l'éditeur ne les a pas acceptés » (outillage.md les tient « ouverts »).
10. developpement.md anc. l. 39, hors du `ou` : « Chaque table de totaux est une table d'établissement » contredisait S191 (`totaux_temps_jour`, table du cabinet, `BelongsToSociete`) ; exception ajoutée avec la mention S191.
11. Front matter d'api-et-webhooks.md changé (le vérificateur le signale en ERREUR) : deux motifs `paths` retirés (`app/Http/Resources/**` et `Webhook`), qui chargeaient la règle de l'API refusée en codant Stripe ou les ressources Laravel. G5-35 retirait tous les `paths`, mais un fichier sans `paths` se charge dans toutes les sessions. À juger.
12. api-et-webhooks.md : « Une écriture de PILIQI vient toujours d'un écran, de SUPER PDP… » complété par « d'une notification de Stripe ».
13. Feuille de route : FOURNISSEURS-SOCIETE et TVA27 notés « fait » d'après l'historique du dépôt ; les renvois des étapes 12 et 13 pointent vers abonnements.md et administration-de-l-editeur.md (Q24.4, Q24.5, Q25.10).

Risques signalés :
- Lignes périmées qu'aucun élément ne vise : organisation-du-travail.md anc. l. 30 (« faut-il une API ? » dans les « treize questions » ; proposition : retirer la question, « douze questions ») ; feuille-de-route.md anc. l. 10 (« Factures d'achat (saisie, API) », étape faite ; proposition : « (saisie) »). L'API est refusée par l'éditeur le 15/12/2026 : ces deux corrections suivent une décision de l'éditeur ; fais-les si elles tiennent.
- integrations anc. l. 45 : loi non relue (S268, loi à relire) ; seul « de l'établissement… chez lui » → « de la société sur son compte Stripe » (S252).
- nouveau-piliqi.md, ligne « Zéro erreur » fusionnée : la vérification de toutes les pages avant le code disparaît (S254, `disparait`) ; seule la page à part `images-module-1d/` que le code suit est gardée. Vérifie que la décision de l'éditeur du 19/12/2026 (zéro erreur pour le code, pas pour la maquette ; dans la maquette ne se corrige que ce qui changerait le code ou une erreur visible sur un seul écran ; quand une image et une règle diffèrent, le code suit la règle ; les données d'exemple ne s'accordent plus d'une page à l'autre) est dite en entier, avec sa mention.
- developpement.md : le compteur des paiements pas encore versés passe dans une table d'établissement à part (`paiements_en_ligne_a_verser`) et `comptes_paiement_en_ligne` devient une table de la société (G5-23) : changement de schéma pour le lot L82 ; vérifie l'isolation (BelongsToSociete / BelongsToEtablissement, clés composées, `app:verifier-isolation`).
- Le groupe C demande de vérifier que developpement.md garde les dépôts sur le lien, côté société (S192 ; anc. l. 60 et 67 ; index (societe_id, lien_id, created_at)).
