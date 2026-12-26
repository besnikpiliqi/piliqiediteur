R='/home/user/piliqiediteur/.claude/rules/'
def edit(f, old, new):
    p=R+f; t=open(p,encoding='utf-8').read()
    assert t.count(old)==1, (f, old[:60], t.count(old))
    open(p,'w',encoding='utf-8').write(t.replace(old,new))
edit('comptabilite.md', "`4711` opérations bancaires à classer (décision de Claude, option recommandée, 19/12/2026, S071, S081).",
 "`4711` opérations bancaires à classer ; `4579` « Associés – Acomptes sur dividendes à payer », sous `457` (S308) (décision de Claude, option recommandée, 19/12/2026, S071, S081).")
edit('comptabilite-cloture-banque-et-tresorerie.md',
 "jusqu'à son affectation, saisie ensuite ; d'ici là,",
 "jusqu'à son affectation, saisie ensuite, `1209` « Acomptes sur dividendes » gardant son solde à part, jamais fondu dans `120` (S308) ; d'ici là,")
p=R+'lois-a-relire.md'; t=open(p,encoding='utf-8').read()
def append_bullet(t, start, add):
    i=t.index(start); j=t.index("\n",i)
    return t[:j]+add+t[j:]
t=append_bullet(t,"- **S224** (source non officielle)",
 " Aussi **S308** (source non officielle) · Code de commerce, L. 232-12, L. 232-17 et R. 232-17 (Légifrance), et PCG, art. 1211-12, 1214-44, 1214-45, 821-1 et 822-1 (recueil de l'ANC) : acompte sur un bilan certifié par un commissaire aux comptes, au plus le bénéfice de ce bilan, décidé par le gérant, le conseil d'administration ou le directoire ; répétition seulement si la distribution était irrégulière et que l'associé le savait ou ne pouvait l'ignorer ; la ligne de la liasse qui reprend `1209` est à vérifier. Règles : `missions-du-cabinet.md`, « L'acompte sur dividende, décidé par » ; `comptabilite-cloture-banque-et-tresorerie.md`, « `1209` « Acomptes sur dividendes » gardant ».")
t=append_bullet(t,"- **S228** (source non officielle)",
 " Aussi **S309** (source non officielle) · Code monétaire et financier, L. 561-9, L. 561-10 (modifié par la loi n° 2025-1249 du 22/12/2025), L. 561-10-1, L. 561-10-2 et R. 561-12 (Légifrance), NPLAB (référentiel normatif de l'Ordre) et règlement (UE) 2024/1624, art. 26, § 2, et 90 : niveaux de risque, vigilance renforcée en cas de risque élevé (L. 561-10-1 ou L. 561-10-2 : lequel ?), mesures complémentaires (personne politiquement exposée, pays listé), revue au plus tous les ans ou tous les cinq ans à partir du 10/07/2027 ; la désignation du responsable du dispositif vaut-elle l'habilitation de la NPLAB, § 35 ? Règles : `equipe-du-cabinet.md`, « Le niveau de risque se choisit » et « Un dossier en « Vigilance renforcée » ».")
open(p,'w',encoding='utf-8').write(t)
