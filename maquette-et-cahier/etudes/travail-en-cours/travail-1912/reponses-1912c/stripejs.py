import sys, shutil
from pathlib import Path
R = Path('/home/user/piliqiediteur/.claude/rules')
ICI = Path(__file__).resolve().parent
ED = "décision de l'éditeur du 19/12/2026, S257-Q2"
QT = "décision de Claude, option recommandée, 19/12/2026, S257-Q2-traceurs, question posée à l'éditeur"
CL = "décision de Claude du 19/12/2026, S257-Q2"
E = [
 ('integrations-et-paiement-en-ligne.md',
  "  - Aucune page de PILIQI ne charge un script, une police, un cadre ni une image du prestataire : le client va à sa page par un simple lien, sans formulaire, et `form-action` ne s'élargit pas (voir « Écrans ») ; le lot du paiement en ligne ne commence qu'avec la réponse écrite de Stripe, demandée par l'éditeur avant d'accepter les conditions de Stripe Connect et gardée par lui, que sa page de paiement hébergée suffit à leur clause « France » 9.1 (stripe.js) ; si Stripe répond non, la question revient à l'éditeur (décision de Claude, option recommandée, 19/12/2026, S257-Q2, question posée à l'éditeur).\n",
  "  - Stripe.js se charge sur la seule page publique du lien de paiement, comme le demande la clause « France » 9.1 des conditions de Stripe Connect, sans attendre de réponse écrite de Stripe (" + ED + ") ; aucune autre page de PILIQI ne charge un script, une police, un cadre ni une image du prestataire ; le client va à la page de Stripe par le lien « Payer », sans formulaire, et `form-action` ne s'élargit pas (voir « Écrans ») ; la balise est exactement `<script src=\"https://js.stripe.com/v3/\" nonce=\"…\" async></script>`, l'adresse `/v3/` étant celle que nomme la clause, sans `integrity`, sans copie servie par PILIQI, sans appel à `Stripe()` ni Elements, sans `advancedFraudSignals=false` ; le script peut lire l'adresse de la page, secret compris, ce qui est accepté : la page ne montre presque rien de plus que ce que le passage envoie déjà à Stripe, et le secret ne sert qu'à payer cette facture (balise et adresse du secret : " + CL + ") ; le script ne se charge qu'avec l'accord du client : avant le lien « Payer », la page dit « Stripe, qui reçoit votre paiement, propose de déposer sur cet appareil des traceurs contre la fraude à la carte. », avec « Accepter » et « Refuser », aussi simples l'un que l'autre, et un lien vers la mention d'information (voir « Données personnelles ») ; sans choix ou après « Refuser », rien de Stripe ne se charge et « Payer » mène quand même à la page de Stripe ; « Accepter » charge le script dans le navigateur, sans appel au serveur ; le choix ne se garde pas, chaque ouverture de la page le redemandant (" + QT + ").\n"),
 ('integrations-et-paiement-en-ligne.md',
  "son total et son restant dû : ni le client, ni les lignes, ni le PDF ; elle ne pose aucun témoin, et PILIQI ne compte ni les ouvertures ni les clics du lien.",
  "son total et son restant dû : ni le client, ni les lignes, ni le PDF ; PILIQI n'y pose aucun témoin, ceux de Stripe ne s'y posant qu'avec l'accord du client (ci-dessus, « Stripe.js se charge »), et PILIQI ne compte ni les ouvertures ni les clics du lien."),
 ('ecrans.md',
  "  - Aucune page ne charge rien d'un autre site (la police Inter est servie par PILIQI).\n",
  "  - Aucune page ne charge rien d'un autre site (la police Inter est servie par PILIQI), hors Stripe.js sur la seule page publique d'un lien de paiement, avec l'accord du client (voir « Intégrations et paiement en ligne ») (" + ED + ").\n"),
 ('ecrans.md',
  "les rapports de violation vont à PILIQI, jamais à un autre site (décision de Claude, option recommandée, 19/12/2026, S243) ;",
  "les rapports de violation vont à PILIQI, jamais à un autre site (décision de Claude, option recommandée, 19/12/2026, S243) ; sur la seule page publique d'un lien de paiement, `script-src` ajoute `https://js.stripe.com https://*.js.stripe.com`, `frame-src` vaut ces deux origines au lieu de `'none'` et `connect-src` ajoute `https://api.stripe.com`, les seules origines que la documentation de Stripe donne pour Stripe.js, et rien d'autre (ni `hooks.stripe.com`, ni `maps.googleapis.com`, ni image de Stripe, ni `Cross-Origin-Embedder-Policy`) ; un autre site de Stripe qu'un rapport de violation montrerait se soumet à l'éditeur avant d'être ajouté ; les tests lisent l'en-tête et la balise exacts, sans jamais charger le script de Stripe (" + CL + ") ;"),
 ('ecrans.md',
  "aucun bandeau, tous les témoins servant la connexion ou sa sécurité, et tout nouveau traceur qui ne sert ni l'une ni l'autre se soumet d'abord à l'éditeur ;",
  "aucun bandeau, tous les témoins servant la connexion ou sa sécurité, et tout nouveau traceur qui ne sert ni l'une ni l'autre se soumet d'abord à l'éditeur ; seule la page publique d'un lien de paiement demande au client s'il accepte les traceurs de Stripe, que « Cookies et traceurs » liste : `__stripe_mid` (un an), `__stripe_sid` (30 minutes), `m` de `m.stripe.com` (deux ans) et le stockage de session de `m.stripe.network` (voir « Intégrations et paiement en ligne ») (" + QT + ") ;"),
 ('ecrans.md',
  "aucune mesure d'audience (loi n° 78-17, art. 82 ; CNIL, lignes directrices et recommandation du 17/09/2020) (décision de Claude du 13/12/2026).",
  "aucune mesure d'audience ; les traceurs de Stripe, sur la seule page d'un lien de paiement, sont ceux de Stripe et ne se posent qu'avec l'accord du client (loi n° 78-17, art. 82 ; CNIL, lignes directrices et recommandation du 17/09/2020) (décision de Claude du 13/12/2026 ; traceurs de Stripe : " + QT + ")."),
 ('donnees-personnelles.md',
  "Avant la mise en production, l'éditeur relit l'avenant de protection des données de Stripe Connect ; s'il fait de Stripe un sous-traitant de PILIQI, la question revient à l'éditeur (décision de Claude du 13/12/2026)",
  "La politique de confidentialité, et la mention que la page d'un lien de paiement lie, disent des traceurs de Stripe : leur finalité, la lutte contre la fraude au paiement par carte ; les données lues (appareil, navigateur, activité sur la page, adresse IP) ; leurs noms et durées (voir « Écrans ») ; leur destinataire, Stripe, qui déclare n'en faire que la lutte contre la fraude et la sécurité, avec les liens vers sa politique de confidentialité et ses réglages des témoins ; leurs responsables, l'éditeur de PILIQI, qui sert la page, et Stripe, conjointement (CNIL, lignes directrices du 17/09/2020, § 38) ; les droits de la personne (" + CL + "). Avant la mise en production, l'éditeur relit l'avenant de protection des données de Stripe Connect ; s'il fait de Stripe un sous-traitant de PILIQI, la question revient à l'éditeur (décision de Claude du 13/12/2026)"),
 ('lois-a-relire.md',
  "l'éditeur les relit avant la mise en production et, avant de les accepter, obtient de Stripe une réponse écrite que sa page de paiement hébergée suffit à la clause 9.1 (S257-Q2, question posée à l'éditeur).",
  "l'éditeur les relit avant la mise en production ; PILIQI charge stripe.js à l'adresse `/v3/` que nomme la clause, sur la seule page publique du lien de paiement, avec l'accord du client (" + ED + ") ; se relisent aussi, au lot qui le code, l'article 82 de la loi n° 78-17, les lignes directrices et la recommandation de la CNIL du 17/09/2020 (§ 38, 48 et 49), sa FAQ des cookies (questions 16 et 17 : traceurs contre la fraude, CAPTCHA) et, s'il est adopté, l'article 88 a du RGPD que propose le « Digital Omnibus » (COM(2025) 837), qui exempterait de consentement les traceurs nécessaires à la sécurité d'un service demandé (S257-Q2-traceurs, question posée à l'éditeur)."),
 ('lois-a-relire.md',
  "`integrations-et-paiement-en-ligne.md`, « le lot du paiement en ligne ne commence »",
  "`integrations-et-paiement-en-ligne.md`, « Stripe.js se charge sur la seule page »"),
]
textes = {}
for f, a, b in E:
    t = textes.get(f) or (R / f).read_text(encoding='utf-8')
    n = t.count(a)
    if n != 1:
        sys.exit(f"ECHEC {f}: {n} fois : {a[:110]}")
    textes[f] = t.replace(a, b)
for f, t in textes.items():
    sv = ICI / (f.replace('.md', '.avant-stripejs.md'))
    if not sv.exists():
        shutil.copy2(R / f, sv)
    (R / f).write_text(t, encoding='utf-8')
    print('ok', f)
