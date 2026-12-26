---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Filament/App/**/*Poste*"
  - "app/Policies/*Poste*"
  - "tests/**/*Poste*"
  - "database/migrations/*_create_postes_reconnus_table.php"
---

# Postes reconnus · etablissement

Règles au commit : `84734c3d`.

Page « Postes reconnus » de l'établissement : reconnaître le navigateur ouvert et retirer un poste, ce qui ferme ses sessions. Partie d'essai de forme : elle suit chaque forme fixée par `CONSIGNES.md` (fiche, tables lues et écrites, garde, index demandé, EXPLAIN) ; ses annexes sont `postes-reconnus.donnees.md` (fiche de la table) et `postes-reconnus.donnees-2.md` (index, lectures et tests du serveur).

À lire aussi : `commun/isolation.md` (lectures hors portée), `commun/developpement-et-securite.md`, `commun/ecrans-et-gestes.md`, `commun/vitesse-et-tables-de-totaux.md`, `commun/emails-audit-et-fichiers.md` (journal d'audit), `commun/conservation.md` (effacement d'un poste retiré), `commun/outillage.md`, `commun/organisation.md`, `commun/tables-de-la-base.md` (conventions de la base), `commun/fichiers-recus-et-place.md`, `commun/fonctions-de-la-societe.md`, `commun/ce-que-voit-un-cabinet.md`.

## 1. Boutons qui ouvrent la partie

- « Postes reconnus », entrée du menu de l'établissement : propriétaire, responsable de l'établissement, administrateur autorisé à nommer et retirer les responsables dans les établissements de sa portée (section 2, « Postes reconnus ») ; route `postes-reconnus` du panneau de l'établissement.
- « Postes reconnus », lien du profil : les mêmes comptes, la liste en lecture seule.

## 2. Règles

### Postes reconnus

- Premier mot de passe : un compte créé par la société a pour premier mot de passe son identifiant, remis en main propre par qui l'a créé, jamais envoyé par e-mail.
  - Témoin d'un poste reconnu (décision de Claude) : exempté de consentement, il ne sert que la connexion et sa sécurité ; il dure 13 mois et se renouvelle à chaque connexion réussie depuis ce poste ; chaque poste retient sa dernière connexion ; un poste sans connexion depuis 13 mois est retiré d'office par PILIQI, au journal d'audit, et sa liste le montre « Retiré d'office » ; la ligne d'un poste retiré s'efface 1 an après son retrait, le journal d'audit gardant les gestes.
  - Postes reconnus : le propriétaire, un responsable de l'établissement et un administrateur autorisé à nommer et retirer les responsables, dans les établissements de sa portée, reconnaissent et retirent les postes ; la page « Postes reconnus » s'ouvre à eux et, parmi les comptes qui attendent un poste, ne montre à cet administrateur que les responsables ; chaque reconnaissance et chaque retrait s'inscrivent au journal d'audit. Un établissement d'un cabinet d'expertise comptable n'a pas de postes reconnus, aucun de ses comptes n'ayant son identifiant pour mot de passe (décision de Claude, option recommandée).
    - Retirer un poste ferme, dans la même transaction, toutes les sessions ouvertes depuis ce poste, quel que soit le compte, sauf celle de qui retire ; chaque session retient le poste par lequel elle s'est ouverte, par son uuid, jamais par son jeton ; la fenêtre « Retirer » le dit : « Les sessions ouvertes depuis ce poste se ferment, sauf la vôtre. ». Une session ne retient qu'un poste d'un établissement de la portée de son compte, et la fenêtre ne dit ni combien de sessions se ferment ni lesquelles (décision de Claude).
    - « Retirer » est toujours permis, même dans un établissement en lecture seule ; « Reconnaître ce navigateur » est permis tant que l'équipe de l'établissement se gère (suspension, fermeture temporaire, résiliation), et refusé dans un établissement cédé ou fermé pour cessation, par « Cet établissement est fermé : aucun navigateur ne s'y reconnaît plus. » (décision de Claude).

## 3. Écrans

N26.20 · Postes reconnus : page `en-cours/images-module-26/N26.20-postes-reconnus-panneau-etablissement-vue-s-hadd.html` ; sur téléphone, E26.5 (`en-cours/images-module-26/E26.5-liste-postes-telephone.html`), en cartes. États : liste vide ; liste avec des postes, un poste « Retiré d'office » ; fenêtre « Retirer ».

| Bouton | Ce qu'il fait | Droit | Écriture | Jeton | Journal |
|---|---|---|---|---|---|
| « Reconnaître ce navigateur » | ouvre la fenêtre du nom du poste, puis enregistre le poste | voir section 5 | `postes_reconnus` (`nom`, `jeton_hache`, `reconnu_par`, `reconnu_par_nom`) | non | « Poste reconnu » |
| « Retirer » | ouvre la fenêtre « Retirer », puis retire le poste et ferme ses sessions | voir section 5 | `postes_reconnus` (`retire_par`, `retire_par_nom`, `retire_le`) | non | « Poste retiré » |
| « Annuler » (fenêtre) | ferme la fenêtre, sans appel au serveur | aucun | aucune | non | non |

Geste « Reconnaître ce navigateur », dans une seule transaction :

1. `GardeEquipeQuiSeGere` relit l'établissement sous verrou partagé et refuse un établissement cédé ou fermé pour cessation, par « Cet établissement est fermé : aucun navigateur ne s'y reconnaît plus. ».
2. `ReconnaitreLePosteAction` relit le compte et son affectation dans l'établissement actif, tire l'uuid et le secret du témoin, écrit la ligne de `postes_reconnus` avec l'empreinte du secret.
3. `InscrireAuJournal` inscrit « Poste reconnu » au journal d'audit de la société, avec l'uuid du poste.

Geste « Retirer », dans une seule transaction :

1. `RetirerLePosteAction` relit le poste par son uuid dans l'établissement actif, sous verrou de sa ligne, et refuse un poste déjà retiré par la même alerte qu'un poste inconnu.
2. `RetirerLePosteAction` écrit `retire_par`, `retire_par_nom` et `retire_le`.
3. `FermerLesSessionsDuPoste` ferme toutes les sessions ouvertes depuis ce poste, sauf celle de qui retire.
4. `InscrireAuJournal` inscrit « Poste retiré » au journal d'audit de la société, avec l'uuid du poste.

## 4. Données

### Tables de la partie

`postes_reconnus` : sa fiche est dans `postes-reconnus.donnees.md` ; ses index et leurs lectures, dans `postes-reconnus.donnees-2.md`.

### Tables d'autres parties

#### Tables lues

| Table | Partie propriétaire | Colonnes lues | Lecture permise | Index |
|---|---|---|---|---|
| `affectations` | etablissement/equipe-de-l-etablissement | `user_id`, `etablissement_id`, `role` | `isolation-et-lectures.md:30` : table de la société, lue dans la société active | unicité (user_id, etablissement_id) ; `affectations_compte_etablissement_idx ON affectations (etablissement_id, user_id)` |
| `users` | societe/comptes | `name`, `role_societe`, `statut` | `isolation-et-lectures.md:30` : compte de la société active | clé primaire |

#### Tables écrites

| Table | Partie propriétaire | Action appelée | Étapes |
|---|---|---|---|
| `journal_audit` | commun/emails-audit-et-fichiers | `InscrireAuJournal` | Reconnaître 3 ; Retirer 4 |
| `sessions` | acces/connexion | `FermerLesSessionsDuPoste` | Retirer 3 |

### Noms partagés

- `PosteReconnuDuTemoin` · lecture · fourni
- `InscrireAuJournal` · action · pris à commun/emails-audit-et-fichiers
- `FermerLesSessionsDuPoste` · action · pris à acces/connexion
- `GardeEquipeQuiSeGere` · garde · pris à societe/etablissements

### Champs des écrans

- Liste des postes (N26.20, E26.5) : `postes_reconnus_etablissement_idx` (etablissement_id, retire_le, derniere_connexion_le DESC), lecture décrite dans `postes-reconnus.donnees-2.md`.
- Nom du poste (saisie) → `postes_reconnus.nom`. « Reconnu par » → `reconnu_par_nom`. « Dernière connexion » → `derniere_connexion_le`. « Retiré d'office » → `retire_le` rempli et `retire_par` vide.

## 5. Droits

| Geste | P | A | R | V | O |
|---|---|---|---|---|---|
| Voir la liste | oui | oui, s'il peut nommer et retirer les responsables de cet établissement | oui | non | non |
| « Reconnaître ce navigateur » | oui | oui, même condition | oui | non | non |
| « Retirer » | oui, même en lecture seule | oui, même condition, même en lecture seule | oui, même en lecture seule | non | non |

Un compte sans le droit ne voit ni l'entrée du menu ni la page, qui répond comme une page absente.

## 6. Code existant repris

`database/migrations/2026_10_02_200007_create_postes_reconnus_table.php`, repris et changé comme le dit la fiche.

## 7. Tests

- En navigateur (`tests/Browser/Etablissement/PostesReconnus*`) : chaque bouton de la section 3, la fenêtre « Retirer » et sa phrase, « Annuler » sans appel au serveur, le poste « Retiré d'office », la liste vide.
- Du serveur et de la concurrence : `postes-reconnus.donnees-2.md`.

## 8. Lot

Lot de la partie : L07.

La table vient avec la connexion (L07), après les comptes et les affectations (L04) et le journal d'audit (L05).

### Noms pris et leur lot

- `InscrireAuJournal` · L05 · déjà là
- `FermerLesSessionsDuPoste` · L07 · vient avec le même lot, ses tests compris
- `GardeEquipeQuiSeGere` · L11 · arrive avec L11, ses tests compris ; d'ici là, aucun établissement n'est cédé ni fermé, l'étape 1 de « Reconnaître ce navigateur » laisse tout passer, et son test le vérifie.

## 9. Points ouverts

1. Question : la dernière connexion d'un poste n'a pas de colonne dans `cahier/2/postes_reconnus.md:17` alors que section 2, « Postes reconnus » la fait retenir. Recommandation : ajouter `derniere_connexion_le` à la fiche. Option (a), appliquée en attendant : la fiche de `postes-reconnus.donnees.md` l'ajoute.
