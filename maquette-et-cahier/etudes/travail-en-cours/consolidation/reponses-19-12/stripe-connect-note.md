# Passage à Stripe Connect (S257, réponse b de l'éditeur)

Note de Claude du 19/12/2026, pour préparer la réécriture des règles. Rien n'est encore écrit dans les règles ni dans la maquette.

Décision de l'éditeur (19/12/2026, S257), mot pour mot : « B), donc chaque société son compte chez stripe et connecte avec piliqi pour faire les paiements. »

Les règles déjà décidées restent :
- chaque société a son propre compte Stripe, à son nom ;
- PILIQI ne touche jamais l'argent : aucun frais de plateforme, aucun transfert ;
- la carte seule, Apple Pay et Google Pay compris ;
- dans la formule Complète ;
- paiement d'une facture par un lien ;
- les notifications, les contestations, les remboursements signalés et les versements.

Ce qui change : PILIQI devient une **plateforme Stripe Connect**. L'éditeur ouvre un compte Stripe de plateforme. La société connecte son propre compte Stripe à ce compte par un bouton. PILIQI ne garde plus aucune clé ni aucun secret propre à une société.

Plusieurs points bloquent ou demandent un choix de l'éditeur (section c) :
- la clause « France » des conditions Connect sur stripe.js ;
- l'unicité d'un compte Stripe dans tout le logiciel ;
- la coupure ;
- l'usage du tableau de bord Stripe de la plateforme par l'éditeur.

---

## a) Les faits de Stripe

Chaque fait a été lu le 19/12/2026 à l'adresse donnée. Les citations sont en anglais, comme sur la page. « Non confirmé » veut dire : pas trouvé dans les pages lues.

### Connecter un compte qui existe : l'OAuth des comptes Standard

**F1. Déconseillé pour une nouvelle plateforme, mais encore permis**
- https://docs.stripe.com/connect/oauth-standard-accounts : « OAuth isn't recommended for new Connect platforms. We recommend using Connect Onboarding for Standard accounts instead. »
- https://docs.stripe.com/connect/standard-accounts : la page est marquée « Deprecated feature » pour les nouvelles plateformes et renvoie aux Accounts v2. Elle dit aussi : « If you're an extension or an application that needs access to an existing account so you can provide services to your users, you can still use OAuth. »

**F2. La page d'autorisation de Stripe crée aussi le compte**
- https://docs.stripe.com/connect/oauth-standard-accounts : « The process of creating a Stripe account is incorporated into our authorization flow. You don't need to worry about whether or not your users already have accounts. »
- La personne choisit chez Stripe un compte qu'elle a déjà, ou en crée un.

**F3. Le lien d'autorisation est un GET vers Stripe**
- https://docs.stripe.com/connect/oauth-reference : l'autorisation « Sends the user to Stripe ». L'adresse est `https://connect.stripe.com/oauth/authorize?response_type=code&client_id=ca_…&scope=read_write`.
- Une plateforme demande `read_write`. `read_only` est réservé aux extensions et produit une erreur (oauth-standard-accounts).
- `redirect_uri` doit être exactement une des adresses déclarées dans les réglages de la plateforme. En mode réel, elle est en HTTPS. Sans `redirect_uri`, la première adresse déclarée sert.
- `state` : « To prevent CSRF attacks, add the state parameter… Your site should confirm the state parameter hasn't been modified. »

**F4. Le retour de Stripe**
- https://docs.stripe.com/connect/oauth-standard-accounts : en cas d'accord, le retour porte `scope`, `state` et `code` ; en cas de refus, `error=access_denied`.

**F5. L'échange du code**
- https://docs.stripe.com/connect/oauth-reference.
- Un POST à `https://connect.stripe.com/oauth/token`, avec `grant_type=authorization_code` et `code`, sous la clé secrète de la plateforme. Une clé restreinte qui a le droit « Connect OAuth » en écriture convient aussi (oauth-standard-accounts).
- Le code « can only be used once and expires in 5 minutes ».
- « Per OAuth v2, this endpoint isn't idempotent. Consuming an authorization code more than once revokes the account connection. »
- La réponse porte `stripe_user_id` (`acct_…`), `livemode`, `scope` et `token_type`.
- `access_token`, `refresh_token` et `stripe_publishable_key` sont **dépréciés**. Ensuite, chaque appel se fait avec la clé de la plateforme et l'en-tête `Stripe-Account: acct_…`.

**F6. Un compte contrôlé par une autre plateforme est refusé**
- https://docs.stripe.com/connect/oauth-standard-accounts : depuis juin 2021, une plateforme ne peut pas connecter en `read_write` un compte contrôlé par une autre plateforme.
- Les données créées sur le compte se voient du titulaire du compte et de toute autre plateforme connectée à lui.

**F7. Le débranchement**
- https://docs.stripe.com/connect/oauth-reference : un POST à `https://connect.stripe.com/oauth/deauthorize`, avec `client_id` et `stripe_user_id`.
- « After revocation, the account can't be accessed by your platform in the Dashboard or through the API. »
- « You can only revoke a Standard account's access ». Pour un compte que la plateforme contrôle, l'erreur est `no_deauth_on_controlled_account`.
- https://docs.stripe.com/connect/webhooks.md?accounts-namespace=v1 : le titulaire d'un compte Standard peut débrancher la plateforme lui-même. La plateforme reçoit alors `account.application.deauthorized`, qui arrive aussi à la fermeture du compte.

### Créer le compte depuis la plateforme (Accounts v2, Account Links)

**F8. Accounts v2 et OAuth**
- https://docs.stripe.com/connect/accounts-v2 : Accounts v2 est recommandé pour les nouvelles intégrations.
- Une limite : « You must use Accounts v1 … Using OAuth to authenticate connected accounts ». L'OAuth reste donc en v1.
- Les comptes v2 émettent aussi les événements v1, dont `account.updated`.

**F9. Une plateforme française qui crée un compte passe par des jetons de compte**
- https://docs.stripe.com/connect/account-tokens : une plateforme française passe par des jetons de compte pour `identity` (hors le pays), `display_name`, `contact_email` et `contact_phone`. Ces jetons se créent avec Stripe.js ou une clé publiable.
- En v1, la même page le demande pour la conformité à la DSP2.
- https://docs.stripe.com/api/v2/core/accounts/create : l'erreur « account_token_required — Account token required for platforms in mandated countries (e.g., France) ».

**F10. Le lien d'inscription (Account Link)**
- https://docs.stripe.com/api/account_links/create (v1) : adresse `https://connect.stripe.com/setup/c/…`, à usage unique, `expires_at` d'environ 5 minutes.
- https://docs.stripe.com/api/v2/core/account-links/create (v2) : adresse `https://accounts.stripe.com/r/…`, environ 10 minutes, version `2026-12-16.endive`.
- https://docs.stripe.com/connect/standard-accounts : « Don't email… account link URLs ». Authentifier la personne avant de la rediriger.
- Le retour à `return_url` ne veut pas dire que l'inscription est finie : il faut lire `details_submitted` et `charges_enabled`.

**F11. Un compte que la plateforme crée est un compte qu'elle contrôle**
- https://docs.stripe.com/connect/migrate-to-controller-properties : un compte de type Standard vaut `fees.payer=account`, `losses.payments=stripe`, `requirement_collection=stripe` et `stripe_dashboard.type=full`. Le type de tableau de bord ne change plus.
- Avec F7, ce compte créé par la plateforme ne se débranche pas par `/oauth/deauthorize`.
- Non confirmé : comment ce compte se sépare de la plateforme sans être rejeté.

### Les frais, les pertes et les factures de Stripe

**F12. La société paie ses frais à Stripe, sans frais Connect**
- https://docs.stripe.com/connect/direct-charges-fee-payer-behavior : « Stripe collects fees directly from your connected account. We don't charge any Connect fees to it or to your platform. »
- Les frais de contestation, de Radar et de 3DS sont aussi à la charge du compte connecté.

**F13. Les pertes**
- https://docs.stripe.com/connect/risk-management : quand Stripe répond des pertes, il les couvre, ne prend aucune réserve sur la plateforme et laisse au compte son tableau de bord complet. « If you pay the listed prices… we don't charge additional fees for negative balance liability. »
- https://docs.stripe.com/connect/disputes : en paiement direct, la contestation se débite du solde du compte connecté.

**F14. Le prix pour la plateforme**
https://stripe.com/fr/connect/pricing :
- **Option « Stripe gère la tarification » : « Aucuns frais pour votre plateforme. »** L'inscription et les versements sont sans frais. Seuls se paient les virements instantanés (1 %) et les versements internationaux (à partir de 0,25 %).
- Quand la plateforme fixe elle-même les prix : 2 € par compte actif et par mois, plus 0,25 % + 0,10 € par versement.

**F15. Les factures des frais de Stripe vont à la société**
- https://stripe.com/fr/legal/connect (conditions « Stripe Connect—Platform », « Last modified: December 14, 2026 »), article 4.4 (b) : « for each Transaction on Connected Accounts without Platform Pricing Control, Stripe is providing its Services to the Connected Accounts and will issue Tax invoices directly to the Connected Accounts only. »

### Les paiements

**F16. Le paiement direct**
- https://docs.stripe.com/connect/direct-charges.md?platform=web&ui=stripe-hosted : le paiement vit sur le compte connecté.
- « We recommend using direct charges for connected accounts that have access to the full Stripe Dashboard. » Ce mode convient aux plateformes qui fournissent un logiciel (« software as a service »).
- La session de paiement (Checkout) se crée avec l'en-tête `Stripe-Account: acct_…`. `application_fee_amount` n'est pas obligatoire.
- La page de paiement porte l'image de marque du compte connecté.

**F17. Les moyens de paiement**
- https://docs.stripe.com/changelog/endive/2026-09-30/remove-payment-method-types-checkout-sessions : depuis la version d'API `2026-09-30.endive`, `payment_method_types` est retiré d'une session de paiement (erreur 400). `allowed_payment_method_types` le remplace et filtre en silence.
- https://docs.stripe.com/payments/link/checkout-link : Link peut paraître même avec la carte seule ; `wallet_options[link][display]=never` le cache pour une session ; un paiement fait par Link a `payment_method.type=link`.
- https://docs.stripe.com/payments/payment-method-configurations : « Checkout supports Apple Pay and Google Pay with no integration changes ».
- Non confirmé : l'inscription d'un domaine pour Apple Pay, avec une page Checkout hébergée sur le compte connecté.

### Les notifications (webhooks)

**F18. Un seul point d'arrivée pour tous les comptes connectés**
- https://docs.stripe.com/connect/webhooks.md?accounts-namespace=v1 : un point d'arrivée de portée « Connected accounts » reçoit les événements de tous les comptes connectés. Chaque événement porte un champ `account` de premier niveau.
- « the production endpoint receives live and test events » des comptes connectés : il faut lire `livemode`.
- Événements cités pour les paiements directs : `payment_intent.succeeded`, `payment_intent.payment_failed`, `charge.refunded`, `refund.failed`, `charge.dispute.created`, `charge.dispute.updated`, `charge.dispute.closed`, `payout.failed`, `account.updated` et `account.application.deauthorized`.
- Pour retrouver un événement manqué : lister les événements avec `Stripe-Account`.
- Non confirmé : combien de temps Stripe garde cette liste.

**F19. Les règles générales des notifications**
https://docs.stripe.com/webhooks, relu en Markdown à https://docs.stripe.com/webhooks.md :
- Signature `Stripe-Signature` sur le corps brut, comparée en temps constant. Tolérance par défaut de 5 minutes ; « Don't use a tolerance value of `0` ».
- Un secret par point d'arrivée, différent en test et en réel.
- Changement du secret : « delay its expiration for up to 7 days ». Pendant ce délai, Stripe signe avec chaque secret actif.
- Nouvelles tentatives jusqu'à 3 jours en réel. Une redirection (3xx) compte comme un échec.
- Aucun ordre garanti : « Track event IDs to identify duplicate deliveries ».
- Doublons : « In some cases, two separate Event objects are generated and sent. To identify these duplicates, use the ID of the object in `data.object` along with the `event.type`. »
- Répondre 2xx vite et traiter dans une file. Le point d'arrivée sort de la protection CSRF. Stripe envoie depuis une liste d'adresses IP publiée.

### Les clés de la plateforme

**F20. Une clé de la plateforme sert pour tous les comptes**
- https://docs.stripe.com/connect/authentication : un appel pour un compte connecté se fait avec la clé de la plateforme et `Stripe-Account: acct_…`.
- https://docs.stripe.com/keys/restricted-api-keys : une clé restreinte (`rk_…`) a des droits par ressource. « If you use Connect, you can also select the permission to allow for this key when accessing connected accounts. » Les droits de la plateforme Connect sont marqués « Elevated risk ».
- https://docs.stripe.com/keys-best-practices :
  - une clé par usage ;
  - les clés dans un coffre de secrets ou des variables d'environnement, jamais dans le code ;
  - des clés limitées à des adresses IP ;
  - un changement régulier des clés ;
  - Stripe peut désactiver une clé exposée.

### Ce que PILIQI lit du compte

**F21. Le nom légal se lit, le SIREN non**
- https://docs.stripe.com/api/accounts/object.md?query=company : `company.name`, « The company's legal name. Also available for accounts where controller.requirement_collection is `stripe` ».
- Après un Account Link, seule une partie de `company` est rendue (https://docs.stripe.com/api/accounts/object.md).
- `company.tax_id_provided` et `company.vat_id_provided` sont des booléens : **le SIREN ne se lit pas chez Stripe**.
- `details_submitted`, `charges_enabled` et `payouts_enabled` disent où en est le compte.
- Non confirmé : le nom lisible pour un entrepreneur individuel (`business_type=individual`) connecté par OAuth. `business_profile.name` reste le nom public.

### Les conditions de Stripe pour la plateforme

**F22. Clause « France » : stripe.js sur les pages de paiement**
- https://stripe.com/fr/legal/connect, conditions « Stripe Connect—Platform » du 14/12/2026 (texte anglais de la page) :
  > « France. The following Regional Terms apply for Users in France. 9.1 Use of Stripe.js. User will load the stripe.js JavaScript library from https://js.stripe.com/v2/ or https://js.stripe.com/v3/ on all pages with which customers and donors interact when making payments to User or Connected Accounts. User must also use the stripe.js JavaScript library to tokenise Payment Method Account Details. »
- Cette clause n'est que dans les conditions Connect. PILIQI n'y était pas tenu avec la clé collée, puisqu'il n'était pas partie à ces conditions.
- Non confirmé : qu'une page Checkout hébergée par Stripe, où PILIQI ne fait qu'envoyer le client, suffise à la clause.

**F23. La plateforme répond de ce qui se fait avec ses clés et doit l'écrire dans ses conditions**
https://stripe.com/fr/legal/connect, conditions « Connect—Infrastructure » :
- Article 3.3 : « User is responsible for all Activity initiated by User, User's representatives, and any individual or entity using User's credentials, including User's Stripe Account login and password and User's Stripe API key. »
- Article 3.4 : « User's Platform Provider Agreement must explain how User accesses and uses Connected Account Data, and the Activity that User may conduct on the Connected Accounts' behalf via the Stripe Connect Services. User's Platform Provider Agreement must also authorize User to perform that Activity, and to share the Connected Account Data with Stripe. »
- Article 4.2 : un compte inscrit par l'inscription hébergée par Stripe, sans « Platform Pricing Control », « may terminate User's ability to conduct Activity on their Stripe accounts at any time ».

**F24. La plateforme ne reçoit pas l'argent**
- https://stripe.com/connect/eu-guide (guide d'information mis à jour le 14/09/2021) : « Platforms that use Stripe Connect do not receive payments owed by buyers to sellers ».
- Le guide ne dit rien de propre à la France.

**F25. L'inscription de la plateforme**
- https://docs.stripe.com/connect/how-connect-works : la plateforme termine son inscription Connect dans son tableau de bord (dashboard.stripe.com/connect).
- Les erreurs qui le rappellent : `platform_registration_required`, `connect_profile_not_submitted`, `connect_identity_not_verified`.

### Ce qui n'a pas pu être confirmé

- **N1.** Si Stripe envoie encore des événements d'un compte après son débranchement. F7 dit seulement que la plateforme n'accède plus au compte.
- **N2.** Si la page Checkout hébergée suffit à la clause France 9.1 (F22).
- **N3.** Comment un compte créé par la plateforme (Account Link) s'en sépare sans être rejeté (F11).
- **N4.** Combien de temps Stripe garde la liste des événements d'un compte.
- **N5.** L'inscription d'un domaine pour Apple Pay avec Checkout sur un compte connecté.
- **N6.** Le rôle de Stripe envers PILIQI pour les données personnelles. L'avenant de protection des données de Connect n'a pas été lu.
- **N7.** Le nom lisible d'un entrepreneur individuel (F21).
- **N8.** Les obligations de droit français ou européen au-delà du guide d'information de 2021 (F24).
- **N9.** Le nom et l'icône de la plateforme montrés à la société sur la page d'autorisation de Stripe : la page de ces réglages n'a pas été lue.
- **N10.** Le droit d'une clé restreinte qui permet le débranchement (`/oauth/deauthorize`). Seul le droit « Connect OAuth » en écriture pour l'échange du code a été lu (F5).

---

## b) Les règles proposées

**Mode d'emploi.** Pour chaque ligne qui change, on trouve :
- « Ancienne ligne » : le début exact de la ligne, recopié du fichier de `consolidation/nouveau/` le 19/12/2026 ;
- « Texte nouveau » : la ligne complète qui la remplace ;
- « Ligne nouvelle » : une ligne à ajouter, avec l'endroit où la mettre.

Une ligne marquée « suit Qn a » dépend d'une question de la section c) et est écrite avec l'option a. Si l'éditeur choisit b, elle se réécrit.

Les numéros de ligne ne sont qu'un repère, car un autre agent écrit dans ces fichiers.

### b.1 `integrations-et-paiement-en-ligne.md`

**1. Le passage à Connect** (ligne nouvelle, sous « - Prestataire accepté », après la sous-ligne « - Moyens (QP2… »)
> - Stripe Connect (décision de l'éditeur du 19/12/2026, S257) : chaque société a son compte chez Stripe et le connecte à PILIQI pour faire les paiements ; l'éditeur a pour cela un compte Stripe de plateforme, à son nom, qui ne reçoit aucun paiement d'une société (voir « Administration de l'éditeur », « Compte Stripe de la plateforme ») ; chaque paiement est un paiement direct sur le compte de la société, sans frais de plateforme ni transfert.

**2. Aucun script de Stripe** (suit Q2 a)
- Ancienne ligne : `  - Aucune page de PILIQI ne charge un script, une police, un cadre ni une image du prestataire :` (l. 19)
- Texte nouveau :
> - Aucune page de PILIQI ne charge un script, une police, un cadre ni une image du prestataire : le client va à sa page par un simple lien, sans formulaire, et `form-action` ne s'élargit pas (voir « Écrans ») ; le lot du paiement en ligne ne commence qu'avec la réponse écrite de Stripe, gardée par l'éditeur, que sa page de paiement hébergée suffit à la clause « France » 9.1 de ses conditions Connect (stripe.js) ; si Stripe répond non, la question revient à l'éditeur (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**3. Ce que PILIQI envoie à Stripe et en reçoit**
- Ancienne ligne : `  - PILIQI n'envoie au prestataire que le numéro de la facture, le montant, la devise et le nom de l'établissement,` (l. 20)
- Texte nouveau :
> - PILIQI n'envoie au prestataire que le numéro de la facture, le montant, la devise et le nom de l'établissement, et, pour connecter un compte, que l'identifiant de la plateforme, l'adresse de retour et le `state`, jamais une donnée de la société ni du propriétaire ; il n'en reçoit que l'identifiant du compte connecté, son mode, son nom légal et son état (`details_submitted`, `charges_enabled`, `payouts_enabled`) ; l'état du paiement, son montant, ses dates, ses références et la famille du moyen (toujours « carte », Apple Pay et Google Pay compris ; QP2, décision de Claude, option recommandée, 15/12/2026) ; les remboursements et les contestations de ce paiement ; et, pour chaque versement à la banque, sa référence, sa date, son net et, par paiement, remboursement ou contestation qu'il porte, sa référence, son montant et les frais retenus (décision de Claude, option recommandée, 19/12/2026, S248) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**4. Stripe, destinataire choisi par la société**
- Ancienne ligne : `  - Le prestataire, choisi par la société sous son propre contrat, est un destinataire des données,` (l. 21)
- Texte nouveau :
> - Le prestataire, choisi par la société sous son propre contrat, est un destinataire des données, responsable de ses traitements, jamais un sous-traitant de PILIQI ; la politique de confidentialité le dit (RGPD, art. 4, 7° à 9°, et 28) (voir « Données personnelles »). Les conditions générales de PILIQI disent ce que PILIQI, plateforme Connect, lit et fait sur le compte Stripe connecté pour la société (créer les sessions de paiement ; lire les paiements, les remboursements, les contestations, les versements et l'état du compte), et l'y autorisent (conditions Stripe Connect, Infrastructure, art. 3.4) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**5. Qui connecte, et pour quel compte** (garde la règle d'un compte pour la société ou pour un établissement ; suit Q4 a)
- Ancienne ligne : `- Le compte Stripe (décision de Claude du 13/12/2026 ; QP1, décision de Claude, option recommandée, 15/12/2026) : la société a un compte Stripe,` (l. 23)
- Texte nouveau :
> - Le compte Stripe (décision de Claude du 13/12/2026 ; QP1, décision de Claude, option recommandée, 15/12/2026) : la société a un compte Stripe, à son nom et sous son contrat, que le propriétaire seul connecte, coupe et reconnecte dans « Intégrations » de l'espace de la société, jamais depuis un poste reconnu, la double authentification redemandée, la société validée et son régime de TVA choisi ; ni un administrateur, ni un responsable, ni le cabinet lié, ni l'expert-comptable déclaré : « Le compte de paiement en ligne ne se connecte pas depuis un poste reconnu. » (décision de Claude, option recommandée, 13/12/2026). Chaque établissement s'en sert, sauf celui pour lequel le propriétaire connecte un autre compte Stripe au nom de la société, qui est alors le compte de cet établissement (décision de Claude, option recommandée, 19/12/2026, S252) ; un même compte Stripe ne sert qu'une fois, dans une seule société, tant qu'il est connecté à PILIQI (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**6. La connexion par Stripe** (suit Q1 a)
- Ancienne ligne : `  - Branchement : par une clé restreinte que le propriétaire crée dans le tableau de bord Stripe de la société,` (l. 24)
- Texte nouveau (remplace toute la ligne) :
> - Connexion (décision de l'éditeur du 19/12/2026, S257 ; détail : décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur) : par le bouton « Connecter votre compte Stripe », le propriétaire, après sa double authentification, va sur la page d'autorisation de Stripe (Stripe Connect, OAuth des comptes Standard), y choisit le compte de la société ou en crée un, puis revient dans PILIQI ; PILIQI ne crée aucun compte chez Stripe, n'y préremplit rien et ne voit jamais le mot de passe Stripe. Le compte reste celui de la société, avec son tableau de bord Stripe complet : elle y paie ses frais et répond de ses pertes, et PILIQI n'en contrôle rien. Chaque paiement est une session de paiement que PILIQI crée sur ce compte (en-tête `Stripe-Account`), sans `application_fee_amount`, `transfer_data` ni `on_behalf_of`.

**7. Le retour de Stripe** (ligne nouvelle, après la précédente)
> - Le retour de Stripe : le `state` envoyé à Stripe porte l'uuid public d'une connexion en cours et un secret de 32 octets tirés au hasard, dont seule l'empreinte se garde, comparée en temps constant ; il est lié à la société, au compte visé (celui de la société ou celui d'un établissement), au propriétaire et à sa session ; il vaut dix minutes et sert une fois. Il se marque utilisé dans la transaction qui le lit, avant l'échange du code. Le code ne s'échange qu'une fois, sans jamais de nouvel essai, car Stripe coupe la connexion d'un code échangé deux fois. Un `state` faux, expiré, déjà servi ou d'une autre session, un refus chez Stripe (`access_denied`) ou un échange en échec rendent « La connexion à Stripe n'a pas abouti. Recommencez depuis « Intégrations ». », sans rien enregistrer. Le retour, qui porte le code, renvoie aussitôt (303) à la page de confirmation, sans le code ni le `state` dans l'adresse ; son adresse complète ne s'écrit dans aucun journal, ni dans celui du serveur web (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**8. Le mode réel seul en production** (ligne nouvelle)
> - En production, seul le mode réel de Stripe sert : un compte connecté, un appel ou une notification en mode test (`livemode` faux) y est refusé ou ignoré ; le mode test ne sert qu'hors de la production, avec ses propres réglages (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**9. Un compte qui ne peut pas être connecté** (ligne nouvelle ; suit Q4 a)
> - Un compte déjà connecté à PILIQI pour une autre société, ou que Stripe refuse parce qu'une autre plateforme le contrôle, se refuse par un seul message : « Ce compte Stripe ne peut pas être connecté à votre société. Choisissez ou créez un autre compte chez Stripe. », qui ne dit jamais pourquoi. PILIQI ne garde rien de ce refus et ne débranche jamais chez Stripe un compte connecté pour une autre société (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**10. Le nom lu et la confirmation**
- Ancienne ligne : ``  - Au branchement, PILIQI lit chez Stripe le nom légal du titulaire (`company.name`, à défaut celui de son profil) `` (l. 25)
- Texte nouveau :
> - À la connexion, PILIQI lit chez Stripe le nom légal du titulaire (`company.name`, à défaut le nom public du profil, `business_profile.name`) et le montre au propriétaire : « Ce compte Stripe est au nom de [nom lu chez Stripe]. ». Stripe ne donne pas le SIREN, et aucun écran ne dit que PILIQI l'a lu. Le propriétaire confirme par la case « Ce compte Stripe est celui de [dénomination], SIREN [SIREN] », gardée avec la connexion, le nom lu et l'instant, et inscrite au journal d'audit. Le compte attend cette confirmation dans l'état « à confirmer ». Un nom lu qui ne contient pas la dénomination de la société, comparée sans casse, accents, ponctuation ni forme juridique, ou l'absence de nom, avertit en rouge sans bloquer : « Le nom de ce compte Stripe ne ressemble pas à celui de [dénomination] : vérifiez que c'est bien le compte de votre entreprise. ». Sans confirmation dans les trente minutes, ou sur « Ce n'est pas le bon compte », un compte nouveau passe « abandonné » et PILIQI le débranche chez Stripe ; une reconnexion abandonnée rend au compte son état d'avant, et PILIQI le débranche chez Stripe, sauf si cet état est « coupé », qui garde sa date de coupure ; le contrôle de l'unicité ne lit que l'identifiant du compte (voir « Lectures permises hors portée ») (décision de Claude, option recommandée, 19/12/2026, S258) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**11. Ce que PILIQI garde : plus aucun secret d'une société**
- Ancienne ligne : `  - La clé restreinte et le secret des notifications se gardent chiffrés,` (l. 26)
- Texte nouveau :
> - PILIQI ne garde d'un compte connecté que son identifiant chez Stripe (`acct_…`), son état, le nom lu, la confirmation et leurs dates, jamais une clé, un jeton ni un secret propre à la société ; la réponse de Stripe à l'échange du code, avec ses jetons dépréciés (`access_token`, `refresh_token`, clé publiable), ne s'écrit ni en base, ni dans un journal, ni dans le journal des interfaces. Les clés de la plateforme, son identifiant OAuth (`client_id`) et le secret de signature des notifications sont des secrets de l'éditeur, dans la configuration de production, jamais en base, dans le dépôt ni dans un journal (voir « Administration de l'éditeur », « Compte Stripe de la plateforme ») ; aucun écran d'une société n'a de geste sur un secret (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**12. Les états, chacun lu chez Stripe**
- Ancienne ligne : `  - États : en attente de vérification chez le prestataire, branché, à reconnecter (accès retiré ou expiré chez lui),` (l. 27)
- Texte nouveau :
> - États, chacun lu chez Stripe :
>   - « à confirmer » : au retour de Stripe, en attente de la case ;
>   - « à compléter chez Stripe » : `details_submitted` ou `charges_enabled` faux, lu à la connexion puis par `account.updated` ;
>   - « connecté » : `charges_enabled` vrai ;
>   - « à reconnecter » : `account.application.deauthorized`, quand la société retire l'accès chez Stripe ou que son compte se ferme ;
>   - « en erreur » : Stripe refuse les appels sur ce compte, constaté à l'appel et par une tâche quotidienne ;
>   - « coupé » et « débranché » : voir ci-dessous ;
>   - « abandonné » : voir ci-dessus.
>
>   Seul un compte connecté ouvre un lien ou un passage. « À compléter », « à reconnecter » et « en erreur » vont à l'« À faire » du propriétaire, « à reconnecter » aussi par e-mail. Une panne du point d'arrivée des notifications est un incident de l'éditeur, qui en alerte ses administrateurs, jamais un état du compte d'une société (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**13. Couper le compte** (suit Q3 a)
- Ancienne ligne : `  - « Couper le compte » (propriétaire, double authentification) ferme ses liens ouverts (« Fermé »)` (l. 28)
- Texte nouveau :
> - « Couper le compte » (propriétaire, double authentification) ferme ses liens ouverts (« Fermé ») et n'ouvre plus aucun passage : couper le compte de la société ferme les liens ouverts des établissements qui s'en servent, couper le compte d'un établissement ses seuls liens. La fermeture ou la cession d'un établissement, à sa date, ferme ses liens et coupe le compte propre à cet établissement, jamais celui de la société ; la société qui reprend l'établissement connecte son propre compte. Un compte coupé reste connecté chez Stripe quinze mois, pour que les contestations, les remboursements et les versements de ses paiements passés arrivent encore (code monétaire et financier, L. 133-24 ; CNIL, délibération n° 2018-303, art. 4.2). À leur terme, PILIQI le débranche chez Stripe (`/oauth/deauthorize`) ; il passe « débranché » et sa ligne reste (décision de Claude, option recommandée, 19/12/2026, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**14. Un compte débranché chez Stripe** (ligne nouvelle, après la précédente)
> - Un compte que la société débranche chez Stripe, ou que Stripe ferme, ne reçoit plus rien : il passe « à reconnecter », ou « débranché » s'il était coupé. L'« À faire » du propriétaire dit : « Votre compte Stripe n'est plus connecté à PILIQI : les contestations et les remboursements de ses paiements n'arriveront plus. Reconnectez-le, ou notez-les vous-même. ». Sur un paiement en ligne de ce compte, « Contre-passer » se montre alors au propriétaire et au responsable, motif « Paiement en ligne contesté ». Cette contre-passation à la main reste sans vendeur, hors de toute caisse personnelle, en mode « Paiement en ligne », son auteur inscrit au journal d'audit. À la reconnexion du même compte, PILIQI relit chez Stripe les événements manqués que Stripe garde encore ; un paiement en ligne n'a qu'une contre-passation, faite à la main ou par PILIQI : un événement d'un paiement déjà contre-passé n'écrit rien de plus et se signale dans l'« À faire » (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**15. Les doublons de notifications**
- Ancienne ligne : `  - Une notification est protégée par l'identifiant de son événement, unique pour son compte Stripe` (l. 30)
- Texte nouveau :
> - Une notification est protégée par l'identifiant de son événement, unique pour son compte Stripe (`compte_paiement_en_ligne`, `evenement`) ; chaque écriture qu'elle fait est en plus unique, dans l'établissement, par l'objet de Stripe qu'elle traite et le type de l'événement, car Stripe peut envoyer deux événements pour un même objet (voir « Paiements et avoirs, demandes répétées ») (décision de Claude, option recommandée, 19/12/2026, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**16. Le journal d'audit**
- Ancienne ligne : `  - Branchement, coupure, changement de secret, création et retrait d'un lien s'inscrivent au journal d'audit de la société ;` (l. 31)
- Texte nouveau :
> - Connexion, confirmation, abandon, coupure, débranchement chez Stripe (par la société, par Stripe ou par PILIQI au terme des quinze mois), reconnexion, création et retrait d'un lien s'inscrivent au journal d'audit de la société ; la connexion, la coupure et le débranchement envoient une alerte de sécurité au propriétaire (voir « Connexion et sécurité des comptes ») (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**17. Les événements reçus** (ligne nouvelle, après la précédente)
> - Le point d'arrivée de la plateforme reçoit, des comptes connectés, ces événements :
>   - `checkout.session.completed`, `checkout.session.expired` ;
>   - `charge.refunded`, `refund.failed` ;
>   - `charge.dispute.created`, `charge.dispute.funds_withdrawn`, `charge.dispute.funds_reinstated`, `charge.dispute.closed` ;
>   - `payout.paid`, `payout.failed` ;
>   - `account.updated`, `account.application.deauthorized`.
>
>   Un remboursement en échec (`refund.failed`) retire la note préparée qui n'est pas encore faite ; si la note est déjà faite, l'« À faire » de qui peut noter un remboursement le dit (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**18. « Contre-passer »**
- Ancienne ligne : `  - Sur une ligne « Paiement en ligne », « Contre-passer » ne se montre pas : sa contre-passation n'est faite que par PILIQI.` (l. 46)
- Texte nouveau :
> - Sur une ligne « Paiement en ligne », « Contre-passer » ne se montre pas : sa contre-passation n'est faite que par PILIQI, sauf pour un paiement d'un compte débranché chez Stripe (ci-dessus, « Le compte Stripe ») (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**19. La carte seule, techniquement**
- Ancienne ligne : `  - La page de Stripe ne propose que la carte bancaire (Apple Pay et Google Pay compris), jamais le prélèvement SEPA,` (l. 40)
- Texte nouveau :
> - La page de Stripe ne propose que la carte bancaire (Apple Pay et Google Pay compris), jamais le prélèvement SEPA, le paiement depuis la banque ni PayPal : la session de paiement n'autorise que `card` (`allowed_payment_method_types`) et cache Link (`wallet_options.link.display` à `never`) (décision de Claude, option recommandée, 13/12/2026 ; QP2, décision de Claude, option recommandée, 15/12/2026) (décision de Claude, option recommandée, 19/12/2026, S248) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**20. La réception d'une notification**
- Ancienne ligne : `  - Une notification se reçoit à l'adresse propre du compte, sa signature vérifiée avant toute autre lecture,` (l. 42)
- Texte nouveau :
> - Une notification se reçoit à la seule adresse de la plateforme (`/stripe/notifications`), dans cet ordre :
>   - sa signature est vérifiée par le secret de la plateforme, sur le corps brut, avant toute autre lecture ;
>   - son mode (`livemode`) est comparé à celui du site ;
>   - son compte (`account`) est cherché parmi les comptes encore connectés chez Stripe, sur l'unicité de leur identifiant : « à confirmer », « à compléter », connecté, « en erreur », et coupé pendant ses quinze mois (voir « Développement », « Paiement en ligne »).
>
>   Une notification d'un compte hors de cet ensemble (inconnu, « à reconnecter », « abandonné » ou « débranché »), ou d'un autre mode, reçoit une réponse 2xx et ne se garde pas. Les autres se rangent dans la société de leur compte et se traitent en tâche de fond. Rejouée, une notification ne fait rien de plus. Elle se garde réduite (type, références, montant, état, dates), jamais son corps : dix ans quand elle a fait ou changé un paiement, un an sinon (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**21. Pendant la suspension**
- Ancienne ligne : `  - Pendant la suspension, « Couper le compte » et « Changer le secret des notifications » restent permis` (l. 53)
- Texte nouveau :
> - Pendant la suspension, « Couper le compte » reste permis (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S250) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**22. Le vocabulaire** (ligne nouvelle, à la fin de « Décisions de l'éditeur »)
> - Vocabulaire : les écrans disent « connecter » le compte Stripe ; « brancher », dans les autres règles, veut dire « connecter » (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**23. Les tests** (ligne nouvelle, à la fin de « Décisions de l'éditeur »)
> - Tests du compte Stripe (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur). Stripe est simulé dans la CI, qui ne l'appelle jamais. Chaque cas a son test :
>   - connexion : acceptée ou refusée chez Stripe ; `state` faux, expiré, déjà servi, d'une autre session, d'une autre société ou d'un autre établissement ; code refusé ou échangé deux fois ;
>   - compte refusé : déjà connecté pour une autre société (même message, rien sur elle, aucun débranchement), contrôlé par une autre plateforme, en mode test ;
>   - nom lu : différent ou absent ;
>   - confirmation : faite, abandonnée, délai de trente minutes passé ;
>   - droits : propriétaire seul, double authentification, poste reconnu refusé ;
>   - notification : signature fausse ou trop ancienne ; autre mode ; compte inconnu, débranché ou coupé ; en double ; en désordre ; deux événements pour un même objet ;
>   - débranchement chez Stripe et reconnexion ; coupure, puis débranchement au terme ;
>   - isolation de chaque lecture et de chaque écriture : sociétés, établissements, compte de la société et compte d'un établissement ;
>   - concurrence (groupe `concurrence`) : deux retours du même `state`, deux sociétés qui connectent le même compte, deux notifications du même événement ;
>   - chaque geste de chaque écran en navigateur, sous Chromium, dont l'aller vers Stripe et le retour, simulés.

**24. Lecture hors portée : la réception des notifications** (section « Lectures permises hors portée »)
- Ancienne ligne : `- La réception des notifications d'un compte Stripe, à son adresse propre :` (l. 62)
- Texte nouveau :
> - La réception des notifications de Stripe, à la seule adresse de la plateforme :
>   - la signature est vérifiée par le secret de la plateforme avant toute autre lecture ;
>   - puis, dans tout le logiciel, la seule ligne du compte connecté que nomme `account`, lue sur l'unicité de son identifiant (société, établissement pour le compte propre d'un établissement, état) ;
>   - puis le seul passage ou paiement que nomme la notification, par sa référence, dans cette société et, pour le compte propre d'un établissement, dans cet établissement ;
>   - le travail se fait depuis le contexte de son établissement.
>
>   Un objet qui n'est pas de cette société, ou pas de cet établissement pour le compte propre d'un établissement, est ignoré, sans réponse qui le dise (décision de Claude du 13/12/2026 ; QP1, décision de Claude, option recommandée, 15/12/2026) (décision de Claude, option recommandée, 19/12/2026, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**25. Lecture hors portée : le retour de Stripe** (ligne nouvelle, après la précédente)
> - La connexion d'un compte Stripe, au retour de Stripe : d'abord la connexion en cours que désigne l'uuid public du `state`, dans la société active, son secret comparé à l'empreinte. Puis, dans tout le logiciel, sur la seule colonne de l'identifiant Stripe des comptes encore connectés, le fait que ce compte sert déjà. PILIQI n'en tire que le refus de « Le compte Stripe », jamais la société ni l'établissement de l'autre ligne (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**26. Les tâches planifiées**
- Ancienne ligne : `- Les tâches planifiées (liens qui expirent, état des comptes, fin de la lecture des notifications d'un compte coupé, effacements),` (l. 64)
- Texte nouveau :
> - Les tâches planifiées (liens qui expirent, connexions en cours et comptes « à confirmer » expirés, état des comptes, débranchement chez Stripe d'un compte coupé au terme de ses quinze mois, effacements), qui lisent dans tout le logiciel l'identifiant, la société et l'établissement des lignes dues, puis travaillent depuis le contexte de chaque société, filtrées par elle et par l'établissement (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**27. La violation de données**
- Ancienne ligne : `- Pour l'éditeur, dans sa procédure d'une violation de données, les comptes de paiement en ligne de la seule société touchée` (l. 65)
- Texte nouveau :
> - Pour l'éditeur, dans sa procédure d'une violation de données qui touche une clé de la plateforme Stripe ou le secret de ses notifications : la liste des sociétés qui ont un compte connecté (uuid, SIREN), pour envoyer l'avis à chacune, une société à la fois, sans aucune autre donnée de leurs comptes (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

Les autres lignes de ce fichier restent telles quelles, dont :
- l. 29, qui interdit l'identifiant Stripe sur un écran d'un établissement ;
- l. 66, « jamais leurs secrets », qui reste juste.

### b.2 `developpement.md`

**1. La table des comptes et ses unicités** (remplace la Q1 du compte rendu B ; suit Q3 a et Q4 a)
- Ancienne ligne : ``    - `comptes_paiement_en_ligne` est une table de la société (`BelongsToSociete`) : `` (l. 106)
- Texte nouveau :
> - `comptes_paiement_en_ligne` est une table de la société (`BelongsToSociete`) : un compte par ligne, son `etablissement_id` vide pour le compte de la société, rempli pour le compte propre d'un établissement, visé par (societe_id, etablissement_id). Elle garde l'identifiant Stripe (`acct_…`), l'état, le nom lu, la confirmation et leurs dates, jamais un secret. Unicités :
>   - l'identifiant Stripe est unique dans tout le logiciel parmi les comptes encore connectés chez Stripe (« à confirmer », « à compléter », connecté, « en erreur », et coupé pendant ses quinze mois), unicité voulue (voir « Isolation », « Unicités voulues dans tout le logiciel ») ;
>   - unicité partielle (societe_id) du seul compte de la société qui n'est ni coupé, ni débranché, ni abandonné ;
>   - unicité partielle (societe_id, etablissement_id) du seul compte d'un établissement dans le même cas.
>
>   La reconnexion du même compte dans la même société reprend sa ligne ; un autre compte fait une ligne nouvelle. `app:verifier-isolation` contrôle la table (décision de Claude, option recommandée, 19/12/2026, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**2. La table des connexions en cours** (ligne nouvelle, après la précédente)
> - `connexions_stripe_en_cours` est une table de la société (`BelongsToSociete`) : une connexion par ligne, avec son uuid public, l'empreinte de son secret, le compte visé (`etablissement_id` vide ou rempli, visé par (societe_id, etablissement_id)), le propriétaire, l'empreinte de sa session, l'instant d'expiration et l'instant d'usage. Ni le secret ni son empreinte ne portent d'unicité. Une ligne s'efface un jour après son expiration ou son usage. `app:verifier-isolation` la contrôle (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**3. Les index partiels**
- Ancienne ligne : ``    - les versements à affecter sur un index partiel (societe_id, verse_le) de `versements_prestataire` sans opération de banque ; `` (l. 109)
- Texte nouveau :
> - les versements à affecter sur un index partiel (societe_id, verse_le) de `versements_prestataire` sans opération de banque ; les remboursements à noter sur un index partiel (etablissement_id, signale_le) de `remboursements_signales` non notés ; les contestations de l'« À faire » sur un index partiel (etablissement_id, conteste_le) ; les comptes à compléter, à reconnecter, en erreur ou débranchés chez Stripe sur un index partiel (societe_id) de `comptes_paiement_en_ligne` ; les comptes « à confirmer » expirés sur un index partiel (confirmer_avant) ; les comptes coupés à débrancher sur un index partiel (coupe_le) des seuls comptes coupés encore connectés ; les connexions en cours à effacer sur (expire_le) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur) ;

**4. Le traitement d'une notification**
- Ancienne ligne : `    - une notification se reçoit, se vérifie et se range sans attendre,` (l. 110)
- Texte nouveau :
> - une notification se reçoit à la seule adresse de la plateforme, se vérifie et se range sans attendre : son compte se trouve sur l'unicité de son identifiant Stripe, puis elle se traite en tâche de fond, depuis le contexte de sa société, filtrée par elle, puis par l'établissement du passage ou du paiement qu'elle nomme, après quoi l'écriture de son paiement ne dépend jamais d'un appel au prestataire ; les liens qui expirent sur un index partiel (expire_le) des seuls liens ouverts ; les notifications du journal des interfaces sur (societe_id, interface, survenu_le), effacées par paquets (décision de Claude, option recommandée, 19/12/2026, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**5. La violation de données**
- Ancienne ligne : `  - Elle passe aussi « à reconnecter » les comptes de paiement en ligne de chaque société touchée,` (l. 139)
- Texte nouveau :
> - Quand elle touche une clé de la plateforme Stripe ou le secret de ses notifications, l'éditeur les change aussitôt chez Stripe et dans la configuration, l'inscrit à son registre des violations et envoie l'avis à chaque société qui a un compte connecté ; la société n'a rien à changer (voir « Administration de l'éditeur », « Compte Stripe de la plateforme ») (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.3 `isolation-et-lectures.md` et le protocole de rigueur (suit Q4 a ; seulement si l'éditeur l'accepte)

**1. La liste des unicités voulues**
- Ancienne ligne : `- Les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire) ne se révèlent à un tiers` (l. 91)
- Texte nouveau :
> - Les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire, identifiant d'un compte Stripe encore connecté à PILIQI) ne se révèlent à un tiers par aucun écran ni aucun message, hors les cinq exceptions suivantes :

**2. La cinquième exception** (ligne nouvelle, après la quatrième, « À la déclaration de l'expert-comptable… »)
> - Le refus de connecter un compte Stripe déjà connecté pour une autre société, par le message unique de « Intégrations et paiement en ligne », le même que pour tout compte que Stripe refuse, qui ne dit rien d'autre (décision de l'éditeur à venir, Q4) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**3. Le protocole de rigueur** (`CLAUDE.md`, point 2, puce « Règles `unique`/`exists` » ; modification de l'éditeur seul, que Claude ne fait pas)
- Ajouter « identifiant d'un compte Stripe encore connecté » à la liste entre parenthèses.

### b.4 `ecrans.md`

**1. La règle `form-action`**
- Ancienne ligne : ``  - Aucun formulaire ne part vers un autre site, et aucune page n'élargit `form-action` dans sa politique de contenu, `` (l. 56)
- Texte nouveau :
> - Aucun formulaire ne part vers un autre site, et aucune page n'élargit `form-action` dans sa politique de contenu, sauf la page qui en a besoin pour un service extérieur que l'éditeur a accepté (`outillage.md`), inscrit ici un par un : SUPER PDP (l'origine de sa page d'autorisation, relevée dans sa documentation au lot qui code la connexion, jamais devinée), sur la seule page qui la connecte, où `form-action` vaut `'self'` et ce site ; partout ailleurs, `'self'`. Stripe n'y est pas. Pour connecter un compte, la double authentification et le jeton partent à PILIQI (`'self'`) ; le navigateur va ensuite à la page d'autorisation de Stripe par une simple navigation (lien, ou redirection de Livewire, un GET), jamais par un formulaire ni par la réponse d'un formulaire ; le retour de Stripe est un GET vers PILIQI. Le passage au paiement n'est pas un formulaire : la page du lien porte un lien « Payer » vers `/payer/<uuid public>.<secret>/passage`, qui reprend un passage encore ouvert ou en crée un, puis redirige (303) vers la page de Stripe ; ce lien n'écrit qu'un passage, rejoué sans effet tant qu'il est ouvert. Chaque redirection a son test en navigateur, sous Chromium (décision de Claude, option recommandée, 19/12/2026, S243, S257, question posée à l'éditeur).

**2. La politique de contenu** (l. 58, qui commence par ``      - politique de contenu : `default-src 'self'` ``)
- Inchangée si Q2 a.
- Si Q2 b, elle s'élargit sur la seule page publique du lien, aux origines de Stripe que dit sa documentation, relevées au lot et jamais devinées.

### b.5 `connexion-et-securite.md`

**1. La double authentification**
- Ancienne ligne : `    - Elle est aussi exigée, code redemandé même sur un appareil de confiance, pour brancher, reconnecter ou couper le compte Stripe` (l. 43)
- Texte nouveau :
> - Elle est aussi exigée, code redemandé même sur un appareil de confiance, pour connecter, reconnecter ou couper le compte Stripe de la société et celui d'un établissement, jamais depuis un poste reconnu (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**2. L'alerte de sécurité**
- Ancienne ligne : `    - L'alerte part aussi au propriétaire quand le compte Stripe de la société ou celui d'un établissement est branché ou coupé,` (l. 51)
- Texte nouveau :
> - L'alerte part aussi au propriétaire quand le compte Stripe de la société ou celui d'un établissement est connecté, coupé ou débranché chez Stripe, avec le nom lu chez Stripe (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**3. Le témoin de session** (ligne nouvelle, à la section des sessions)
> - Le témoin de session est `SameSite=Lax`, pour que le retour de Stripe, qui vient d'un autre site, trouve le propriétaire connecté ; ce retour n'écrit rien sans son `state` lié à la session (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.6 `comptes-et-equipe.md`

- Ancienne ligne : `    - Lui sont aussi réservés, avec la double authentification, le branchement, la reconnexion et la coupure du compte Stripe` (l. 99)
- Texte nouveau :
> - Lui sont aussi réservés, avec la double authentification, la connexion, la reconnexion et la coupure du compte Stripe de la société et de celui d'un établissement, dans « Intégrations » de l'espace de la société : ni un administrateur ni un responsable ne les font ; les liens de paiement se créent et se retirent par les comptes autorisés à encaisser dans l'établissement (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée, 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.7 `demandes-repetees.md`

- Ancienne ligne : `  - Paiement en ligne (voir « Intégrations et paiement en ligne ») : portent aussi chacun leur jeton unique,` (l. 31)
- Texte nouveau :
> - Paiement en ligne (voir « Intégrations et paiement en ligne ») : portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : connecter, confirmer, reconnecter et couper le compte Stripe de la société ou celui d'un établissement, créer un lien, « Nouveau lien » et retirer un lien, contre-passer à la main un paiement en ligne d'un compte débranché chez Stripe ; le retour de Stripe est protégé par son `state`, à usage unique ; un lien créé avec l'envoi d'une facture ou d'une relance l'est sous le jeton de cet envoi ; la note d'un remboursement signalé par le prestataire porte le jeton du remboursement, et l'affectation d'un versement du prestataire celui de l'affectation d'une opération de banque ; une notification est protégée par l'identifiant de son événement, unique pour son compte Stripe, chaque écriture qu'elle fait par l'objet de Stripe et le type de l'événement, et un passage par l'unicité d'un passage ouvert ou en attente par facture (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.8 `caisse-et-clotures.md` (liste fermée des effacements)

- Ancienne ligne : `      - les notifications de Stripe qui n'ont fait ni changé aucun paiement, un an après leur réception, et les secrets d'un compte Stripe coupé,` (l. 143)
- Texte nouveau :
> - les notifications de Stripe qui n'ont fait ni changé aucun paiement, un an après leur réception, et les connexions en cours à Stripe, un jour après leur expiration ou leur usage (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur) ;

### b.9 `donnees-personnelles.md` (sous-traitants et violation)

**1. Stripe, destinataire et non sous-traitant**
- Ancienne ligne : `  - Stripe, prestataire du paiement d'une facture par un lien, est, comme la plateforme agréée, un destinataire` (l. 39)
- Texte nouveau :
> - Stripe, prestataire du paiement d'une facture par un lien, est, comme la plateforme agréée, un destinataire que la société choisit sous son propre contrat, responsable de ses traitements, jamais un sous-traitant de PILIQI ni sur leur liste ; le compte Stripe de plateforme de l'éditeur ne sert qu'à connecter le compte de la société et à y agir pour elle ; la politique de confidentialité le dit (voir « Intégrations et paiement en ligne ») (RGPD, art. 4, 7° à 9°, et 28). Avant la mise en production, l'éditeur relit l'avenant de protection des données de Stripe Connect ; s'il fait de Stripe un sous-traitant de PILIQI, la question revient à l'éditeur (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**2. L'avis en cas de violation**
- Ancienne ligne : `  - L'avis dit aussi les comptes Stripe de la société passés « à reconnecter » par la procédure,` (l. 42)
- Texte nouveau :
> - L'avis part aussi à chaque société qui a un compte Stripe connecté quand la violation touche une clé de la plateforme Stripe ou le secret de ses notifications ; il dit que l'éditeur les a changés et que la société n'a rien à faire (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.10 `emails-audit-fichiers.md`

**L'échange du code dans le journal des interfaces** (ligne nouvelle, après la ligne `    - Une notification de Stripe s'y garde réduite` (l. 46))
> - L'échange du code de connexion de Stripe ne s'y garde que réduit (date, compte visé, identifiant Stripe obtenu, résultat), jamais sa réponse ni ses jetons ; une notification d'un compte inconnu ne s'y garde pas (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.11 `tableau-de-bord.md`

- Ancienne ligne : `  - L'« À faire » reçoit aussi les entrées du paiement d'une facture par un lien Stripe :` (l. 58)
- Texte nouveau :
> - L'« À faire » reçoit aussi les entrées du paiement d'une facture par un lien Stripe : contestation, trop-perçu, remboursement à noter ou en échec, compte à compléter chez Stripe, à reconnecter, en erreur ou débranché, versements à affecter, chacune pour qui « Intégrations et paiement en ligne » la nomme, dans l'établissement ou dans l'espace de la société (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S251) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.12 `outillage.md`

**1. OAuth : PILIQI client de Stripe, pas fournisseur**
- Ancienne ligne : `    - chaque service extérieur du cahier se soumet à l'éditeur, un par un, avant le début du code ;` (l. 28)
- Texte nouveau :
> - chaque service extérieur du cahier se soumet à l'éditeur, un par un, avant le début du code ; leur état se lit ici : acceptés, SUPER PDP (plateforme agréée) et Stripe (paiement d'une facture par un lien, par Stripe Connect, voir « Intégrations et paiement en ligne ») ; refusés, l'API publique, ses webhooks et OAuth 2.0 (PILIQI n'offre aucun OAuth ; il n'est que client de celui de Stripe pour connecter le compte d'une société), les connecteurs vers d'autres outils et la lecture automatique des pièces (OCR), qui restent hors de PILIQI, leurs écrans sortis de la maquette (décision de l'éditeur du 15/12/2026) ; ouverts, la signature électronique eIDAS, l'agrégateur bancaire, la réception d'e-mails, les plateformes agréées autres que SUPER PDP, l'authentification unique (SSO), les outils de l'éditeur (Q25.7, ci-dessous), le prestataire d'encaissement de l'éditeur (Q24.4) et la plateforme agréée de ses propres factures (Q24.5) (voir « Abonnements ») ; un service ouvert reste hors de PILIQI, simulé seulement dans la maquette ; le site de chaque service accepté s'inscrit dans la règle des formulaires (`ecrans.md`) (décision de Claude, option recommandée, 19/12/2026, S250, S255) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**2. La version d'API et le paquet** (ligne nouvelle, sous la précédente)
> - Stripe : la version d'API est fixée dans la configuration, `2026-09-30.endive` au moins, et relue sur docs.stripe.com au lot qui code le paiement en ligne ; Stripe est simulé dans la CI, qui ne l'appelle jamais (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

La bibliothèque PHP de Stripe, si le lot la prend, s'inscrit dans la liste des paquets selon sa règle.

### b.13 `api-et-webhooks.md`

- Ancienne ligne : `- L'API publique, ses webhooks et OAuth 2.0 ne se font pas (décision de l'éditeur du 15/12/2026) :` (l. 16)
- Texte nouveau :
> - L'API publique, ses webhooks et OAuth 2.0 ne se font pas (décision de l'éditeur du 15/12/2026) : aucune route `/api`, aucun jeton, aucune adresse de webhook, aucun écran ni aucune entrée de menu « API et webhooks », aucune ligne de journal ni de conservation propre à l'API, et rien dans la démonstration. Une écriture de PILIQI vient toujours d'un écran, de SUPER PDP, d'une notification de Stripe, du livre de police ou d'une tâche de PILIQI. Le retour de l'OAuth de Stripe et l'adresse des notifications de Stripe ne sont ni une API ni un webhook de PILIQI : PILIQI y est client de Stripe (voir « Intégrations et paiement en ligne »). Si l'éditeur revient sur sa décision, ce fichier se réécrit depuis l'étude de la partie 22 (décision de Claude, option recommandée, 19/12/2026, S250) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.14 `administration-de-l-editeur.md`

**Une section nouvelle**, après « - Sécurité de l'espace (décision de Claude du 13/12/2026) » et ses sous-lignes ; Q5 a :
> - Compte Stripe de la plateforme (décision de l'éditeur du 19/12/2026, S257 ; détail : décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur) :
>   - L'éditeur a un compte Stripe de plateforme, à son nom, qui ne reçoit aucun paiement d'une société et ne sert qu'à connecter leurs comptes et à y agir pour elles.
>   - Seuls les administrateurs de l'éditeur y entrent, chacun avec son propre compte chez Stripe et sa double authentification par clé de sécurité, jamais un compte partagé ; chaque changement de ses réglages s'inscrit au journal de l'éditeur.
>   - Son tableau de bord ne sert qu'aux réglages de la plateforme : OAuth et adresse de retour, point d'arrivée des notifications, clés, profil de la plateforme. Il ne sert jamais à ouvrir un compte connecté ni à lire ses paiements : l'éditeur ne lit les données d'une société que par une ouverture, dans PILIQI.
>   - Clés : une clé restreinte par usage, limitée aux adresses IP des serveurs de production, changée chaque année et à tout soupçon. La première sert à l'échange des codes (« Connect OAuth » en écriture) et au débranchement, avec les droits que la documentation de Stripe exige pour lui, relevés au lot. La seconde sert aux paiements sur les comptes connectés : sessions de paiement en écriture ; paiements, remboursements, contestations, soldes, versements, comptes et événements en lecture. La clé secrète entière ne sert pas dans PILIQI.
>   - Le secret de signature des notifications se change chaque année et à tout soupçon ; PILIQI accepte l'ancien au plus vingt-quatre heures, et ce délai se règle aussi chez Stripe.
>   - Une violation qui touche une de ces clés ou ce secret suit « Développement », « Violation de données ».

**Lecture hors portée** (ligne nouvelle, à la section « Lectures permises hors portée »)
> - Dans la procédure d'une violation qui touche une clé de la plateforme Stripe ou le secret de ses notifications, la liste des sociétés qui ont un compte Stripe connecté (uuid, SIREN), pour l'avis, une société à la fois (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

### b.15 Fichiers sans changement

- `paiements-et-avoirs.md` : l. 34 et 38 disent « branché », qui veut dire « connecté » (b.1, ligne 22) ; ses l. 35 et 55 changent (b.16).
- `abonnements-formules.md` : l. 23.
- `isolation-et-lectures.md` : l. 78.
- `comptabilite-cloture-banque-et-tresorerie.md` : l. 37.
- `emails-audit-fichiers.md` : l. 46.
- `ecrans.md` : l. 96.
- `nouveau/CLAUDE.md` : la ligne du tableau.
- `lois-a-relire.md` : y ajouter, par l'agent qui tient ce fichier, les conditions Stripe Connect (France 9.1 ; Infrastructure 3.3, 3.4 et 4.2), à relire avant la mise en production.

### b.16 La contre-passation à la main d'un paiement en ligne (suite de b.1, lignes 14 et 18)

**1. `paiements-et-avoirs.md`, la contestation**
- Ancienne ligne : `    - La contestation d'un paiement en ligne par la banque du client s'enregistre comme une contre-passation de ce paiement,` (l. 35)
- Texte nouveau :
> - La contestation d'un paiement en ligne par la banque du client s'enregistre comme une contre-passation de ce paiement, faite par PILIQI quand le prestataire retire la somme, ou, pour un compte débranché chez Stripe, par le propriétaire ou le responsable (voir « Intégrations et paiement en ligne »), et la facture redevient due ; un litige gagné par l'établissement s'enregistre comme un nouveau paiement (décision de Claude, confirmée le 09/12/2026) ; une facture payée en ligne puis corrigée donne un avoir, laissé en crédit ou remboursé au choix du vendeur (voir « Retours et remboursements ») ; PILIQI ne déclenche jamais de remboursement chez le prestataire : l'établissement le fait chez lui, puis le note (décision de l'éditeur du 12/12/2026) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**2. `paiements-et-avoirs.md`, le motif**
- Ancienne ligne : `    - Une contre-passation saisie par un compte porte un motif, choisi dans une liste :` (l. 55)
- Texte nouveau :
> - Une contre-passation saisie par un compte porte un motif, choisi dans une liste : « Chèque impayé », « Paiement par carte contesté », « Virement rejeté », « Erreur de saisie » ou « Autre », qui exige un texte ; le motif fait partie de son contenu, s'imprime sur son reçu de paiement et s'inscrit au journal d'audit. Celle d'un paiement en ligne, faite par PILIQI, ou à la main pour un compte débranché chez Stripe, avec le seul motif « Paiement en ligne contesté », garde sa règle (voir « Paiement en ligne ») (décision de Claude du 10/12/2026) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**3. `caisse-et-clotures.md`, hors de toute caisse personnelle**
- Ancienne ligne : `    - Un paiement en ligne et sa contre-passation, enregistrés par PILIQI sans vendeur,` (l. 44)
- Texte nouveau :
> - Un paiement en ligne et sa contre-passation, enregistrés sans vendeur, par PILIQI ou, pour un compte débranché chez Stripe, à la main, n'entrent dans aucune caisse personnelle : seulement dans la clôture du jour de l'établissement, dans le mode « Paiement en ligne » (voir « Paiements et avoirs, demandes répétées », « Paiement en ligne » ; décision de Claude) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur).

**4. `developpement.md`, les totaux et l'unicité**
- Ancienne ligne : ``    - les paiements en ligne et leurs contre-passations entrent dans `totaux_encaissements_jour`, `` (l. 105)
- Texte nouveau :
> - les paiements en ligne et leurs contre-passations entrent dans `totaux_encaissements_jour`, mode « Paiement en ligne », vendeur vide, écrits par l'action de paiement et celle de la contre-passation, faite par PILIQI ou à la main ; un paiement en ligne n'a qu'une contre-passation, par une unicité partielle (etablissement_id, paiement_id) de ses contre-passations (décision de Claude, option recommandée, 19/12/2026, S252) (décision de Claude, option recommandée, 19/12/2026, S257, question posée à l'éditeur) ;

**5. `demandes-repetees.md`** : le geste à la main a son jeton ; il est déjà dans le texte nouveau de b.7.

---

## c) Les questions à l'éditeur

Chaque question a une option a, recommandée, avec laquelle la section b) est écrite.

**Q1 (S257-1). Comment la société connecte ou crée son compte Stripe ?**
- **a (recommandée)** : un seul bouton, « Connecter votre compte Stripe ». Il mène à la page de Stripe, où la société choisit le compte qu'elle a déjà ou en crée un (F2). PILIQI ne crée aucun compte.
  - Le compte reste entièrement celui de la société. PILIQI le débranche quand il le faut (F7). PILIQI n'a pas à passer par les jetons de compte qu'impose la France (F9).
  - Le risque : Stripe déconseille cette voie aux nouvelles plateformes, sans l'interdire (F1). S'il la fermait un jour, PILIQI passerait à b.
- **b** : le même bouton pour un compte qui existe, plus un bouton « Créer un compte Stripe », où PILIQI crée le compte et envoie la société finir chez Stripe (Account Link, F10).
  - Le compte créé est contrôlé par PILIQI et ne se débranche pas (F7, F11, N3).
  - Pour préremplir quoi que ce soit, PILIQI passe par des jetons de compte (F9).
- **c** : Accounts v2 seul, la voie que Stripe recommande (F8). Une société qui a déjà un compte Stripe doit en ouvrir un autre, car l'OAuth n'existe qu'en v1. Les défauts de b s'ajoutent.

**Q2 (S257-2). La clause « France » des conditions Connect sur stripe.js (F22) : comment la respecter ?**
- Cette clause oblige la plateforme à charger stripe.js sur les pages où le client paie. Elle contredit deux règles : « Aucune page de PILIQI ne charge un script… du prestataire » et la politique de contenu (`script-src 'self'`).
- **a (recommandée)** : ne charger aucun script. L'éditeur demande à Stripe, par écrit, si la page de paiement hébergée par Stripe, vers laquelle PILIQI envoie le client, suffit. Le lot du paiement en ligne attend cette réponse. Si Stripe dit non, la question revient.
- **b** : charger stripe.js (`https://js.stripe.com/v3/`) sur la seule page publique du lien. La politique de contenu s'élargit sur cette page aux origines de Stripe, relevées au lot. Cela ajoute un script d'un autre site sur une page publique.

**Q3 (S257-3). « Couper le compte » : débrancher aussitôt chez Stripe, ou plus tard ?**
- Une fois le compte débranché, PILIQI ne peut plus rien lire de lui (F7). Une contestation qui arrive ensuite ne se voit donc plus.
- **a (recommandée)** : « Couper » est un geste de PILIQI. Plus de lien ni de passage, mais le compte reste connecté chez Stripe quinze mois, pour recevoir les contestations, les remboursements et les versements des paiements passés. PILIQI le débranche ensuite.
- **b** : « Couper » débranche aussitôt chez Stripe. Les contestations tardives se notent à la main.
- Dans les deux cas, la société peut se débrancher elle-même chez Stripe à tout moment (F7). Il faut donc toujours un moyen de noter à la main une contestation d'un compte débranché (b.1, lignes 14 et 18).
- Q3 et Q4 se décident ensemble : avec a, un compte coupé reste dans l'unicité pendant quinze mois.

**Q4 (S257-4). Un compte Stripe connecté pour une seule société dans tout PILIQI : une nouvelle « unicité voulue dans tout le logiciel » ?**
- Avec Connect, toutes les notifications arrivent à une seule adresse. Chacune nomme seulement son compte Stripe (F18). PILIQI doit donc trouver, pour un compte, une seule ligne. La règle S258 (« l'identifiant du compte Stripe n'est unique que dans la société ») ne suffit plus.
- **a (recommandée)** : l'identifiant d'un compte Stripe est unique dans tout le logiciel, parmi les comptes encore connectés chez Stripe, coupés compris pendant leurs quinze mois.
  - Le refus a un seul message, le même que pour tout compte que Stripe refuse, sans rien dire de l'autre société.
  - La reconnexion du même compte dans la même société reprend sa ligne ; un autre compte fait une ligne nouvelle. Cela remplace la Q1 du compte rendu B.
  - Ce choix ajoute une unicité à la liste du point 2 du protocole de rigueur et à celle de `isolation-et-lectures.md`. Seul l'éditeur peut le décider.
- **b** : garder l'unicité dans la société seulement, et envoyer chaque notification à toutes les lignes de ce compte. Déconseillé : les versements, l'état du compte et son débranchement s'inscriraient dans chaque société qui a ce compte. La clé de la plateforme lirait les versements de la société A pour la société B. Une société verrait l'argent d'une autre.

**Q5 (S257-5). Le tableau de bord Stripe de la plateforme**
- Depuis son compte de plateforme, l'éditeur peut ouvrir dans Stripe chaque compte connecté et voir ses paiements, hors de toute ouverture et sans journal. Cela contredit la règle « Hors d'une ouverture, rien de l'activité d'une société ne se lit… » (`administration-de-l-editeur.md`) et le principe « l'éditeur n'accède aux données métier d'une société que par un moyen explicite et audité » (`developpement.md`, « Sécurité »).
- **a (recommandée)** : le tableau de bord ne sert qu'aux réglages de la plateforme, jamais à ouvrir un compte connecté. Seuls les administrateurs de l'éditeur y entrent, chacun avec son compte et sa double authentification (b.14).
- **b** : il peut servir pendant une ouverture ; l'opérateur note alors chaque page lue au journal de l'éditeur.

**Q6 (S257-6). Les conditions générales de PILIQI**
- Les conditions Connect demandent que les conditions de PILIQI disent ce que PILIQI lit et fait sur le compte Stripe connecté, et l'y autorisent (F23, art. 3.4).
- **a (recommandée)** : Claude écrit la clause dans le texte des conditions générales, l'éditeur la valide.
- **b** : l'éditeur la fait écrire par son conseil.

---

## d) Ce que l'éditeur fait lui-même

Ces gestes se font chez Stripe, au nom de l'entreprise de l'éditeur. Claude ne crée rien chez Stripe et n'y envoie rien.

1. **Ouvrir le compte de plateforme.** Ouvrir un compte Stripe au nom de l'entreprise de l'éditeur. Stripe demande l'identité, le Kbis et un compte bancaire.
2. **Inscrire la plateforme dans Connect.** Dans le tableau de bord, rubrique Connect : remplir le questionnaire et le profil de la plateforme (F25). Choisir que chaque société paie ses frais directement à Stripe (« Stripe gère la tarification »).
3. **Activer la connexion des comptes.** Dans les réglages Connect, activer l'OAuth et déclarer l'adresse de retour de PILIQI (Claude la donne au lot). Noter les deux identifiants de la plateforme, celui de test et celui du mode réel (F3).
4. **Créer la boîte de réception des notifications.** Créer le point d'arrivée des notifications, pour les comptes connectés, avec la liste des événements (b.1, ligne 17). Noter son secret (F18, F19).
5. **Créer les clés.** Créer les deux clés restreintes, avec les droits que Claude donne au lot, et les limiter aux adresses IP des serveurs (F20).
6. **Ranger les secrets.** Mettre ces identifiants, ces clés et ce secret dans la configuration de production. Jamais dans un e-mail, un message à Claude ou le dépôt.
7. **Demander à Stripe, par écrit, avant d'accepter ses conditions Connect**, si sa page de paiement hébergée suffit à la clause « France » 9.1 (Q2).
8. **Lire et accepter les conditions Connect** (F22, F23), une fois la réponse reçue : les accepter lie la plateforme à la clause 9.1.
9. **Faire écrire la clause de l'article 3.4** dans les conditions générales de PILIQI (Q6).
10. **Relire l'avenant de protection des données** de Stripe Connect (N6).
11. **Limiter l'accès au compte de plateforme** aux administrateurs de l'éditeur, chacun avec son propre compte et sa double authentification (Q5).

**Ce que cela coûte**, d'après https://stripe.com/fr/connect/pricing, lu le 19/12/2026 (F14) :
- Ouvrir et tenir le compte Stripe : rien n'y est facturé à la plateforme.
- Connect, avec « Stripe gère la tarification » : **0 €** (« Aucuns frais pour votre plateforme »). L'inscription des comptes et les versements sont sans frais pour la plateforme.
- Les frais de chaque paiement sont payés par la société, directement à Stripe, qui lui envoie ses factures (F12, F15).
- À ne pas choisir : l'option où la plateforme fixe elle-même les prix. Elle coûterait 2 € par compte actif et par mois, plus 0,25 % + 0,10 € par versement, et ferait de PILIQI le facturier des frais.

---

## e) Les écrans de la maquette à redessiner

Dossier : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Rien n'a été modifié.

**Constat.** Aucun écran ne fait coller une clé : la recherche de « clé restreinte » ne trouve rien. Le branchement est déjà dessiné comme un passage par Stripe : N23.6-fenetre-brancher-le-compte dit « Vous allez sur le site de Stripe pour autoriser PILIQI… » et porte le lien « Continuer vers Stripe ». Le travail est donc surtout de retirer et de renommer.

Sauf mention contraire, les écrans sont dans `images-module-23/`. Chaque écran a ses copies dans `images-module-1d/` (`images-module-23-…` et `depart-images-module-23-…`) et son fichier `depart-…`.

**1. Retirer « Changer le secret des notifications »** (bouton, texte ou entrée du journal) :
- N23.1-compte-branche, N23.1-compte-en-erreur, N23.1-compte-societe-suspendue, N23.1-compte-vue-du-responsable, N23.1-compte-poste-reconnu (texte « changer le secret ») ;
- N23.6-fenetre-couper-le-compte, N23.6-fenetre-double-authentification (son texte : « …ou changer le secret ») ;
- N23.8-compte-de-la-societe-branche, N23.8-fenetre-couper-le-compte-de-la-societe ;
- N23.9-paiement-en-ligne-compte-de-la-societe (annotation) ;
- **N23.6-fenetre-changer-le-secret : retirer toute la fenêtre** (« whsec_… », « L'ancien secret reste accepté 24 heures ») ;
- l'entrée « Secret des notifications changé » des journaux d'audit :
  - E23.11-journal-d-audit-paiement-en-ligne ;
  - `images-module-1b/depart-E1.1-journal-d-audit-*` (trois écrans) ;
  - `images-module-24/E24.11-journal-d-audit-abonnement` ;
  - `images-module-25/E25.1-journal-d-audit-*` et `depart-F25.7-journal-d-audit-filtre-origine-l-editeur` ;
  - `images-module-26/E26.6-journal-d-audit-heure-repetee` ;
  - leurs copies ;
- `images-module-23/index.html`, `images-module-23/LISEZMOI.md` et `images-module-1d/LISEZMOI-ECH-U30.md`, qui décrivent la fenêtre.

**2. Renommer « Brancher » en « Connecter votre compte Stripe »** et dire qu'on peut créer le compte chez Stripe (suit Q1 a) :
- N23.1-compte-non-branche ;
- N23.1-compte-coupe (« Brancher un compte ») ;
- N23.6-fenetre-brancher-le-compte ;
- N23.8-compte-de-la-societe-non-branche ;
- N23.8-fenetre-brancher-le-compte-de-la-societe ;
- N23.9 (« Brancher un autre compte pour cet établissement ») ;
- E23.10-menu-societe-integrations.

**3. Le SIREN ne se lit pas chez Stripe (F21)**
- Remplacer « PILIQI lit le titulaire et le SIREN » par « PILIQI lit le nom légal du compte » sur N23.6-fenetre-brancher-le-compte et N23.8-fenetre-brancher-le-compte-de-la-societe.
- Retirer le SIREN de « Titulaire lu chez Stripe SAS Mobile Express · SIREN 005 569 900 » sur :
  - N23.1-compte-branche, N23.1-compte-societe-suspendue, N23.1-compte-vue-du-responsable ;
  - les fenêtres N23.6 ;
  - N23.8-compte-de-la-societe-branche, N23.8-fenetre-couper-le-compte-de-la-societe ;
  - N23.9 ;
  - EM23.3-email-alerte-de-securite-branche, EM23.3-email-alerte-de-securite-coupe.
- Le SIREN reste seulement dans la case de confirmation, où il vient de PILIQI.

**4. Le nom lu ne bloque pas (S258)**
- N23.6-fenetre-brancher-titulaire-refuse bloque (« Rien n'est branché »), alors que S258 avertit en rouge sans bloquer.
- Elle devient la page de confirmation, avec :
  - le nom lu ;
  - l'avertissement en rouge ;
  - la case « Ce compte Stripe est celui de [dénomination], SIREN [SIREN] » ;
  - les boutons « Confirmer » et « Ce n'est pas le bon compte ».
- Cet écart existait déjà avant Connect.

**5. Les états**
- N23.1-compte-en-erreur : retirer « Les notifications de Stripe n'arrivent plus » ; « en erreur » veut dire que Stripe refuse les appels sur ce compte.
- N23.1-compte-en-attente-de-verification devient « à compléter chez Stripe ».
- N23.1-compte-a-reconnecter et EM23.2-email-compte-a-reconnecter se gardent, avec le texte de b.1, ligne 14 (« Votre compte Stripe n'est plus connecté à PILIQI… »).
- N23.1-compte-coupe, N23.1-compte-coupe-d-office et N23.6-fenetre-couper-le-compte : le texte « lus jusqu'au … » suit Q3. Avec a : « Les contestations et remboursements des paiements passés arrivent encore jusqu'au JJ/MM/AAAA. »

**6. Écrans nouveaux à dessiner**
- La page de confirmation au retour de Stripe (point 4).
- Le refus « Ce compte Stripe ne peut pas être connecté à votre société… » (b.1, ligne 9).
- L'échec du retour : « La connexion à Stripe n'a pas abouti… » (b.1, ligne 7).
- L'état « débranché » d'un compte coupé, et l'entrée de l'« À faire » d'un compte débranché chez Stripe.
- Sur la fiche d'une facture (E23.1), la ligne « Paiement en ligne » d'un compte débranché, avec « Contre-passer » (b.1, ligne 18).
- L'e-mail d'alerte « Compte Stripe débranché » (b.5, ligne 2).
- Si Q1 b : « Créer un compte Stripe » et son retour.

**7. Écart déjà présent, à signaler.** Les écrans N23.1 du panneau d'un établissement montrent « Identifiant chez Stripe acct_… » :
- N23.1-compte-branche, -en-erreur, -a-reconnecter, -en-attente-de-verification, -societe-suspendue, -vue-du-responsable ;
- les fenêtres N23.6.

Or la règle (l. 29 de `integrations-et-paiement-en-ligne.md`) interdit l'identifiant Stripe sur un écran d'un établissement. Il reste permis dans « Intégrations » de l'espace de la société (N23.5, N23.8).

**8. Inchangés**
- N23.3 (page publique du lien et page de Stripe) et N23.4 (retours du client).
- Les écrans de banque, de versements et de remboursement : E23.7, E23.8, R23.x, N23.10.
- Le site public (SP1, SP2, SP8, SP10).
