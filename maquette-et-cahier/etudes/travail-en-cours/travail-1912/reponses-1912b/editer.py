import sys
RACINE = "/home/user/piliqiediteur/.claude/rules/"
E = {}
def r(fichier, ancien, nouveau):
    E.setdefault(fichier, []).append((ancien, nouveau))

F = "abonnements-formules.md"
r(F, "les factures en plus, par 10, de 30 à 490 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus : 30 à 490 est le nombre de factures choisi par mois, les 20 comprises dedans, et chaque facture au-dessus des 20 comprises coûte 0,20 € HT par mois (30 factures font 10 en plus, soit 2,00 € HT ; 490 factures font 470 en plus, soit 94,00 € HT) ; chaque facture au-delà du nombre choisi, 20 sans l'option, 0,30 € HT, comptée à la fin du mois ; 500 factures ou plus par mois : sur devis, un nombre tapé au-dessus de 490 ouvrant « Demander un devis » (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; 20 factures comprises, factures ajoutées au forfait à 0,20 € HT chacune et, au-delà des factures du forfait, 0,30 € HT : décision de l'éditeur du 19/12/2026, S097 ; 30 à 490, les 20 comprises dedans : décision de Claude, option recommandée, 19/12/2026, S097, question posée à l'éditeur ; décision de Claude, option recommandée, 19/12/2026, S108).",
  "les factures en plus, par 10, de 30 à 490 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus : le nombre choisi s'ajoute aux 20 comprises, et le nombre de factures du mois est 20 plus ce nombre (30 en plus font 50 factures par mois et coûtent 6,00 € HT ; 490 en plus font 510 factures et coûtent 98,00 € HT) ; chaque facture au-delà du nombre de factures du mois, 20 sans l'option, 0,30 € HT, comptée à la fin du mois (à l'année, au-delà du nombre de l'année : ci-dessous, « Paiement chaque mois ou à l'année ») ; au-delà de 490 factures en plus par mois : sur devis, un nombre tapé au-dessus de 490 ouvrant « Demander un devis » (décision de l'éditeur du 16/12/2026 et décision de l'éditeur du 17/12/2026 ; 20 factures comprises, factures ajoutées au forfait à 0,20 € HT chacune et, au-delà des factures du forfait, 0,30 € HT : décision de l'éditeur du 19/12/2026, S097 ; le nombre choisi s'ajoute aux 20 comprises : décision de l'éditeur du 19/12/2026, S097-30 ; devis au-delà de 490 en plus : décision de Claude, option recommandée, 19/12/2026, S097-30, question posée à l'éditeur ; décision de Claude, option recommandée, 19/12/2026, S108).")
r(F, "- Devis de 500 factures ou plus par mois : « Demander un devis » ouvre « Écrire à l'éditeur » avec le sujet « Devis pour 500 factures ou plus » ; le devis accepté devient une formule datée propre à cette société, écrite par deux opérateurs ; d'ici là, la société garde sa formule, au plus 490 factures choisies par mois, et chaque facture au-delà à 0,30 € HT ;",
  "- Devis au-delà de 490 factures en plus par mois (plus de 510 factures par mois) : « Demander un devis » ouvre « Écrire à l'éditeur » avec le sujet « Devis pour plus de 510 factures par mois » ; le devis accepté devient une formule datée propre à cette société, écrite par deux opérateurs ; d'ici là, la société garde sa formule, au plus 490 factures en plus par mois, et chaque facture au-delà à 0,30 € HT ;")
r(F, "(décision de Claude, option recommandée, 19/12/2026, QM173 ; décision de Claude, option recommandée, 19/12/2026, S097, question posée à l'éditeur ; isolation de la formule propre",
  "(décision de Claude, option recommandée, 19/12/2026, QM173 ; plus de 510 factures par mois : décision de Claude, option recommandée, 19/12/2026, S097-30, question posée à l'éditeur ; isolation de la formule propre")
r(F, "rien ne s'arrête au-delà du nombre choisi, ni une facture,",
  "rien ne s'arrête au-delà du nombre de factures du mois ou de l'année, ni une facture,")
r(F, "avec ou sans e-mail, un jour où il est actif à un moment de ce jour ;",
  "avec ou sans e-mail, suspendu ou non, chaque jour où il existe à un moment de ce jour, jusqu'à son retrait ;")
r(F, "(décision de l'éditeur du 16/12/2026 ; propriétaire, tout autre compte, seuls les comptes actifs : décision de l'éditeur du 19/12/2026, S138 ; décision de Claude, option recommandée, 19/12/2026, QM160).",
  "(décision de l'éditeur du 16/12/2026 ; propriétaire, tout autre compte, seuls les comptes actifs : décision de l'éditeur du 19/12/2026, S138 ; compte suspendu compté jusqu'à son retrait : décision de l'éditeur du 19/12/2026, S138-jour ; décision de Claude, option recommandée, 19/12/2026, QM160).")
r(F, "- Un compte suspendu tout le jour n'est pas actif ce jour-là ; un compte d'administrateur,",
  "- Un compte suspendu compte, tant qu'il n'est pas retiré ; un compte d'administrateur,")
r(F, "et un membre du cabinet compte chaque jour où il est actif ;",
  "et un membre du cabinet compte chaque jour, suspendu ou non, jusqu'à son retrait ;")
r(F, "(établissement fermé ou cédé : décision de l'éditeur du 19/12/2026, S138 ; compte suspendu, compte de plusieurs établissements, membre du cabinet et alerte : décision de Claude, option recommandée, 19/12/2026, S138, question posée à l'éditeur).",
  "(établissement fermé ou cédé : décision de l'éditeur du 19/12/2026, S138 ; compte suspendu : décision de l'éditeur du 19/12/2026, S138-jour ; compte de plusieurs établissements, membre du cabinet et alerte : décision de Claude, option recommandée, 19/12/2026, S138-jour).")
r(F, "il ne change jamais (décision de Claude, option recommandée, 14/12/2026 ; factures reçues : décision de Claude, option recommandée, 19/12/2026, QM155 ; décision de Claude, option recommandée, 19/12/2026, S109).",
  "il ne change jamais (décision de Claude, option recommandée, 14/12/2026 ; factures reçues : décision de Claude, option recommandée, 19/12/2026, QM155 ; table de totaux par jour : décision de l'éditeur du 19/12/2026, S109).")
r(F, "- À 80 % du nombre de factures choisi, à ce nombre et à la première facture au-delà, l'« À faire » de l'espace de la société, un bandeau de la page « Abonnement » et un e-mail par seuil et par mois le disent",
  "- À 80 % du nombre de factures du mois, ou, à l'année, du nombre de l'année, à ce nombre et à la première facture au-delà, l'« À faire » de l'espace de la société, un bandeau de la page « Abonnement » et un e-mail par seuil et par mois, ou par année payée, le disent")
r(F, "(décision de Claude, option recommandée, 19/12/2026, QM172 ; décision de Claude, option recommandée, 19/12/2026, S110, S098).",
  "(décision de Claude, option recommandée, 19/12/2026, QM172 ; décision de Claude, option recommandée, 19/12/2026, S110, S098 ; nombre de l'année : décision de l'éditeur du 19/12/2026, S097-an).")
r(F, "la Simple, « Chaque mois » et 20 factures choisis d'office,",
  "la Simple, « Chaque mois » et aucune facture en plus choisis d'office (20 factures par mois),")
r(F, "; les factures au-delà restent à 0,30 € HT, comptées et payées chaque mois, sans remise ; question ouverte (piste de l'éditeur du 19/12/2026) : à l'année, compter les factures sur l'année payée, douze fois le nombre choisi du mois (240 sans l'option), chaque facture comptée s'en déduisant quel que soit son mois, chaque facture au-delà du nombre de l'année à 0,30 € HT, sans remise, comptée à la fin de son mois et facturée le 1er du mois suivant, un nombre monté en cours d'année ajoutant (nouveau nombre du mois − ancien) × 12 × jours qui restent ÷ jours de l'année, arrondi à la facture du dessus, et les alertes lisant le nombre de l'année et ce qui en reste ; tant que l'éditeur n'a pas répondu, la règle de cette ligne vaut (`organisation-du-travail.md`, « Une recommandation ne remplace jamais ») (question posée à l'éditeur, 19/12/2026, S097) (décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, S116 ; résiliation plus tôt : décision de l'éditeur du 19/12/2026, S100).",
  "; à l'année, les factures se comptent sur l'année payée : le nombre de l'année est douze fois le nombre de factures du mois (240 sans l'option), chaque facture comptée s'en déduit quel que soit son mois, et chaque facture au-delà du nombre de l'année coûte 0,30 € HT, sans remise, comptée à la fin de son mois et facturée le 1er du mois suivant ; un nombre monté en cours d'année ajoute au nombre de l'année (nouveau nombre du mois − ancien) × 12 × jours qui restent, le jour de la hausse compris, ÷ jours de l'année payée, arrondi à la facture du dessus ; les alertes lisent le nombre de l'année et ce qui en reste (décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, S116 ; résiliation plus tôt : décision de l'éditeur du 19/12/2026, S100 ; factures comptées sur l'année : décision de l'éditeur du 19/12/2026, S097-an).")
r(F, "(décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM170 ; décision de Claude, option recommandée, 19/12/2026, S103, question posée à l'éditeur).",
  "(décision de l'éditeur du 17/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM170 ; suspension pour faute non remboursée : décision de l'éditeur du 19/12/2026, S103).")

F = "abonnements.md"
r(F, "le 1er du mois, une facture part pour les factures au-delà du mois écoulé, seulement s'il y en a (",
  "le 1er du mois, une facture part pour les factures au-delà du nombre de l'année comptées le mois écoulé, seulement s'il y en a (voir « Abonnements · formules », « Paiement chaque mois ou à l'année ») (factures comptées sur l'année : décision de l'éditeur du 19/12/2026, S097-an ; ")

F = "vitesse-et-tables-de-totaux.md"
r(F, "hors le compte des factures (ci-dessus, « Chaque table de totaux est une table » ; décision de Claude, option recommandée, 19/12/2026, S109, question posée à l'éditeur) ;",
  "hors le compte des factures (ci-dessus, « Chaque table de totaux est une table » ; décision de l'éditeur du 19/12/2026, S109) ;")

F = "tableau-de-bord.md"
r(F, "(seuils des factures : « À 80 % du nombre de factures choisi » ;",
  "(seuils des factures : « À 80 % du nombre de factures du mois » ;")

F = "comptabilite.md"
r(F, "- Régime micro, alertes (décision de Claude, option recommandée, 19/12/2026, S067, question posée à l'éditeur) :",
  "- Régime micro, alertes (décision de l'éditeur du 19/12/2026, S067-1) :")

F = "integrations-et-paiement-en-ligne.md"
r(F, "détail : décision de Claude, option recommandée, 19/12/2026, S257-Q1, question posée à l'éditeur)",
  "un seul bouton, PILIQI ne créant aucun compte : décision de l'éditeur du 19/12/2026, S257-Q1)")
r(F, "(décision de Claude, option recommandée, 19/12/2026, S252) (décision de Claude, option recommandée, 19/12/2026, S257-Q3, question posée à l'éditeur).",
  "(décision de Claude, option recommandée, 19/12/2026, S252) (quinze mois puis débranchement : décision de l'éditeur du 19/12/2026, S257-Q3).")

ok = True
for fichier, paires in E.items():
    chemin = RACINE + fichier
    texte = open(chemin, encoding="utf-8").read()
    for ancien, nouveau in paires:
        n = texte.count(ancien)
        if n != 1:
            print("ÉCHEC", fichier, n, ancien[:90]); ok = False; continue
        texte = texte.replace(ancien, nouveau)
    if ok and "--ecrire" in sys.argv:
        open(chemin, "w", encoding="utf-8").write(texte)
print("ok" if ok else "pas écrit")
