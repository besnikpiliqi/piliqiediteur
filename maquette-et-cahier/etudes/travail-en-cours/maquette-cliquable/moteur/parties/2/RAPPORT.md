# Rapport — partie 2 « Inscription, connexion, sécurité du compte, transmission » rendue cliquable

## 1. Durée
Début 02:38:36 UTC (20/12/2026) ; fin 02:57:30 UTC ; durée 18 min 54 s (`date -u`), parties 2 et 2b faites ensemble (la durée vaut pour les deux).

## 2. Éléments
| | Nombre |
|---|---|
| Éléments au total (97 pages) | 1 203 |
| Mécaniques (règles 2 à 7 du moteur) | 501 (42 %) |
| « À décider » (99 gestes distincts) | 702 |
| Décidés par **règle de clé** (63 règles) | 510 |
| Décidés **élément par élément** (192 entrées) | 192 |

Méthode : un générateur (`outils/generer.py`) porte la table de décisions ; il écrit `decisions.json` (règle par clé quand tous les éléments de la clé se décident pareil ou à 3 contre quelques exceptions, sinon entrée par élément). Chaque décision a sa `raison`. Politique du 20/12 appliquée : même compte d'abord ; sinon même écran d'un autre compte du même côté (« Autre exemple ») ; sinon hors (avec `cible_hors` validée contre `_global.json` : 119 cibles, 0 absente) ; « à dessiner » en dernier.

## 3. Marques (`verifier.py`)
| Marque | Nombre |
|---|---|
| Liens (page → page de la partie), « Autre exemple » compris | 304 (289 + 15) |
| dont « Autre exemple » (pointillés bleus) | 15 |
| Hors (grisés) | 771 (119 règles ou entrées décidées par moi, toutes vers une autre partie) |
| Écran à dessiner | 7 boutons = 5 écrans |
| Affichage | 104 |
| Sans effet | 17 |
| « Au plus proche » (règle 4) | 5 |

« Autre exemple » (15, marqués par le moteur) : « Valider » de V4, V5, V6, V7 et V8 → V3 (société validée de la Brasserie du Quai) ; « Envoyer un nouveau courrier » de V5 → V6 ; « Accepter la propriété » de T1 et T2 → T3 ; « Annuler la transmission » de T9 → T8 ; « Votre profil » de X1 → P3-profil-inscription-close ; les fenêtres du profil du responsable (P9 → P4, P5) ; « Continuer » de A2-diffusion-partielle et A2-inscription-cabinet → A3 ; « Saisir un NIC » de L1-lien-etablissements → L1-lien-nic-refuse.

## 4. Pages atteignables depuis « Commencer »
`commencer` = `A1-inscription-type-choisi` (étape 1, un type choisi) : **11 / 97** (les 98 de l'index sont atteignables depuis l'index). Mesure faite des deux façons : depuis `A1-inscription-type` 7 / 97 ; depuis `A1-inscription-type-choisi` 11 / 97. Choix du second : c'est le même écran d'étape 1 dans l'état où l'on peut continuer. Trois causes structurelles, non corrigeables par des décisions :
1. Les deux cases « Entreprise » / « Cabinet » ne sont pas des éléments que le moteur reconnaît : `A1-inscription-type` ne peut mener qu'au refus « aucun type choisi » (c'est ce que fait « Continuer », fidèle au dessin), jamais à `A1-…-choisi`.
2. L'inscription continue par le lien de l'e-mail (EM01, dessiné en partie 2b) : l'étape 4 (`L1-…`) n'a donc aucun lien entrant dans la partie. Depuis `L1-lien-etablissements` on atteindrait 19 pages.
3. Après une connexion réussie, chaque page d'arrivée (tableau de bord) est dessinée dans une autre partie : les profils (P1…P12), les transmissions (T…) et les vérifications (V…) n'ont d'entrée que par leurs propres liens.

## 5. Écrans à dessiner (5 écrans, 7 boutons)
| # | Écran | Page · bouton | Classement |
|---|---|---|---|
| 1 | Mise en service de la double authentification d'un membre du cabinet (fenêtre du profil) | D5-2fa-obligatoire · « Activer la double authentification » | manque pour la maquette seulement (la fenêtre existe pour C. Ferrand, règle commune de `connexion-et-securite.md` ; aucune page d'un compte du cabinet ne la montre) |
| 2 | Profil après le retrait d'un appareil de confiance (la ligne disparaît de la liste) | P6, P7, P8 · « Retirer » (3) | **manque pour le code** : aucune règle ne dit si le retrait redemande le mot de passe ou le code, aucun écran ne montre la liste après le retrait |
| 3 | Écran « Justificatifs » de l'expert-comptable déclaré | P10 · menu « Justificatifs » | manque pour la maquette seulement : aucune page d'aucune partie n'est un écran « Justificatifs » (la partie 16 montre « Pièces », autre entrée du même menu), mais les règles disent ce que l'expert-comptable déclaré y lit (justificatifs déposés : `cabinet-hors-des-etablissements.md` l. 38, `isolation-cabinets.md` l. 28) |
| 4 | Fenêtre « Changer le mot de passe » de l'expert-comptable déclaré | P10 · « Changer le mot de passe » | manque pour la maquette seulement (fenêtre P4 existe pour le propriétaire) ; un lien de contenu ne passe pas du cabinet à la société |
| 5 | Fenêtre « Mettre en service la double authentification » de l'expert-comptable déclaré | P10 · « Mettre en service » | manque pour la maquette seulement (fenêtre P5) ; même raison |

## 6. Contradictions et remarques sur les pages
- La partie 2b redessine en « v2 » une trentaine d'écrans de cette partie (propriétaire, code du courrier, connexion, 2FA, mot de passe, profils, transmission). Les deux versions restent dans les galeries : cette partie ne mène qu'à ses anciens écrans ; seuls les pieds de page publics (Mentions, Politique, CGU, Aide) mènent à la 2b (« hors »).
- D3-2fa-secours : « il vous restera 6 codes de secours » (corrigé en 2b : « 9 sur 10 »). P1 : double authentification « Proposée à tout compte » (2b : « Obligatoire pour le propriétaire »). V5 : destinataire du courrier de la Brasserie du Quai pour le Garage Lambert (corrigé en 2b).
- Une page « Vérification » n'existe que pour É. Garnier : pour les autres comptes, l'entrée de menu « Vérification » (et « Tableau de bord » de J. Lambert et M. Vasseur, dont la société attend son code) est grisée vers l'écran d'une autre partie, car la règle 7 interdit de mener à un autre compte.
- « Enregistrer » (nom du profil) renvoie à la même page (self) : aucune page ne montre la notification « Profil enregistré » pour ce geste seul.
- Aucune contradiction de montants ou de dates relevée (SIREN et dates du dossier fixe cohérents).

## 7. Résultat de `verifier.py`
**RÉSULTAT : OK** (dernier passage 02:57 UTC), 0 « à décider », 97 pages construites, aucun `cible_hors` vers la même partie, 0 `cible_hors` absente de `_global.json`. Contrôle au pixel (`A1-inscription-type-choisi`, `P5-profil-2fa-activer`) : 21 px différents sur 1 365 760 au pied de l'en-tête à 1280 px, écart max 2 ; les autres tailles et thèmes identiques (un faux écart de fenêtre vu une fois ne s'est pas reproduit). Parcours Playwright (sans erreur de page) : Commencer → Continuer → Continuer → Recevoir le lien → Se connecter → Mot de passe oublié ? → Envoyer le lien, retour ×2, puis « Inscrire ma société » ; une capture gardée (`controle/parcours-1.png`). Outils : `outils/generer.py`, `outils/atteignables.py`, `outils/valider_cibles.py`, `outils/parcours.js`.

## 8. Ce qui a gêné
- **Défaut du moteur (pendant mon travail)** : `construire.py` gardait `onsubmit="return false"` sur les `<div>` issus des `<form>` : 49 erreurs de `verifier.py` au premier passage ; le moteur a été corrigé entre-temps (0 erreur au dernier passage, sans mon contournement, que j'ai supprimé).
- Les cases à cocher / radios (type de société, « je les ai gardés ») ne sont pas des éléments : le parcours « choix du type » ne se modélise pas.
- `au_plus_proche` est permis pour « Annuler la transmission » (abandon d'un état) ; le LISEZMOI ne le dit que pour Fermer/Annuler.
