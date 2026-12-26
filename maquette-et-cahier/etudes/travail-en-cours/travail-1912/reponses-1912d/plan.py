import sys
from pathlib import Path
P = Path('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md')
t = P.read_text(encoding='utf-8')
E = [
 # L82 Dépend de
 ("L80 (conservation, effacements, violations) ; et de la réponse écrite de Stripe ci-dessous, sans laquelle le lot ne commence pas. Il ne dépend plus de L81, retiré.",
  "L80 (conservation, effacements, violations, mention d'information des traceurs de Stripe). Il ne dépend plus de L81, retiré."),
 # L82 Entrée
 ("  - la réponse écrite de Stripe, demandée par l'éditeur avant d'accepter les conditions de Stripe Connect et gardée par lui, que sa page de paiement hébergée suffit à la clause « France » 9.1 (stripe.js) de ces conditions ; si Stripe répond non, la question revient à l'éditeur (`integrations-et-paiement-en-ligne.md`, S257-Q2, question posée à l'éditeur) : tant qu'elle manque, le lot attend et l'étape 11 reste ouverte ;\n",
  "  - la décision de l'éditeur du 19/12/2026 (S257-Q2) : stripe.js se charge sur la seule page publique du lien de paiement, comme le demande la clause « France » 9.1 des conditions de Stripe Connect, sans attendre de réponse écrite de Stripe, et seulement avec l'accord du client (`integrations-et-paiement-en-ligne.md`, « Stripe.js se charge sur la seule page » ; S257-Q7, question posée à l'éditeur) ; l'éditeur relit ces conditions avant la mise en production (`lois-a-relire.md`, « L82 · Intégrations externes ») ;\n"),
 # L82 Écrans : à dessiner aussi
 ("qui remplace les fenêtres « Brancher le compte » et « Changer le secret », dessinées pour des clés saisies.\n",
  "qui remplace les fenêtres « Brancher le compte » et « Changer le secret », dessinées pour des clés saisies. À dessiner aussi : sur la page publique du lien (N23.3), le choix des traceurs de Stripe avant « Payer » (« Stripe, qui reçoit votre paiement, propose de déposer sur cet appareil des traceurs contre la fraude à la carte. », « Accepter », « Refuser », lien vers la mention d'information) et la page après « Refuser » (S257-Q2, S257-Q7).\n"),
 # L82 Ce que le lot écrit
 ("« Payé », « Réglée autrement », « Expiré », « Retiré », « Fermé » ; sa page publique sans témoin ;",
  "« Payé », « Réglée autrement », « Expiré », « Retiré », « Fermé » ; sa page publique, sans témoin de PILIQI, avec le choix des traceurs de Stripe avant « Payer » : « Accepter » ajoute dans le navigateur, sans appel au serveur, la balise exacte `<script src=\"https://js.stripe.com/v3/\" nonce=\"…\" async></script>`, sans `integrity`, sans copie servie par PILIQI, sans `Stripe()` ni Elements ; « Refuser » ou aucun choix ne charge rien de Stripe, et « Payer » mène quand même à la page de Stripe ; le choix ne se garde pas ; son en-tête de sécurité propre (`script-src` et `frame-src` avec `https://js.stripe.com https://*.js.stripe.com`, `connect-src` avec `https://api.stripe.com`, rien d'autre ; L110 ajoute ces traceurs à « Cookies et traceurs ») ;"),
 # L82 Règles appliquées : renvois
 ("`comptabilite-cloture-banque-et-tresorerie.md` §7 ; `emails-audit-fichiers.md` §27 ; `isolation-et-lectures.md` §13, §14 ; `paiements-et-avoirs.md` §2, §5, §8 ; et ce qui vaut dans chaque lot (4.2, « * »).\n- **Calculs** : montant du passage",
  "`comptabilite-cloture-banque-et-tresorerie.md` §7 ; `donnees-personnelles.md` §5 ; `ecrans.md` §23.4, §28, §29 ; `emails-audit-fichiers.md` §27 ; `isolation-et-lectures.md` §13, §14 ; `paiements-et-avoirs.md` §2, §5, §8 ; et ce qui vaut dans chaque lot (4.2, « * »).\n- **Calculs** : montant du passage"),
 # L82 Tests
 ("paiement au comptoir qui expire le passage ; trop-perçu ; contestation puis litige gagné ; remboursement signalé, `refund.failed` avant et après la note ; société suspendue puis levée ; établissement fermé ;\n",
  "paiement au comptoir qui expire le passage ; trop-perçu ; contestation puis litige gagné ; remboursement signalé, `refund.failed` avant et après la note ; société suspendue puis levée ; établissement fermé ;\n  - page publique du lien : l'en-tête de sécurité exact de cette page et la balise exacte de stripe.js, lus sans jamais charger le script de Stripe ; aucune balise de Stripe avant le choix ni après « Refuser », et « Payer » qui mène au passage dans les deux cas ; « Accepter » qui ajoute la balise sans aucun appel au serveur ; le choix redemandé à chaque ouverture ; aucune autre page qui charge quoi que ce soit de Stripe ;\n"),
 ("de la connexion par Stripe Connect, de E23.1 à E23.11 et de la page publique.\n",
  "de la connexion par Stripe Connect, de E23.1 à E23.11 et de la page publique, choix des traceurs de Stripe compris.\n"),
 # L82 Marques
 ("- **Marques** : « Attend la réponse écrite de Stripe : clause « France » 9.1 (S257-Q2) ». « Attend l'écran de la maquette : connexion du compte Stripe par Stripe Connect (à dessiner) ».",
  "- **Marques** : « Attend l'écran de la maquette : connexion du compte Stripe par Stripe Connect (à dessiner) ». « Attend l'écran de la maquette : choix des traceurs de Stripe sur la page du lien (à dessiner, S257-Q2) »."),
 # L82 questions
 ("- **Questions ouvertes (relevé des lots)** : S251, S252, S257, S257-Q2, S257-Q4 (sections en 4.4) : le lot code la règle écrite, sans la trancher ; une réponse de l'éditeur, quand elle vient, change la règle.\n",
  "- **Questions ouvertes (relevé des lots)** : S251, S252, S257, S257-Q4, S257-Q7 (sections en 4.4) : le lot code la règle écrite, sans la trancher ; une réponse de l'éditeur, quand elle vient, change la règle. S257-Q1, S257-Q2 et S257-Q3 sont tranchées (décision de l'éditeur du 19/12/2026) : le lot code leur décision.\n"),
 # L06 questions
 ("- **Questions ouvertes (relevé des lots)** : S243 (sections en 4.4) : le lot code la règle écrite",
  "- **Questions ouvertes (relevé des lots)** : S243, S257-Q7 (sections en 4.4) : le lot code la règle écrite"),
 # L110 écrit
 ("les pages légales et « Cookies et traceurs » ; le pied des pages publiques (L07)",
  "les pages légales et « Cookies et traceurs », qui liste aussi les traceurs de Stripe de la seule page d'un lien de paiement, posés avec l'accord du client (L82) ; le pied des pages publiques (L07)"),
 # L110 questions
 ("- **Marques** : « Attend l'écran de la maquette : pages légales ».\n- **Fait** : CI verte ; chaque page acceptée par l'éditeur.\n",
  "- **Marques** : « Attend l'écran de la maquette : pages légales ».\n- **Questions ouvertes (relevé des lots)** : S257-Q7 (sections en 4.4) : le lot code la règle écrite, sans la trancher ; une réponse de l'éditeur, quand elle vient, change la règle.\n- **Fait** : CI verte ; chaque page acceptée par l'éditeur.\n"),
 # 4.1 note
 ("- §1 : S257-Q2 : le lot attend la réponse écrite de Stripe sur la clause « France » 9.1.\n",
  "- §2 : S257-Q2 : stripe.js sur la seule page publique du lien de paiement, sans attendre de réponse écrite de Stripe (décision de l'éditeur du 19/12/2026), avec l'accord du client (S257-Q7, question posée à l'éditeur).\n"),
 # 4.1 ecrans rows
 ("| 23.1 | Les mentions légales donnent les mentions de la loi … | L110 | — | L07 |",
  "| 23.1 | Les mentions légales donnent les mentions de la loi … | L110 | — | L07, L82 |"),
 ("| 23.4 | Tout ce que PILIQI écrit ou lit dans le … | L06 | L110, chaque lot (*) | — |",
  "| 23.4 | Tout ce que PILIQI écrit ou lit dans le … | L06 | L82, L110, chaque lot (*) | — |"),
 ("| 28 | Aucune page ne charge rien d'un autre site | L06 | L86, chaque lot (*) | — |",
  "| 28 | Aucune page ne charge rien d'un autre site | L06 | L82, L86, chaque lot (*) | — |"),
 ("| 29 | Aucun formulaire ne part vers un autre site | L06 | L38, L87 | — |",
  "| 29 | Aucun formulaire ne part vers un autre site | L06 | L38, L82, L87 | — |"),
 ("| 5 | Contrat de sous-traitance | L80 | L110 | — |",
  "| 5 | Contrat de sous-traitance | L80 | L82, L110 | — |"),
 # 4.2 L82 row
 ("`comptabilite-cloture-banque-et-tresorerie.md` §7 ; `emails-audit-fichiers.md` §27 ; `isolation-et-lectures.md` §13, §14 ; `paiements-et-avoirs.md` §2, §5, §8 |",
  "`comptabilite-cloture-banque-et-tresorerie.md` §7 ; `donnees-personnelles.md` §5 ; `ecrans.md` §23.4, §28, §29 ; `emails-audit-fichiers.md` §27 ; `isolation-et-lectures.md` §13, §14 ; `paiements-et-avoirs.md` §2, §5, §8 |"),
 # 4.4 rows
 ("| L06 | S243 : `ecrans.md` §29 | — |", "| L06 | S243 : `ecrans.md` §29 ; S257-Q7 : `ecrans.md` §23.4 | — |"),
 (" ; S257-Q2 : `integrations-et-paiement-en-ligne.md` §2, `lois-a-relire.md` §32 ; S257-Q4 : ", " ; S257-Q4 : "),
 ("`vitesse-et-tables-de-totaux.md` §18 | S268, S282, S283, S284, S257 |",
  "`vitesse-et-tables-de-totaux.md` §18 ; S257-Q7 : `integrations-et-paiement-en-ligne.md` §2, `lois-a-relire.md` §32 | S268, S282, S283, S284, S257 |"),
 ("| L109 | — | — |\n| L88 | — | S276 (voir sous le tableau) |", "| L109 | — | — |\n| L110 | S257-Q7 : `ecrans.md` §23.1 | — |\n| L88 | — | S276 (voir sous le tableau) |"),
 # partie 4 restent à dessiner
 ("Restent à dessiner : la connexion du compte Stripe par Stripe Connect (L82), la sortie du micro",
  "Restent à dessiner : la connexion du compte Stripe par Stripe Connect et le choix des traceurs de Stripe sur la page du lien (L82), la sortie du micro"),
 # partie 5
 ("| L82 (« Entrée » : réponse écrite de Stripe sur la clause « France » 9.1, S257-Q2) |",
  "| L82 (« Entrée » : stripe.js sur la seule page du lien de paiement, sans attendre de réponse écrite de Stripe, avec l'accord du client, S257-Q2, S257-Q7) |"),
]
for a, b in E:
    n = t.count(a)
    if n != 1:
        sys.exit(f"ECHEC {n} : {a[:120]}")
    t = t.replace(a, b)
P.write_text(t, encoding='utf-8')
print("ok", len(E))
