# Éléments à décider · partie 2

750 éléments à décider en 109 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `contenu|politique de confidentialité|` · 66 élément(s) · 62 page(s)
- motif : résultat à nommer
- premier : `A1-inscription-type` #4 « Politique de confidentialité »

## `contenu|aide|` · 58 élément(s) · 58 page(s)
- motif : résultat à nommer
- premier : `A1-inscription-type` #6 « Aide »
  - suggestion : `D2-2fa-code-faux` (1.0) · Double authentification · code refusé

## `contenu|conditions générales d’utilisation|` · 58 élément(s) · 58 page(s)
- motif : résultat à nommer
- premier : `A1-inscription-type` #5 « Conditions générales d’utilisation »

## `contenu|mentions légales|` · 58 élément(s) · 58 page(s)
- motif : résultat à nommer
- premier : `A1-inscription-type` #3 « Mentions légales »

## `contenu|p piliqi|` · 58 élément(s) · 58 page(s)
- motif : résultat à nommer
- premier : `A1-inscription-type` #0 « P PILIQI »
  - suggestion : `A2-repertoire-indisponible` (0.5) · Inscription · répertoire Sirene indisponible
  - suggestion : `A2-siren-ferme` (0.5) · Inscription · entreprise cessée au répertoire
  - suggestion : `A2-siren-inconnu` (0.5) · Inscription · SIREN inconnu au répertoire

## `contenu|afficher le mot de passe|` · 42 élément(s) · 30 page(s)
- motif : résultat à nommer
- premier : `A3-inscription-proprietaire` #2 « Afficher le mot de passe »
  - suggestion : `A3-inscription-champs-obligatoires` (1.0) · Inscription · étape 3, champs obligatoires
  - suggestion : `A3-inscription-erreurs` (1.0) · Inscription · étape 3, les refus de saisie
  - suggestion : `A3-mot-de-passe-refus` (1.0) · Inscription · mots de passe refusés par la règle

## `contenu|se connecter|` · 32 élément(s) · 32 page(s)
- motif : résultat à nommer
- premier : `A1-inscription-type` #1 « Se connecter »
  - suggestion : `M2-mot-de-passe-enregistre` (1.0) · Mot de passe oublié · mot de passe enregistré
  - suggestion : `P10-profil-expert-comptable` (1.0) · Profil · l’expert-comptable déclaré

## `contenu|retour|` · 17 élément(s) · 17 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `A2-inscription-siren` #3 « Retour »

## `contenu|changer le mot de passe|` · 13 élément(s) · 13 page(s)
- motif : résultat à nommer
- premier : `P5-profil-2fa-activer` #20 « Changer le mot de passe »
  - suggestion : `A3-inscription-champs-obligatoires` (0.5) · Inscription · étape 3, champs obligatoires
  - suggestion : `A3-inscription-erreurs` (0.5) · Inscription · étape 3, les refus de saisie
  - suggestion : `A3-mot-de-passe-refus` (0.5) · Inscription · mots de passe refusés par la règle

## `contenu|enregistrer|` · 13 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `P5-profil-2fa-activer` #18 « Enregistrer »

## `contenu|continuer|` · 12 élément(s) · 12 page(s)
- motif : résultat à nommer
- premier : `A1-inscription-type` #2 « Continuer »
  - suggestion : `A2-inscription-siren` (1.0) · Inscription · étape 2, le SIREN lu au répertoire
  - suggestion : `A2-siren-inconnu` (1.0) · Inscription · SIREN inconnu au répertoire
  - suggestion : `L1-lien-aucun-etablissement` (1.0) · Le lien · étape 4, aucun établissement coché

## `contenu|valider|` · 12 élément(s) · 12 page(s)
- motif : résultat à nommer
- premier : `K1-code-saisie` #3 « Valider »

## `contenu|lire au répertoire sirene|` · 10 élément(s) · 10 page(s)
- motif : résultat à nommer
- premier : `A2-inscription-siren` #2 « Lire au répertoire Sirene »
  - suggestion : `A2-repertoire-indisponible` (1.0) · Inscription · répertoire Sirene indisponible
  - suggestion : `A2-siren-inconnu` (1.0) · Inscription · SIREN inconnu au répertoire
  - suggestion : `A2-siren-ferme` (0.5) · Inscription · entreprise cessée au répertoire

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|comptes` · 10 élément(s) · 10 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `P5-profil-2fa-activer` #8 « Comptes »
  - suggestion : `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|ma maison ferrand siren` · 10 élément(s) · 10 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `P5-profil-2fa-activer` #4 « MA MAISON FERRAND SIREN 007 788 995 »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|tableau de bord` · 10 élément(s) · 10 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `P5-profil-2fa-activer` #5 « Tableau de bord »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|vérification` · 10 élément(s) · 10 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `P5-profil-2fa-activer` #9 « Vérification »
  - suggestion : `V2-verification-attente` · Vérification · le courrier est parti
  - suggestion : `V3-verification-valide` · Vérification · la société est validée
  - suggestion : `V4-verification-expire-bientot` · Vérification · le code expire dans deux jours

## `contenu|changer d’adresse|` · 8 élément(s) · 8 page(s)
- motif : résultat à nommer
- premier : `P5-profil-2fa-activer` #19 « Changer d’adresse »
  - suggestion : `A2-diffusion-partielle` (0.5) · Inscription · entrepreneur individuel en diffusion partielle
  - suggestion : `A3-inscription-adresse-exemple` (0.5) · Inscription · étape 3, une adresse d’exemple
  - suggestion : `A3-inscription-champs-obligatoires` (0.5) · Inscription · étape 3, champs obligatoires

## `contenu|déconnexion|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `X1-inscription-close` #3 « Déconnexion »
  - suggestion : `X1-inscription-close-menu-du-compte` (1.0) · Inscription close · menu du compte

## `contenu|inscrire ma société|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `C1-connexion` #4 « Inscrire ma société »
  - suggestion : `A1-inscription-type` (1.0) · Inscrire votre société
  - suggestion : `A1-inscription-type-choisi` (1.0) · Inscrire votre société
  - suggestion : `A1-inscription-type-refus` (1.0) · Inscrire votre société

## `contenu|mettre en service|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `P5-profil-2fa-activer` #21 « Mettre en service »
  - suggestion : `N2-mise-service-double-authentification-membre-cabi` (1.0) · Cabinet · mettre en service la double authentification
  - suggestion : `N2-fenetre-mettre-service-double-authentification-e` (0.5) · Double authentification · expert-comptable déclaré
  - suggestion : `P7-profil-2fa-en-service` (0.5) · Profil · double authentification en service

## `contenu|mot de passe oublié ?|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `C1-connexion` #1 « Mot de passe oublié ? »
  - suggestion : `M1-lien-attente` (1.0) · Mot de passe oublié · une attente avant de redemander
  - suggestion : `M1-lien-envoye` (1.0) · Mot de passe oublié · lien envoyé
  - suggestion : `M1-mot-de-passe-oublie` (1.0) · Mot de passe oublié · la demande

## `contenu|refuser la proposition|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `T1-transmission-proposition` #18 « Refuser la proposition »
  - suggestion : `T2-transmission-refus` (1.0) · Transmission · refuser la proposition
  - suggestion : `T5-transmission-adresse-changee` (0.5) · Transmission de la propriété

## `contenu|télécharger mes données|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `X1-inscription-close` #1 « Télécharger mes données »
  - suggestion : `X1-inscription-close-menu-du-compte` (1.0) · Inscription close · menu du compte
  - suggestion : `X1-inscription-close-telecharger-mes-donnees` (1.0) · Inscription close · télécharger mes données

## `contenu|votre profil|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `X1-inscription-close` #2 « Votre profil »
  - suggestion : `P1-profil-proprietaire` (1.0) · Profil · le propriétaire
  - suggestion : `P10-profil-expert-comptable` (1.0) · Profil · l’expert-comptable déclaré
  - suggestion : `P11-adresse-confirmee` (1.0) · Profil · la nouvelle adresse est confirmée

## `fenetre|afficher le mot de passe|` · 7 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `P8-profil-2fa-desactiver` #25 « Afficher le mot de passe »
  - suggestion : `A3-inscription-champs-obligatoires` (1.0) · Inscription · étape 3, champs obligatoires
  - suggestion : `A3-inscription-erreurs` (1.0) · Inscription · étape 3, les refus de saisie
  - suggestion : `A3-mot-de-passe-refus` (1.0) · Inscription · mots de passe refusés par la règle

## `menu|LF L. Fontaine Administrateur · SAS Mobile Express|comptes` · 7 élément(s) · 7 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T1-transmission-proposition` #8 « Comptes »
  - suggestion : `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire

## `menu|LF L. Fontaine Administrateur · SAS Mobile Express|mo mobile express siren` · 7 élément(s) · 7 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T1-transmission-proposition` #4 « MO MOBILE EXPRESS SIREN 005 569 900 »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|LF L. Fontaine Administrateur · SAS Mobile Express|tableau de bord` · 7 élément(s) · 7 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T1-transmission-proposition` #5 « Tableau de bord »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|LF L. Fontaine Administrateur · SAS Mobile Express|vérification` · 7 élément(s) · 7 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T1-transmission-proposition` #9 « Vérification »
  - suggestion : `V2-verification-attente` · Vérification · le courrier est parti
  - suggestion : `V3-verification-valide` · Vérification · la société est validée
  - suggestion : `V4-verification-expire-bientot` · Vérification · le code expire dans deux jours

## `contenu|me connecter|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `L4-lien-invalide` #3 « Me connecter »
  - suggestion : `M2-mot-de-passe-enregistre` (1.0) · Mot de passe oublié · mot de passe enregistré
  - suggestion : `P10-profil-expert-comptable` (1.0) · Profil · l’expert-comptable déclaré

## `contenu|modifier|` · 6 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `L3-lien-confirmation` #1 « Modifier »

## `contenu|choisir mon mot de passe|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `M2-nouveau-mot-de-passe` #3 « Choisir mon mot de passe »
  - suggestion : `M4-premier-mot-de-passe` (1.0) · Premier mot de passe · un membre doit choisir le sien
  - suggestion : `A3-inscription-champs-obligatoires` (0.5) · Inscription · étape 3, champs obligatoires
  - suggestion : `A3-inscription-erreurs` (0.5) · Inscription · étape 3, les refus de saisie

## `contenu|me connecter pour demander un nouveau courrier|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `K1-code-saisie` #4 « Me connecter pour demander un nouveau courrier »
  - suggestion : `V5-nouveau-courrier` (0.75) · Vérification · demander un nouveau courrier
  - suggestion : `V6-courrier-epuise` (0.75) · Vérification · plus aucun nouveau courrier possible
  - suggestion : `M2-lien-invalide` (0.5) · Mot de passe oublié · lien expiré ou déjà servi

## `contenu|me déconnecter|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `D5-2fa-obligatoire` #4 « Me déconnecter »

## `contenu|s’abonner|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `EM-essai-finit-dans-trois-jours` #0 « S’abonner »

## `contenu|activer la double authentification|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `D5-2fa-obligatoire` #3 « Activer la double authentification »
  - suggestion : `D1-2fa-code` (0.67) · Double authentification · le code de l’application
  - suggestion : `D2-2fa-code-faux` (0.67) · Double authentification · code refusé
  - suggestion : `D3-2fa-secours` (0.67) · Double authentification · un code de secours

## `contenu|désactiver|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `P6-profil-codes-de-secours` #22 « Désactiver »
  - suggestion : `P8-profil-2fa-desactiver` (1.0) · Profil · désactiver la double authentification

## `contenu|recevoir le lien d’inscription|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `A3-inscription-proprietaire` #5 « Recevoir le lien d’inscription »
  - suggestion : `A4-inscription-envoyee` (0.67) · Inscription · vérifiez vos e-mails
  - suggestion : `C1-connexion` (0.67) · Connexion
  - suggestion : `A2-cabinet-code` (0.33) · Inscription · code d’activité

## `contenu|voir mes codes de secours|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `P6-profil-codes-de-secours` #21 « Voir mes codes de secours »
  - suggestion : `N2-mise-service-double-authentification-membre-cabi-apres` (1.0) · Cabinet · codes de secours
  - suggestion : `D1-2fa-code` (0.5) · Double authentification · le code de l’application
  - suggestion : `D3-2fa-secours` (0.5) · Double authentification · un code de secours

## `contenu|vérifier|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `D1-2fa-code` #1 « Vérifier »

## `fenetre|annuler|` · 4 élément(s) · 4 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `V5-nouveau-courrier` #20 « Annuler »
  - suggestion : `V4-verification-expire-bientot` (0.81) · Vérification · le code expire dans deux jours
  - suggestion : `V6-courrier-epuise` (0.343) · Vérification · plus aucun nouveau courrier possible
  - suggestion : `V2-verification-attente` (0.329) · Vérification · le courrier est parti

## `fenetre|fermer|` · 4 élément(s) · 4 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `V5-nouveau-courrier` #19 « Fermer »
  - suggestion : `V4-verification-expire-bientot` (0.81) · Vérification · le code expire dans deux jours
  - suggestion : `V6-courrier-epuise` (0.343) · Vérification · plus aucun nouveau courrier possible
  - suggestion : `V2-verification-attente` (0.329) · Vérification · le courrier est parti

## `contenu|accepter la propriété|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `T1-transmission-proposition` #19 « Accepter la propriété »
  - suggestion : `T3-transmission-acceptee` (0.5) · Propriété acceptée
  - suggestion : `T5-transmission-adresse-changee` (0.5) · Transmission de la propriété

## `contenu|commencer l’essai gratuit|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `L3-lien-confirmation` #3 « Commencer l’essai gratuit »
  - suggestion : `X1-inscription-close-apres-l-essai` (0.67) · Inscription close après l’essai gratuit · PILIQI
  - suggestion : `X2-essai-termine-administrateur` (0.67) · Votre essai gratuit est terminé · autre compte · PILIQI
  - suggestion : `X2-essai-termine-proprietaire` (0.67) · Votre essai gratuit est terminé · propriétaire · PILIQI

## `contenu|renvoyer le lien|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `P2-profil-adresse-en-attente` #19 « Renvoyer le lien »
  - suggestion : `A4-inscription-envoyee` (0.5) · Inscription · vérifiez vos e-mails
  - suggestion : `C1-connexion` (0.5) · Connexion
  - suggestion : `L1-lien-aucun-etablissement` (0.5) · Le lien · étape 4, aucun établissement coché

## `contenu|retirer|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `P6-profil-codes-de-secours` #23 « Retirer »

## `contenu|retour à la connexion|` · 3 élément(s) · 3 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `M1-mot-de-passe-oublie` #2 « Retour à la connexion »
  - suggestion : `C1-connexion` (0.5) · Connexion
  - suggestion : `C1-connexion-proprietaire` (0.5) · Connexion · le propriétaire avec son adresse e-mail
  - suggestion : `C2-connexion-erreur` (0.5) · Connexion · identifiant ou mot de passe faux

## `fenetre|télécharger|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N2-mise-service-double-authentification-membre-cabi-apres` #8 « Télécharger »
  - suggestion : `X1-inscription-close-menu-du-compte` (1.0) · Inscription close · menu du compte
  - suggestion : `X1-inscription-close-telecharger-mes-donnees` (1.0) · Inscription close · télécharger mes données

## `menu|EG É. Garnier Propriétaire · SAS Brasserie du Quai|comptes` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `V1-premieres-etapes` #6 « Comptes »
  - suggestion : `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire

## `menu|MV M. Vasseur Propriétaire · SAS Librairie Vasseur|comptes` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `V6-courrier-epuise` #6 « Comptes »
  - suggestion : `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire

## `menu|MV M. Vasseur Propriétaire · SAS Librairie Vasseur|li librairie vasseur siren` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `V6-courrier-epuise` #4 « LI LIBRAIRIE VASSEUR SIREN 009 214 891 »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|MV M. Vasseur Propriétaire · SAS Librairie Vasseur|tableau de bord` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `V6-courrier-epuise` #5 « Tableau de bord »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|mo mobile express siren` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T8-transmission-proposer` #4 « MO MOBILE EXPRESS SIREN 005 569 900 »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|tableau de bord` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T8-transmission-proposer` #5 « Tableau de bord »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|vérification` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T8-transmission-proposer` #9 « Vérification »
  - suggestion : `V2-verification-attente` · Vérification · le courrier est parti
  - suggestion : `V3-verification-valide` · Vérification · la société est validée
  - suggestion : `V4-verification-expire-bientot` · Vérification · le code expire dans deux jours

## `contenu|annuler le changement|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `P2-profil-adresse-en-attente` #20 « Annuler le changement »

## `contenu|contacter l’éditeur|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `A2-siren-pris` #4 « Contacter l’éditeur »
  - suggestion : `K5-code-validation-impossible` (0.5) · Le code du courrier · validation impossible
  - suggestion : `K6-code-procedure-editeur` (0.5) · Le code du courrier · courrier d’une procédure de l’éditeur
  - suggestion : `V6-courrier-epuise` (0.5) · Vérification · plus aucun nouveau courrier possible

## `contenu|demander un nouveau courrier|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `V4-verification-expire-bientot` #17 « Demander un nouveau courrier »
  - suggestion : `V5-nouveau-courrier` (1.0) · Vérification · demander un nouveau courrier
  - suggestion : `V6-courrier-epuise` (1.0) · Vérification · plus aucun nouveau courrier possible
  - suggestion : `K1-code-saisie` (0.67) · Le code du courrier · la saisie

## `contenu|déposer des pièces pour l’éditeur|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `V6-courrier-epuise` #17 « Déposer des pièces pour l’éditeur »
  - suggestion : `V7-depot-de-pieces` (1.0) · Vérification · déposer des pièces pour l’éditeur
  - suggestion : `V8-piece-deposee` (0.67) · Vérification · pièce déposée
  - suggestion : `K5-code-validation-impossible` (0.33) · Le code du courrier · validation impossible

## `contenu|quitter piliqi|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `X2-essai-termine-proprietaire` #2 « Quitter PILIQI »
  - suggestion : `X2-quitter-piliqi` (1.0) · Votre essai gratuit est terminé · quitter PILIQI · PILIQI
  - suggestion : `A2-repertoire-indisponible` (0.5) · Inscription · répertoire Sirene indisponible
  - suggestion : `A2-siren-ferme` (0.5) · Inscription · entreprise cessée au répertoire

## `contenu|saisir le code du courrier|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `A2-siren-pris` #3 « Saisir le code du courrier »
  - suggestion : `K1-code-saisie` (0.67) · Le code du courrier · la saisie
  - suggestion : `K2-code-faux` (0.67) · Le code du courrier · code faux, expiré ou inconnu
  - suggestion : `K3-code-trop-de-saisies` (0.67) · Le code du courrier · trop de saisies

## `contenu|utiliser un code de secours|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `D1-2fa-code` #2 « Utiliser un code de secours »
  - suggestion : `D3-2fa-secours` (0.67) · Double authentification · un code de secours
  - suggestion : `A2-cabinet-code` (0.33) · Inscription · code d’activité
  - suggestion : `A2-diffusion-partielle` (0.33) · Inscription · entrepreneur individuel en diffusion partielle

## `fenetre|activer|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N2-mise-service-double-authentification-membre-cabi` #7 « Activer »

## `fenetre|copier|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N2-mise-service-double-authentification-membre-cabi-apres` #6 « Copier »
  - suggestion : `P6-profil-codes-de-secours` (1.0) · Profil · les codes de secours

## `fenetre|envoyer la proposition|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `T8-transmission-proposer` #21 « Envoyer la proposition »
  - suggestion : `T1-transmission-proposition` (0.5) · Transmission · la proposition vue par le nouveau propriétaire
  - suggestion : `T2-transmission-refus` (0.5) · Transmission · refuser la proposition
  - suggestion : `T5-transmission-adresse-changee` (0.5) · Transmission de la propriété

## `fenetre|imprimer|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N2-mise-service-double-authentification-membre-cabi-apres` #7 « Imprimer »
  - suggestion : `P6-profil-codes-de-secours` (1.0) · Profil · les codes de secours

## `fenetre|terminer|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N2-mise-service-double-authentification-membre-cabi-apres` #9 « Terminer »

## `menu|JL J. Lambert Propriétaire · SARL Garage Lambert|comptes` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `V4-verification-expire-bientot` #6 « Comptes »
  - suggestion : `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire

## `menu|JL J. Lambert Propriétaire · SARL Garage Lambert|ga garage lambert siren` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `V4-verification-expire-bientot` #4 « GA GARAGE LAMBERT SIREN 009 324 625 »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|JL J. Lambert Propriétaire · SARL Garage Lambert|tableau de bord` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `V4-verification-expire-bientot` #5 « Tableau de bord »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|JM J. Morel Propriétaire · SAS Atelier Morel|comptes` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `S1-societe-suspendue` #8 « Comptes »
  - suggestion : `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire

## `menu|JM J. Morel Propriétaire · SAS Atelier Morel|vérification` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `S1-societe-suspendue` #9 « Vérification »
  - suggestion : `V2-verification-attente` · Vérification · le courrier est parti
  - suggestion : `V3-verification-valide` · Vérification · la société est validée
  - suggestion : `V4-verification-expire-bientot` · Vérification · le code expire dans deux jours

## `contenu|annuler la connexion|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `D1-2fa-code` #3 « Annuler la connexion »
  - suggestion : `C1-connexion` (0.5) · Connexion
  - suggestion : `C1-connexion-proprietaire` (0.5) · Connexion · le propriétaire avec son adresse e-mail
  - suggestion : `C2-connexion-erreur` (0.5) · Connexion · identifiant ou mot de passe faux

## `contenu|annuler la transmission|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `T9-transmission-en-attente` #18 « Annuler la transmission »
  - suggestion : `T1-transmission-proposition` (0.5) · Transmission · la proposition vue par le nouveau propriétaire
  - suggestion : `T2-transmission-refus` (0.5) · Transmission · refuser la proposition
  - suggestion : `T4-transmission-expiree` (0.5) · Transmission · lien expiré, annulé ou qui ne vous est pas destiné

## `contenu|déconnexion|umout` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X1-inscription-close-menu-du-compte` #6 « Déconnexion »

## `contenu|envoyer le lien|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `M1-mot-de-passe-oublie` #1 « Envoyer le lien »
  - suggestion : `A4-inscription-envoyee` (0.5) · Inscription · vérifiez vos e-mails
  - suggestion : `C1-connexion` (0.5) · Connexion
  - suggestion : `L1-lien-aucun-etablissement` (0.5) · Le lien · étape 4, aucun établissement coché

## `contenu|je n’ai plus de code|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `D3-2fa-secours` #3 « Je n’ai plus de code »
  - suggestion : `A2-cabinet-code` (1.0) · Inscription · code d’activité
  - suggestion : `A2-diffusion-partielle` (1.0) · Inscription · entrepreneur individuel en diffusion partielle
  - suggestion : `A2-inscription-cabinet` (1.0) · Inscription · votre entreprise

## `contenu|ouvrir la page « vérification »|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `EM-abonnement-courrier-parti` #0 « Ouvrir la page « Vérification » »
  - suggestion : `V2-verification-attente` (1.0) · Vérification · le courrier est parti
  - suggestion : `V3-verification-valide` (1.0) · Vérification · la société est validée
  - suggestion : `V4-verification-expire-bientot` (1.0) · Vérification · le code expire dans deux jours

## `contenu|recommencer l’inscription|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `L4-lien-invalide` #2 « Recommencer l’inscription »
  - suggestion : `A2-cabinet-code` (0.5) · Inscription · code d’activité
  - suggestion : `A2-diffusion-partielle` (0.5) · Inscription · entrepreneur individuel en diffusion partielle
  - suggestion : `A2-inscription-cabinet` (0.5) · Inscription · votre entreprise

## `contenu|recommencez la demande|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A4-inscription-envoyee` #2 « recommencez la demande »
  - suggestion : `M1-mot-de-passe-oublie` (0.5) · Mot de passe oublié · la demande
  - suggestion : `P11-adresse-connexion-requise` (0.5) · Profil · le lien de la nouvelle adresse se suit connecté

## `contenu|redemander un lien|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `M2-lien-invalide` #1 « Redemander un lien »
  - suggestion : `M1-lien-attente` (1.0) · Mot de passe oublié · une attente avant de redemander
  - suggestion : `A4-inscription-envoyee` (0.5) · Inscription · vérifiez vos e-mails
  - suggestion : `C1-connexion` (0.5) · Connexion

## `contenu|redemandez un lien|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `M1-lien-envoye` #1 « redemandez un lien »
  - suggestion : `A4-inscription-envoyee` (0.5) · Inscription · vérifiez vos e-mails
  - suggestion : `C1-connexion` (0.5) · Connexion
  - suggestion : `L1-lien-aucun-etablissement` (0.5) · Le lien · étape 4, aucun établissement coché

## `contenu|retour à mon espace|` · 1 élément(s) · 1 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `T4-transmission-expiree` #3 « Retour à mon espace »
  - suggestion : `A2-siren-metier-de-la-sante` (0.5) · Inscription · métier de la santé
  - suggestion : `EM-essai-termine` (0.5) · E-mail : essai terminé · PILIQI

## `contenu|revenir au code de l’application|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `D3-2fa-secours` #2 « Revenir au code de l’application »
  - suggestion : `D1-2fa-code` (0.67) · Double authentification · le code de l’application
  - suggestion : `P5-profil-2fa-activer` (0.67) · Profil · mettre en service la double authentification
  - suggestion : `V2-verification-attente` (0.67) · Vérification · le courrier est parti

## `contenu|revérifier auprès de l’insee|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `V2-verification-attente` #17 « Revérifier auprès de l’INSEE »
  - suggestion : `A2-repertoire-indisponible` (0.33) · Inscription · répertoire Sirene indisponible

## `contenu|saisir le code|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `V1-premieres-etapes` #16 « Saisir le code »
  - suggestion : `P5-profil-2fa-activer` (1.0) · Profil · mettre en service la double authentification
  - suggestion : `A2-cabinet-code` (0.5) · Inscription · code d’activité
  - suggestion : `A2-diffusion-partielle` (0.5) · Inscription · entrepreneur individuel en diffusion partielle

## `contenu|saisir un nic|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `L1-lien-etablissements` #1 « Saisir un NIC »
  - suggestion : `P5-profil-2fa-activer` (1.0) · Profil · mettre en service la double authentification

## `contenu|télécharger les documents|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `S2-societe-resiliee` #18 « Télécharger les documents »
  - suggestion : `X1-inscription-close-menu-du-compte` (0.5) · Inscription close · menu du compte
  - suggestion : `X1-inscription-close-telecharger-mes-donnees` (0.5) · Inscription close · télécharger mes données

## `contenu|télécharger mes données|go` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X1-inscription-close-menu-du-compte` #4 « Télécharger mes données »
  - suggestion : `X1-inscription-close-telecharger-mes-donnees` (1.0) · Inscription close · télécharger mes données

## `contenu|votre profil|go` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X1-inscription-close-menu-du-compte` #5 « Votre profil »
  - suggestion : `P1-profil-proprietaire` (1.0) · Profil · le propriétaire
  - suggestion : `P10-profil-expert-comptable` (1.0) · Profil · l’expert-comptable déclaré
  - suggestion : `P11-adresse-confirmee` (1.0) · Profil · la nouvelle adresse est confirmée

## `fenetre|changer le mot de passe|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `P4-profil-mot-de-passe` #27 « Changer le mot de passe »
  - suggestion : `A3-inscription-champs-obligatoires` (0.5) · Inscription · étape 3, champs obligatoires
  - suggestion : `A3-inscription-erreurs` (0.5) · Inscription · étape 3, les refus de saisie
  - suggestion : `A3-mot-de-passe-refus` (0.5) · Inscription · mots de passe refusés par la règle

## `fenetre|déposer la pièce|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `V7-depot-de-pieces` #20 « Déposer la pièce »
  - suggestion : `V8-piece-deposee` (0.5) · Vérification · pièce déposée

## `fenetre|désactiver|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `P8-profil-2fa-desactiver` #27 « Désactiver »

## `fenetre|envoyer le lien|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `P3-profil-changer-adresse` #25 « Envoyer le lien »
  - suggestion : `A4-inscription-envoyee` (0.5) · Inscription · vérifiez vos e-mails
  - suggestion : `C1-connexion` (0.5) · Connexion
  - suggestion : `L1-lien-aucun-etablissement` (0.5) · Le lien · étape 4, aucun établissement coché

## `fenetre|envoyer un nouveau courrier|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `V5-nouveau-courrier` #21 « Envoyer un nouveau courrier »
  - suggestion : `K1-code-saisie` (0.67) · Le code du courrier · la saisie
  - suggestion : `V6-courrier-epuise` (0.67) · Vérification · plus aucun nouveau courrier possible
  - suggestion : `A4-inscription-envoyee` (0.33) · Inscription · vérifiez vos e-mails

## `fenetre|quitter piliqi|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X2-quitter-piliqi` #9 « Quitter PILIQI »
  - suggestion : `A2-repertoire-indisponible` (0.5) · Inscription · répertoire Sirene indisponible
  - suggestion : `A2-siren-ferme` (0.5) · Inscription · entreprise cessée au répertoire
  - suggestion : `A2-siren-inconnu` (0.5) · Inscription · SIREN inconnu au répertoire

## `fenetre|refuser la proposition|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `T2-transmission-refus` #22 « Refuser la proposition »
  - suggestion : `T1-transmission-proposition` (0.5) · Transmission · la proposition vue par le nouveau propriétaire
  - suggestion : `T5-transmission-adresse-changee` (0.5) · Transmission de la propriété

## `fenetre|téléchargez-les|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `X2-quitter-piliqi` #7 « Téléchargez-les »

## `menu|EG É. Garnier Propriétaire · SAS Brasserie du Quai|br brasserie du quai siren` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `V1-premieres-etapes` #4 « BR BRASSERIE DU QUAI SIREN 006 371 298 »
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire
  - suggestion : `T3-transmission-acceptee` · Propriété acceptée

## `menu|EG É. Garnier Propriétaire · SAS Brasserie du Quai|vérification` · 1 élément(s) · 1 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `V1-premieres-etapes` #7 « Vérification »
  - suggestion : `V2-verification-attente` · Vérification · le courrier est parti
  - suggestion : `V3-verification-valide` · Vérification · la société est validée

## `menu|LF L. Fontaine Propriétaire · SAS Mobile Express|comptes` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T3-transmission-acceptee` #8 « Comptes »
  - suggestion : `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire

## `menu|LF L. Fontaine Propriétaire · SAS Mobile Express|mo mobile express siren` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T3-transmission-acceptee` #4 « MO MOBILE EXPRESS SIREN 005 569 900 »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|LF L. Fontaine Propriétaire · SAS Mobile Express|vérification` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `T3-transmission-acceptee` #9 « Vérification »
  - suggestion : `V2-verification-attente` · Vérification · le courrier est parti
  - suggestion : `V3-verification-valide` · Vérification · la société est validée
  - suggestion : `V4-verification-expire-bientot` · Vérification · le code expire dans deux jours

## `menu|SM S. Marchetti Expert-comptable · SAS Maison Ferrand|cabinet comptable` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `P10-profil-expert-comptable` #6 « Cabinet comptable »
  - suggestion : `N2-fenetre-mettre-service-double-authentification-e` · Double authentification · expert-comptable déclaré

## `menu|SM S. Marchetti Expert-comptable · SAS Maison Ferrand|comptes` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `P10-profil-expert-comptable` #7 « Comptes »
  - suggestion : `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire

## `menu|SM S. Marchetti Expert-comptable · SAS Maison Ferrand|mf maison ferrand siren` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `P10-profil-expert-comptable` #4 « MF MAISON FERRAND SIREN 007 788 995 »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|SM S. Marchetti Expert-comptable · SAS Maison Ferrand|tableau de bord` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `P10-profil-expert-comptable` #5 « Tableau de bord »
  - suggestion : `V1-premieres-etapes` · Après le paiement · les premières étapes du propriétaire
  - suggestion : `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire
  - suggestion : `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire

## `menu|SM S. Marchetti Expert-comptable · SAS Maison Ferrand|vérification` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `P10-profil-expert-comptable` #8 « Vérification »
  - suggestion : `V2-verification-attente` · Vérification · le courrier est parti
  - suggestion : `V3-verification-valide` · Vérification · la société est validée
  - suggestion : `V4-verification-expire-bientot` · Vérification · le code expire dans deux jours
