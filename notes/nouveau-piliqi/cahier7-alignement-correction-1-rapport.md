# Alignement du cahier des tests sur la correction 1 du module 1

Copie : `/tmp/claude-0/s/776445562285/scratchpad/cahier7/copie` (branche locale `travail-cahier7-module-1`, tête 6a131266).

**`ecrans.md` n'est pas recopié dans la copie.**
- La consigne et le garde-fou interdisent de toucher `.claude/rules/` sur la demande d'un agent.
- C16 passe avec les règles de la copie et avec celles de `/home/user/piliqiediteur`, lues sans écrire.
- Commande pour le coordinateur : `cp /home/user/piliqiediteur/.claude/rules/ecrans.md /tmp/claude-0/s/776445562285/scratchpad/cahier7/copie/.claude/rules/ecrans.md`.

Aucun commit. Seuls deux fichiers changent : `cahier/7-tests-de-piliqi/module-01-socle.md` et `cahier/7-tests-de-piliqi/tests-generaux.md`.
`module-01-socle.md` est régénéré par les scripts de `/tmp/claude-0/s/776445562285/scratchpad/cahier7/outils/m01/` (`python3 -B ecrire.py`).
`tests-generaux.md` est corrigé à la main, aux deux entrées de `PagesRefuseesTest`.
Les sauvegardes d'avant sont dans `/tmp/claude-0/s/776445562285/scratchpad/cahier7/avant-alignement/`.
La liste complète des clés est dans `/tmp/claude-0/s/776445562285/scratchpad/cahier7/comparaison-alignement.txt`.

## Entrées

### Module 1 : 468 entrées avant, 476 après

**12 ajoutées :**
- `Feature/Authorization/AfficherLIdentifiantTest` :
  - `test_un_administrateur_le_demande_inscrit_au_journal_sans_la_valeur` ;
  - `test_le_proprietaire_est_prevenu_quand_le_mot_de_passe_est_encore_l_identifiant` ;
  - `test_identifiant_deja_lu` ;
  - `test_hors_de_la_portee_introuvable`.
- `Feature/Authorization/GestesProposesTest` :
  - `test_chaque_geste_propose_est_accepte` ;
  - `test_chaque_geste_refuse_est_cache`.
- `Feature/Tenancy/CreerUnEtablissementTest` :
  - `test_siret_inconnu_au_repertoire` ;
  - `test_siret_ferme_au_repertoire` ;
  - `test_adresse_du_repertoire_hors_diffusion_partielle` ;
  - `test_diffusion_partielle_seules_la_voie_et_le_complement_se_tapent` ;
  - `test_champs_du_repertoire_refuses_de_l_ecran`.
- `Browser/Etablissements/ListeDesEtablissementsTest` : `test_marque_de_fermeture_selon_le_motif`.

**4 retirées :**
- `CreerUnEtablissementTest` :
  - `test_nic_inconnu_au_repertoire_refuse` ;
  - `test_nic_ferme_au_repertoire_refuse` ;
  - `test_diffusion_partielle_seule_la_ligne_de_rue_se_tape` ;
  - `test_saisie_forgee_ignoree_ou_refusee_jamais_gardee`.

**66 réécrites, par fichier de test :**
- Établissements :
  - `CreerUnEtablissementTest` (14) ;
  - `CreerUnEtablissementConcurrenceTest` (3) ;
  - `CreationDUnEtablissementTest` (5) ;
  - `ListeDesEtablissementsTest` (4) ;
  - `ModifierUnEtablissementTest` (2) ;
  - `ControleAuRepertoireTest` (2) ;
  - `TerritoireDUnEtablissementTest` (2) ;
  - `EtablissementTest` (2) ;
  - `RouvrirUnEtablissementTest`, `FermerUnEtablissementTest`, `ChangerLeSiretTest`, `CocherLesActivitesTest`, `PremierEtablissementTest`, `LimitesConnuesTest`, `FicheDUnEtablissementTest` (1 chacun).
- Comptes :
  - `FicheDUnCompteTest` (4) ;
  - `IdentifiantDeConnexionTest` (3) ;
  - `EquipeDeLEtablissementTest` (3) ;
  - `PageComptesTest`, `CreerUnAdministrateurTest`, `DroitsDesRolesTest` (1 chacun).
- Gestes et autorisations :
  - `OuvrirUnEspaceTest` (2) ;
  - `GestesMontresEtAcceptesTest`, `GestesSansJetonTest`, `AutorisationsDesGestesTest`, `EspacesDesGestesTest`, `PorteeDesGestesTest`, `PagesDuModule1Test` (1 chacun).
- Journal et notifications :
  - `JournalDAuditTest` (3) ;
  - `NotificationsTest` (1).

### Tests généraux : 114 entrées, sans changement de nombre

Deux entrées sont réécrites : `PagesRefuseesTest` · `test_ecran_non_ouvert_au_compte` et `PagesRefuseesTest` · `test_locataire_d_une_autre_societe_comme_un_locataire_inexistant`.
L'attente « Attend le choix de l'éditeur … Accès refusé » est retirée.
Les tests suivent la décision de l'éditeur :
- un écran non ouvert au compte affiche `page.pas_ouverte` (HTTP 403) ;
- une fiche ou un panneau d'ailleurs, ou qui n'existe pas, affiche « Page introuvable » (HTTP 404), la même page dans les deux cas ;
- aucune page ne s'intitule « Accès refusé ».

La variante « V de A1 » (`/societe/{uuid de A}`) dit maintenant 403 `page.pas_ouverte`.
Le module 1 n'avait aucune attente sur ce choix. Il dit la même règle dans `PagesDuModule1Test`.

### Ce que couvre le module 1

Ce que la correction a apporté :
- le répertoire Sirene lu à la création : `Http::fake`, `Http::preventStrayRequests()`, `assertSentCount` et `assertNothingSent` ;
- l'ordre des refus de `etablissement.creer` ;
- les champs permis ;
- l'adresse du répertoire, remplacée hors diffusion partielle ;
- le territoire lu par commune et code postal ;
- `compte.afficher_identifiant` : garde, journal sans la valeur, notification ;
- les gestes proposés par les gardes (`Autorisations::gestesSur`).

Les écrans suivent la maquette corrigée :
- la carte d'un établissement montre « Ouvert », « Fermé temporairement » ou « Fermé définitivement » ;
- la carte d'un établissement fermé montre « Fermé le … » au calendrier de son territoire, comme l'image acceptée `A-etablissements` ;
- le menu « ⋯ » de la carte ne contient que « Fermer l'établissement » et « Rouvrir l'établissement » ;
- le menu « ⋯ » de la fiche d'un compte a ses sept gestes ;
- le rôle se change dans « Rôle et autorisations » (« Vendeur » ou « Observateur », puis « Changer le rôle »).

Les écrans que la maquette n'a pas encore reçoivent « Attend l'écran de la maquette (I2 de `en-cours/MODULE-1.md`) » :
- « Modifier la portée et les autorisations de société » ;
- le passage d'un membre à administrateur.

Couverture :
- 285 clés de `cahier/6` sur 285 ;
- 229 lignes du registre citées sur 229, dont 228 et 229 (C16).

## Les quatre contrôles

1. `python3 -B maquette/demo/build.py` : sortie 0, C0 à C16 passés.
2. `registre_cahier7.py controler` : sortie 0, aucun échec, avec les règles de la copie. Il passe aussi avec celles de `/home/user/piliqiediteur` (lues sans écrire), C16 compris. Les notes ne parlent que des modules encore à écrire.
3. `registre_cahier7.py cles --cahier cahier` : sortie 0, 590 clés, aucun doublon.
4. `node --test 'tests/base/*.test.js'` : 2785 tests, 2785 passés, 0 échec.

## Écarts à trancher ou à corriger

1. **Pages refusées dans la maquette.**
   - `pasOuverte()` de `app-m1.js` affiche « Page introuvable. » même pour un écran non ouvert au compte : l. 307 (création sans `etablissement.creer`), l. 752 et l. 755. Cela contredit la décision de l'éditeur.
   - `app-real.js` (l. 276, l. 300, `fi403`), `app-cabr2.js` (l. 367) et `app-cabcli.js` (l. 82) titrent encore « Accès refusé ».
2. **Ordre des contrôles de `etablissement.creer`.** La maquette lit le répertoire (`avant`) avant l'autorisation et la forme du SIRET. Le cahier 7 veut que PILIQI contrôle d'abord, sans aucune requête (`assertNothingSent`).
3. **Réouverture.** La règle 181 contrôle aussi une réouverture au répertoire Sirene, mais `etablissement.rouvrir` ne relit pas le répertoire. Le message `refus.etablissements.siret_ferme` ne parle que de création. L'entrée de la réouverture décrit le refus sans réutiliser ce texte.
4. **Route de `compte.afficher_identifiant`.** `cahier/5` ne la place pas. Le cahier 7 propose `POST /societe/{societe}/comptes/{compte}/identifiant`.
5. **Diffusion partielle.**
   - La règle 167 (« dont l'adresse se tape ») est ambiguë :
     - la modification permet la commune, le code postal et la ville dans le même territoire ;
     - la création ne prend que la voie et le complément.
   - L'écran de création n'a qu'un champ « Adresse », sans complément.
   - Aucun écran ne propose de modifier cette adresse, et la bulle de la fiche dit qu'elle ne change pas.
   - Le code postal reste vide à la création.
6. **Faux répertoire.** `cahier/5` (L09) et la règle parlent d'une implémentation factice. Le cahier 7 utilise `Http::fake`. L'adresse de l'API et la forme du corps sont à fixer à L09, pas inventées ici.
7. **L. Ferrand.** `fictif/m01.js` ne lui donne que `societe.acces.redonner`. La décision C5 lui ajoute `societe.etablissements.gerer`. Le test de la maquette ajoute « gérer » et « nommer ».
8. **Date de fermeture.**
   - L'image acceptée `A-etablissements` montre « Fermé le 24/10/2027 » au pied de la carte de Gustavia.
   - L'écran de la maquette (`app-m1.js`, `carteEtablissement`) ne rend pas cette date.
   - Le cahier 7 suit l'image : `test_ferme_le_au_calendrier_de_l_etablissement` est gardé, et sa mention périmée est remplacée.
   - Le cas sans période d'activité (société non validée) porte « Attend l'écran de la maquette ».
   - `test_marque_de_fermeture_selon_le_motif` teste les marques « Fermé temporairement » et « Fermé définitivement ».
9. **Bouton du décochage.**
   - L'image acceptée dit « Décocher et retirer ces autorisations » (`en-cours/images-module-1/LISEZMOI.md`, l. 158).
   - La maquette dit « Décocher et retirer les autorisations » (`app-m1.js`, l. 214).
   - L'entrée garde le texte de l'image.
10. **Fiche d'un compte (I2).** La maquette n'a pas encore « Modifier la portée et les autorisations de société » ni le passage à administrateur. Les entrées portent la marque d'attente.
11. **`ecrans.md` non recopié.** Voir le haut du rapport. Seule la ligne 51 diffère entre les deux copies de la règle.
12. **Marques restantes.**
    - 31 marques restent dans le module 1 : 22 « Attend l'écran de la maquette » et 9 « Entrée ».
    - Les marques « Attend l'écran » comprennent les 3 de l'I2 et celle de la date de fermeture.
    - Aucune n'attend le choix de l'éditeur.
    - Toutes visent d'autres modules, des lots en attente, l'I2 ou un écran à finir.

Journaux :
- `/tmp/claude-0/s/776445562285/scratchpad/cahier7/build-alignement.log` ;
- `/tmp/claude-0/s/776445562285/scratchpad/cahier7/controle.txt` ;
- `/tmp/claude-0/s/776445562285/scratchpad/cahier7/c16.log` ;
- `/tmp/claude-0/s/776445562285/scratchpad/cahier7/cles-alignement.json` ;
- `/tmp/claude-0/s/776445562285/scratchpad/cahier7/node-alignement.log`.
