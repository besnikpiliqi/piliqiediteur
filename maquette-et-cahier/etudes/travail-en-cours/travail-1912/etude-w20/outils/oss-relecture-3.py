R='/home/user/piliqiediteur/.claude/rules/'
def edit(f, old, new):
    p=R+f; t=open(p,encoding='utf-8').read()
    assert t.count(old)==1, (f, old[:70], t.count(old))
    open(p,'w',encoding='utf-8').write(t.replace(old,new))
G='guichet-unique-oss.md'
# l.29 : défauts 1, 3, 5
edit(G,"Une fin notée après sa date d'effet liste dans l'« À faire » de l'espace de la société les documents dont une ligne du guichet est datée depuis cette date, à régulariser directement auprès du pays du client avec le comptable ; ils n'entrent dans aucune déclaration et leur TVA reste en `44575` jusqu'à l'écriture saisie de qui tient la comptabilité (",
 "Une fin notée après sa date d'effet liste dans l'« À faire » de l'espace de la société, à qui y voit la TVA de la société, les documents dont la TVA d'une ligne du guichet devient exigible depuis cette date (voir « Trimestre d'une ligne »), à régulariser directement auprès du pays du client avec le comptable ; ils n'entrent dans aucune déclaration et leur TVA reste en `44575` jusqu'à une écriture saisie de qui tient la comptabilité ; dans un exercice « Tenue hors de PILIQI », la liste le dit seulement (")
# l.55 : défaut 5
edit(G,"Un avoir émis après la date d'effet de la fin, avant le dépôt noté de la déclaration finale, y entre en correction (règlement 282/2011, art. 61, § 1 ; décision de Claude, option recommandée, 20/12/2026, QW20-3).",
 "Un avoir émis depuis la date d'effet de la fin, avant le dépôt noté de la déclaration finale, y entre dans les trois ans : déduit de ses lignes s'il corrige une ligne de son trimestre, en correction s'il corrige une ligne d'un trimestre précédent (règlement 282/2011, art. 61, § 1, et 61 bis, § 1 ; guide de l'OSS, partie 2, question 11 ; décision de Claude, option recommandée, 20/12/2026, QW20-3).")
# l.68 : défaut 2
edit(G,"et le total à payer déclaré, prérempli de celui de la déclaration préparée (QW20-2) ;",
 "et le total à payer déclaré, prérempli de celui de la déclaration préparée (QW20-2) ; dès son dépôt noté, le total à payer de la déclaration est ce total déclaré ;")
# l.69 : défauts 2 et 4
edit(G,"une note de paiement déjà affectée ne se remplace que par une note du même montant et de la même déclaration, sinon qui tient la comptabilité extourne d'abord son affectation, et l'opération revient à affecter (décision de Claude, 20/12/2026, QW19-3).",
 "une note de paiement déjà affectée ne se remplace que par une note du même montant et de la même déclaration, sinon son affectation se défait d'abord (voir « Comptabilité de la société : clôture, banque et trésorerie », « Banque ») ; une note de dépôt déjà écrite ne se remplace que par une note du même total déclaré, sinon PILIQI extourne l'écriture du dépôt par une extourne liée et la refait d'après la nouvelle note, au brouillard quand le total déclaré diffère du préparé (décision de Claude, 20/12/2026, QW19-3).")
# l.82 : défauts 1, 2, mineur
edit(G,"une déclaration sans écart ni pays négatif, « néant » comprise, n'a pas d'écriture",
 "une déclaration sans écart ni pays négatif, « néant » comprise, dont le total déclaré est celui de la déclaration préparée, n'a pas d'écriture")
edit(G,"et entre à l'« À faire » de qui tient la comptabilité, qui la complète (décision de Claude, option recommandée, 20/12/2026, QW20-2).",
 "et entre à l'« À faire » de qui tient la comptabilité, qui la complète ; dans un exercice « Tenue hors de PILIQI », ce brouillard ne naît pas : l'écriture du dépôt se génère d'après la déclaration préparée, et l'écart entre les deux totaux s'affiche seulement sur la déclaration notée (décision de Claude, option recommandée, 20/12/2026, QW20-2).")
edit(G,"(guide de l'OSS, partie 2, questions 11 et 13). L'avoir d'une ligne",
 "(règlement 282/2011, art. 63, 2e alinéa ; guide de l'OSS, partie 2, questions 11 et 13, et partie 3, question 5). L'avoir d'une ligne")
edit(G,"à son dépôt noté si son total à payer est nul, sinon par ses paiements affectés.",
 "à l'écriture de son dépôt si son total à payer est nul, sinon par ses paiements affectés.")
# l.102 S293 : défaut 5
edit(G,"rappels comptés pour l'exclusion, un impayé de moins de 100 € par période n'y entrant pas (§ 80 et 90).",
 "rappels comptés pour l'exclusion, un impayé de moins de 100 € par période n'y entrant pas (§ 80 et 90) ; avoir émis entre la date d'effet de la fin et le dépôt de la déclaration finale (art. 61, § 1, et 61 bis, § 1 ; QW20-3).")
# comptabilite l.39 : défaut 2
edit('comptabilite.md',"déclaration du guichet unique (OSS) déposée qui a un écart ou un pays négatif,",
 "déclaration du guichet unique (OSS) déposée qui a un écart, un pays négatif ou un total déclaré différent du préparé,")
# isolation l.38 : défaut 3
edit('isolation-espace-de-la-societe.md',"les listes de l'« À faire » de l'inscription notée et des avoirs à régulariser hors du guichet, qu'il voit seul, nomment chaque document et son établissement (voir « Guichet unique OSS », « Inscription notée », « Avoir d'une ligne du guichet », « Registre »)",
 "les listes de l'« À faire » de l'inscription notée, de la fin notée après sa date d'effet et des avoirs à régulariser hors du guichet, qu'il voit seul, nomment chaque document et son établissement (voir « Guichet unique OSS », « Inscription notée », « Fin de l'inscription », « Avoir d'une ligne du guichet », « Registre »)")
# banque l.36 : défaut 4 (ajout à la fin du sous-point, sans nouvelle ligne)
p=R+'comptabilite-cloture-banque-et-tresorerie.md'; t=open(p,encoding='utf-8').read()
i=t.index("  - PILIQI propose chaque rapprochement sans rien créer"); j=t.index("\n",i)
t=t[:j]+" Une affectation se défait par l'extourne liée de son écriture, par qui affecte la banque ; ses lettrages se délettrent, et l'opération revient à affecter (décision de Claude, option recommandée, 20/12/2026, QW19-3)."+t[j:]
open(p,'w',encoding='utf-8').write(t)
