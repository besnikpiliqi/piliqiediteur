import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-F')
from moteur import construire, ecrire, ecrire_journal, lire

D = 'décision de Claude, option recommandée, 19/12/2026'


def faire(F, rep=None, sup=None, ins=None, verifier_contre=None):
    old, new, anciennes, nouvelles = construire(F, rep=rep, sup=sup, ins=ins, verifier_contre=verifier_contre)
    ecrire(F, new)
    ecrire_journal(F, anciennes, nouvelles)
    print('ok', F, len(old), '->', len(new))


# ---------- paiements-et-avoirs.md ----------
F = 'paiements-et-avoirs.md'
old = lire(F)
l38 = old[37]
a38 = "    - L'établissement paie les frais du prestataire sur son propre compte chez lui ; PILIQI"
assert l38.startswith(a38) and l38.endswith("jamais déduits du paiement (décision de Claude).")
n38 = l38.replace(a38, "    - La société paie les frais de Stripe sur son compte Stripe, ou celui que le propriétaire a branché pour l'établissement ; PILIQI")[:-1] + " (" + D + ", S252)."
l49 = old[48]
a49 = "ou un bon d'avoir, dont on saisit le numéro)"
assert l49.count(a49) == 1 and l49.endswith("jamais comme un paiement d'un mode.")
n49 = l49.replace(a49, "ou un bon d'avoir, dont on saisit le numéro et le code de contrôle)")[:-1] + " (" + D + ", S009)."
l68 = old[67]
a68 = "sert de bon d'avoir : son numéro permet d'imputer son crédit"
assert l68.count(a68) == 1 and l68.endswith("tout ce qui reste dû).")
n68 = l68.replace(a68, "sert de bon d'avoir : son numéro et son code de contrôle (ci-dessous) permettent d'imputer son crédit")[:-1] + " (" + D + ", S009)."
faire(F,
      rep={
          38: (n38, ['S252'], "« L'établissement paie les frais du prestataire sur son propre compte chez lui » (compte par établissement, remplacé par le compte Stripe de la société, QP1, 15/12/2026) ; ligne oubliée par la synthèse"),
          49: (n49, ['S009'], "l'imputation d'un bon d'avoir par son seul numéro"),
          68: (n68, ['S009'], "l'imputation d'un bon d'avoir par son seul numéro"),
          20: ("      - Seul un paiement en ligne confirmé au-delà du restant dû fait exception à cette ligne et au total imputé : il s'enregistre en entier, et « Intégrations et paiement en ligne » dit où va l'excédent (décision de Claude, option recommandée, 13/12/2026) (" + D + ", S251).",
               ['S251'], "la condition « Si le paiement en ligne est accepté », levée par la décision de l'éditeur du 15/12/2026 (Stripe)"),
          34: ("    - À distance, le client paie une facture émise par un lien, sur la page de Stripe, par carte bancaire seulement (Apple Pay et Google Pay compris), sur le compte Stripe de la société, ou celui que le propriétaire a branché pour l'établissement de la facture : l'argent va directement à la société, jamais à l'éditeur ; le lien ne propose que le restant dû et cesse quand la facture est soldée (décision du 02/11/2026 ; le restant dû et la fin du lien : décision de Claude ; moyens réduits à la carte par la décision du 15/12/2026) (" + D + ", S248, S252).",
               ['S248', 'S252'], "le paiement depuis la banque et par PayPal (QP2, 15/12/2026) ; « le compte de l'établissement chez son prestataire » (QP1, 15/12/2026)"),
          40: ("    - Le compte Stripe de la société et celui d'un établissement, le lien et sa page, le passage, l'attente, le refus, le trop-perçu, la contestation tardive, le remboursement signalé et le versement : voir « Intégrations et paiement en ligne » (décision de Claude du 13/12/2026) (" + D + ", S252).",
               ['S252'], "« Le compte de l'établissement chez son prestataire » (QP1, 15/12/2026) ; ligne oubliée par la synthèse, de même objet que l. 34"),
      },
      ins={
          47: [("    - Un acompte ne se reçoit que sur un devis émis ou accepté, ni refusé, ni expiré, ni rétracté, ni remplacé, ni transformé : « Ce devis ne peut plus recevoir d'acompte : il est [état]. » ; le devis fait pour un paiement reçu avant tout document s'émet (« Émettre ») dans le même geste que l'enregistrement de l'acompte, avec toutes les mentions d'un devis, et son acceptation se note ensuite comme toute réponse notée (" + D + ", S012).", ['S012'])],
          70: [("    - Un bon d'avoir imprime, sous son numéro, un code de contrôle de huit caractères tirés au hasard, et un code-barres qui porte les deux ; son crédit ne s'impute qu'avec le numéro et ce code, ou par la lecture du code-barres ; cinq codes faux de suite sur un même bon le bloquent jusqu'au lendemain, au calendrier de l'établissement, et s'inscrivent au journal des événements ; chaque imputation d'un bon s'inscrit au journal d'audit, avec le compte qui l'a faite (" + D + ", S009).", ['S009'])],
      },
      verifier_contre={40: "    - Le compte de l'établissement chez son prestataire, le lien et sa page",
                       47: "    - Un devis signé hors de l'établissement",
                       48: "  - Crédit d'avoir :",
                       70: "    - L'avoir d'annulation d'un ticket transformé en facture n'est pas un bon d'avoir",
                       71: "  - Facture en retard :"})

# ---------- demandes-repetees.md ----------
F = 'demandes-repetees.md'
old = lire(F)
l28 = old[27]
a28 = "la validation d'une fiche de comptage, de casse ou de transfert, en sortie comme en entrée, la suppression de son brouillon"
assert l28.count(a28) == 1 and l28.endswith("(décision de Claude du 13/12/2026).")
n28 = l28.replace(a28, "la validation d'une fiche de comptage ou de casse, la suppression de son brouillon")[:-1] + " (" + D + ", S003)."
l32 = old[31]
assert l32.startswith("  - Si le paiement en ligne est accepté (voir « Intégrations et paiement en ligne »), portent aussi chacun")
n32 = l32.replace("  - Si le paiement en ligne est accepté (voir « Intégrations et paiement en ligne »), portent aussi chacun",
                  "  - Paiement en ligne (voir « Intégrations et paiement en ligne ») : portent aussi chacun")
for a, b in [("brancher, reconnecter et couper le compte de paiement en ligne d'un établissement, changer le secret de ses notifications",
              "brancher, reconnecter et couper le compte Stripe de la société ou celui d'un établissement, changer le secret de ses notifications"),
             ("unique dans l'établissement, et un passage", "unique pour son compte Stripe, et un passage")]:
    assert n32.count(a) == 1, a
    n32 = n32.replace(a, b)
assert n32.endswith("(décision de Claude du 13/12/2026).")
n32 = n32[:-1] + " (" + D + ", S251, S252)."
l33 = old[32]
a33 = "ajouter, changer ou retirer le moyen de paiement de l'abonnement, régler une facture de PILIQI due"
assert l33.count(a33) == 1 and l33.endswith("(décision de Claude du 13/12/2026).")
n33 = l33.replace(a33, "ajouter, changer ou retirer le moyen de paiement de l'abonnement, changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année) et annuler une baisse à venir, ces derniers avec l'avant et l'après, régler une facture de PILIQI due")[:-1] + " (" + D + ", S131)."
faire(F,
      rep={
          28: (n28, ['S003'], "la fiche de transfert, « en sortie comme en entrée »"),
          32: (n32, ['S251', 'S252'], "la condition « Si le paiement en ligne est accepté » ; « le compte de paiement en ligne d'un établissement » ; « unique dans l'établissement »"),
          33: (n33, ['S131'], ''),
      },
      sup={31: (['S250'], "le jeton `Idempotency-Key` de l'API et les jetons de ses gestes (jeton de l'API, adresse de webhook, secret, « Essayer »), l'API étant refusée par l'éditeur le 15/12/2026")})

# ---------- catalogue.md ----------
F = 'catalogue.md'
old = lire(F)
l25 = old[24]
assert l25.endswith("ne sont pas gérés (décision de Claude du 10/12/2026).")
n25 = l25[:-1] + " ; pour une entité publique, le délai proposé est 30 jours ; un délai plus long avertit sans refuser : « Un acheteur public paie en 30 jours au plus (50 jours pour un établissement public de santé) : vérifiez le délai de votre marché (code de la commande publique, R. 2192-10). » (" + D + ", S263)."
faire(F,
      rep={
          25: (n25, ['S263'], ''),
          70: ("  - Une référence produit est unique dans l'établissement sans tenir compte de la casse (« ABC » et « abc » sont la même référence) et s'enregistre telle que saisie. Elle est facultative : quand elle manque, elle prend la forme « P » suivie de six chiffres au moins (« P000123 »), tirée d'une séquence de l'établissement, sans code d'établissement ni année ; si cette référence est déjà prise, la séquence passe au numéro suivant, dans la même transaction (" + D + ", S250, S261).",
               ['S250', 'S261'], "« y compris pour un produit reçu par l'API »"),
          71: ("    - La forme « OCC- » suivie du numéro d'ordre du livre de police (« OCC-2027-000045 ») est réservée aux objets d'occasion nés du livre de police : toute autre référence de cette forme, sans tenir compte de la casse, est refusée : « Cette forme de référence est réservée aux objets du livre de police. » (" + D + ", S250, S261).",
               ['S250', 'S261'], "« saisie ou reçue par l'API »"),
      })

# ---------- documents-de-vente.md ----------
F = 'documents-de-vente.md'
old = lire(F)
l142 = old[141]
a142 = "quel que soit l'écran ou l'API."
assert l142.count(a142) == 1 and l142.endswith("seul un nouvel ajout se réunit à une ligne.")
n142 = l142.replace(a142, "quel que soit l'écran.")[:-1] + " (" + D + ", S250)."
faire(F,
      rep={142: (n142, ['S250'], "« ou l'API »")},
      ins={25: [("    - Un brouillon n'est pas une vente : il ne compte ni dans les tuiles « Ventes », ni dans un total, ni dans un graphique ; il ne se compte que dans « À émettre » (" + D + ", H2).", ['H2'])]},
      verifier_contre={25: "  - Une facture brouillon n'a pas de numéro : elle est numérotée à son émission.",
                       26: "  - Numérotation (décision de Claude du 10/12/2026) :"})

# ---------- hebergement-chantiers-location.md ----------
F = 'hebergement-chantiers-location.md'
faire(F,
      ins={41: [("    - Une formule à prix unique d'un hébergement dont la nuitée est exonérée se partage comme un menu (voir « Prix et TVA des ventes », « Restauration ») : la part de l'hébergement est une ligne exonérée, avec le motif « Location d'un logement, hors hébergement », les repas des lignes de leur taux ; la taxe de séjour prend le HT de la ligne d'hébergement ; sans ce motif déclaré, la formule ne se vend pas, avec le message de la nuitée (" + D + ", S011).", ['S011'])]},
      verifier_contre={41: "    - La nuitée d'un meublé de tourisme ou d'une chambre d'hôtes",
                       42: "  - État de la taxe de séjour et reversement"})

# ---------- fichiers sans élément applicable ----------
for F in ['prix-et-tva-des-achats.md', 'devis.md', 'territoires-et-ventes-hors-de-france.md']:
    faire(F)
