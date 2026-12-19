import sys, shutil
from pathlib import Path
P = Path('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md')
ICI = Path(__file__).resolve().parent
ED = "décision de l'éditeur du 19/12/2026"
ECRANS = ("N24.1, 17 états (à l'année, actif, année qui se renouvelle, au-delà du nombre, baisse à venir, cabinet, cabinet dans l'espace du cabinet, carte expirée, en retard, mandat révoqué, "
          "nombre de factures proche, paiement échoué, poste reconnu, prix annoncé, résiliation à venir, suspension annoncée, vue de l'administrateur) et ses 4 copies de `images-module-1c` et `images-module-1d` ; "
          "N24.3, 6 (fenêtres carte, code incorrect et prélèvement SEPA, « Régler maintenant » : choix, rien à payer, virement) ; N24.4, 6 (résilier : à l'année, date future, fenêtre, refus du code, du nom et du poste reconnu) ; "
          "N24.6, 2 (facture de l'année, facture sur deux territoires) ; N24.10, 4 (fenêtre, refus du poste reconnu, sous la Complète, prendre plus de factures à l'année) ; N24.11, 2 (premières étapes, société invitée par son cabinet) ; "
          "N24.13, 2 (passer à l'année, revenir au mois) ; N25.4 « Fiche de la société validée, abonnement » ; SP8 « Abonnements »")
E = [
 # 2.2 et socle
 ("- Le dépôt garde son code : Laravel 13, Filament 3, les trois panneaux,",
  "- Le dépôt garde son code : Laravel 13, Filament 3 (Filament 5 dès L01, S256), les trois panneaux,"),
 ("Aucune mise à jour pendant le développement (`outillage.md`, « Paquets : pendant le développement, aucune mise à jour »). Les versions sont celles-ci, fixées par `composer.lock` et `package-lock.json` :\n\n| Paquet | Version | Rôle |",
  "Au premier lot (L01), chaque paquet passe à sa dernière version stable, version majeure comprise (au 19/12/2026 : Filament 5, Livewire 4, Pest 5 avec PHPUnit 13, Laravel 13.46.0 ou plus récent), après l'analyse de ce qui change, et la CI passe tout ; L01 écrit ici les versions exactes que fixent alors `composer.lock` et `package-lock.json`. Ensuite, aucune mise à jour pendant le développement, hors la version corrective d'une faille publiée, dans un commit à part, aussitôt connue, ou à la demande de l'éditeur (`outillage.md`, « Paquets », " + ED + ", S256). Les versions d'avant L01 sont celles-ci :\n\n| Paquet | Version avant L01 | Rôle |"),
 # L01
 ("renommer « magasin » en « établissement » dans tout le dépôt, mettre l'outillage de la partie 2 à jour, sans qu'aucun comportement ne change ni qu'aucun test ne s'affaiblisse.",
  "renommer « magasin » en « établissement » dans tout le dépôt, mettre l'outillage de la partie 2 à jour et chaque paquet à sa dernière version stable (S256), sans qu'aucun comportement ne change ni qu'aucun test ne s'affaiblisse."),
 ("- **Ce que le lot écrit**, en quatre commits :",
  "- **Ce que le lot écrit**, en cinq commits :"),
 ("  - « Outillage du socle » : les versions de 2.2 vérifiées dans `composer.lock` et `package-lock.json` ;",
  "  - « Versions des paquets » (" + ED + ", S256) : chaque paquet à sa dernière version stable, version majeure comprise, après l'analyse écrite de ce qui change (notes de version de Laravel, Filament 5, Livewire 4, Pest 5, PHPUnit 13 et de chaque outil de 2.2), le code et les fichiers publiés de Filament adaptés, chaque test gardé avec toutes ses assertions ; les versions exactes écrites en 2.2 ; le mode sans `eval` de Livewire 4 et d'Alpine essayé sur chaque écran existant par les tests en navigateur de la CI : `'unsafe-eval'` se retire de la politique de contenu s'il les fait tous marcher, sinon il reste, avec sa raison, et `style-src-attr 'unsafe-inline'` se revoit de même, le résultat écrit dans `ecrans.md`, « En-têtes de sécurité » ;\n  - « Outillage du socle » : les versions de 2.2 vérifiées dans `composer.lock` et `package-lock.json` ;"),
 ("  - `resume-des-tests.php` : un rapport avec un test sauté échoue ; un rapport sans saut passe.\n",
  "  - `resume-des-tests.php` : un rapport avec un test sauté échoue ; un rapport sans saut passe ;\n  - `composer.lock` et `package-lock.json` portent les versions de 2.2 (test qui les lit) ; chaque écran existant passe ses tests en navigateur sous la politique de contenu que `ecrans.md` écrit après l'essai du mode sans `eval`.\n"),
 ("- **Questions ouvertes (relevé des lots)** : S256, S257-Q1 ; et une question ouverte sans numéro (sections en 4.4) : le lot code la règle écrite, sans la trancher ; une réponse de l'éditeur, quand elle vient, change la règle.",
  "- **Questions ouvertes (relevé des lots)** : une question ouverte sans numéro (sections en 4.4) : le lot code la règle écrite, sans la trancher ; une réponse de l'éditeur, quand elle vient, change la règle. S256 et S257-Q1 sont tranchées (" + ED + ") : le lot code leur décision."),
 # L06
 ("- **Questions ouvertes (relevé des lots)** : S243, S257-Q1 (sections en 4.4)",
  "- **Questions ouvertes (relevé des lots)** : S243 (sections en 4.4)"),
 # L91
 ("- **Questions ouvertes (relevé des lots)** : S109, S191 (sections en 4.4)",
  "- **Questions ouvertes (relevé des lots)** : S191 (sections en 4.4)"),
 # L82
 ("- **Questions ouvertes (relevé des lots)** : S251, S252, S257, S257-Q1, S257-Q2, S257-Q3, S257-Q4, S257-Q6 (sections en 4.4)",
  "- **Questions ouvertes (relevé des lots)** : S251, S252, S257, S257-Q2, S257-Q4 (sections en 4.4)"),
 # L83
 ("les comptes du forfait (hors celui du propriétaire, chaque compte actif à un moment du jour ; un compte suspendu tout le jour ou dont tous les établissements sont fermés ou cédés ne compte pas ; chaque membre actif d'un cabinet compte) ; le nombre de factures choisi ;",
  "les comptes du forfait (hors celui du propriétaire, chaque compte, suspendu ou non, chaque jour où il existe à un moment de ce jour, jusqu'à son retrait ; un compte d'administrateur, de responsable, de vendeur ou d'observateur ne compte pas un jour où aucun de ses établissements n'a été dans une période d'activité ; chaque membre d'un cabinet compte, suspendu ou non, jusqu'à son retrait) ; le nombre de factures en plus choisi, qui s'ajoute aux 20 comprises ;"),
 ("les alertes à 80 %, au nombre choisi et à la première facture au-delà (« À faire », bandeau, un e-mail par seuil et par mois), jamais un arrêt d'une facture, d'une réception ni d'une vente ; les factures au-delà à 0,30 € HT ; « Demander un devis » de 500 factures ou plus, lien `mailto:` vers l'adresse de « Aide et contact », sujet « Devis pour 500 factures ou plus »,",
  "les alertes à 80 % du nombre de factures du mois (20 plus le nombre choisi), ou, à l'année, du nombre de l'année, à ce nombre et à la première facture au-delà (« À faire », bandeau, un e-mail par seuil et par mois, ou par année payée), jamais un arrêt d'une facture, d'une réception ni d'une vente ; les factures au-delà à 0,30 € HT ; à l'année, les factures comptées sur l'année payée : le nombre de l'année, douze fois le nombre du mois, chaque facture comptée s'en déduisant quel que soit son mois, chaque facture au-delà comptée à la fin de son mois et facturée le 1er du mois suivant, un nombre monté en cours d'année ajoutant (nouveau − ancien) × 12 × jours qui restent ÷ jours de l'année payée, arrondi à la facture du dessus (" + ED + ", S097-an) ; « Demander un devis » au-delà de 490 factures en plus par mois, lien `mailto:` vers l'adresse de « Aide et contact », sujet « Devis pour plus de 510 factures par mois »,"),
 ("  - factures : 60 choisies : (60 − 20) × 0,20 = 8,00 € pour le mois entier dès qu'un jour compte, au plus haut nombre choisi du mois ; 75 émises : 15 au-delà × 0,30 = 4,50 € ; 20 choisies et 16 émises : alerte des 80 % ;",
  "  - factures : 40 en plus choisies (60 factures par mois) : 40 × 0,20 = 8,00 € pour le mois entier dès qu'un jour compte, au plus haut nombre choisi du mois ; 75 émises : 15 au-delà × 0,30 = 4,50 € ; aucune en plus (20 par mois) et 16 émises : alerte des 80 % ;\n  - factures à l'année, sans option : 240 pour l'année, 30 émises en janvier et 10 en février s'en déduisent toutes ; la 241e, émise en octobre, coûte 0,30 € HT sur la facture du 1er novembre ; 30 en plus pris le 1er juillet d'une année payée du 01/01 au 31/12 (365 jours) : 30 × 12 × 184 ÷ 365 = 181,48, soit 182 factures ajoutées au nombre de l'année (422) ;"),
 ("un compte actif une minute, suspendu tout le jour, dont les établissements sont tous fermés ;",
  "un compte qui existe une minute du jour ; un compte suspendu tout le jour, compté jusqu'à son retrait ; un compte dont les établissements sont tous fermés ou cédés, non compté ; un membre du cabinet suspendu, compté ;"),
 ("  - factures comptées : 15, 16, 20 et 21 sur 20 choisies ;",
  "  - factures comptées : 15, 16, 20 et 21 sur 20 par mois (aucune en plus) ; à l'année, 239, 240 et 241 sur 240, la 241e facturée le 1er du mois suivant ; un nombre monté en cours d'année, arrondi à la facture du dessus ;"),
 ("« Relevé des lots : Q24.1 est close ; la formule et la garde des fonctions sont en L90 ; la piste de l'éditeur du 19/12/2026 (compter, à l'année, les factures sur l'année payée) reste une question ouverte que ce lot ne tranche pas : il compte par mois civil, comme la règle l'écrit ».",
  "« Relevé des lots : Q24.1 est close ; la formule et la garde des fonctions sont en L90 ; à l'année, les factures se comptent sur l'année payée (" + ED + ", S097-an) ». « Textes des écrans : le code suit la règle, jamais le texte d'une image qui en diffère (" + ED + ", « zéro erreur pour le code ») ; ces 45 pages montrent encore les factures « dont 20 comprises » à 0,20 € au-delà de 20, le devis à 500 factures ou un compte suspendu non compté : " + ECRANS + " »."),
 ("- **Questions ouvertes (relevé des lots)** : Q24.2, Q24.3, Q24.4, Q24.5, Q24.6, Q24.13, S096, S097, S103, S109, S133, S135, S136, S138, S253 ; et une question ouverte sans numéro (sections en 4.4)",
  "- **Questions ouvertes (relevé des lots)** : Q24.2, Q24.3, Q24.4, Q24.5, Q24.6, Q24.13, S096, S097 (devis au-delà de 490 factures en plus), S133, S135, S136, S253 (sections en 4.4) ; S097-30, S097-an, S103, S109 et S138-jour sont tranchées (" + ED + ")"),
 # L84
 ("- **Questions ouvertes (relevé des lots)** : Q25.7, Q25.10, S103, S133, S134, S251, S257, S257-Q5 (sections en 4.4)",
  "- **Questions ouvertes (relevé des lots)** : Q25.7, Q25.10, S133, S134, S251, S257, S257-Q5 (sections en 4.4)"),
 # L109
 ("#### L109 · État du service, hébergement chez Scaleway et test de restauration trimestriel",
  "#### L109 · Hébergement chez Scaleway et test de restauration trimestriel"),
 ("le test de restauration chaque trimestre ; la page publique de l'état du service, servie par une petite instance Scaleway à part, dans une autre zone, sans site tiers.\n- **Dépend de** : L87 (configuration de production), L84 (incidents écrits depuis l'espace de l'éditeur, journal de l'éditeur).",
  "le test de restauration chaque trimestre ; pas de page de l'état du service pour l'instant (" + ED + ", S264).\n- **Dépend de** : L87 (configuration de production), L84 (journal de l'éditeur)."),
 ("« Reprise après une panne et état du service » ; S264 (question posée à l'éditeur) ;",
  "« Reprise après une panne et état du service » ; S264 (" + ED + ") ;"),
 ("- **Écrans** : SP12 « État du service » (`site-public/`) ; l'écriture d'un incident dans l'espace de l'éditeur (à dessiner avec l'étude de la partie 25, si elle ne l'a pas).",
  "- **Écrans** : aucun ; SP12 « État du service » (`site-public/`) ne se code pas (S264)."),
 ("chaque essai daté au journal de l'éditeur ; la page statique de l'état du service, son contrôle de chaque minute de l'adresse de santé de PILIQI, la disponibilité du jour, les incidents écrits par un opérateur ; aucune donnée d'une société sur la page.",
  "chaque essai daté au journal de l'éditeur."),
 ("« Reprise après une panne et état du service » (§31), « La page de l'état du service est servie par … » (§32), « Ce serveur est une petite instance Scaleway » (§33) ;",
  "« Reprise après une panne et état du service » (§31), « Pas de page de l'état du service pour l'instant » (§32) ;"),
 ("- **Tests** : l'adresse de santé, qui ne dit rien d'une société ; la page de l'état du service lisible quand PILIQI ne répond plus (essai : PILIQI arrêté) ; un incident écrit et inscrit au journal de l'éditeur ; la restauration",
  "- **Tests** : aucune route ni aucun lien « État du service » ; la restauration"),
 ("- **Vérification de l'isolation** : la page de l'état du service ne lit aucune table d'une société.\n- **Questions ouvertes (relevé des lots)** : S264 (sections en 4.4) : le lot code la règle écrite, sans la trancher ; une réponse de l'éditeur, quand elle vient, change la règle.\n",
  "- **Vérification de l'isolation** : la sauvegarde restaurée garde chaque société et chaque établissement isolés (`app:verifier-isolation` sur la base restaurée).\n"),
 # L110
 ("L108 (aide), L109 (état du service).",
  "L108 (aide), L109 (hébergement)."),
 ("le pied des pages publiques (L07) qui y mène.",
  "le pied des pages publiques (L07) qui y mène ; sans page ni lien « État du service » (" + ED + ", S264) : le pied de chaque page de la maquette et la carte « Après une panne » de SP7 le montrent encore, le code suit la règle."),
 # 4.1 outillage
 ("#### `outillage.md` (35 sections)", "#### `outillage.md` (34 sections)"),
 ("| 32 | La page de l'état du service est servie par … | L109 | — | — |\n| 33 | Ce serveur est une petite instance Scaleway | L109 | — | — |\n",
  "| 32 | Pas de page de l'état du service pour l'instant | L109 | — | — |\n"),
 ("| L109 | `outillage.md` §26, §31 à §33 | — |", "| L109 | `outillage.md` §26, §31, §32 | — |"),
 # 4.3 table and écart 23
 ("| L109 | État du service, hébergement chez Scaleway et test de restauration trimestriel | après L87 | Mise en production |",
  "| L109 | Hébergement chez Scaleway et test de restauration trimestriel | après L87 | Mise en production |"),
 ("23. La piste de l'éditeur du 19/12/2026 (à l'année, compter les factures sur l'année payée) est une question ouverte de `abonnements-formules.md` (S097). — option a : L83 compte par mois civil, comme la règle l'écrit, sans trancher ; une réponse de l'éditeur change la règle avant le lot.",
  "23. À l'année, les factures se comptent sur l'année payée (" + ED + ", S097-an) : L83 le code, comme `abonnements-formules.md` l'écrit."),
 # 4.4 rows
 ("| L01 | S256 : `outillage.md` §22 ; S257-Q1 : `api-et-webhooks.md` §1, `outillage.md` §2 ; sans numéro : `outillage.md` §22 | — |",
  "| L01 | sans numéro : `outillage.md` §22 | — |"),
 ("| L06 | S243 : `ecrans.md` §29 ; S257-Q1 : `ecrans.md` §29 | — |", "| L06 | S243 : `ecrans.md` §29 | — |"),
 ("| L91 | S109 : `vitesse-et-tables-de-totaux.md` §6 ; S191 : `vitesse-et-tables-de-totaux.md` §6 | — |",
  "| L91 | S191 : `vitesse-et-tables-de-totaux.md` §6 | — |"),
 (" ; S257-Q1 : `integrations-et-paiement-en-ligne.md` §2, `integrations-et-paiement-en-ligne.md` §3 ; S257-Q2 :", " ; S257-Q2 :"),
 (" ; S257-Q3 : `integrations-et-paiement-en-ligne.md` §14, `integrations-et-paiement-en-ligne.md` §3, `integrations-et-paiement-en-ligne.md` §5, `vitesse-et-tables-de-totaux.md` §18 ; S257-Q4 :", " ; S257-Q4 :"),
 (" ; S257-Q6 : `integrations-et-paiement-en-ligne.md` §2 | S268,", " | S268,"),
 (" ; S097 : `abonnements-formules.md` §16, `abonnements-formules.md` §30 ; S103 : `abonnements-formules.md` §34, `abonnements.md` §6 ; S109 : `vitesse-et-tables-de-totaux.md` §19 ; S133 :",
  " ; S097 : `abonnements-formules.md` §16 ; S133 :"),
 (" ; S136 : `abonnements.md` §52, `abonnements.md` §6 ; S138 : `abonnements-formules.md` §20 ; S253 : `.claude/feuille-de-route.md` §20 ; sans numéro : `abonnements-formules.md` §30 | S156,",
  " ; S136 : `abonnements.md` §52, `abonnements.md` §6 ; S253 : `.claude/feuille-de-route.md` §20 | S156,"),
 (" ; S103 : `administration-de-l-editeur.md` §7 ; S133 : `administration-de-l-editeur.md` §3 ;", " ; S133 : `administration-de-l-editeur.md` §3 ;"),
 ("| L109 | S264 : `outillage.md` §33 | — |", "| L109 | — | — |"),
 # partie 5
 ("| API publique REST, webhooks, OAuth 2.0 : refusés (décision de l'éditeur du 15/12/2026) ; Q22.1 et Q23.12 sans objet ; PILIQI n'est que client de l'OAuth de Stripe (S257-Q1) |",
  "| API publique REST, webhooks, OAuth 2.0 : refusés (décision de l'éditeur du 15/12/2026) ; Q22.1 et Q23.12 sans objet ; PILIQI n'est que client de l'OAuth de Stripe (" + ED + ", S257-Q1) |"),
 ("| Page de l'état du service, sur une instance Scaleway à part (S264, question posée à l'éditeur) | `outillage.md` | L109 |",
  "| Page de l'état du service : pas pour l'instant (" + ED + ", S264) | `outillage.md` | aucun |"),
]
t = P.read_text(encoding='utf-8')
for a, b in E:
    n = t.count(a)
    if n != 1:
        sys.exit(f"ECHEC {n} fois : {a[:120]!r}")
    t = t.replace(a, b)
sv = ICI / 'plan.avant.md'
if not sv.exists():
    shutil.copy2(P, sv)
P.write_text(t, encoding='utf-8')
print('ok', len(E), 'remplacements')
