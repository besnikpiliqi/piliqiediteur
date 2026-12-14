# Module 2 : images des écrans, acceptées par l'éditeur

**Acceptées le 09/12/2026** : les 97 écrans et leurs textes (« ils sont parfaits »). Les décisions de droit sont écrites dans les règles (`comptes-et-equipe.md`, `ecrans.md`, `societe-et-etablissements.md`) et dans `cahier/4` (R6 à R9) ; les réponses aux questions sont plus bas, « Réponses aux questions ». En codant ces écrans, les adresses e-mail fictives sont sur le domaine réservé `.example` (`demonstration.md`), à la place de `@exemple.fr` des images.

97 écrans nouveaux (S139 de `CONTRADICTIONS.md`) dans le style accepté le 08/12/2026 (`ecrans.md`) : l’inscription, le lien d’inscription, le code du courrier recommandé, la connexion, la double authentification, le mot de passe, la société suspendue ou close, le profil et la transmission de la propriété. Ce sont des images : aucun code n’est écrit dans la maquette. Un écran ne se code qu’une fois son image acceptée, et comme elle (`CLAUDE.md`, point 8).

## Comment lire ce dossier

- `index.html` montre les 388 images, groupées comme ci-dessous. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé.
- Chaque écran a sa page HTML autonome, du même nom que ses images. Elle n'a ni script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page.
  - Les fenêtres sont dessinées ouvertes ; derrière un voile, la page est `inert`.
  - Les QR codes sont des SVG en ligne, fictifs.
- Chaque écran existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte (pixel pour pixel celui de la capture PNG) au facteur 2 : `<écran>-<clair|sombre>-<1280|390>.webp`.
- Styles : les feuilles de la maquette (`app.css` à `app6.css`), `module-1.css` (inchangé d'un octet) et `module-2.css`, qui n'ajoute que les composants qui manquaient. Aucun fichier de la maquette n'est modifié.
- Espace public : une page sobre, centrée, avec le logo PILIQI, sans menu latéral, le pied de page des mentions. Espace connecté : la barre et le menu de la maquette, verts dans l'administration de la société, indigo dans le panneau d'un établissement ; les pages d'une société suspendue, résiliée ou révoquée n'ont pas de menu (`coque-simple`).
- Textes : 9 du catalogue `maquette/demo/messages-fr.json`, 92 repris mot pour mot du PILIQI existant (retrouvés dans son code), 13 adaptés de l'existant, 381 proposés. Les textes adaptés et proposés sont tous écrits plus bas, dans « Textes à relire » ; `TEXTES.md` donne en plus les textes repris à l'identique.
- Aucune TVA ne s'affiche nulle part dans ces écrans.

## Données fictives

Dates à partir du jour d’ancrage, le 03/12/2027, à l’heure de Paris. Chaque SIREN et chaque SIRET passe la clé de Luhn. Adresses e-mail en `@exemple.fr`. Aucune vraie entreprise ni vraie personne.

| Société | Données | Écrans |
|---|---|---|
| SAS Brasserie du Quai | SIREN 006 371 298, établissements …00016 (siège), …00024, …00032 ; propriétaire qui s’inscrit : gerance.brasserie@exemple.fr | A1 à A4, L1 à L4, K1 à K4 |
| SARL Cabinet Delmas Expertise | SIREN 002 619 419, code 69.20Z, Nantes | A2-inscription-cabinet, D5 |
| SARL Boutique Lemoine | SIREN 007 141 930, code 47.71Y | A2-cabinet-code |
| SARL Atelier Roche | SIREN 009 712 415, cessée le 30/06/2027 | A2-siren-ferme |
| Entrepreneur individuel (diffusion partielle) | SIREN 005 739 255, Rennes, code 74.14Y | A2-diffusion-partielle, L1-lien-diffusion-partielle |
| Dr A. K. (cabinet médical) | SIREN 003 344 553, établissement …00015, code 86.21Y | L1-lien-avertissement |
| SIREN inconnu | SIREN 002 772 424 (valide, absent du répertoire) | A2-siren-inconnu |
| SARL Garage Lambert | SIREN 009 324 625 ; propriétaire J. Lambert ; code qui expire le 05/12/2027 | V4, V5, X1 |
| SAS Librairie Vasseur | SIREN 009 214 891 ; propriétaire M. Vasseur ; second courrier déjà parti | V6 à V8 |
| SAS Maison Ferrand | SIREN 007 788 995 (m01.js) ; propriétaire C. Ferrand, c.ferrand@exemple.fr, nouvelle adresse c.ferrand.nouvelle@exemple.fr ; expert-comptable S. Marchetti (s.marchetti@exemple.fr) | C, D, M, P, S1, V1, V3 |
| SAS Mobile Express | SIREN 005 569 900 ; propriétaire S. Haddad, administrateur L. Fontaine (l.fontaine@exemple.fr) | T1 à T9 |

## Les écrans

### Inscription

Les trois premières étapes de la demande, sur une page publique : le type de la société, son SIREN lu au répertoire Sirene, le propriétaire.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `A1-inscription-type` · Inscription · étape 1, le type de la société | public | Le menu sans valeur par défaut devient deux choix en ligne : « Entreprise » et « Cabinet d’expertise comptable », avec la phrase qui dit que le choix sera définitif à la création. |
| `A1-inscription-type-choisi` · Inscription · étape 1, un type choisi | public | Le choix retenu passe en couleur : le rond plein, le fond et le trait de la ligne. |
| `A2-inscription-cabinet` · Inscription · étape 2, un cabinet d’expertise comptable | public | Cabinet Delmas Expertise : le code 69.20Z est contrôlé tout de suite, avant tout courrier ; il est affiché avec sa vérification. |
| `A2-inscription-siren` · Inscription · étape 2, le SIREN lu au répertoire | public | Brasserie du Quai (SAS) : le SIREN saisi, sa lecture au répertoire Sirene (nom, forme, siège, code d’activité, état actif) et « Continuer ». |
| `A3-inscription-proprietaire` · Inscription · étape 3, le propriétaire | public | Adresse e-mail, mot de passe (œil, confirmation, règles qui se cochent), les deux acceptations, l’information sur les données et celle sur l’assujetti unique. |

### États de l’inscription

Ce que l’inscription refuse ou signale : SIREN déjà pris, inconnu, cessé, cabinet dont le code n’est pas 69.20Y ou 69.20Z, répertoire indisponible, diffusion partielle, refus de saisie.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `A1-inscription-type-refus` · Inscription · étape 1, aucun type choisi | public | Le refus de continuer sans type : « Choisissez le type d’activité de votre société. » sous les deux choix. |
| `A2-cabinet-code` · Inscription · cabinet dont le code n’est pas 69.20Y ou 69.20Z | public | Le type « Cabinet » choisi pour une entreprise qui exerce une autre activité : refus sur le champ, avec son code lu au répertoire et la sortie « Choisir Entreprise ». |
| `A2-diffusion-partielle` · Inscription · entrepreneur individuel en diffusion partielle | public | Un entrepreneur individuel qui a demandé la diffusion partielle : nom, adresse et enseigne ne sont pas diffusés, seuls la commune et le code d’activité le sont ; l’écran le dit et ne montre rien d’inventé. |
| `A2-repertoire-indisponible` · Inscription · répertoire Sirene indisponible | public | L’INSEE ne répond pas : le texte de PILIQI, sans rien perdre de la saisie ; l’état que les règles imposent d’afficher, que la liste de la consigne oublie. |
| `A2-siren-ferme` · Inscription · entreprise cessée au répertoire | public | Atelier Roche, cessée le 30/06/2027 : sa lecture au répertoire est montrée (donnée publique), avec le motif de PILIQI ; rien ne s’inscrit. |
| `A2-siren-inconnu` · Inscription · SIREN inconnu au répertoire | public | Un SIREN valide mais absent du répertoire Sirene : le motif de PILIQI, sous le champ, et « Continuer » inactif. |
| `A2-siren-invalide` · Inscription · SIREN mal formé | public | Un SIREN de 8 chiffres : la règle de PILIQI refuse avant toute lecture au répertoire, en disant ce qui ne va pas (9 chiffres, clé de contrôle). |
| `A2-siren-pris` · Inscription · le SIREN est déjà pris | public | Le seul refus permis : le texte de PILIQI mot pour mot, sans nom, date ni état de la société qui tient ce SIREN. Aucune lecture du répertoire n’est montrée. |
| `A3-inscription-adresse-exemple` · Inscription · étape 3, une adresse d’exemple | public | Une adresse sur un domaine réservé aux exemples (.example, .test, example.com…) : PILIQI la refuse, parce qu’aucun e-mail n’y arrive. |
| `A3-inscription-champs-obligatoires` · Inscription · étape 3, champs obligatoires | public | Rien n’est saisi : les messages de validation de PILIQI (« Le champ adresse e-mail est obligatoire. ») sous l’adresse et le mot de passe. |
| `A3-inscription-erreurs` · Inscription · étape 3, les refus de saisie | public | Chaque refus sous son champ, en français : adresse invalide, mot de passe refusé (texte du catalogue), confirmation différente, acceptation manquante. |
| `A3-mot-de-passe-refus` · Inscription · mots de passe refusés par la règle | public | Les trois refus du catalogue en trois états d’un même champ : un caractère répété, une suite de chiffres, trop court ; les règles de la liste passent en rouge une à une. |
| `L1-lien-code-refuse` · Le lien · étape 4, un code d’établissement refusé | public | Le code d’un établissement mal formé, puis déjà pris par un autre établissement de la société : « Ce code est déjà utilisé : choisissez-en un autre, par exemple LYON2. ». |
| `L1-lien-diffusion-partielle` · Le lien · étape 4, établissement en diffusion partielle | public | L’entrepreneur individuel : la liste ne donne que la commune ; le NIC se saisit à la main, l’adresse se tape, et le courrier part à l’adresse du registre national des entreprises. |
| `L1-lien-nic-refuse` · Le lien · étape 4, un NIC saisi à la main est refusé | public | Les cinq refus d’un établissement saisi par son NIC : NIC mal formé, SIRET invalide, SIRET inconnu du répertoire, établissement fermé, établissement d’une autre entreprise. |

### Le lien d’inscription

Le message « vérifiez vos e-mails », puis les trois dernières étapes que le lien ouvre (établissements, « Je vends moi-même ici », confirmation) et le lien expiré ou déjà servi.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `A4-inscription-envoyee` · Inscription · vérifiez vos e-mails | public | Le message neutre de PILIQI, quoi que contiennent les informations saisies, et ce qui suit : le lien valable 24 heures, les établissements, le courrier recommandé. |
| `L1-lien-aucun-etablissement` · Le lien · étape 4, aucun établissement coché | public | Le refus de continuer sans établissement : la société naît avec au moins un établissement. |
| `L1-lien-etablissements` · Le lien · étape 4, les établissements | public | Les trois établissements actifs de Brasserie du Quai lus au répertoire : le siège et la Cave cochés, chacun avec son code et ses activités proposées d’après son code d’activité ; Traiteur du Quai décoché. |
| `L1-lien-avertissement` · Le lien · étape 4, un avertissement du code d’activité | public | Un cabinet médical (code 86.21Y, activité exonérée de TVA) : aucune activité proposée, et l’avertissement du code d’activité, qui ne bloque rien. |
| `L2-lien-vente` · Le lien · étape 5, « Je vends moi-même ici » | public | Pour chaque établissement choisi, la case « Je vends moi-même ici » (cochée au siège, décochée à la Cave), ce qu’elle ouvre et le mot de passe redemandé. |
| `L2-lien-vente-mot-de-passe` · Le lien · étape 5, mot de passe incorrect | public | Le refus du catalogue sous le champ du mot de passe redemandé. |
| `L3-lien-case-non-cochee` · Le lien · étape 6, la case « définitif » non cochée | public | Sans la case, rien n’est consommé ni créé : le refus de PILIQI dit pourquoi, sous la case. |
| `L3-lien-confirmation` · Le lien · étape 6, la confirmation | public | Le récapitulatif avec « Modifier », le type encore modifiable, la case « définitif », le courrier recommandé annoncé, et le bouton qui crée la société. |
| `L3-lien-trop-de-courriers` · Le lien · étape 6, trop de courriers depuis cette adresse | public | La limite de courriers par adresse IP : le lien reste valable, le texte de PILIQI le dit. |
| `L4-lien-invalide` · Le lien · expiré, déjà servi ou inconnu | public | Une seule page, un seul texte pour un lien expiré (24 heures), déjà servi ou inconnu : l’écran ne dit pas lequel des trois. |

### Le code du courrier recommandé

La page publique que le QR code du courrier ouvre : saisie du SIREN et du code, et chacun de ses refus.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `K1-code-saisie` · Le code du courrier · la saisie | public | Page publique, ouverte par le QR code du courrier : SIREN déjà rempli, code, puis l’adresse e-mail et le mot de passe (ceux de l’inscription, ou un choix nouveau pour qui devient propriétaire). |
| `K2-code-faux` · Le code du courrier · code faux, expiré ou inconnu | public | Un seul message pour un code faux, expiré, déjà servi ou un SIREN sans courrier : l’écran ne dit pas lequel. Le code et le mot de passe ne reviennent jamais. |
| `K3-code-trop-de-saisies` · Le code du courrier · trop de saisies | public | Les saisies manquées font attendre, jamais bloquer pour de bon : le texte de PILIQI, la durée et la reprise. |
| `K4-code-mot-de-passe` · Le code du courrier · mot de passe de l’inscription | public | Le code est bon, mais le mot de passe n’est pas celui de l’inscription faite avec cette adresse : le texte de PILIQI sous le champ. |
| `K5-code-validation-impossible` · Le code du courrier · validation impossible | public | Le code est juste mais la société ne peut pas être validée (par exemple un SIRET déjà réservé) : l’éditeur est prévenu, le code reste valable, et l’écran ne dit rien d’autre. |
| `K6-code-procedure-editeur` · Le code du courrier · courrier d’une procédure de l’éditeur | public | Le courrier de la procédure de l’éditeur (récupérer l’accès du propriétaire, libérer un SIREN) : objet du courrier, SIREN et code seulement ; le bon code ne connecte personne. |

### Le courrier recommandé, côté société

Ce que voit le propriétaire connecté tant que la société attend son code : étapes, attente, code qui expire, nouveau courrier, dépôt de pièces, société validée, inscription close.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `V1-premieres-etapes` · Après l’inscription · les premières étapes du propriétaire | administration de la société | Là où le lien d’inscription mène : la liste d’étapes d’une société qui attend son code (inscription et courrier faits, saisie du code en cours, puis la configuration). |
| `V2-verification-attente` · Vérification · le courrier est parti | administration de la société | La chronologie de la vérification, le destinataire, la saisie du code dans l’application, le contrôle des établissements et ce qui est possible si le courrier n’arrive pas (avec sa date). |
| `V3-verification-valide` · Vérification · la société est validée | administration de la société | Le bon code : la confirmation de PILIQI, la chronologie terminée et ce que la validation ouvre. Le propriétaire signe désormais les attestations dans l’application. |
| `V4-verification-expire-bientot` · Vérification · le code expire dans deux jours | administration de la société | Le code du premier courrier vaut encore deux jours : bandeau d’alerte, la date de clôture, et « Demander un nouveau courrier » désormais possible. |
| `V5-nouveau-courrier` · Vérification · demander un nouveau courrier | administration de la société | La fenêtre de confirmation : le texte de PILIQI, un seul nouveau courrier, le premier code ne vaudra plus. |
| `V6-courrier-epuise` · Vérification · plus aucun nouveau courrier possible | administration de la société | Le nouveau courrier a déjà été demandé : « Demander un nouveau courrier » disparaît, et le dépôt de pièces pour l’éditeur devient la seule voie. |
| `V7-depot-de-pieces` · Vérification · déposer des pièces pour l’éditeur | administration de la société | La fenêtre de dépôt : le texte de PILIQI (Kbis, pièce d’identité, effacement à la décision), le type de la pièce et le fichier déposé. |
| `V8-piece-deposee` · Vérification · pièce déposée | administration de la société | Après le dépôt : la confirmation de PILIQI et l’état « pièces déposées, l’éditeur traite le cas ». |

### Connexion

La page de connexion, son refus unique, l’attente après des essais manqués, le poste non reconnu, le compte fermé.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `C1-connexion` · Connexion | public | L’identifiant de 8 chiffres ou l’adresse e-mail du propriétaire, le mot de passe (avec son œil et « Mot de passe oublié ? »), « Rester connecté » réservé au propriétaire, et le lien d’inscription. |
| `C1-connexion-proprietaire` · Connexion · le propriétaire avec son adresse e-mail | public | Le même écran, rempli par le propriétaire avec son adresse e-mail et « Rester connecté » coché : seul son compte y a droit. |
| `C2-connexion-erreur` · Connexion · identifiant ou mot de passe faux | public | Une seule phrase pour un identifiant inconnu, une adresse inconnue ou un mot de passe faux : l’écran ne dit jamais lequel est faux. |
| `C2-connexion-forme` · Connexion · identifiant mal formé | public | Un identifiant de 7 chiffres : la forme est refusée sous le champ (« L’identifiant compte 8 chiffres. ») avant toute recherche de compte, donc sans rien dire d’un compte. |
| `C3-connexion-attente` · Connexion · trop d’essais, une attente | public | Les essais manqués font attendre, jamais bloquer pour de bon, jamais sur un poste où le compte s’est déjà connecté ; la réponse est la même pour un identifiant qui n’existe pas. |
| `C4-connexion-poste-non-reconnu` · Connexion · mot de passe encore égal à l’identifiant, poste non reconnu | public | Tant que le mot de passe d’un compte est son identifiant, il n’ouvre ce compte que depuis un poste de l’établissement reconnu : le texte de PILIQI dit quoi faire. |
| `C5-connexion-compte-ferme` · Connexion · compte suspendu ou retiré | public | Un compte suspendu ou retiré ne se connecte plus : une phrase du catalogue, sans dire pourquoi ni qui l’a décidé. |

### Double authentification

Le code de l’application, le code refusé, le code de secours, l’appareil à reconnaître, la double authentification exigée d’un compte de cabinet, et sa mise en service dans le profil.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `D1-2fa-code` · Double authentification · le code de l’application | public | Après le mot de passe : six cases pour le code de l’application d’authentification, valable 30 secondes ; la voie du code de secours est à côté. |
| `D2-2fa-code-faux` · Double authentification · code refusé | public | Un code faux ou périmé : les six cases passent en erreur, le message dit pourquoi et ce qui aide (l’heure du téléphone) ; les essais font attendre. |
| `D3-2fa-secours` · Double authentification · un code de secours | public | Le téléphone est perdu : un code de secours à usage unique, et ce qu’il reste ; un accès perdu suit ensuite les règles de l’accès redonné. |
| `D4-2fa-appareil` · Double authentification · reconnaître cet appareil | public | Pour tout compte qui a la double authentification, sur un appareil personnel : ne plus redemander le code pendant 30 jours, sauf pour un geste qui l’exige (décision de l’éditeur du 09/12/2026). Jamais proposé sur un poste reconnu d’un établissement. |
| `D5-2fa-obligatoire` · Double authentification · exigée pour un compte du cabinet | public | Un compte d’un cabinet d’expertise comptable ne travaille pas sans double authentification : la page qui l’exige à la première connexion et mène à l’activation. |
| `P5-profil-2fa-activer` · Profil · mettre en service la double authentification | administration de la société | La fenêtre en trois pas : l’application, le QR code (fictif) avec la clé à saisir à la main, le premier code à six chiffres qui confirme le réglage. |
| `P6-profil-codes-de-secours` · Profil · les codes de secours | administration de la société | Dix codes à usage unique, montrés une seule fois à l’activation : les copier, les imprimer, les garder hors de l’ordinateur ; la case « je les ai gardés » avant de fermer. |
| `P7-profil-2fa-en-service` · Profil · double authentification en service | administration de la société | Le même profil une fois la double authentification en service : état, codes de secours restants, appareils de confiance que le propriétaire peut retirer. |
| `P8-profil-2fa-desactiver` · Profil · désactiver la double authentification | administration de la société | La désactivation redemande le mot de passe ; elle est refusée pour un compte d’un cabinet, où la double authentification est obligatoire. |

### Mot de passe

Mot de passe oublié (demande, message neutre, nouveau mot de passe, lien invalide), lien de l’expert-comptable déclaré, premier mot de passe d’un membre.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `M1-lien-attente` · Mot de passe oublié · une attente avant de redemander | public | Un lien vient d’être demandé : « Veuillez patienter avant de réessayer. » (60 secondes entre deux demandes). |
| `M1-lien-envoye` · Mot de passe oublié · lien envoyé | public | Le message neutre de PILIQI : le même quelle que soit l’adresse saisie, propriétaire ou non. |
| `M1-mot-de-passe-oublie` · Mot de passe oublié · la demande | public | Le propriétaire saisit son adresse de connexion ; les autres comptes, qui n’ont pas d’adresse de connexion, sont renvoyés à qui peut leur redonner l’accès. |
| `M2-lien-invalide` · Mot de passe oublié · lien expiré ou déjà servi | public | Le lien du mot de passe ne vaut qu’une fois et un temps : le texte de PILIQI, et la façon d’en demander un nouveau. |
| `M2-mot-de-passe-enregistre` · Mot de passe oublié · mot de passe enregistré | public | La confirmation de PILIQI et la suite : se connecter ; toutes les sessions ont été fermées. |
| `M2-nouveau-mot-de-passe` · Mot de passe oublié · choisir un nouveau mot de passe | public | La page du lien : deux champs, les règles du mot de passe choisi qui se cochent, et le bouton. |
| `M2-nouveau-mot-de-passe-refus` · Mot de passe oublié · mot de passe refusé | public | Un mot de passe refusé par la règle : le texte du catalogue, sous le champ, et la règle en cause en rouge. |
| `M3-expert-comptable-identifiant` · Mot de passe · l’identifiant de l’expert-comptable | public | Une fois le mot de passe choisi, la page du lien montre l’identifiant, à noter ; jamais dans un e-mail ni un document. |
| `M3-expert-comptable-lien` · Mot de passe · le lien de l’expert-comptable de la société | public | L’expert-comptable déclaré n’a jamais son identifiant pour mot de passe : il choisit le sien par un lien de 7 jours envoyé à son adresse professionnelle. |
| `M4-mot-de-passe-refus` · Premier mot de passe · refus : l’identifiant | administration de la société | Le mot de passe ne doit ni être l’identifiant ni le contenir : le texte du catalogue. |
| `M4-premier-mot-de-passe` · Premier mot de passe · un membre doit choisir le sien | administration de la société | Un responsable ou un administrateur se connecte avec son identifiant pour mot de passe : avant toute autre page, il doit en choisir un à lui (« Exiger son propre mot de passe »). |

### Société suspendue ou close

Ce que voit le propriétaire d’une société suspendue, résiliée ou révoquée ; l’inscription close est dans le groupe du courrier recommandé.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `S1-societe-suspendue` · Société suspendue · ce que voit le propriétaire | administration de la société | Après la connexion (confirmation « Dernière connexion » du catalogue) : le bandeau qui dit ce qui continue (consultation, téléchargements, équipe, clôtures, déclarations) et ce qui s’arrête (ventes, e-mails aux clients). |
| `S2-societe-resiliee` · Société résiliée ou révoquée · ce que voit le propriétaire | administration de la société | Une société résiliée ou révoquée est en lecture seule comme une société suspendue ; un bandeau gris dit pourquoi et ce qui se conserve dix ans. |
| `X1-inscription-close` · Connexion · inscription close | administration de la société | Sans code au bout de 30 jours, l’inscription est close et le SIREN libéré : ce que voit le compte qui se connecte encore avec son identifiant, et comment s’inscrire de nouveau. |

### Profil

Le profil connecté : nom, adresse e-mail et sa confirmation, mot de passe, double authentification, postes reconnus ; profil d’un membre et de l’expert-comptable.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `P1-profil-proprietaire` · Profil · le propriétaire | administration de la société | Compte, identifiant et dernière connexion, nom, adresse e-mail de connexion, mot de passe, double authentification (non activée) et postes reconnus : tout se change ici, mot de passe actuel redemandé. |
| `P10-profil-expert-comptable` · Profil · l’expert-comptable déclaré | administration de la société | Son adresse professionnelle est obligatoire (elle reçoit les liens de son mot de passe, ne sert jamais à se connecter) ; une nouvelle adresse vaut une fois confirmée. |
| `P11-adresse-confirmee` · Profil · la nouvelle adresse est confirmée | public | La page que le lien ouvre : la nouvelle adresse de connexion est en service, connectez-vous avec elle ; l’ancienne en a été prévenue. |
| `P11-adresse-connexion-requise` · Profil · le lien de la nouvelle adresse se suit connecté | public | Le lien de confirmation d’une nouvelle adresse ouvert sans être connecté au compte visé : la page demande l’identifiant et le mot de passe, puis le lien se suit de nouveau. |
| `P12-adresse-expert-confirmee` · Profil · la nouvelle adresse professionnelle de l’expert-comptable est confirmée | public | Même page pour l’expert-comptable : les liens de son mot de passe partiront à l’adresse confirmée ; il se connecte toujours avec son identifiant. |
| `P2-profil-adresse-en-attente` · Profil · une nouvelle adresse attend sa confirmation | administration de la société | La nouvelle adresse de connexion ne prend effet qu’après le lien envoyé à cette adresse, valable 24 heures ; l’ancienne reste valable et en est prévenue. |
| `P3-profil-adresse-lien-envoye` · Profil · le lien est parti | administration de la société | La notification de PILIQI après l’enregistrement : « Profil enregistré », le lien de 24 heures, et la règle qui change l’adresse seulement une fois le lien suivi. |
| `P3-profil-changer-adresse` · Profil · changer d’adresse de connexion | administration de la société | La fenêtre : la nouvelle adresse, le mot de passe actuel, et la promesse de ce qui se passe ensuite ; refus si l’adresse est déjà celle d’un autre propriétaire, sans rien révéler d’autre. |
| `P3-profil-inscription-close` · Profil · l’inscription de la société est close | administration de la société | Une société dont l’inscription est close : son propriétaire n’a plus d’adresse de connexion et ne peut plus en demander une ; le refus de PILIQI le dit. |
| `P4-profil-mot-de-passe` · Profil · changer le mot de passe | administration de la société | La fenêtre : mot de passe actuel (refus du catalogue s’il est faux), nouveau, confirmation et règles ; toutes les autres sessions se ferment. |
| `P9-profil-membre` · Profil · un responsable qui n’a pas encore choisi son mot de passe | panneau d’un établissement | Le profil d’un membre : pas d’adresse de connexion (seulement un contact facultatif), le rappel « votre mot de passe est encore votre identifiant », et l’identifiant qu’il peut lire. |

### Transmission de la propriété

La proposition vue par le nouveau propriétaire, l’acceptation, le refus, le lien expiré, les refus de mot de passe et de caisse ouverte, et la proposition côté propriétaire.

| Écran | Espace | Ce qu’il montre |
|---|---|---|
| `T1-transmission-proposition` · Transmission · la proposition vue par le nouveau propriétaire | administration de la société | L. Fontaine, administrateur, ouvre le lien : qui transmet à qui, jusqu’à quand, ce qui change pour lui et pour l’ancien propriétaire, son mot de passe redemandé, « Accepter la propriété » et « Refuser ». |
| `T2-transmission-refus` · Transmission · refuser la proposition | administration de la société | La fenêtre de refus : rien ne change, le propriétaire en est prévenu, la proposition tombe et il en refait une autre s’il le veut. |
| `T3-transmission-acceptee` · Transmission · la propriété est acceptée | administration de la société | Le texte de PILIQI (« Vous êtes désormais le propriétaire de la société. »), l’espace du nouveau propriétaire et ce qu’il lui reste à faire : cocher « Je vends moi-même ici » là où il vend. |
| `T4-transmission-expiree` · Transmission · lien expiré, annulé ou qui ne vous est pas destiné | administration de la société | Après 24 heures, ou si le propriétaire a annulé, ou si le lien n’est pas pour ce compte : un seul texte de PILIQI, qui ne dit pas lequel. |
| `T5-transmission-adresse-changee` · Transmission · l’adresse a changé depuis la demande | administration de la société | L’adresse du compte n’est plus celle à laquelle la proposition a été envoyée : le lien ne vaut plus, il faut demander au propriétaire une nouvelle proposition. |
| `T5-transmission-adresse-prise` · Transmission · l’adresse ne peut pas devenir celle d’un propriétaire | administration de la société | Un propriétaire ne partage pas son adresse de connexion avec un autre : le refus ne dit rien d’autre que « cette adresse », et renvoie au profil. |
| `T5-transmission-mot-de-passe` · Transmission · mot de passe incorrect | administration de la société | Le refus du catalogue sous le champ du mot de passe. |
| `T6-transmission-mot-de-passe-identifiant` · Transmission · le mot de passe est encore l’identifiant | administration de la société | Personne ne devient propriétaire avec un mot de passe égal à son identifiant : le refus dit quoi faire, et le bouton reste inactif. |
| `T7-transmission-caisse-ouverte` · Transmission · une caisse personnelle du propriétaire est ouverte | administration de la société | La transmission attend que toutes les caisses personnelles de l’ancien propriétaire soient fermées : l’écran le dit, sans rien révéler d’un autre établissement que ceux de la personne. |
| `T8-transmission-proposer` · Transmission · le propriétaire propose | administration de la société | Depuis l’espace de la société : choisir un administrateur actif (qui a choisi son mot de passe et renseigné son adresse), redonner son mot de passe, voir ce qui changera. |
| `T8-transmission-proposer-refus` · Transmission · les comptes qui ne peuvent pas la recevoir | administration de la société | Dans la fenêtre du propriétaire, chaque compte qui ne peut pas devenir propriétaire dit pourquoi : pas d’adresse e-mail, mot de passe encore égal à l’identifiant, adresse égale à la sienne. |
| `T9-transmission-en-attente` · Transmission · en attente, vue du propriétaire | administration de la société | Le propriétaire voit sa proposition en cours : à qui, jusqu’à quand, « Annuler la transmission » ; rien n’a changé tant que le lien n’est pas suivi. |

### Écrans ajoutés à ceux que la consigne liste

Les règles ou le PILIQI existant prévoient ces états que la liste oublie :

- `A2-repertoire-indisponible` : le répertoire Sirene ne répond pas : état que les règles imposent d’afficher (`MESSAGE_REPERTOIRE_INDISPONIBLE`).
- `L1-lien-aucun-etablissement` : aucun établissement coché : la société naît avec au moins un établissement.
- `L1-lien-diffusion-partielle, L1-lien-avertissement` : les cas de la liste des établissements : entrepreneur individuel en diffusion partielle, avertissement du code d’activité.
- `L3-lien-case-non-cochee, L3-lien-trop-de-courriers` : les deux refus de la page de confirmation.
- `K3 à K6` : trop de saisies, mot de passe de l’inscription, validation impossible, courrier d’une procédure de l’éditeur.
- `V1, V4 à V8, X1` : les étapes du propriétaire qui attend son code, le code qui expire, le nouveau courrier, le dépôt de pièces, l’inscription close.
- `C4, C5, D5` : poste non reconnu, compte fermé, double authentification exigée d’un compte de cabinet.
- `M3, M4` : lien de l’expert-comptable déclaré, premier mot de passe d’un membre.
- `S2` : société résiliée ou révoquée.
- `P11, P12` : les pages que les liens de confirmation d’adresse ouvrent.
- `T5 à T9` : refus de mot de passe, mot de passe égal à l’identifiant, caisse ouverte, proposition côté propriétaire, proposition en attente.
- `A1-inscription-type-refus, A2-siren-invalide, A3-inscription-adresse-exemple, A3-inscription-champs-obligatoires` : les refus de saisie que le PILIQI existant fait déjà et que la première série ne montrait pas : aucun type, SIREN mal formé, adresse d’exemple (`PasUnDomaineReserve`), champs obligatoires (`lang/fr/validation.php`).
- `L1-lien-nic-refuse, L1-lien-code-refuse` : les refus d’un NIC saisi à la main (NIC, SIRET, inconnu, fermé, autre entreprise) et d’un code d’établissement (forme, déjà pris).
- `C2-connexion-forme, M1-lien-attente` : l’identifiant mal formé (`IdentifiantDeConnexion::MESSAGE_FORME`) et l’attente entre deux demandes de lien (`lang/fr/passwords.php`).
- `P11-adresse-connexion-requise, P3-profil-inscription-close` : le lien de confirmation d’adresse ouvert hors connexion et le refus d’une nouvelle adresse quand l’inscription est close.
- `T5-transmission-adresse-changee, T5-transmission-adresse-prise, T8-transmission-proposer-refus` : les refus de la transmission que l’existant fait et que la première série ne montrait pas : adresse changée, adresse impossible, comptes qui ne peuvent pas la recevoir.

## Ce que le PILIQI existant apportait, et où cela se retrouve

Rien ne se retire (S139). Chaque champ, choix, message et geste de l’existant se retrouve dans une image.

| Page de PILIQI | Ce qu’elle apportait | Où dans les images |
|---|---|---|
| `InscriptionSociete` (+ `TypeDActivite`) | Le menu « Votre activité » sans valeur par défaut ; le SIREN contrôlé (clé de Luhn) et lu au répertoire ; l’adresse e-mail, le mot de passe et sa confirmation ; l’acceptation ; le message neutre « Si ces informations permettent l’inscription… » ; le refus du SIREN déjà pris. | A1 à A4 : le menu devient deux choix en ligne ; le message neutre est celui de A4 ; le refus du SIREN pris est A2-siren-pris, mot pour mot, sans rien d’autre ; les refus de saisie sont A3-inscription-erreurs. |
| `ControleSirene`, `CreerSocieteAction` | Les motifs : SIREN inconnu, entreprise cessée, code d’activité qui n’est pas 69.20Y ni 69.20Z pour un cabinet, répertoire indisponible. | A2-siren-inconnu, A2-siren-ferme, A2-cabinet-code, A2-repertoire-indisponible : chaque motif est un état, son texte repris mot pour mot. |
| `ConfirmerInscriptionController` + `inscription/confirmer.blade` | Le lien de 24 heures, la liste des établissements actifs du SIREN à cocher, le code et les activités de chacun, « Je vends moi-même ici », le mot de passe redemandé, la case « définitif » du type, la limite de courriers par adresse IP, le lien invalide. | L1 à L4 : une page à six étapes en deux temps (« Votre demande », « Après votre e-mail ») ; un seul écran, un seul texte pour le lien expiré, déjà servi ou inconnu (L4). |
| `code/saisir.blade` + `CodeDuCourrierController` + `SaisirCodeDeConfirmationAction` | La page publique du code : SIREN, code, adresse e-mail et mot de passe de l’inscription (ou un choix nouveau pour qui devient propriétaire) ; un message unique pour un code faux ; la limite de saisies par heure ; le mot de passe qui n’est pas celui de l’inscription ; la validation impossible ; le courrier d’une procédure de l’éditeur. | K1 à K6, un état par refus, sans jamais redonner le code ni le mot de passe saisis. |
| `VerificationSociete` (page de la société) | La chronologie, le destinataire, la saisie du code, le nouveau courrier (confirmation), le dépôt de pièces, la pièce déposée. | V1 à V8 et X1 ; la date de clôture à 30 jours, un seul nouveau courrier au plus tôt 15 jours après le premier (`societe-et-etablissements.md`). |
| `Connexion` | L’identifiant de 8 chiffres ou l’adresse e-mail du propriétaire ; le mot de passe ; « Rester connecté » ; le refus unique ; la limite d’essais ; le poste non reconnu ; le compte suspendu ou retiré ; la confirmation « Dernière connexion ». | C1 à C5 et S1 (la confirmation « Dernière connexion » du catalogue s’affiche au premier écran d’une société suspendue). |
| `DemandeDeLien`, `PageDuLien`, `ChoisirSonMotDePasseParLeLienAction` | La demande de lien, la réponse neutre, la page du lien (deux champs), le lien invalide, le lien de l’expert-comptable. | M1 à M3. |
| `ChoisirSonMotDePasse` + `ExigerSonPropreMotDePasse` | Le premier mot de passe qu’un membre doit choisir avant toute autre page ; les refus du catalogue (identifiant, répété, suite, trop court). | M4-premier-mot-de-passe et M4-mot-de-passe-refus. |
| `ModifierProfil` | Nom, adresse e-mail de connexion, mot de passe actuel redemandé, nouveau mot de passe, adresse professionnelle de l’expert-comptable, notification « Profil enregistré ». | P1 à P4, P9, P10 ; la double authentification (P5 à P8) et les postes reconnus sont ajoutés par les règles. |
| Règles de validation et `lang/` (`SirenValide`, `NicValide`, `SiretValide`, `CodeMagasinLibre`, `PasUnDomaineReserve`, `IdentifiantDeConnexion`, `lang/fr/validation.php`, `lang/fr/passwords.php`) | Les refus de saisie : SIREN, NIC, SIRET, code d’établissement, adresse d’exemple, identifiant mal formé, champ obligatoire, attente entre deux demandes de lien. | A1-inscription-type-refus, A2-siren-invalide, A3-inscription-adresse-exemple, A3-inscription-champs-obligatoires, L1-lien-nic-refuse, L1-lien-code-refuse, C2-connexion-forme, M1-lien-attente. |
| `ConfirmerNouvelleAdresseController` + `profil/adresse.blade` | La page ouverte par le lien qui confirme la nouvelle adresse (propriétaire, expert-comptable). | P11 et P12. |
| `AccepterLaTransmission` (+ `AccepterLaTransmissionDeLaProprieteAction`) | La proposition, le mot de passe redemandé, l’acceptation, le refus, l’expiration, le refus d’un mot de passe égal à l’identifiant, la caisse personnelle ouverte. | T1 à T9, dont les trois écrans côté propriétaire ajoutés (proposer, en attente, caisse ouverte). |

### Messages de l’existant sans écran

Chaque message du PILIQI existant (constantes `MESSAGE_*`, `MOTIF_*`, règles de validation, `lang/`) a un état dans les images, sauf ceux-ci, qui n’en ont pas, et pourquoi :

| Message | Pourquoi aucune image |
|---|---|
| `DemanderLaTransmissionDeLaProprieteAction::MESSAGE_PROPRIETAIRE_SEUL`, `MESSAGE_INSCRIPTION_CLOSE` | Garde du serveur : le geste « Transmettre la propriété » n’est offert qu’au propriétaire (T8), et plus du tout quand l’inscription est close (X1). Pas d’image : aucun écran n’offre le geste refusé. |
| `DemanderLaTransmissionDeLaProprieteAction::MESSAGE_AUCUNE_DEMANDE` | Couvert par T4 : un seul texte, qui ne dit pas si la proposition est expirée, annulée ou destinée à un autre compte. |
| `ControleSirene::MOTIF_TERRITOIRE_NON_GERE` (« Le logiciel ne gère pas encore les magasins situés en Guyane, à Mayotte ou dans une collectivité d’outre-mer ») | Retiré : le module 1 (images acceptées, `A-creation-guyane`) gère déjà la Guyane et les territoires ; le texte est obsolète et contient « magasins ». À confirmer (question 10). |
| `SaisirCodeDeConfirmationAction::MAGASINS_CHANGES`, `CorrigerSirenAction::MESSAGE_MAGASINS_CHANGES` | Le premier est un code interne, montré par K5 (« validation impossible ») ; le second est une procédure de l’éditeur, hors de ce module. |
| `lang/fr/passwords.php` : `sent`, `reset`, `token`, `user` | Remplacés par les textes neutres de l’existant (`DemandeDeLien::REPONSE`, M1-lien-envoye, M2-mot-de-passe-enregistre, M2-lien-invalide) ; `user` (« Aucun compte ne correspond à cette adresse e-mail. ») ne s’affiche jamais, pour ne rien révéler. `throttled` est M1-lien-attente. |
| E-mails (`lang/fr.json`, notifications) | Les e-mails (lien d’inscription, code, mot de passe oublié, nouvelle adresse, transmission) ne sont pas des écrans de ce module ; leur texte se conçoit avec les e-mails de la maquette. |

## Composants de `module-2.css`

| Section | Classes | Rôle |
|---|---|---|
| 1. Espace public | `body.pub`, `.pub-haut`, `.pub-centre`, `.pub-carte`, `.pub-entete`, `.pub-pastille`, `.pub-titre`, `.pub-formulaire`, `.pub-actions`, `.pub-pied` | Page sobre, centrée, logo, sans menu latéral ; pied avec les mentions. |
| 2. Parcours d’inscription | `.parcours`, `.parcours-court` | Six étapes en deux temps ; une barre simple à 390 px. |
| 3. Choix | `.choix`, `.choix__ligne`, `.choix__etendu`, `.puces` | Une ligne bordée, le rond ou la case puis son libellé, le choix retenu en couleur (`:has(input:checked)`). |
| 4. Champs | mot de passe avec œil, règles qui se cochent, message d’erreur sous le champ | Les champs viennent de `module-1.css` ; ceci n’ajoute que ce qui manque. |
| 5. Répertoire Sirene et courrier | `.sirene`, `.recap`, `.chronologie`, `.destinataire`, `.code-lettre` | La lecture au répertoire, le récapitulatif, la chronologie du courrier recommandé. |
| 6. Double authentification | `.otp`, `.qr`, `.secret`, `.pas-a-pas`, `.codes-secours`, `.rappel-securite` | Six cases de code, QR code en SVG en ligne (fictif), clé, pas à pas, dix codes de secours. |
| 7. Espace connecté | `.coque-simple`, `.centre-simple`, `.bandeau`, `.flash`, `.cartes-deux`, `.identite-profil`, `.ligne-reglage`, `.etat-securite`, `.liste-postes`, `.consequences`, `.etapes-demarrage`, `.depot`, `.avant-apres`, `.note-legale` | Pages sans menu (connexion d’un compte suspendu), bandeaux, profil, postes reconnus, dépôt de pièces, avant/après de la transmission. |
| 8. Compléments | pages à parcours, lignes de chiffres, rappels | Ajustements de mise en page. |
| 9. Activités à cocher | `.activite` | Une ligne bordée, la case puis l’activité. |

Les jetons `--m1-*` de `module-1.css` changent seuls de valeur en mode sombre ; `module-2.css` ne les récrit pas.

## Textes à relire

Les 13 textes adaptés de l’existant et les 381 textes proposés, avec leurs écrans. Les 9 du catalogue et les 92 repris mot pour mot sont dans `TEXTES.md`.

| Source | Texte | Écrans |
|---|---|---|
| `prop` | Commerce, artisanat, bâtiment, hôtellerie, restauration, profession libérale, service, agriculture, association assujettie : l’espace de la société et ses établissements, chacun avec ses activités. | `A1-inscription-type`, `A1-inscription-type-choisi`, `A1-inscription-type-refus` |
| `adapté:TypeDActivite` | Réservé aux cabinets inscrits au tableau de l’Ordre des experts-comptables, dont le code d’activité est 69.20Y ou 69.20Z : l’espace du cabinet pour suivre ses clients, plus ses établissements, où il facture ses honoraires. | `A1-inscription-type`, `A1-inscription-type-choisi`, `A1-inscription-type-refus` |
| `adapté:TypeDActivite::rappelDuChoixDefinitif` | Ce choix se confirme sur la page du lien reçu par e-mail, où il peut encore changer ; il devient définitif à la création de la société : il décide des espaces de PILIQI et ne changera pas, même si votre activité change ensuite. | `A1-inscription-type`, `A1-inscription-type-choisi` |
| `prop` | Un cabinet d’expertise comptable inscrit son SIREN comme toute société ; son code d’activité au répertoire Sirene est contrôlé avant tout courrier. | `A1-inscription-type` |
| `prop` | Quelques minutes : votre entreprise, son propriétaire, puis un lien envoyé par e-mail pour terminer. | `A1-inscription-type`, `A1-inscription-type-choisi`, `A1-inscription-type-refus` |
| `prop` | Lu au répertoire Sirene de l’INSEE le 03/12/2027 à 09:12 : données publiques, jamais modifiées par PILIQI. | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-ferme`, `A2-cabinet-code` |
| `prop` | Lire au répertoire Sirene | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-pris`, `A2-siren-inconnu` et 5 autres |
| `prop` | Votre entreprise | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-pris`, `A2-siren-inconnu` et 5 autres |
| `prop` | Entrez votre SIREN : PILIQI lit votre entreprise au répertoire Sirene de l’INSEE, que tout le monde peut consulter. | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-pris`, `A2-siren-inconnu` et 5 autres |
| `prop` | Code 69.20Z (NAF rév. 2) : c’est bien celui d’un cabinet d’expertise comptable. | `A2-inscription-cabinet` |
| `prop` | Saisir le code du courrier | `A2-siren-pris`, `L4-lien-invalide`, `K1-code-saisie`, `K2-code-faux` et 5 autres |
| `prop` | Contacter l’éditeur | `A2-siren-pris`, `S1-societe-suspendue` |
| `prop` | Cessée le 30/06/2027 : elle ne peut pas s’inscrire. | `A2-siren-ferme` |
| `adapté:ControleSirene::MOTIF_ACTIVITE_NON_COMPTABLE` | Le code d’activité de cette entreprise au répertoire Sirene n’est pas 69.20Y ni 69.20Z (activités comptables) : elle ne peut pas s’inscrire comme cabinet d’expertise comptable. | `A2-cabinet-code` |
| `prop` | Si votre société n’est pas un cabinet, revenez à l’étape 1 et choisissez « Entreprise ». | `A2-cabinet-code` |
| `prop` | Ce SIREN est en diffusion partielle : le répertoire ne diffuse ni le nom, ni l’adresse, ni l’enseigne. Vous les saisirez vous-même à l’étape des établissements ; le courrier recommandé partira à l’adresse que le registre national des entreprises donne au représentant légal. | `A2-diffusion-partielle` |
| `prop` | Lu au répertoire Sirene de l’INSEE le 03/12/2027 à 09:12. | `A2-diffusion-partielle` |
| `prop` | Elle reçoit le lien d’inscription, puis sert à vous connecter une fois confirmée. Vous pourrez aussi vous connecter avec votre identifiant de 8 chiffres. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Confirmez-le | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `P4-profil-mot-de-passe`, `A3-inscription-adresse-exemple` et 1 autres |
| `prop` | Au moins 8 caractères | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `M2-nouveau-mot-de-passe` et 6 autres |
| `prop` | Pas un seul caractère répété | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `M2-nouveau-mot-de-passe` et 6 autres |
| `prop` | Pas une suite de chiffres | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `M2-nouveau-mot-de-passe` et 6 autres |
| `prop` | Ce que vous acceptez | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | J’accepte les conditions générales d’utilisation de PILIQI. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Version du 03/12/2027 : la date et la version de votre acceptation sont conservées. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Je déclare agir pour cette entreprise. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Un courrier recommandé partira au représentant légal : seule la saisie de son code valide la société. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | PILIQI traite votre adresse e-mail et votre mot de passe (haché) pour créer votre compte. Vos droits d’accès, de rectification et d’effacement, la durée de conservation et le contact de l’éditeur sont dans la  | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | politique de confidentialité | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `adapté:InscriptionSociete::INFORMATION_ASSUJETTI_UNIQUE` | Une société membre d’un assujetti unique (groupe TVA, art. L. 234-2 du CIBS) ne peut pas encore vendre dans PILIQI : elle peut s’inscrire, mais aucune vente, facture, avoir, encaissement ni devis numéroté réel n’y sera possible. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Le propriétaire | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `A3-inscription-adresse-exemple` et 1 autres |
| `prop` | Vous serez le seul propriétaire de la société dans PILIQI : les autres personnes ont des comptes d’administrateur, de responsable, de vendeur ou d’observateur. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Recevoir le lien d’inscription | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Saisissez une adresse e-mail valide, par exemple prenom.nom@societe.fr. | `A3-inscription-erreurs` |
| `prop` | Les deux mots de passe ne sont pas identiques. | `A3-inscription-erreurs` |
| `prop` | Cochez la case pour accepter les conditions générales d’utilisation. | `A3-inscription-erreurs` |
| `prop` | Cochez la case pour déclarer que vous agissez pour cette entreprise. | `A3-inscription-erreurs` |
| `prop` | Le mot de passe suit la règle du mot de passe choisi, partout dans PILIQI. | `A3-mot-de-passe-refus` |
| `prop` | Vérifiez vos e-mails | `A4-inscription-envoyee`, `M1-lien-envoye` |
| `prop` | Ouvrez le lien de l’e-mail | `A4-inscription-envoyee`, `M1-lien-envoye` |
| `prop` | Valable jusqu’à demain, 04/12/2027, à 14:32 | `A4-inscription-envoyee` |
| `prop` | Choisissez vos établissements | `A4-inscription-envoyee` |
| `prop` | Ceux que vous gérez dans PILIQI, et ce que vous y faites | `A4-inscription-envoyee` |
| `prop` | Confirmez : le courrier recommandé part | `A4-inscription-envoyee` |
| `prop` | Au représentant légal, à l’adresse officielle du siège | `A4-inscription-envoyee` |
| `prop` | Saisissez le code du courrier | `A4-inscription-envoyee` |
| `prop` | Il valide la société : valable 30 jours | `A4-inscription-envoyee` |
| `prop` | Rien reçu au bout de quelques minutes ? Regardez vos courriers indésirables, puis  | `A4-inscription-envoyee` |
| `prop` | recommencez la demande | `A4-inscription-envoyee` |
| `prop` | . Le lien ne sert qu’une fois. | `A4-inscription-envoyee` |
| `prop` | Établissements actifs de votre SIREN | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-diffusion-partielle`, `L1-lien-avertissement` |
| `prop` | Court, unique dans la société : il entre dans tous les numéros de l’établissement. | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` | Ses numéros | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` | Ce que cet établissement fait | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` | Cochées d’après son code d’activité  | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` |  : changez-les si besoin. | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` | Un établissement absent de la liste ?  | `L1-lien-etablissements` |
| `prop` | Saisir un NIC | `L1-lien-etablissements` |
| `prop` | SAS | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-nic-refuse`, `L1-lien-code-refuse` |
| `prop` | lu au répertoire Sirene le 03/12/2027 | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-nic-refuse`, `L1-lien-code-refuse` |
| `prop` | Choisissez au moins un établissement : une société naît avec au moins un établissement. Les autres se créent ensuite dans l’espace de la société. | `L1-lien-etablissements` |
| `prop` | Vos établissements | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-diffusion-partielle`, `L1-lien-avertissement` et 2 autres |
| `prop` | Cochez ceux que vous gérez dans PILIQI, un SIRET chacun, et confirmez ce qu’ils font. | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-diffusion-partielle`, `L1-lien-avertissement` et 2 autres |
| `prop` | Cochez au moins un établissement : une société naît avec au moins un établissement. | `L1-lien-aucun-etablissement` |
| `prop` | diffusion partielle | `L1-lien-diffusion-partielle` |
| `prop` | Établissement non diffusé | `L1-lien-diffusion-partielle` |
| `prop` | Rennes · 74.14Y Autres activités spécialisées de design : seules la commune et le code d’activité sont publics. | `L1-lien-diffusion-partielle` |
| `prop` | NIC de l’établissement | `L1-lien-diffusion-partielle`, `L1-lien-nic-refuse` |
| `prop` | Les 5 derniers chiffres de votre SIRET. | `L1-lien-diffusion-partielle` |
| `prop` | Adresse de l’établissement | `L1-lien-diffusion-partielle` |
| `prop` | À taper : le répertoire ne la diffuse pas. | `L1-lien-diffusion-partielle` |
| `prop` | Code postal | `L1-lien-diffusion-partielle` |
| `prop` | Commune | `L1-lien-diffusion-partielle` |
| `prop` | Celle du répertoire : elle ne change pas. | `L1-lien-diffusion-partielle` |
| `prop` | Le courrier recommandé part toujours à l’adresse que le registre national des entreprises (INPI) donne au représentant légal, jamais à celle que vous tapez ici. | `L1-lien-diffusion-partielle` |
| `prop` | Autorisations de vente et caisse personnelle dans cet établissement | `L2-lien-vente` |
| `prop` | Cochée, elle vous donne dans cet établissement les autorisations de vente : créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d’avoir, vendre sans stock. | `L2-lien-vente` |
| `prop` | Vos ventes sont à votre nom, comme celles de tout vendeur, et vous avez une caisse personnelle. | `L2-lien-vente` |
| `prop` | Vous la décochez quand votre caisse y est fermée. Aucune vente réelle n’est possible avant la validation de la société. | `L2-lien-vente` |
| `prop` | Votre mot de passe | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `P1-profil-proprietaire`, `P2-profil-adresse-en-attente` et 11 autres |
| `prop` | Redemandé pour cocher « Je vends moi-même ici ». | `L2-lien-vente` |
| `prop` | Votre vente | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `L3-lien-confirmation`, `L3-lien-case-non-cochee` et 1 autres |
| `prop` | Vendez-vous vous-même dans vos établissements ? Vous pourrez le changer plus tard, un établissement après l’autre. | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |
| `prop` | Confirmez votre inscription | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Relisez : à la confirmation, votre société et votre compte sont créés. | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `adapté:ConfirmerInscriptionController` | Un courrier recommandé partira aussitôt au représentant légal de votre entreprise, à l’adresse officielle de son siège, avec le code qui valide l’inscription. Vous serez connecté à l’espace de votre société, que vous pourrez configurer en attendant ce code. | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Société | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Propriétaire | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | L’adresse sert à se connecter une fois confirmée par un lien. | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Modifier | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Établissements | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | « Je vends moi-même ici » cochée ; décochée à la Cave du Quai | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Confirmer et envoyer le courrier recommandé | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Un lien d’inscription ne vaut que 24 heures et ne sert qu’une fois. Recommencez votre demande : un nouvel e-mail vous sera envoyé. | `L4-lien-invalide` |
| `prop` | Recommencer l’inscription | `L4-lien-invalide` |
| `prop` | Me connecter | `L4-lien-invalide`, `M2-mot-de-passe-enregistre`, `M3-expert-comptable-identifiant`, `P11-adresse-confirmee` et 2 autres |
| `prop` | Votre société est déjà inscrite et vous attendez un courrier ?  | `L4-lien-invalide` |
| `prop` | entrepreneur individuel · lu au répertoire Sirene le 03/12/2027 | `L1-lien-avertissement` |
| `prop` | Activité exonérée de TVA : déclarez son motif dans les paramètres fiscaux. Aucune TVA ne s’affichera sur ses documents. | `L1-lien-avertissement` |
| `prop` | Un établissement a toujours, sans case : services, devis, factures, avoirs, paiements, caisse sécurisée et clôtures. Les six cases ouvrent ce que la loi demande en plus. | `L1-lien-avertissement` |
| `prop` | Code du courrier (XXXX-XXXX-XXXX) | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe` et 8 autres |
| `prop` | Votre compte | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe` et 13 autres |
| `adapté:code/saisir.blade` | Si vous avez inscrit la société, saisissez l’adresse e-mail et le mot de passe de votre inscription : vos comptes restent. Sinon, choisissez votre adresse e-mail et votre mot de passe : vous devenez propriétaire, et les comptes créés avant vous sont retirés de la société ; votre adresse ne servira à vous connecter qu’une fois confirmée par le lien qui lui sera envoyé. | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe` et 1 autres |
| `prop` | Le courrier recommandé | `K1-code-saisie`, `K4-code-mot-de-passe` |
| `prop` | Le code, au format XXXX-XXXX-XXXX, est imprimé sous le QR code du courrier, qui ouvre cette page avec le SIREN déjà rempli. | `K1-code-saisie`, `K4-code-mot-de-passe` |
| `prop` | Saisissez le SIREN et le code imprimés sur le courrier recommandé. La personne qui saisit ce code devient propriétaire de l’inscription de la société. | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe` et 1 autres |
| `prop` | Vous n’avez plus le courrier ?  | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe` et 1 autres |
| `prop` | Me connecter pour demander un nouveau courrier | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe` et 1 autres |
| `prop` | Vous pourrez réessayer à 10:47. | `K3-code-trop-de-saisies` |
| `prop` | récupération de l’accès du propriétaire | `K6-code-procedure-editeur` |
| `prop` | Inscription confirmée | `V1-premieres-etapes`, `V2-verification-attente`, `V3-verification-valide`, `V4-verification-expire-bientot` et 1 autres |
| `prop` | Brasserie du Quai · 2 établissements, le 03/12/2027 à 09:41 | `V1-premieres-etapes` |
| `prop` | Fait | `V1-premieres-etapes` |
| `prop` | Courrier recommandé envoyé | `V1-premieres-etapes`, `V2-verification-attente`, `V3-verification-valide`, `V4-verification-expire-bientot` et 1 autres |
| `prop` | Au représentant légal, à l’adresse officielle du siège, le 03/12/2027 | `V1-premieres-etapes` |
| `prop` | Il valide la société : valable jusqu’au 02/01/2028 | `V1-premieres-etapes` |
| `prop` | Saisir le code | `V1-premieres-etapes`, `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier` et 3 autres |
| `prop` | Vérifier vos établissements | `V1-premieres-etapes` |
| `prop` | Leur contrôle au répertoire Sirene, leurs activités et leur vente | `V1-premieres-etapes` |
| `prop` | À faire | `V1-premieres-etapes` |
| `prop` | Créer votre équipe | `V1-premieres-etapes` |
| `prop` | Administrateurs, responsables, vendeurs et observateurs | `V1-premieres-etapes` |
| `prop` | Choisir le régime de TVA de la société | `V1-premieres-etapes` |
| `prop` | Exigé avant la première vente d’un établissement en métropole | `V1-premieres-etapes` |
| `prop` | Bienvenue dans PILIQI | `V1-premieres-etapes` |
| `prop` | Brasserie du Quai · SIREN  | `V1-premieres-etapes` |
| `prop` | Votre société attend le code de son courrier recommandé | `V1-premieres-etapes` |
| `prop` | Vous la configurez dès maintenant : identité, établissements, équipe, catalogue. Aucune vente, facture, avoir, paiement, devis numéroté, PDF de document ni e-mail à un client n’est possible avant la validation. | `V1-premieres-etapes` |
| `prop` | 03/12/2027 · au nom du représentant légal | `V2-verification-attente` |
| `prop` | Remise contre signature | `V2-verification-attente` |
| `prop` | En attente · le code vaut jusqu’au 02/01/2028 | `V2-verification-attente` |
| `prop` | Saisie du code | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise` et 2 autres |
| `prop` | Elle valide la société | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise` et 2 autres |
| `prop` | Où en est votre courrier | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise` et 1 autres |
| `prop` | Destinataire du courrier | `V2-verification-attente`, `V5-nouveau-courrier` |
| `prop` | Président de la SAS Brasserie du Quai | `V2-verification-attente`, `V5-nouveau-courrier` |
| `prop` | Nom lu au registre national des entreprises (INPI) ; adresse officielle du siège. Remise contre signature au destinataire en personne. | `V2-verification-attente`, `V5-nouveau-courrier` |
| `prop` | Le code est à usage unique. Il vaut 30 jours. | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise` et 2 autres |
| `prop` | Contrôlé au répertoire Sirene | `V2-verification-attente` |
| `prop` | Contrôle en attente | `V2-verification-attente` |
| `prop` | Contrôle des établissements | `V2-verification-attente` |
| `prop` | Chaque établissement est contrôlé au répertoire Sirene avant toute vente. | `V2-verification-attente` |
| `prop` | À partir du  | `V2-verification-attente` |
| `prop` | Un nouveau courrier recommandé | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise` et 2 autres |
| `prop` | Un seul peut être demandé, au plus tôt 15 jours après le premier : le premier code ne vaut plus. | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Des pièces pour l’éditeur | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise` et 2 autres |
| `prop` | Après le nouveau courrier | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V8-piece-deposee` |
| `prop` | L’éditeur traite votre cas à la main, sur pièces ; elles sont effacées dès sa décision. | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise` et 2 autres |
| `prop` | Le courrier n’arrive pas ? | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise` et 2 autres |
| `prop` | En attente du code | `V2-verification-attente` |
| `prop` | Vérification de la société | `V2-verification-attente`, `V3-verification-valide`, `V4-verification-expire-bientot`, `V5-nouveau-courrier` et 3 autres |
| `prop` | Remis au représentant légal | `V3-verification-valide` |
| `prop` | 06/12/2027 | `V3-verification-valide` |
| `prop` | Code saisi : société validée | `V3-verification-valide` |
| `prop` | 06/12/2027 à 10:12 · par É. Garnier | `V3-verification-valide` |
| `prop` | Votre société est validée | `V3-verification-valide` |
| `prop` | Les ventes, factures et encaissements réels sont ouverts dans vos établissements. | `V3-verification-valide` |
| `prop` | Votre courrier | `V3-verification-valide` |
| `prop` | Ce que la validation ouvre | `V3-verification-valide` |
| `prop` | Les tickets, factures, avoirs, paiements et devis numérotés de vos établissements. | `V3-verification-valide` |
| `prop` | Le PDF des documents et leur envoi par e-mail aux clients. | `V3-verification-valide` |
| `prop` | La signature des attestations dans l’application, réservée à vous. | `V3-verification-valide` |
| `prop` | Validée le 06/12/2027 | `V3-verification-valide` |
| `prop` | Code non saisi | `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Il vaut jusqu’au 05/12/2027, dans 2 jours | `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Le code de votre courrier expire dans 2 jours | `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Sans code le 05/12/2027, l’inscription est close et le SIREN libéré. Demandez un nouveau courrier maintenant si le premier n’est pas arrivé. | `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Possible | `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Expire le 05/12/2027 | `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Envoyer un nouveau courrier | `V5-nouveau-courrier` |
| `prop` | Demander un nouveau courrier | `V5-nouveau-courrier` |
| `prop` | Garage Lambert · SIREN  | `V5-nouveau-courrier` |
| `prop` | Premier courrier envoyé | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | 30/10/2027 · son code ne vaut plus | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Nouveau courrier envoyé | `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | 15/11/2027 · le seul permis | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Il vaut jusqu’au 15/12/2027 | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Déjà demandé | `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Le nouveau courrier est parti le 15/11/2027 : aucun autre ne peut être demandé. | `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Dernier courrier envoyé | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Extrait Kbis ou extrait du registre national des entreprises | `V7-depot-de-pieces` |
| `prop` | Pièce d’identité du représentant légal | `V7-depot-de-pieces` |
| `prop` | PDF · 212 Ko · prêt à être déposé | `V7-depot-de-pieces` |
| `prop` | Formats acceptés : PDF, JPG, PNG, 10 Mo au plus. Le fichier est contrôlé par un antivirus avant d’être gardé. | `V7-depot-de-pieces` |
| `prop` | Déposer la pièce | `V7-depot-de-pieces` |
| `prop` | Librairie Vasseur · SIREN  | `V7-depot-de-pieces` |
| `prop` | Pièce déposée | `V8-piece-deposee` |
| `prop` | 03/12/2027 · extrait Kbis | `V8-piece-deposee` |
| `prop` | L’éditeur traite votre cas | `V8-piece-deposee` |
| `prop` | Il vous écrit : seul le code d’un courrier valide la société | `V8-piece-deposee` |
| `prop` | Où en est votre dossier | `V8-piece-deposee` |
| `prop` | Pièces déposées | `V8-piece-deposee` |
| `prop` | Cette inscription est close | `X1-inscription-close` |
| `prop` | Le code du courrier recommandé n’a pas été saisi dans les 30 jours : l’inscription de Garage Lambert, SIREN  | `X1-inscription-close` |
| `prop` | , est close le 05/12/2027 et son SIREN est libéré. | `X1-inscription-close` |
| `prop` | Votre compte reste dans l’inscription close : vous ne vous connectez plus qu’avec votre identifiant. | `X1-inscription-close` |
| `prop` | Votre adresse e-mail n’est plus une adresse de connexion : elle peut servir à une nouvelle inscription. | `X1-inscription-close` |
| `prop` | Aucune vente ni aucun document n’a été créé : rien n’est à conserver. | `X1-inscription-close` |
| `prop` | Inscrire la société de nouveau | `X1-inscription-close` |
| `prop` | Me déconnecter | `X1-inscription-close`, `D5-2fa-obligatoire`, `M4-premier-mot-de-passe` |
| `prop` | Mot de passe oublié ? | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente` et 3 autres |
| `prop` | Compte du propriétaire seulement, sur un appareil personnel. Jamais sur un poste reconnu d’un établissement. | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente` et 3 autres |
| `prop` | Se connecter | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente` et 3 autres |
| `prop` | Avec votre identifiant de 8 chiffres, ou, pour le propriétaire, son adresse e-mail. | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente` et 3 autres |
| `prop` | Votre société n’est pas encore dans PILIQI ?  | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente` et 3 autres |
| `prop` | Inscrire ma société | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente` et 3 autres |
| `prop` | Trop d’essais manqués : patientez 2 minutes avant de réessayer. Votre compte n’est pas bloqué. | `C3-connexion-attente` |
| `adapté:Connexion` | Si votre mot de passe est encore votre identifiant, connectez-vous depuis un poste reconnu de votre établissement, puis choisissez votre mot de passe dans votre profil. | `C4-connexion-poste-non-reconnu` |
| `prop` | Propriétaire · SAS Maison Ferrand | `D1-2fa-code`, `D2-2fa-code-faux`, `D3-2fa-secours`, `D4-2fa-appareil` et 10 autres |
| `prop` | Vérifier | `D1-2fa-code`, `D2-2fa-code-faux`, `D3-2fa-secours`, `D4-2fa-appareil` |
| `prop` | Utiliser un code de secours | `D1-2fa-code`, `D2-2fa-code-faux` |
| `prop` | Annuler la connexion | `D1-2fa-code` |
| `prop` | Ouvrez votre application d’authentification et saisissez le code à six chiffres de PILIQI. | `D1-2fa-code`, `D2-2fa-code-faux`, `D4-2fa-appareil` |
| `prop` | Vérification en deux étapes | `D1-2fa-code`, `D2-2fa-code-faux`, `D4-2fa-appareil` |
| `prop` | Ce code n’est pas valable. Il change toutes les 30 secondes : vérifiez que l’heure de votre téléphone est réglée automatiquement, puis saisissez le code affiché. | `D2-2fa-code-faux` |
| `prop` | Code de secours | `D3-2fa-secours` |
| `prop` | Un des dix codes remis à l’activation. Chaque code ne sert qu’une fois. | `D3-2fa-secours` |
| `prop` | Après un code de secours, ajoutez de nouveau votre application depuis votre profil : il vous restera 6 codes de secours. | `D3-2fa-secours` |
| `prop` | Revenir au code de l’application | `D3-2fa-secours` |
| `prop` | Je n’ai plus de code | `D3-2fa-secours` |
| `prop` | Saisissez un des codes de secours gardés lors de l’activation de la double authentification. | `D3-2fa-secours` |
| `prop` | Un code de secours | `D3-2fa-secours` |
| `prop` | Ne plus demander le code sur cet appareil pendant 30 jours | `D4-2fa-appareil` |
| `prop` | Appareil personnel seulement. Vous le retirez à tout moment dans votre profil, sous « Appareils reconnus ». | `D4-2fa-appareil` |
| `prop` | Votre cabinet exige la double authentification | `D5-2fa-obligatoire` |
| `prop` | Les comptes d’un cabinet d’expertise comptable ouvrent les dossiers de ses clients : la double authentification est obligatoire pour s’y connecter. | `D5-2fa-obligatoire` |
| `prop` | Installez une application d’authentification | `D5-2fa-obligatoire`, `P5-profil-2fa-activer` |
| `prop` | Par exemple FreeOTP, Aegis, Google Authenticator ou Microsoft Authenticator, sur votre téléphone. | `D5-2fa-obligatoire` |
| `prop` | Scannez le QR code de PILIQI | `D5-2fa-obligatoire` |
| `prop` | Vous le verrez à l’étape suivante, avec dix codes de secours à garder. | `D5-2fa-obligatoire` |
| `prop` | Saisissez le code à six chiffres | `D5-2fa-obligatoire`, `P5-profil-2fa-activer` |
| `prop` | Il confirme que l’application est bien réglée. | `D5-2fa-obligatoire` |
| `prop` | Activer la double authentification | `D5-2fa-obligatoire` |
| `prop` | Adresse e-mail de connexion | `M1-mot-de-passe-oublie`, `M1-lien-attente` |
| `prop` | Celle de votre compte de propriétaire, confirmée par un lien. | `M1-mot-de-passe-oublie`, `M1-lien-attente` |
| `prop` | Envoyer le lien | `M1-mot-de-passe-oublie`, `P3-profil-changer-adresse`, `M1-lien-attente` |
| `prop` | Vous n’êtes pas le propriétaire ? Vous n’avez pas d’adresse de connexion : demandez à votre responsable, ou au propriétaire, de vous redonner l’accès. Personne ne redonne l’accès du propriétaire : s’il n’a plus son adresse, il s’adresse à l’éditeur. | `M1-mot-de-passe-oublie` |
| `prop` | Retour à la connexion | `M1-mot-de-passe-oublie`, `M2-lien-invalide`, `M1-lien-attente` |
| `prop` | Mot de passe oublié | `M1-mot-de-passe-oublie`, `M1-lien-attente` |
| `prop` | Le propriétaire reçoit un lien pour choisir un nouveau mot de passe. | `M1-mot-de-passe-oublie`, `M1-lien-attente` |
| `prop` | Il vaut une heure et ne sert qu’une fois | `M1-lien-envoye` |
| `prop` | Choisissez un nouveau mot de passe | `M1-lien-envoye` |
| `prop` | Toutes vos sessions se ferment | `M1-lien-envoye` |
| `prop` | Reconnectez-vous | `M1-lien-envoye` |
| `prop` | Avec votre identifiant ou votre adresse e-mail | `M1-lien-envoye` |
| `prop` | Rien reçu ? Regardez vos courriers indésirables, puis  | `M1-lien-envoye` |
| `prop` | redemandez un lien | `M1-lien-envoye` |
| `prop` | Au moins 8 caractères ; ni un seul caractère répété, ni une suite de chiffres. | `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus` |
| `prop` | Toutes vos sessions ouvertes ont été fermées. Le propriétaire est prévenu du changement. | `M2-mot-de-passe-enregistre` |
| `prop` | Un lien de mot de passe ne sert qu’une fois et expire. Le propriétaire en redemande un ; un autre compte le demande à qui gère son accès. | `M2-lien-invalide` |
| `prop` | Redemander un lien | `M2-lien-invalide` |
| `prop` | Le propriétaire de la société Maison Ferrand vous a ouvert un compte d’expert-comptable. Ce lien vaut 7 jours. | `M3-expert-comptable-lien` |
| `prop` | Après avoir choisi votre mot de passe, vous verrez votre identifiant de 8 chiffres : vous vous connecterez avec lui, jamais avec votre adresse e-mail. | `M3-expert-comptable-lien` |
| `prop` | Voici votre identifiant de connexion : notez-le, vous ne le recevrez par aucun e-mail. | `M3-expert-comptable-identifiant` |
| `prop` | Votre adresse professionnelle sert à recevoir les liens de votre mot de passe ; elle ne sert jamais à vous connecter. | `M3-expert-comptable-identifiant` |
| `prop` | Votre société est suspendue | `S1-societe-suspendue` |
| `prop` | Tous vos établissements sont en lecture seule : plus aucune vente ni aucun e-mail aux clients. Vous consultez et téléchargez encore vos documents, vous gérez votre équipe, et vos clôtures, déclarations et preuves continuent jusqu’au bout. | `S1-societe-suspendue` |
| `prop` | Ce qui reste possible | `S1-societe-suspendue` |
| `prop` | Consulter et télécharger vos documents, registres et journaux. | `S1-societe-suspendue` |
| `prop` | Gérer votre équipe et fermer un établissement. | `S1-societe-suspendue` |
| `prop` | Clôturer vos caisses, déposer et faire valider vos déclarations de TVA. | `S1-societe-suspendue` |
| `prop` | Ce qui est arrêté | `S1-societe-suspendue` |
| `prop` | Créer un ticket, une facture, un avoir, un devis numéroté ou un encaissement. | `S1-societe-suspendue` |
| `prop` | Envoyer un e-mail à un client. | `S1-societe-suspendue` |
| `prop` | Créer ou rouvrir un établissement, modifier ses paramètres ou ses activités. | `S1-societe-suspendue` |
| `prop` | Une question sur la suspension ?  | `S1-societe-suspendue` |
| `prop` | Tableau de bord | `S1-societe-suspendue`, `S2-societe-resiliee`, `T3-transmission-acceptee` |
| `prop` | Atelier Morel · SIREN  | `S1-societe-suspendue`, `S2-societe-resiliee` |
| `prop` | Suspendue | `S1-societe-suspendue` |
| `prop` | Votre abonnement est résilié | `S2-societe-resiliee` |
| `prop` | La société reste en lecture seule : documents, registres et journaux se conservent 10 ans et se téléchargent. Aucune vente, aucun e-mail aux clients. | `S2-societe-resiliee` |
| `prop` | Résiliée le 30/11/2027 | `S2-societe-resiliee` |
| `prop` | Télécharger vos documents | `S2-societe-resiliee` |
| `prop` | Tous vos documents restent téléchargeables, période par période. | `S2-societe-resiliee` |
| `prop` | Télécharger les documents | `S2-societe-resiliee` |
| `prop` | Votre profil | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 8 autres |
| `prop` | Dernière connexion | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 8 autres |
| `prop` | Votre nom | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 6 autres |
| `prop` | Nom | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 6 autres |
| `prop` | Il s’affiche dans les documents que vous signez et au journal d’audit. Un changement de nom ne réécrit aucun document déjà émis. | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 6 autres |
| `prop` | Enregistrer | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 6 autres |
| `prop` | Confirmée par un lien le 12/10/2027. Elle sert à vous connecter et à « Mot de passe oublié ». | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 5 autres |
| `prop` | Changer d’adresse | `P1-profil-proprietaire`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 3 autres |
| `prop` | Mot de passe | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 8 autres |
| `prop` | Modifié le 12/10/2027. Au moins 8 caractères ; ni votre identifiant, ni un seul caractère répété, ni une suite de chiffres. | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 7 autres |
| `prop` | Changer le mot de passe | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 8 autres |
| `prop` | Double authentification : non activée | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 3 autres |
| `prop` | Proposée à tout compte. Elle est exigée pour donner l’accord sur une déclaration de TVA et pour gérer le lien avec un cabinet. | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 3 autres |
| `prop` | Double authentification | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 6 autres |
| `prop` | Mettre en service | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 3 autres |
| `prop` | Poste de la caisse · Lyon · Les Halles | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 5 autres |
| `prop` | Ce poste | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 5 autres |
| `prop` | Reconnu le 02/11/2027 par M. Joseph | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 5 autres |
| `prop` | Poste du bureau · Lyon · Les Halles | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 5 autres |
| `prop` | Reconnu le 14/09/2027 par C. Ferrand | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 5 autres |
| `prop` | Postes reconnus | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 5 autres |
| `prop` | Un poste reconnu est un ordinateur d’un établissement que le propriétaire ou un responsable a reconnu : il permet l’accès avec un identifiant pour mot de passe. Reconnaître ou retirer un poste se fait dans « Postes reconnus » de l’établissement. | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe` et 5 autres |
| `prop` | Une nouvelle adresse attend sa confirmation : c.ferrand.nouvelle@exemple.fr. Le lien, envoyé le 03/12/2027 à 08:15, vaut jusqu’au 04/12/2027 à 08:15 ; l’adresse actuelle reste valable d’ici là. | `P2-profil-adresse-en-attente`, `P3-profil-adresse-lien-envoye` |
| `prop` | Renvoyer le lien | `P2-profil-adresse-en-attente`, `P3-profil-adresse-lien-envoye`, `T9-transmission-en-attente` |
| `prop` | Annuler le changement | `P2-profil-adresse-en-attente`, `P3-profil-adresse-lien-envoye` |
| `prop` | Nouvelle adresse e-mail de connexion | `P3-profil-changer-adresse` |
| `prop` | Un lien de confirmation, valable 24 heures, sera envoyé à la nouvelle adresse ; l’ancienne en est prévenue. Votre adresse ne changera qu’une fois ce lien suivi. | `P3-profil-changer-adresse` |
| `prop` | Changer d’adresse de connexion | `P3-profil-changer-adresse` |
| `prop` | Adresse actuelle : c.ferrand@exemple.fr | `P3-profil-changer-adresse` |
| `adapté:ModifierProfil` | Un lien de confirmation, valable 24 heures, vient d’être envoyé à c.ferrand.nouvelle@exemple.fr : votre adresse de connexion ne changera qu’une fois ce lien suivi. | `P3-profil-adresse-lien-envoye` |
| `prop` | Vos autres sessions se ferment à l’enregistrement, et le propriétaire est prévenu du changement s’il n’est pas à l’origine du changement. | `P4-profil-mot-de-passe` |
| `prop` | FreeOTP, Aegis, Google Authenticator, Microsoft Authenticator : toute application de codes à usage unique convient. | `P5-profil-2fa-activer` |
| `prop` | Scannez ce QR code | `P5-profil-2fa-activer` |
| `prop` | Ou saisissez la clé ci-dessous, si votre application ne lit pas le QR code. | `P5-profil-2fa-activer` |
| `prop` | Clé à saisir à la main | `P5-profil-2fa-activer` |
| `prop` | Celui que l’application affiche maintenant : il confirme que le réglage est bon. | `P5-profil-2fa-activer` |
| `prop` | Ce QR code est fictif, de démonstration : il ne relie aucun compte. | `P5-profil-2fa-activer` |
| `prop` | Activer | `P5-profil-2fa-activer` |
| `prop` | Mettre en service la double authentification | `P5-profil-2fa-activer` |
| `prop` | Compte C. Ferrand | `P5-profil-2fa-activer` |
| `prop` | Gardez ces codes hors de cet ordinateur : chacun ne sert qu’une fois, et ils ne s’afficheront plus. Sans application ni code, l’accès se redonne selon les règles de l’accès redonné. | `P6-profil-codes-de-secours` |
| `prop` | Copier | `P6-profil-codes-de-secours` |
| `prop` | Imprimer | `P6-profil-codes-de-secours` |
| `prop` | Télécharger | `P6-profil-codes-de-secours` |
| `prop` | J’ai gardé ces codes en lieu sûr. | `P6-profil-codes-de-secours` |
| `prop` | Terminer | `P6-profil-codes-de-secours` |
| `prop` | Vos codes de secours | `P6-profil-codes-de-secours` |
| `prop` | La double authentification est en service | `P6-profil-codes-de-secours` |
| `prop` | Double authentification : en service | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Application d’authentification réglée le 03/12/2027. Codes de secours : 10 sur 10 disponibles. | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | En service | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Voir mes codes de secours | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Désactiver | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Appareils de confiance | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Ordinateur personnel · Firefox | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Cet appareil | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Code non redemandé jusqu’au 02/01/2028 · dernière connexion le 02/12/2027 | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Retirer | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Sans double authentification, votre mot de passe seul protège ce compte. Vous ne pourrez plus donner l’accord de la société sur une déclaration de TVA ni gérer le lien avec un cabinet. | `P8-profil-2fa-desactiver` |
| `prop` | Désactiver la double authentification | `P8-profil-2fa-desactiver` |
| `prop` | Responsable · Lyon · Les Halles | `P9-profil-membre` |
| `prop` | Encore votre identifiant. | `P9-profil-membre` |
| `prop` | Expert-comptable de la société · SAS Maison Ferrand | `P10-profil-expert-comptable` |
| `prop` | Votre adresse est confirmée | `P11-adresse-confirmee`, `P12-adresse-expert-confirmee` |
| `adapté:ConfirmerNouvelleAdresseController` | Votre adresse de connexion est désormais c.ferrand.nouvelle@exemple.fr : connectez-vous avec elle. | `P11-adresse-confirmee` |
| `adapté:ConfirmerNouvelleAdresseController` | Votre adresse professionnelle est désormais s.marchetti@exemple.fr : les liens de votre mot de passe y partiront. Vous vous connectez toujours avec votre identifiant. | `P12-adresse-expert-confirmee` |
| `prop` | Redemandé pour accepter. Il ne doit pas être égal à votre identifiant. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | Proposée par S. Haddad le 03/12/2027 à 10:05 · valable jusqu’au 04/12/2027 à 10:05 | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | Il reste 23 h 41 | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | Propriétaire aujourd’hui | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | Propriétaire demain | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `adapté:AccepterLaTransmission` | En confirmant, vous devenez le propriétaire de la société : vous aurez tous les droits dans la société et dans chacun de ses établissements, sauf celui de vendre, et votre adresse l.fontaine@exemple.fr deviendra votre adresse de connexion. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | S. Haddad devient administrateur : toutes les autorisations d’établissement sauf celles de vente, toutes celles de la société ; il garde son identifiant et ne se connecte plus qu’avec lui. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | Vous signez les attestations à la main : seul le propriétaire qui a validé la société par le code du courrier les signe dans l’application. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | Refuser la proposition | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
| `prop` | SAS Mobile Express · SIREN  | `T1-transmission-proposition`, `T2-transmission-refus`, `T3-transmission-acceptee`, `T5-transmission-mot-de-passe` et 7 autres |
| `prop` | Vous refusez de devenir propriétaire de la société SAS Mobile Express. Rien ne change : S. Haddad reste propriétaire, il en est prévenu, et le lien reçu ne sert plus. | `T2-transmission-refus` |
| `prop` | Je refuse la propriété de la société. | `T2-transmission-refus` |
| `prop` | SAS Mobile Express | `T2-transmission-refus`, `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | Votre adresse de connexion est l.fontaine@exemple.fr. L’ancien propriétaire, S. Haddad, est administrateur. | `T3-transmission-acceptee` |
| `prop` | À faire en tant que propriétaire | `T3-transmission-acceptee` |
| `prop` | Cochez « Je vends moi-même ici » | `T3-transmission-acceptee` |
| `prop` | Dans chaque établissement où vous vendez : elle se décoche à chaque transmission. | `T3-transmission-acceptee` |
| `prop` | Voir les établissements | `T3-transmission-acceptee` |
| `prop` | Signez les attestations à la main | `T3-transmission-acceptee` |
| `prop` | Elles ne se signent pas dans l’application pour un propriétaire par transmission. | `T3-transmission-acceptee` |
| `prop` | Une proposition de transmission vaut 24 heures et ne s’accepte que connecté au compte à qui elle est adressée. Demandez au propriétaire d’en faire une nouvelle. | `T4-transmission-expiree` |
| `prop` | Retour à mon espace | `T4-transmission-expiree` |
| `prop` | Vous ne pouvez pas devenir propriétaire tant que votre mot de passe est votre identifiant. Choisissez d’abord le vôtre dans votre profil, puis revenez à ce lien : il reste valable. | `T6-transmission-mot-de-passe-identifiant` |
| `prop` | La propriété ne peut pas passer maintenant : une caisse personnelle de S. Haddad est encore ouverte. Elle passera dès que toutes ses caisses seront fermées ; le lien reste valable jusqu’au 04/12/2027 à 10:05. | `T7-transmission-caisse-ouverte` |
| `prop` | Administrateur qui devient propriétaire | `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | administrateur de tous les établissements | `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | Pas encore d’adresse e-mail : elle est exigée pour recevoir le lien. | `T8-transmission-proposer` |
| `prop` | Un lien part à l’adresse de L. Fontaine, valable 24 heures. La propriété ne passe que quand il le suit, connecté à son compte ; jusque-là rien ne change et vous pouvez annuler. | `T8-transmission-proposer` |
| `prop` | Envoyer la proposition | `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | Transmettre la propriété | `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | Propriétaire de la société | `T8-transmission-proposer` |
| `prop` | Un seul propriétaire par société, même avec plusieurs associés. | `T8-transmission-proposer` |
| `prop` | Proposition envoyée à L. Fontaine | `T9-transmission-en-attente` |
| `prop` | En attente de son acceptation | `T9-transmission-en-attente` |
| `prop` | Le lien vaut jusqu’au 04/12/2027 à 10:05 | `T9-transmission-en-attente` |
| `prop` | La propriété passe | `T9-transmission-en-attente` |
| `prop` | S. Haddad devient administrateur | `T9-transmission-en-attente` |
| `prop` | Transmission de la propriété | `T9-transmission-en-attente` |
| `prop` | En attente | `T9-transmission-en-attente` |
| `prop` | Une transmission est en attente | `T9-transmission-en-attente` |
| `prop` | Rien ne change tant que L. Fontaine n’a pas suivi le lien : vous restez propriétaire, avec tous vos droits. | `T9-transmission-en-attente` |
| `prop` | Où en est la proposition | `T9-transmission-en-attente` |
| `prop` | Annuler la transmission | `T9-transmission-en-attente` |
| `adapté:lang/validation::required` | Le champ adresse e-mail est obligatoire. | `A3-inscription-champs-obligatoires` |
| `adapté:lang/validation::required` | Le champ mot de passe est obligatoire. | `A3-inscription-champs-obligatoires` |
| `prop` | Établissements saisis à la main : cinq essais refusés | `L1-lien-nic-refuse` |
| `prop` | Chaque refus dit pourquoi, sous le champ ; rien ne s’enregistre tant qu’un NIC est refusé. | `L1-lien-nic-refuse` |
| `prop` | Cave du Quai et Traiteur du Quai : deux codes refusés | `L1-lien-code-refuse` |
| `prop` | Le code est unique dans la société : il entre dans tous les numéros de l’établissement. | `L1-lien-code-refuse` |
| `prop` | Confirmer votre nouvelle adresse | `P11-adresse-connexion-requise` |
| `prop` | Administrateur de tous les établissements | `T8-transmission-proposer-refus` |
| `prop` | administrateur de Fort-de-France | `T8-transmission-proposer-refus` |

## Décisions à écrire

Décisions de droit que les règles ne contiennent pas encore, avec leurs sources. Le coordinateur les écrit dans les règles et dans `cahier/4`. Une source marquée « à relire » n’a pas pu être confirmée sur le texte lui-même pendant ce travail.

1. **Acceptation des conditions générales d’utilisation.** La case « J’accepte les conditions générales d’utilisation de PILIQI » est non précochée et obligatoire, avec le lien vers les conditions, lisibles avant la demande ; sans elle rien n’est créé (A3-inscription-erreurs). PILIQI conserve la preuve : version des conditions acceptée, instant en UTC, société et propriétaire concernés.
   - Sources : Code civil, art. 1127-1 à 1127-3 (contrat conclu par voie électronique : information avant la commande, vérification et correction avant confirmation, accusé de réception) ; l’art. 1127-2 est confirmé, le texte des art. 1127-1 et 1127-3 est à relire sur Légifrance avant l’écriture. L’art. 1127-3 permet d’y déroger entre professionnels : PILIQI le respecte quand même, parce que le coût est nul.
2. **Vérification de la commande avant confirmation et accusé de réception.** Le récapitulatif de l’étape 6 (L3-lien-confirmation) permet de revoir et de corriger chaque donnée (« Modifier ») avant le bouton qui crée la société. L’accusé de réception est un e-mail envoyé après ce bouton (société créée, courrier recommandé parti, lien de la page « Vérification ») : le lien d’inscription n’en tient pas lieu, puisqu’il précède la confirmation. Cet e-mail n’est pas un écran ; il est à écrire avec les e-mails du module.
   - Sources : Code civil, art. 1127-2 (le destinataire de l’offre doit avoir la possibilité de vérifier le détail de sa commande et son prix total, et de corriger d’éventuelles erreurs, avant de confirmer ; l’auteur de l’offre accuse réception sans délai injustifié de la commande qui lui a été ainsi adressée).
3. **Déclaration d’agir pour l’entreprise.** La seconde case de A3 : « Je déclare agir pour cette entreprise ». Elle n’est qu’une déclaration : la preuve de la qualité vient du courrier recommandé, adressé au siège officiel, dont le code valide la société ; avant cette validation aucune opération commerciale réelle n’est permise (`societe-et-etablissements.md`).
   - Sources : Aucune source légale propre : la case reprend la règle de l’éditeur (vérification par courrier recommandé au siège) et ne crée aucune obligation nouvelle.
4. **Information sur les données personnelles.** À la demande, une information courte au-dessus du bouton : le responsable du traitement (l’éditeur), les finalités (créer et sécuriser le compte, vérifier la société, facturer), la base légale (exécution du contrat), la durée (celle de la société, puis 10 ans pour les documents), les droits, le contact ; avec le lien vers la politique de confidentialité complète.
   - Sources : RGPD, art. 13 (données collectées auprès de la personne) et art. 14 pour les données lues au répertoire Sirene (données publiques de l’entreprise) ; Code de commerce, art. L123-22 (conservation 10 ans des documents comptables).
5. **Mentions légales sur toutes les pages publiques.** Chaque page publique porte en pied : Mentions légales, Politique de confidentialité, Conditions générales d’utilisation, Aide. L’éditeur du service est identifiable avant toute inscription.
   - Sources : Loi n° 2004-575 du 21 juin 2004 (LCEN), art. 6 (III : identification de l’éditeur d’un service de communication au public en ligne) ; la loi n° 2024-449 du 21 mai 2024 (SREN) a modifié la loi de 2004 : la numérotation et la liste exacte des mentions sont à relire sur la version en vigueur de Légifrance avant l’écriture.
6. **Mot de passe.** Les images montrent les règles du catalogue : au moins 8 caractères, ni l’identifiant, ni un seul caractère répété, ni une suite de chiffres. Ces règles seules ne suffisent pas à la recommandation de la CNIL : avec une restriction d’accès (cas n° 2, § 42) elle demande l’équivalent de 50 bits d’entropie, dont le premier exemple est 8 caractères au minimum avec 3 des 4 catégories (majuscules, minuscules, chiffres, caractères spéciaux pris dans au moins 11), et sans restriction d’accès (cas n° 1, § 41) 80 bits (12 caractères de 4 catégories, ou 14 de 3 catégories, ou 7 mots). Décision : PILIQI applique le cas n° 2, avec la temporisation de la décision suivante ; la règle « trois des quatre catégories » s’ajoute donc à la liste des règles (une ligne de plus dans A3, M2, M4 et P4) et au catalogue (un message de refus). Si l’éditeur préfère allonger sans catégories, l’exemple 2 du cas n° 1 demande 14 caractères.
   - Sources : CNIL, délibération n° 2022-100 du 21 juillet 2022 portant adoption d’une recommandation relative aux mots de passe et autres secrets partagés, § 41 à 44 (texte lu) ; ANSSI, recommandations relatives à l’authentification multifacteur et aux mots de passe (2021).
7. **Un seul message pour toute erreur de connexion, de code et de lien.** Identifiant inconnu, adresse inconnue, mot de passe faux, compte inexistant : une seule phrase. Code du courrier faux, expiré, déjà servi, SIREN sans courrier : une seule phrase. Lien d’inscription, de mot de passe ou de transmission expiré, déjà servi, inconnu ou destiné à un autre compte : une seule page. La demande de « mot de passe oublié » et l’inscription répondent de même, que l’adresse ou le SIREN existe ou non, hors le refus du SIREN déjà pris que la règle de l’éditeur permet.
   - Sources : OWASP, Authentication Cheat Sheet et Forgot Password Cheat Sheet (messages génériques, jeton à usage unique, durée courte) ; `isolation-et-lectures.md` (aucun écran ne révèle l’existence d’une donnée d’une autre société).
8. **Attente après des essais manqués.** Des essais manqués font attendre, jamais bloquer pour de bon, et jamais sur un poste où le compte s’est déjà connecté : un blocage définitif permettrait à un tiers d’empêcher le propriétaire de se connecter. La temporisation augmente de façon exponentielle, dépasse une minute après cinq essais manqués (l’image dit deux minutes) et permet au plus 25 essais par 24 heures ; l’autre forme permise est un plafond de 10 essais par heure. Le choix tient compte de la vraisemblance d’un déni de service.
   - Sources : CNIL, délibération n° 2022-100 du 21 juillet 2022, § 43 et 44 (formes de la restriction d’accès : temporisation exponentielle supérieure à une minute après cinq échecs et 25 essais par 24 heures au plus, ou 10 essais par heure, ou captcha, ou blocage après 10 échecs au plus ; prise en compte du déni de service) ; ANSSI, recommandations 2021.
9. **Double authentification.** Codes à usage unique de l’application (six chiffres, 30 secondes, norme TOTP), dix codes de secours à usage unique montrés une seule fois et enregistrés hachés ; mise en service confirmée par un premier code ; désactivation avec le mot de passe ; exigée d’un compte d’un cabinet d’expertise comptable ; proposée à tout compte.
   - Sources : RFC 6238 (TOTP) ; CNIL, délibération n° 2025-019 du 20 mars 2025 (authentification multifacteur) ; ANSSI, recommandations relatives à l’authentification multifacteur (2021).
10. **Appareil de confiance : cookie nécessaire à la sécurité.** Si l’éditeur retient l’appareil de confiance (question 2), le cookie qui le retient est un cookie d’authentification : exempté de consentement parce qu’il est strictement nécessaire au service demandé, il n’est posé que sur demande de la personne (case non précochée), pour 30 jours, révocable depuis le profil, et la page le dit.
   - Sources : Loi n° 78-17 du 6 janvier 1978, art. 82 (transposition de l’art. 5(3) de la directive 2002/58/CE) ; CNIL, lignes directrices « cookies et autres traceurs », délibération n° 2020-091 du 17 septembre 2020 modifiée par la délibération n° 2025-131 (traceurs exemptés : authentification, sécurité).
11. **Durée des liens envoyés par e-mail.** Lien d’inscription : 24 heures, une fois. Lien de confirmation d’une nouvelle adresse : 24 heures, une fois, et l’ancienne adresse en est prévenue. Lien de transmission de la propriété : 24 heures. Lien du premier mot de passe de l’expert-comptable déclaré : 7 jours. Lien de « mot de passe oublié » : une fois, 60 minutes (réglage du PILIQI existant), et une demande par minute au plus. Un lien n’est jamais envoyé à une adresse non confirmée, hors celui qui la confirme.
   - Sources : OWASP, Forgot Password Cheat Sheet (jeton aléatoire, usage unique, durée courte) ; règles de l’éditeur pour les 24 heures et les 7 jours.
12. **Code du courrier recommandé et pièces déposées.** Le code vaut 30 jours ; l’inscription est close sans code à l’échéance ; un seul nouveau courrier ; ensuite, pièces déposées dans l’application, effacées dès la décision de l’éditeur. Les pièces demandées sont limitées à un extrait Kbis (ou du registre national des entreprises) de moins de trois mois et à une pièce d’identité du représentant légal ; elles sont chiffrées, effacées dès la décision de l’éditeur et au plus tard 30 jours après leur dépôt (texte du PILIQI existant), et la page dit à quoi elles servent et quand elles s’effacent.
   - Sources : RGPD, art. 5-1-c (minimisation) et 5-1-e (limitation de la conservation) ; CNIL, fiche « Les durées de conservation » et recommandations sur la copie de pièce d’identité (finalité précise, durée limitée) ; les trois mois de l’extrait sont l’usage de PILIQI existant et non un texte, à confirmer.
13. **Société suspendue, résiliée ou révoquée.** La société reste lisible : consultation et téléchargement des documents, registres et journaux, équipe, clôtures et déclarations ; plus aucune vente ni aucun e-mail aux clients. Les documents se conservent 10 ans sans purge.
   - Sources : Code de commerce, art. L123-22 (conservation 10 ans) ; règles de l’éditeur (`caisse-et-clotures.md`, `societe-et-etablissements.md`).
14. **Transmission de la propriété.** Le nouveau propriétaire accepte connecté à son compte, avec son mot de passe, après lecture de ce qui change pour lui et pour l’ancien propriétaire ; la proposition vaut 24 heures ; le refus ne change rien et prévient le propriétaire ; un mot de passe égal à l’identifiant est refusé ; une caisse personnelle ouverte de l’ancien propriétaire retarde la transmission.
   - Sources : Règles de l’éditeur (`comptes-et-equipe.md`) ; aucune source légale propre.

## Questions pour l’éditeur

Des choix de produit, chacun avec ma proposition.

1. **Règle du mot de passe (A3, M2, M4, P4).** Proposition : Ajouter « trois des quatre catégories de caractères » aux trois règles du catalogue (8 caractères, pas de caractère répété, pas de suite de chiffres), pour atteindre les 50 bits que la CNIL demande avec une temporisation (« Décisions à écrire », n° 6). Le catalogue actuel (8 caractères sans catégories) n’atteint pas ce niveau ; l’alternative est de demander 14 caractères de 3 catégories sans temporisation. C’est à la fois un point de droit (recommandation, non une obligation) et de produit (le premier mot de passe d’un membre).
2. **Appareil de confiance 30 jours (D4).** Proposition : Le proposer au seul propriétaire, sur son appareil personnel, jamais sur un poste reconnu d’un établissement ; case non précochée, retrait dans le profil (P7). Sans lui, le propriétaire saisit un code à chaque connexion ; la décision sur le cookie est dans « Décisions à écrire ».
3. **Postes reconnus dans le profil (P1, P7).** Proposition : Le profil montre les postes reconnus du compte, en lecture, et renvoie à « Postes reconnus » de l’établissement pour les reconnaître ou les retirer. Reconnaître un poste reste un geste d’établissement (règle existante) ; le profil ne montre que ce qui concerne le compte.
4. **Pages d’une société résiliée ou révoquée (S2).** Proposition : Même lecture seule que la suspension, avec un bandeau gris qui dit pourquoi et que les documents se conservent dix ans. Les règles ne distinguent ces deux états que par leur cause ; l’éditeur peut préférer une page unique.
5. **Durées d’attente après des essais manqués (C3, D2).** Proposition : Deux minutes après cinq essais manqués, qui doublent à chaque série, au plus 25 essais par 24 heures ; le même régime pour le code de l’application. Le code du courrier garde le plafond existant (K3). Les durées ne sont pas dans les règles de l’éditeur ; elles suivent la recommandation de la CNIL (« Décisions à écrire », n° 8).
6. **Adresse refusée pour une transmission (T5-transmission-adresse-prise).** Proposition : Garder le texte de l’existant, qui ne dit que « cette adresse », mais l’éditeur confirme qu’il ne révèle pas l’unicité de l’adresse d’un propriétaire (`isolation-et-lectures.md`) : celui qui le lit est un administrateur de la société, qui apprend seulement que son adresse ne peut pas devenir celle d’un propriétaire. Le texte de P3 (« Cette adresse e-mail ne peut pas être utilisée. ») est plus neutre ; l’éditeur peut préférer l’employer ici aussi.
7. **Gestes non dessinés.** Proposition : Ne pas dessiner « Se déconnecter partout » ni l’export des données personnelles (RGPD) dans ce module. Les règles ne les décrivent pas ; l’export des données relève de la politique de confidentialité. À dessiner si l’éditeur le décide.
8. **Contrôle du code d’activité d’un cabinet (A2-inscription-cabinet, A2-cabinet-code).** Proposition : Le contrôler à l’étape 2, tout de suite, avant tout courrier. Le PILIQI existant le fait à ce moment ; le refuser plus tard coûterait un courrier recommandé.
9. **Refuser une transmission (T2).** Proposition : Le nouveau propriétaire peut refuser : rien ne change, le propriétaire est prévenu, la proposition tombe. Le PILIQI existant propose le refus ; les règles ne l’interdisent pas.
10. **Textes de l’existant à changer.** Proposition : Remplacer « magasin » par « établissement » dans les textes repris, supprimer le menu déroulant des types d’activité (deux choix en ligne), garder l’avertissement du code d’activité exonéré de TVA (L1-lien-avertissement) et retirer le motif « territoire non géré » (`MOTIF_TERRITOIRE_NON_GERE`), obsolète depuis les images du module 1 qui gèrent la Guyane. Le vocabulaire est une décision de l’éditeur du 07/12/2026 ; les autres points sont des choix de dessin que l’éditeur confirme.
11. **Code du courrier : page publique et page connectée.** Proposition : Garder les deux (K1 publique par QR code, V2 connectée), comme le PILIQI existant. La page publique sert à qui n’est pas encore connecté ; la page connectée sert au propriétaire qui l’est.
12. **Fin de la vie du code.** Proposition : Le code vaut 30 jours ; l’écran « expiré » est « expire dans 2 jours » (V4) puis « inscription close » (X1) ; « épuisé » se lit « nouveau courrier déjà demandé » (V6). Ces états suivent les règles (`societe-et-etablissements.md`) ; les noms de la consigne (« expiré », « épuisé ») n’y ont pas de page à eux.

## Réponses aux questions (09/12/2026)

1. Mot de passe : trois des quatre sortes de caractères s'ajoutent (décision de droit, R7 de `cahier/4`).
2. Appareil retenu 30 jours : proposé à tout compte qui a la double authentification, sur un appareil personnel, jamais sur un poste reconnu d'un établissement (décision de l'éditeur).
3. Postes reconnus dans le profil : comme proposé (décision du coordinateur, `comptes-et-equipe.md`).
4. Société résiliée ou révoquée : même lecture seule que la suspension, avec son bandeau (décision de l'éditeur).
5. Attente après des essais manqués : comme proposé (décision de droit, R7).
6. Adresse refusée pour une transmission : le texte neutre de P3, « Cette adresse e-mail ne peut pas être utilisée. », sert aussi à T5 (décision du coordinateur, `isolation-et-lectures.md`).
7. « Se déconnecter partout » et l'export des données personnelles : pas dans ce module ; l'export se conçoit avec l'étape 9 (module 21).
8. Code d'activité d'un cabinet : contrôlé à l'étape 2, avant tout courrier (`cabinets.md`).
9. Refuser une transmission : oui (décision de l'éditeur).
10. Textes de l'existant : comme proposé (« établissement », deux choix en ligne, avertissement du code d'activité exonéré gardé, motif « territoire non géré » retiré).
11. Code du courrier : les deux pages sont gardées (K1 publique, V2 connectée).
12. Fin de la vie du code : comme proposé (V4, X1, V6).

## Contrôles

- Les 97 pages et leurs 388 PNG ont été regardés en montages (1 280 et 390 px, mode clair et mode sombre) au fil de la construction. Dernière série : le remplacement des adresses par `@exemple.fr` et les 13 écrans ajoutés ont été regardés en montage pour un échantillon (A4, P2, T1, K1 et les 13 nouveaux) ; les 31 pages qui portent une adresse ont passé les contrôles automatiques complets.
- Playwright (Chromium) ouvre chaque page dans chaque mode et à chaque largeur : 0 requête autre que `file://`, Inter chargée, aucune classe sans définition dans les feuilles, aucun mot « magasin », aucun défilement de côté à 390 px.
- Contraste mesuré dans le DOM : texte à 4,5:1 au moins (3:1 pour les grands textes), bordure d’un champ ou d’un état à 3:1 au moins, en clair, en sombre par la préférence du navigateur et en sombre par `data-theme="dark"`.
- Chaque SIREN et chaque SIRET fictif passe la clé de Luhn (vérifié à la construction ; la construction s’arrête sinon).
- `index.html` : 97 liens de pages, 388 images, aucune cassée, aucune adresse extérieure, aucun défilement de côté.
- `module-1.css` n’a pas changé d’un octet ; aucun fichier de la maquette n’est modifié.

## Écarts avec la consigne

- Les adresses e-mail sont en `@exemple.fr` comme la consigne le demande ; aucune adresse d’une vraie personne.
- La consigne cite `app-m1.css` (`maquette/demo/app-m1.css`, qui existe) ; les images du module 1 acceptées ne l’emploient pas (elles embarquent `app.css` à `app6.css` et `module-1.css`), et celles-ci font de même.
- Le QR code de la double authentification est fictif (SVG en ligne, sans lien avec un compte) ; l’image le dit.
- Les écrans de la liste de la consigne « code expiré » et « code épuisé » n’ont pas de page à eux : voir la dernière question.

## Balayage des données du 14/12/2026

- Données fixes · SIRET 006 371 298 00015 → 003 344 553 00015, clé de Luhn recalculée (1 page).
- Données fixes · code d’activité 25.62A · Décolletage, usinage → 25.53Y · Usinage des métaux (1 page).
- Données fixes · code d’activité 47.25Z → 47.25Y (1 page).
- Données fixes · code d’activité 47.25Z · Commerce de détail de boissons → 47.25Y · Commerce de détail de boissons (2 pages).
- Données fixes · code d’activité 47.71Z → 47.71Y (1 page).
- Données fixes · code d’activité 47.71Z · Commerce de détail d’habillement → 47.71Y · Commerce de détail d’habillement (1 page).
- Données fixes · code d’activité 56.10A → 56.11G (1 page).
- Données fixes · code d’activité 56.10A · Restauration traditionnelle → 56.11G · Restauration traditionnelle (3 pages).
- Données fixes · code d’activité 56.21Z · Services des traiteurs → 56.21Y · Activités de traiteur événementiel (2 pages).
- Données fixes · code d’activité 74.10Z → 74.14Y (1 page).
- Données fixes · code d’activité 74.10Z · Activités spécialisées de design → 74.14Y · Autres activités spécialisées de design (3 pages).
- Données fixes · code d’activité 86.21Z → 86.21Y (3 pages).
- Données fixes · code d’activité 86.21Z · Activité des médecins généralistes → 86.21Y · Activités de médecine générale (1 page).
- Gardé volontairement · le code 69.20Z (NAF rév. 2) reste dans 1 page, parce qu’elle montre exprès un code NAF rév. 2 (le répertoire en donne encore un, ou la règle cite « 69.20Y ou 69.20Z ») : A2-cabinet-code.
- Images · 8 pages recapturées sur 8 modifiées (32 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : A2-cabinet-code, A2-diffusion-partielle, A2-inscription-siren, A2-siren-ferme, L1-lien-aucun-etablissement, L1-lien-avertissement, L1-lien-diffusion-partielle, L1-lien-etablissements.
