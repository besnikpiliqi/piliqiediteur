# Stripe.js sur la page publique de paiement : recherche du 19/12/2026

Pages publiques seulement. Légifrance a répondu 403 (anti-robot) : l'article 82 vient du site de la CNIL.

## 1. La clause France de Stripe

**Où elle se trouve.** Elle est dans le contrat « Stripe Services Agreement — Service Terms », partie « Stripe Connect—Platform » (« Last modified: December 14, 2026 »), section 9 « Regional Terms », rubrique « France », article 9.1. L'adresse est https://stripe.com/legal/ssa-service-terms#stripe-connect-platform. Les adresses stripe.com/legal/connect et stripe.com/fr/legal/connect renvoient toutes deux vers cette page, qui est en anglais seulement.

> « France. The following Regional Terms apply for Users in France. 9.1 Use of Stripe.js. User will load the stripe.js JavaScript library from https://js.stripe.com/v2/ or https://js.stripe.com/v3/ on all pages with which customers and donors interact when making payments to User or Connected Accounts. User must also use the stripe.js JavaScript library to tokenise Payment Method Account Details. »

**Champ et priorité.** « The Regional Terms in Section 9 (Regional Terms) of these Stripe Connect Terms apply based on User's Stripe Account Country. » ; « If there is a conflict between the Stripe Connect Terms and the Regional Terms, the Regional Terms prevail. »

**Nature.** Obligation contractuelle (« will load », « must »), à la charge de la plateforme (l'éditeur, compte Stripe français).

**Checkout.** La clause ne parle pas de Checkout, ni pour l'exempter ni pour le viser. Sa première phrase couvre la page de la facture qui porte le bouton « Payer par carte » (« pages with which customers … interact when making payments »), et peut-être les pages de retour (succès, annulation) : à trancher. Pour la seconde (tokeniser avec stripe.js), la carte est saisie chez Stripe, qui y collecte ses signaux (§5), mais aucun texte de Stripe ne dit que Checkout hébergé suffit pour le 9.1 : seule une réponse écrite de Stripe le dirait.

**Contradiction sur l'adresse du script.** Le contrat ne cite que `/v2/` et `/v3/`. La documentation, elle, recommande l'adresse versionnée (https://docs.stripe.com/sdks/stripejs-versioning) :

> « `<script src="https://js.stripe.com/endive/stripe.js"></script>` » … « Stripe.js v3 is no longer recommended for integrations, but we'll continue to support it. » … « Stripe.js v3 isn't deprecated ».

Décision pour l'éditeur : `https://js.stripe.com/v3/` suit la lettre du contrat ; sans appel à Stripe.js, la version ne change rien au fonctionnement.

## 2. CSP de Stripe.js

**Directives documentées.** Source : https://docs.stripe.com/security/guide, section « Content Security Policy ».

> « Stripe.js
> - `connect-src`, `https://api.stripe.com`, `https://maps.googleapis.com`
> - `frame-src`, `https://*.js.stripe.com`, `https://js.stripe.com`, `https://hooks.stripe.com`
> - `script-src`, `https://*.js.stripe.com`, `https://js.stripe.com`, `https://maps.googleapis.com` »
>
> « If you're using a payment method with redirect functions (for example, cards that might require 3D Secure or iDeal), include `https://hooks.stripe.com` as a `frame-src` directive. »

**Le simple chargement du script** demande donc :
- `script-src` et `frame-src` : `https://js.stripe.com https://*.js.stripe.com` ;
- `connect-src` : `https://api.stripe.com`.

`maps.googleapis.com` ne sert qu'à l'Address Element (même page). `hooks.stripe.com` sert aux paiements avec redirection dans Elements ; ici la 3-D Secure se passe sur Checkout. Je déduis (Stripe ne le dit pas) que la rubrique « Checkout » (`checkout.stripe.com`, `img-src https://*.stripe.com`) vise Checkout intégré, pas une redirection.

**Ce que Stripe ne documente pas.** La page d'aide sur la fraude dit que les signaux partent vers `m.stripe.com` et que Stripe.js « can load hCaptcha ». Ni `m.stripe.com`, ni `m.stripe.network`, ni hCaptcha ne figurent dans la liste CSP : ils ne s'ajoutent pas sans décision de l'éditeur.

**`'unsafe-inline'`, `'unsafe-eval'`.** Stripe n'en demande aucun pour Stripe.js. Le seul hachage de `style-src` concerne les « Connect embedded components ».

**Trusted Types.** Même page : « you must allow dynamic scripts to be loaded from `https://js.stripe.com` and `https://*.js.stripe.com` », par une politique `default`, donc un script de plus portant le nonce.

**Isolation d'origine croisée.** « Currently, we don't support Cross-origin isolated sites » : pas de `Cross-Origin-Embedder-Policy: require-corp` sur cette page.

**Nonce.** Stripe n'en parle pas ; un attribut `nonce` sur `<script src>` relève de la CSP standard. Avec `'strict-dynamic'`, MDN (https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) : « the following source expression values are all ignored: `<host-source>` … ».

**SRI.** La documentation n'en parle pas. La seule source est un salarié de Stripe sur GitHub (https://github.com/stripe/stripe-js/issues/167, 16/04/2021) : « We don't support subresource integrity because we regularly deploy changes to the script hosted at https://js.stripe.com/v3 ». Un autre l'a redit le 03/10/2024. La documentation (https://docs.stripe.com/js/including) exige : « it should always be loaded directly from `https://js.stripe.com`, rather than included in a bundle or hosted yourself. »

**Couper les signaux de fraude.** Source : https://docs.stripe.com/disputes/prevention/advanced-fraud-detection.

> « set `advancedFraudSignals` as a query parameter in the Stripe.js script tag, or … use the `pure` export, and call `setLoadParameters` »
>
> « `<script src="https://js.stripe.com/endive/stripe.js?advancedFraudSignals=false"></script>` »

Le README (https://github.com/stripe/stripe-js) réserve `setLoadParameters` à `@stripe/stripe-js/pure`. Couper les signaux irait contre le but de la clause : seulement avec l'accord écrit de Stripe.

## 3. Cookies et stockage

**Inventaire de Stripe.** Source : https://stripe.com/cookie-settings. Ces entrées sont dans la rubrique « Essential — Cookies that are strictly necessary… », sous-rubrique « Required — These cookies are necessary for our systems to work. » :

| Nom | Description (Stripe) | Domaine (colonne de Stripe) | Type | Durée |
|---|---|---|---|---|
| `__stripe_mid` | « Set for fraud prevention purposes and helps us assess the risk associated with an attempted transaction. » | « .checkout.stripe.com, .onelink.com, request » | First party | 1 year |
| `__stripe_sid` | idem | idem | First party | 30 minutes |
| `m` | « For fraud detection. Helps Stripe assess the risk associated with an attempted transaction on the your website. » | « .m.stripe.com » | First party | 2 years |
| `_ab`, `_mf`, `id` | « Set for fraud prevention purposes… » | « m.stripe.network » | Session storage | Session |

**Le domaine « request ».** Je le lis comme le domaine de la page qui charge Stripe.js, donc celui de l'application. Va dans ce sens, sans le dire, un intervenant marqué « Contributor » sur https://github.com/stripe/stripe-js/issues/906 (2026) : « They also need to be set/read using javascript so HttpOnly isn't possible. » Vu depuis l'application, `m` est le cookie d'un autre site. Le chemin et le sous-domaine exacts de ces cookies ne sont pas documentés : il faut les observer.

**Autres pages de Stripe.**
- https://docs.stripe.com/js/appendix/cookies : « Stripe.js only uses essential cookies to ensure the site works properly, detect and prevent fraud, and understand how people interact with Stripe. »
- https://stripe.com/legal/cookies-policy (20/06/2024) : « Customers should check our Users' sites for more information about the use of Stripe cookies for fraud detection. »
- Page fraude : « Stripe only uses this data for fraud detection and security purposes ». Les caractéristiques de l'appareil sont comparées « to similar patterns observed across other businesses on Stripe's network ».

## 4. Droit français

**Article 82 de la loi Informatique et Libertés** (texte pris sur https://www.cnil.fr/fr/le-cadre-national/la-loi-informatique-et-libertes, Légifrance étant bloqué) :

> « Ces dispositions ne sont pas applicables si l'accès aux informations stockées dans l'équipement terminal de l'utilisateur ou l'inscription d'informations dans l'équipement terminal de l'utilisateur : Soit, a pour finalité exclusive de permettre ou faciliter la communication par voie électronique ; Soit, est strictement nécessaire à la fourniture d'un service de communication en ligne à la demande expresse de l'utilisateur. »

**Lignes directrices, délibération 2020-091.** Source : https://www.cnil.fr/sites/default/files/atoms/files/lignes_directrices_de_la_cnil_sur_les_cookies_et_autres_traceurs.pdf.
- §48 : « l'utilisation d'un même traceur pour plusieurs finalités, dont certaines n'entrent pas dans le cadre de ces exemptions, nécessite de recueillir préalablement le consentement ».
- §49, liste des traceurs exemptés : le choix sur les traceurs ; « les traceurs destinés à l'authentification auprès d'un service, y compris ceux visant à assurer la sécurité du mécanisme d'authentification » ; le panier d'achat et la facturation ; la personnalisation de l'interface ; l'équilibrage de charge ; l'accès limité des sites payants ; certains traceurs de mesure d'audience. **La lutte contre la fraude au paiement n'y figure pas.**
- §38 : l'éditeur du site et le tiers qui dépose des traceurs « sont réputés être responsables conjoints du traitement ».

**Recommandation 2020-092** (version consolidée du 16/01/2026, que la délibération 2025-131 a modifiée seulement pour le consentement sur plusieurs terminaux), https://cnil.fr/sites/default/files/2026-01/recommandation_cookies_consolidee.pdf, §5 :

> « la Commission recommande que les utilisateurs soient également informés de l'existence de ces traceurs et de leurs finalités en intégrant, par exemple, une mention les concernant dans la politique de confidentialité. »

**FAQ de la CNIL (29/04/2026).** Source : https://www.cnil.fr/fr/cookies-et-autres-traceurs/regles/cookies/FAQ.
- Question n° 16 : « Si les traceurs utilisés à des fins de lutte contre la fraude, de manière générale, n'entrent pas dans les exemptions prévues par l'article 82 de la loi Informatique et Libertés, la CNIL considère que cela peut être le cas dans certaines hypothèses particulières. Il en va notamment ainsi de ceux destinés à assurer la sécurité d'un mécanisme d'authentification de l'utilisateur ».
- Question n° 17 (CAPTCHA) : sans consentement « Lorsque ces solutions ont pour seule finalité la sécurisation du site » ; consentement nécessaire « lorsque les opérations de lecture et d'écriture poursuivent également d'autres finalités », par exemple quand le fournisseur réutilise les données « pour leur propre compte ». Stripe permet de couper hCaptcha (page fraude) : « To opt out of use of hCAPTCHA integration, reach out to Stripe Support. »

**Textes européens.**
- G29, avis 04/2012, §3.3 (https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2012/wp194_en.pdf) : l'exemption couvre la sécurité « of the service that has been explicitly requested by the user », non celle « of websites or third party services that have not been explicitly requested by the user. »
- CEPD, lignes directrices 2/2023, v2.0 du 07/10/2024 (https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf). §33 : du JavaScript qui fait envoyer des informations par le navigateur « clearly falls within the scope of Article 5(3) ePD » ; les exemptions n'y sont pas traitées (§4).
- « Digital Omnibus », proposition COM(2025) 837, futur article 88a(3)(d) : il exempterait ce qui est nécessaire pour « maintaining or restoring the security of a service provided by the controller and requested by the data subject ». Ce n'est qu'une proposition : au 19/12/2026, l'Observatoire législatif du Parlement européen (procédure 2025/0360(COD)) indique « Awaiting committee decision ».

**Conclusion.** L'exemption n'est pas établie, et la CNIL penche vers un consentement obligatoire. Contre l'exemption :
- la FAQ n° 16 écarte en principe les traceurs de lutte contre la fraude ;
- Stripe déclare aussi la finalité « understand how people interact with Stripe » (§48 des lignes directrices) ;
- les signaux servent tout le réseau Stripe ;
- hCaptcha relève de la question n° 17 ;
- le paiement marche sans ces signaux, puisque Stripe les collecte de toute façon sur Checkout.

Pour l'exemption : le client a expressément demandé à payer, la finalité est la sécurité de ce paiement, sans usage publicitaire, et le futur article 88a(3)(d) irait dans ce sens.

Conflit réel entre le contrat Stripe et le droit : **à trancher par l'éditeur** (protocole n° 4). Options :
- **(A)** Charger Stripe.js sans demander de consentement, en invoquant la sécurité d'un service expressément demandé. Le risque est la position de la CNIL.
- **(B)** Demander son choix au client sur la page avant de charger Stripe.js. S'il refuse, le bouton mène quand même à Checkout. Le risque est contractuel, côté Stripe (9.1). La question n° 17 note qu'une sécurité soumise au consentement devient « inopérante ».
- **(C)** Demander d'abord à Stripe, par écrit : si Checkout hébergé suffit pour le 9.1 France ; si charger le script sans appeler `Stripe()` y satisfait ; quelle adresse (v3 ou versionnée) il exige ; et couper hCaptcha.

Dans tous les cas, informer : la CNIL le recommande, le RGPD l'impose (adresse IP et données de l'appareil partent chez Stripe).

## 5. Autres points pour le développeur

- **Pages couvertes.** https://docs.stripe.com/disputes/prevention/advanced-fraud-detection : « Stripe therefore encourages including Stripe.js on every page of the shopping experience, not just the checkout page. » C'est un encouragement : une seule page ne suit pas ce conseil, sans enfreindre aucune exigence écrite. Le contrat, lui, vise les pages de paiement.
- **Ce que Stripe collecte sur Checkout.** Même page : « Stripe will continue to collect fraud detection risk factors on Stripe domains, like on Stripe Checkout payment pages. »
- **`form-action`.** MDN (https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/form-action) : « Whether `form-action` should block redirects after a form submission is debated and browser implementations of this aspect are inconsistent (e.g., Firefox 57 doesn't block the redirects whereas Chrome 63 does). » `navigate-to` n'existe pas : MDN ne liste que `form-action` et `frame-ancestors` comme « Navigation directives ».
- **Domaine personnalisé.** https://docs.stripe.com/payments/checkout/custom-domains : pour une « Direct charge », c'est « The **connected account's** domain » qui sert ; `session.url` peut donc ne pas être sur `checkout.stripe.com`.
- **Deux façons de faire le bouton**, à choisir par l'éditeur :
  - **(a) formulaire POST puis 303** (exemple de Stripe, https://docs.stripe.com/checkout/quickstart : `<form action="/create-checkout-session" method="POST">`, `res.redirect(303, session.url);`). `form-action` doit nommer l'origine exacte de Checkout, connue seulement si la session est créée au rendu de la page ; sinon Chrome bloque le paiement chez une société à domaine personnalisé.
  - **(b) lien `<a href>` GET vers une route de l'application qui crée la session et répond 303.** Aucune directive CSP ne s'applique, quel que soit le domaine. Mais c'est un GET qui crée quelque chose : à confronter aux règles des demandes répétées.

## Ce qu'il faut écrire dans les règles

1. **Une seule page.** Stripe.js ne se charge que sur la page publique du lien de paiement. Test : aucune autre réponse ne contient `js.stripe.com`, ni dans le HTML ni dans la CSP.
2. **La balise.** Exactement `<script src="https://js.stripe.com/v3/" nonce="…" async></script>`, ou `…/endive/stripe.js` selon la décision de l'éditeur (§1). Ni `integrity`, ni copie locale, ni `advancedFraudSignals=false` sans accord écrit de Stripe. Ni appel à `Stripe()`, ni Elements.
3. **La CSP de cette page.** C'est la politique de base, avec seulement ces ajouts :
   - `script-src` : `https://js.stripe.com https://*.js.stripe.com` ;
   - `frame-src` : `https://js.stripe.com https://*.js.stripe.com` ;
   - `connect-src` : `https://api.stripe.com` ;
   - `form-action` : l'origine de `session.url`, seulement avec la façon (a) du §5.

   Interdits : `'unsafe-inline'`, `'unsafe-eval'`, `hooks.stripe.com`, `maps.googleapis.com`, `img-src` Stripe, `Cross-Origin-Embedder-Policy: require-corp`. Exemple (base stricte supposée, façon (a), domaine Stripe par défaut) :
   `default-src 'self'; script-src 'nonce-{N}' https://js.stripe.com https://*.js.stripe.com; frame-src https://js.stripe.com https://*.js.stripe.com; connect-src 'self' https://api.stripe.com; form-action 'self' https://checkout.stripe.com; object-src 'none'; base-uri 'none'; frame-ancestors 'none'`.
   Tests de la CI (déterministes, sans réseau) : en-tête exact et balise exacte. En production, les violations remontent par `report-uri`/`report-to` ; tout hôte Stripe non documenté qui apparaît va à l'éditeur avant d'être ajouté. Pas de test qui charge js.stripe.com : ce script change sans préavis (« receives updates continuously over time », page des versions).
4. **Bouton : façon (a) ou (b) du §5**, à décider par l'éditeur.
5. **Consentement : à trancher par l'éditeur** (options A, B, C du §4). Si un choix est demandé : Stripe.js ne se charge qu'après acceptation, refuser est aussi simple qu'accepter, et le paiement par Checkout reste possible après un refus.
6. **Mention d'information**, dans tous les cas, sur la page ou par un lien depuis elle :
   - finalité : lutte contre la fraude au paiement par carte, traceurs déposés par Stripe ;
   - données : appareil et navigateur, activité sur la page, adresse IP ;
   - traceurs et durées : `__stripe_mid` (1 an), `__stripe_sid` (30 min), `m` sur `m.stripe.com` (2 ans), stockage de session sur `m.stripe.network`, peut-être hCaptcha ;
   - destinataire : Stripe (usage déclaré : fraude et sécurité, jamais publicité), liens vers https://stripe.com/privacy et https://stripe.com/cookie-settings ;
   - responsabilité conjointe possible (§38 des lignes directrices) et droits de la personne.
7. **Démarche de l'éditeur.** Écrire à Stripe : portée du 9.1 France avec Checkout hébergé, script chargé sans `Stripe()`, adresse admise, retrait de hCaptcha.
