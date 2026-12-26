# Rapport — partie 2b « Corrections de la partie 2 (v2) et pages publiques » rendue cliquable

## 1. Durée
Début 02:38:36 UTC (20/12/2026) ; fin 02:57:30 UTC ; durée 18 min 54 s (`date -u`), parties 2 et 2b faites ensemble (la durée vaut pour les deux).

## 2. Éléments
| | Nombre |
|---|---|
| Éléments au total (107 pages) | 1 440 |
| Mécaniques (règles 2 à 7 du moteur) | 624 (43 %) |
| « À décider » (105 gestes distincts) | 816 |
| Décidés par **règle de clé** (71 règles) | 595 |
| Décidés **élément par élément** (221 entrées) | 221 |

Méthode et politique : comme en partie 2 (`outils/generer.py` ; même compte, puis « Autre exemple », puis hors, puis à dessiner). Particularités de la 2b : les pieds de page publics (Mentions, Politique, CGU, Aide et contact, Cookies) mènent aux pages N9…N13 de **cette** partie ; les écrans v2 mènent d'abord à leur frère v2 ; ce que la 2b n'a pas redessiné (étapes 2 à 6 de l'inscription, `V3`, `T1`, `T8`, `M1-lien-attente`, fenêtre « Changer d'adresse ») est un « hors » vers la partie 2 (`2:…`), 149 `cible_hors` contrôlées contre `_global.json`, 0 absente. Les e-mails (EM01…EM06) mènent à l'écran que leur bouton ouvre.

## 3. Marques (`verifier.py`)
| Marque | Nombre |
|---|---|
| Liens (page → page de la partie), « Autre exemple » compris | 530 (515 + 15) |
| dont « Autre exemple » | 15 |
| Hors (grisés) | 688 (149 règles ou entrées décidées par moi, toutes vers une autre partie) |
| Écran à dessiner | 51 boutons = 12 écrans |
| Affichage | 158 |
| Sans effet | 13 |
| « Au plus proche » (règle 4) | 3 |

« Autre exemple » : les fenêtres et la liste du profil du responsable (M. Joseph : P6-autre-compte, P8-v2, P9-v2) → pages de C. Ferrand ; « Mettre en service » de V1-v2 (É. Garnier) → fenêtre de C. Ferrand ; « Déposer des pièces » de V2-courrier-impossible → V7-v2 (M. Vasseur).

## 4. Pages atteignables depuis « Commencer »
`commencer` = `C1-connexion-proprietaire-v2` : **24 / 107** (index : 108 / 108). Mesures depuis d'autres entrées : A2-diffusion-partielle-v2 21 ; V1-premieres-etapes-v2 23 ; A3-inscription-proprietaire-v2 20 ; C1-connexion-v2 19 ; P1-profil-proprietaire-v2 19. Causes des pages non atteignables :
1. Les 19 e-mails (EM…) et les pages du lien (K1…K5-v2, M2/M3/M4-v2, P11-v2, L3-adresse-introuvable) s'ouvrent par un lien d'e-mail : aucune page ne mène à eux sauf EM → page.
2. Les fenêtres « Confirmez avec la double authentification » (N14) sont ouvertes par des gestes d'autres parties (paiement, Stripe, comptes bancaires) : aucun geste de la 2b n'y mène.
3. Après une connexion réussie, l'arrivée (tableau de bord) est dessinée dans une autre partie ; les profils (P1…P16) ne s'atteignent que par leurs propres liens.

## 5. Écrans à dessiner (12 écrans, 51 boutons)
| # | Écran | Boutons | Classement |
|---|---|---|---|
| 1 | Aperçu du PDF des conditions générales (version du 03/12/2027) | « Télécharger (PDF) » ×12 (inscription, code du courrier, N11, C6) | manque pour la maquette seulement (le texte est la page N11 ; le code sait quoi produire) |
| 2 | Aperçu du PDF de la version acceptée (01/09/2027) | « Version acceptée (PDF) » ×2, « Télécharger (PDF) » du profil | manque pour la maquette seulement |
| 3 | Aperçu du PDF d'une version des conditions | « PDF » ×3 de N11 | manque pour la maquette seulement |
| 4 | Profil après le retrait d'un appareil de confiance | « Retirer » ×18 | **manque pour le code** : aucune règle ne dit si le retrait redemande le mot de passe ou le code, ni ce que l'écran montre |
| 5 | Confirmation par un code de secours à la place du code de l'application (fenêtre N14) | « Utiliser un code de secours » ×3 | manque pour la maquette seulement (la règle dit « code de l'application ou code de secours ») |
| 6 | Résultat du geste confirmé par le code (fenêtre N14) | « Confirmer » ×1 | manque pour la maquette seulement (dépend du geste qui a demandé le code) |
| 7 | Écran « Justificatifs » de l'expert-comptable déclaré | menu de P10-v2 | manque pour la maquette seulement : aucune page n'est un écran « Justificatifs » (« Pièces », partie 16, est une autre entrée), mais les règles disent ce qu'il lit (`cabinet-hors-des-etablissements.md` l. 38, `isolation-cabinets.md` l. 28) |
| 8 | Fenêtre « Changer le mot de passe » de l'expert-comptable | P10-v2 | manque pour la maquette seulement (fenêtre P4-v2 existe pour le propriétaire ; lien cabinet → société refusé) |
| 9 | Fenêtre « Mettre en service la 2FA » de l'expert-comptable | P10-v2 | manque pour la maquette seulement (fenêtre P5-v2) |
| 10 | Fenêtre « Télécharger mes données » de l'expert-comptable | P10-v2 | manque pour la maquette seulement (fenêtre P16) |
| 11 | Liste des appareils connectés après la déconnexion d'un seul appareil | « Déconnecter » ×6 (P15) | manque pour la maquette seulement (la liste moins une ligne ; la liste vide existe) |
| 12 | Fenêtre « Ajouter un véhicule » du profil | P15 · « Ajouter un véhicule » | manque pour la maquette seulement (les champs sont fixés par `charges-et-tva.md`, « Véhicule ») |

## 6. Contradictions et remarques
- « Ajouter un véhicule » (carte « Mes véhicules ») est posé en bas de « Vos appareils et connexions » : sans rapport avec la page, probablement une erreur de dessin.
- P13/P14/P15/N14 : l'annotation dit « section sous Appareils de confiance » ; le bouton « Retirer » de cette liste (18 pages) n'a aucun écran résultat.
- Les pages `-v2` coexistent avec leurs anciennes versions (partie 2) : un même parcours (par exemple « Connexion → code → profil ») existe en deux versions, avec des textes différents (voir `RAPPORT.md` de la partie 2).
- N10 : deux liens vers des pages de Stripe (site extérieur) sont grisés en « hors » avec `cible_hors: null`.
- Aucune contradiction de montant ou de date relevée.

## 7. Résultat de `verifier.py`
**RÉSULTAT : OK** (dernier passage 02:57 UTC), 0 « à décider », 107 pages construites, aucun `cible_hors` vers la même partie. Contrôle au pixel (`C1-connexion-proprietaire-v2`, `P4-profil-mot-de-passe-v2`) : 21 px différents sur 1 416 960 au pied de l'en-tête à 1280 px, écart max 2 ; autres tailles et thèmes identiques (un faux écart de fenêtre vu une fois ne s'est pas reproduit). Parcours Playwright (sans erreur de page) : Commencer → Se connecter → Utiliser un code de secours → Je n'ai plus de code → Écrire à l'éditeur, retour ×2, Revenir au code de l'application, Annuler la connexion ; une capture (`controle/parcours-1.png`). Outils : `outils/generer.py`, `outils/atteignables.py`, `outils/valider_cibles.py`, `outils/parcours.js`.

## 8. Ce qui a gêné
- Les gestes de menu (« Tableau de bord », « Vérification ») d'un compte sans écran propre dans la partie sont grisés vers une autre partie (règle 7) ; pour les sociétés qui attendent leur code (N. Perret, J. Lambert, M. Vasseur), la cible est la liste des premières étapes de la partie 2.
- La 2b n'a aucune page de l'inscription au-delà de l'étape 3 ni de page « validée » : ces suites sont des « hors » vers la partie 2.
- Une page `-v2` qui ne redessine qu'un détail (anti-robot, destinataire) oblige à choisir entre le frère v2 et l'ancienne page de la partie 2 : j'ai pris le frère v2 quand il existe, sinon un « hors » vers `2:…`.
