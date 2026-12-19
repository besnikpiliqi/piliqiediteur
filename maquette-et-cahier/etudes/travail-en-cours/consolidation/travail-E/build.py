# Construit les fichiers du groupe E et leurs journaux.
import json, os, sys

R = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
ORIG = R + 'travail-E/orig/'
NOUV = R + 'nouveau/'
JOUR = R + 'journal/'
os.makedirs(JOUR, exist_ok=True)

M = lambda *s: '(décision de Claude, option recommandée, 19/12/2026, ' + ', '.join(s) + ')'
NEWF = 'comptabilite-cloture-banque-et-tresorerie.md'


def lire(f):
    t = open(ORIG + f, encoding='utf-8').read()
    assert t.endswith('\n')
    return t[:-1].split('\n')


def sub(texte, ancien, nouveau):
    assert texte.count(ancien) == 1, (ancien, texte)
    return texte.replace(ancien, nouveau)


def fin(texte, ancienne_fin, nouvelle_fin):
    assert texte.endswith(ancienne_fin), (ancienne_fin, texte[-80:])
    return texte[: len(texte) - len(ancienne_fin)] + nouvelle_fin


class Plan:
    """Sorties : dict fichier -> liste d'entrées ; journal de l'ancien fichier."""

    def __init__(self, f):
        self.f = f
        self.vieux = lire(f)
        self.sorties = {}
        self.supprimees = {}
        self.utilisees = set()

    def vieille(self, sortie, n, texte=None, S=None, disparait=''):
        assert n not in self.utilisees, n
        self.utilisees.add(n)
        t = self.vieux[n - 1] if texte is None else texte
        self.sorties.setdefault(sortie, []).append(('old', n, t, S or [], disparait))

    def neuve(self, sortie, texte, S):
        self.sorties.setdefault(sortie, []).append(('new', None, texte, S, ''))

    def supprime(self, n, S, disparait, remplacee_par=None):
        assert n not in self.utilisees, n
        self.utilisees.add(n)
        self.supprimees[n] = (S, disparait, remplacee_par)

    def garde(self, sortie, a, b):
        for n in range(a, b + 1):
            self.vieille(sortie, n)

    def ecrire(self):
        assert self.utilisees == set(range(1, len(self.vieux) + 1)), sorted(set(range(1, len(self.vieux) + 1)) - self.utilisees)
        anciennes, nouvelles = [], []
        for sortie, entrees in self.sorties.items():
            with open(NOUV + sortie, 'w', encoding='utf-8') as fh:
                fh.write('\n'.join(e[2] for e in entrees) + '\n')
            for i, (k, n, t, S, disp) in enumerate(entrees, 1):
                ref = f'{sortie}:{i}'
                if k == 'new':
                    nouvelles.append({'nouvelle': ref, 'S': S})
                    continue
                old = self.vieux[n - 1]
                if t == old:
                    assert not S, (n, S)
                    etat = 'inchangée' if sortie == self.f else 'déplacée'
                else:
                    assert S, n
                    etat = 'réécrite'
                anciennes.append({'ligne': n, 'etat': etat, 'nouvelle': ref, 'S': S, 'disparait': disp})
        for n, (S, disp, par) in self.supprimees.items():
            anciennes.append({'ligne': n, 'etat': 'supprimée', 'nouvelle': par, 'S': S, 'disparait': disp})
        anciennes.sort(key=lambda e: e['ligne'])
        j = {'fichier': self.f, 'anciennes': anciennes, 'nouvelles_sans_ancienne': nouvelles}
        with open(JOUR + self.f + '.json', 'w', encoding='utf-8') as fh:
            json.dump(j, fh, ensure_ascii=False, indent=1)
            fh.write('\n')


# ---------------------------------------------------------------- comptabilite.md
p = Plan('comptabilite.md')
V = p.vieux
F1, F2 = 'comptabilite.md', NEWF
p.garde(F1, 1, 11)
l110 = V[109]
p.vieille(F1, 12, "- Dans la Complète (voir « Abonnements »), PILIQI tient toute la comptabilité générale de la société, même sans cabinet lié : plan de comptes, journaux par établissement, écritures générées depuis chaque document et écritures saisies, pièces justificatives, lettrage, rapprochement bancaire, grand livre, balance, immobilisations et amortissements, charges et produits constatés d'avance, provisions, stocks de clôture, TVA, clôture et réouverture de l'exercice, comptes annuels et liasse fiscale, fichier des écritures comptables (FEC) conforme et son contrôle, piste d'audit fiable, conservation (décision du 09/12/2026 ; formule : décision de l'éditeur du 18/12/2026) " + M('S051') + '.',
          ['S051'], "« PILIQI tient toute la comptabilité générale de chaque société » : dans toutes les formules ; la règle vaut seulement dans la Complète")
p.neuve(F1, "  - Dans les autres formules, chaque exercice est « Tenue hors de PILIQI » (ci-dessous, « Tenue hors de PILIQI par mon expert-comptable ») : les écritures générées se font toujours et s'exportent au format du FEC ; la TVA en temps réel, la CA3 notée, les charges et la « Trésorerie » de l'Étendue marchent sans elle ; le micro-entrepreneur garde son livre des recettes (formule : décision de l'éditeur du 18/12/2026) " + M('S051') + '.', ['S051'])
p.garde(F1, 13, 13)
p.vieille(F1, 14, fin(sub(V[13], '- Le propriétaire choisit,', '- Dans la Complète, le propriétaire choisit,'), '(décisions du 09/12/2026) :', '(décisions du 09/12/2026) ' + M('S051') + ' :'),
          ['S051'], "le choix de la tenue hors de la Complète")
p.garde(F1, 15, 16)
p.vieille(F1, 17, fin(V[16], 'pour cet expert-comptable.', "pour cet expert-comptable. Hors de la Complète, l'export se télécharge par le propriétaire seul, avec la double authentification, et s'inscrit au journal d'audit de la société ; rien ne se fige ni ne se clôture, et les « À faire » de la comptabilité (mois à figer, `4711`) n'existent pas ; ceux de la banque vont à qui voit la banque de la société " + M('S065') + '.'),
          ['S065'], '')
p.garde(F1, 18, 43)
p.vieille(F1, 44, fin(V[43], 'gardé pour régler une facture en `411`, comme un paiement ;', "gardé pour régler une facture en `411`, comme un paiement : `1651` au débit, `411` du client au crédit, journal `CA-DG` de l'établissement " + M('S056') + ' ;'),
          ['S056'], '')
p.garde(F1, 45, 46)
p.neuve(F1, "    - celle d'un particulier (« Créée par le livre de police » ou « Créée par le dépôt-vente ») va au crédit de `401`, sur un seul compte auxiliaire par établissement, « Rachats et dépôts de particuliers [code de l'établissement] » ; son libellé et `PieceRef` ne portent que le numéro de la facture et le numéro d'ordre du livre, jamais le nom, l'adresse ni la pièce d'identité de la personne, qui ne sortent jamais du livre de police ; un entrepreneur individuel ou une personne morale garde son compte de fournisseur " + M('S055') + ' ;', ['S055'])
p.vieille(F1, 47, fin(V[46], '`401` ou `4216` (note de frais) au crédit ;', "`401` ou `4216` (note de frais) au crédit ; la note de frais d'un compte que la société déclare « dirigeant non salarié » va au crédit de `4682` « Notes de frais des dirigeants à rembourser » (subdivision de PILIQI sous `468`), jamais en `4216` " + M('S071') + ' ;'),
          ['S071'], '')
p.garde(F1, 48, 49)
p.vieille(F1, 50, "  - déclaration de TVA notée ou copiée : son écriture de liquidation au journal `TV`, à la date du dépôt, jamais depuis les soldes des comptes : chaque compte de TVA de la période est soldé par les montants enregistrés que compte `TvaDeLaPeriode`, en centimes ; `44551` reçoit la TVA nette due (ligne 28), `44567` le crédit à reporter (ligne 27) et `44583` le remboursement demandé (ligne 26) de la déclaration ; l'écart d'arrondi à l'euro va en `658` quand la TVA déclarée est la plus haute, en `758` sinon (voir « Déclaration de TVA », « Arrondi »), tant qu'il ne dépasse pas 1 € par ligne de taux de la déclaration ; au-delà, l'écriture n'est pas générée : elle naît au brouillard, préremplie, sa pièce la CA3, et entre à l'« À faire » de qui tient la comptabilité, qui la complète des ventes faites hors de PILIQI " + M('S042', 'S054') + ' ;',
          ['S042', 'S054'], "« ses montants lus de la déclaration » : seuls `44551`, `44567` et `44583` les lisent de la déclaration, les comptes de TVA de la période étant soldés par les montants enregistrés ; l'écart sans compte fixé")
for t in [
    "  - paiement d'une facture d'achat ou règlement d'un déposant en espèces : `401` (compte du fournisseur, ou celui des rachats et dépôts de particuliers) au débit, `530` au crédit, journal `CA-ESP` de l'établissement ; noté par un autre mode, il n'a pas d'écriture : l'affectation de son opération de banque l'écrit (voir `" + NEWF + "`, « contre une facture d'achat validée ») " + M('S056') + ' ;',
    "  - paiement du mode « Reprise » : `401` au débit (le compte des rachats et dépôts de particuliers pour une reprise à un particulier, le compte du fournisseur pour un entrepreneur individuel ou une personne morale), `411` du client au crédit, journal `AC` de l'établissement " + M('S056') + ' ;',
    "  - facture finale qui impute un acompte : `4191` au débit, `411` du client au crédit, pour le TTC de l'acompte imputé ; la régularisation de TVA de l'acompte suit les comptes de TVA de la facture " + M('S056') + ' ;',
    "  - remboursement d'une détaxe au visa noté : la TVA de la vente détaxée, `44571…` de son taux au débit, `411` du client au crédit, puis le remboursement, `411` au débit et le compte de son mode au crédit " + M('S056') + ' ;',
    "  - TVA collectée d'un cadeau déjà déduit (voir « Charges et TVA », « Cadeaux ») : le compte de la charge au débit, `44571…` de son taux au crédit, journal `CH`, à la date de la déclaration en cours " + M('S056') + ' ;',
    "  - régularisation du prorata : `44566` au débit et le compte de la charge au crédit pour une hausse, l'inverse pour une baisse, journal `CH`, à la date de la confirmation du prorata définitif " + M('S056') + ' ;',
    "  - écart de comptage d'une caisse : pas d'écriture générée ; l'écart gardé entre dans « Pièces » pour qui tient la comptabilité, qui saisit `530` contre `658` ou `758`, sa pièce l'écart du comptage " + M('S056') + ' ;',
]:
    p.neuve(F1, t, ['S056'])
p.garde(F1, 51, 52)
p.vieille(F1, 53, fin(sub(V[52], 'ou `4674` « Remboursements', 'ou `4684` « Remboursements'), 'rapprochée comme le dit « Banque » ;', 'rapprochée comme le dit « Banque » ' + M('S081') + ' ;'),
          ['S081'], '`4674`, mal rangé sous `467` pour un solde créditeur')
p.garde(F1, 54, 57)
p.vieille(F1, 58, "  - Trésorerie : `530` caisse, un seul compte pour tous les établissements, chaque écriture désignant son établissement par son journal (`CA-ESP-[code]`), le grand livre et la balance pouvant se filtrer par journal ; `5115` cartes, `5116` virements et prélèvements, `5117` titres-restaurant et chèques-vacances, `5118` paiements en ligne, à encaisser (sous `511`) " + M('S091') + '.',
          ['S091'], "« `530` caisse de chaque établissement », qui laissait croire à un compte par établissement")
p.vieille(F1, 59, "  - Tiers : `4216` notes de frais ; `4471` taxe de séjour ; `4671` débours ; `4672` produits à recevoir divers ; `4673` TVA étrangère à régulariser ; `4681` charges à payer diverses ; `4682` « Notes de frais des dirigeants à rembourser » ; `4684` « Remboursements aux clients à rapprocher » ; `4711` opérations bancaires à classer " + M('S071', 'S081') + '.',
          ['S071', 'S081'], '`4674`')
p.garde(F1, 60, 66)
p.vieille(F1, 67, fin(sub(V[66], 'une nouvelle production du même exercice donne le même fichier ;', "« Télécharger » rend toujours le FEC déjà produit, à l'identique ; « Produire de nouveau » donne un nouveau fichier, gardé à côté du précédent avec sa date, son empreinte et son auteur, dont seuls `EcritureLet` et `DateLet` peuvent différer, le lettrage étant celui en vigueur ce jour-là ; la page liste chaque FEC produit de l'exercice ;"), 'le FEC remis par le cabinet se garde de même.', 'le FEC remis par le cabinet se garde de même ' + M('S043') + '.'),
          ['S043'], "« une nouvelle production du même exercice donne le même fichier »")
p.garde(F1, 68, 68)
p.vieille(F1, 89, fin(V[88], "; ce qu'il lui tient en plus (clôture, inventaire, comptes annuels, liasse, FEC), dont la loi le dispense (L. 123-28 ; CGI, art. 50-0), attend la décision de l'éditeur.", "; il ne lui tient rien d'autre (ni clôture, ni inventaire, ni comptes annuels, ni liasse, ni FEC), dont la loi le dispense (L. 123-28 ; CGI, art. 50-0), dans aucune formule " + M('S067', "question posée à l'éditeur") + '.'),
          ['S067'], "« attend la décision de l'éditeur » (option a écrite, question posée à l'éditeur) ; la ligne vient après « Documentation », la suite du fichier passant dans " + NEWF)
p.neuve(F1, "- Comptes annuels, liasse fiscale, bilan d'ouverture, clôture et à-nouveaux, travaux d'inventaire, immobilisations, banque, contrôles, trésorerie, impôts et taxes : voir « Comptabilité de la société : clôture, banque et trésorerie » (`" + NEWF + "`).", ['partage'])
# second fichier
for t in V[0:5]:
    p.neuve(F2, t, ['partage'])
p.neuve(F2, '# Comptabilité de la société : clôture, banque et trésorerie', ['partage'])
p.neuve(F2, '', ['partage'])
p.neuve(F2, "Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Ce fichier est la partie « Comptes annuels, liasse fiscale, bilan d'ouverture, clôture et à-nouveaux, travaux d'inventaire, immobilisations, banque, contrôles, trésorerie, impôts et taxes » de « Comptabilité de la société », mise à part le 19/12/2026 pour la taille ; ses règles sont de celles-là, et les deux se lisent ensemble.", ['partage'])
p.neuve(F2, '', ['partage'])
p.neuve(F2, "## Décisions de l'éditeur", ['partage'])
p.neuve(F2, '', ['partage'])
p.garde(F2, 69, 85)
p.neuve(F2, "- Clôture et à-nouveaux : la clôture d'un exercice génère, au journal `AN` de l'exercice suivant, à son premier jour, l'écriture d'à-nouveaux des comptes des classes 1 à 5, par compte et par compte auxiliaire, le résultat de l'exercice en `120` (bénéfice) ou `129` (perte) (intitulés du plan de 2025 : « Résultat de l'exercice - bénéfice », « Résultat de l'exercice – perte »), jusqu'à son affectation, saisie ensuite ; d'ici là, les pages de l'exercice suivant montrent des soldes d'ouverture « provisoires », jamais enregistrés " + M('S069') + '.', ['S069'])
p.garde(F2, 86, 88)
p.neuve(F2, "- Immobilisations et inventaire : une ligne de charge cochée « Immobilisation » validée crée une fiche d'immobilisation (compte, libellé, base HT et TVA non déductible comprise, date de mise en service saisie, durée saisie), donnée de la société ; PILIQI calcule seulement l'amortissement linéaire au prorata des jours (année de 360 jours), et propose à la clôture l'écriture `6811` contre `28…` au journal `IN`, que qui tient la comptabilité valide ou corrige ; le dégressif, les composants, les charges et produits constatés d'avance et les provisions se saisissent en écritures d'inventaire, PILIQI n'en calculant aucun " + M('S068') + '.', ['S068'])
p.garde(F2, 90, 92)
p.vieille(F2, 93, "    - Paiement en ligne (voir « Intégrations et paiement en ligne ») : une opération se propose aussi contre un versement de Stripe, du compte Stripe de la société ou de celui d'un établissement, à qui a dans sa portée chaque établissement dont ce versement compte un paiement, ses parts remplies (`5118`, frais de Stripe ou `4711`) (décision de Claude du 13/12/2026) " + M('S252') + '.',
          ['S252'], "« Si le paiement en ligne est accepté » (Stripe accepté le 15/12/2026) ; « un versement du prestataire […] d'un établissement de la portée de la personne » : le compte peut être celui de la société")
p.garde(F2, 94, 109)
p.supprime(110, ['S051'], "« Elle remplace comptabilite.md l. 12. » ; le reste est réécrit à la place de l. 12", 'comptabilite.md:12')
p.vieille(F2, 111, fin(sub(V[110], "l'échéance « TVA de [mois] (CA3) » montre la ligne 32 de la CA3 que le cabinet lié a préparée, dès qu'elle existe, sinon", "l'échéance « TVA de [mois] (CA3) », ou « TVA du [n]e trimestre [année] (CA3) » au trimestriel, montre la ligne 32 de la CA3 que le cabinet lié a préparée, dès qu'elle existe, ou la TVA nette due d'une CA3 notée, sinon"), 'charges à valider comprises.', 'charges à valider comprises ' + M('S070') + '.'),
          ['S070'], '')
p.ecrire()

# ---------------------------------------------------------------- caisse-et-clotures.md
f = 'caisse-et-clotures.md'
p = Plan(f)
V = p.vieille
VV = p.vieux
p.garde(f, 1, 25)
p.neuve(f, "    - Le fond de caisse est un réglage de la caisse de l'établissement, en centimes, 0 € au départ, le même pour chaque caisse personnelle qui s'y ouvre, réglé par qui modifie les réglages de la caisse, daté, en ajout seul, inscrit au journal d'audit ; il n'est ni un encaissement ni une écriture, et ne sert qu'aux espèces attendues du comptage " + M('S062') + '.', ['S062'])
p.garde(f, 26, 29)
ATTEST = "    - L'attestation ne couvre que ce qui est enregistré dans PILIQI : un autre outil qui encaisse lui-même des particuliers a ses propres obligations (CGI, art. 286, I, 3° bis ; BOI-TVA-DECLA-30-10-30, § 40 et 280) (décision de Claude du 13/12/2026) " + M('S250') + '.'
p.garde(f, 31, 39)
p.vieille(f, 40, fin(sub(VV[39], "sans vente ni encaissement à fermer, il est grisé, avec la bulle « Aucune vente ni encaissement à fermer. »", "sans vente, encaissement ni mouvement d'espèces à fermer, il est grisé, avec la bulle « Aucune vente, aucun encaissement ni aucun mouvement d'espèces à fermer. »"), '(décision du 07/12/2026).', '(décision du 07/12/2026) ' + M('S063') + '.'),
          ['S063'], '')
p.garde(f, 41, 45)
p.neuve(f, "    - Après la clôture manuelle du jour, jusqu'à son minuit, sont refusés les tickets, les factures, les avoirs, les acomptes, les dépôts de garantie reçus ou rendus et les remboursements, à la caisse comme hors d'elle : « La journée est clôturée : ce geste se fera après minuit. » ; seuls se notent encore les paiements reçus hors de la caisse et les paiements en ligne, qui comptent dans la clôture suivante (ci-dessous, « les encaissements par mode de paiement ») " + M('S057') + '.', ['S057'])
p.garde(f, 46, 63)
p.vieille(f, 64, fin(VV[63], '(décision de Claude du 10/12/2026).', "(décision de Claude du 10/12/2026) ; le ticket Z a la série « Z », par établissement, l'année de son numéro étant celle de la journée clôturée (« Z-MTR-2027-000123 ») " + M('S058') + '.'),
          ['S058'], '')
p.garde(f, 65, 86)
p.neuve(f, "    - JET 130 : l'ouverture ou le retrait des pièces de l'établissement à l'expert-comptable de la société (lien d'un cabinet ou déclaration), avec l'identifiant du lien ou de la déclaration (voir « Cabinets d'expertise comptable ») ; la source de ce numéro, le référentiel du journal des événements, se vérifie au lot qui le code " + M('S237') + '.', ['S237'])
p.garde(f, 87, 113)
p.vieille(f, 114, fin(sub(VV[113], '(comptage, casse, transfert)', '(comptage, casse)'), '(décision de Claude du 13/12/2026).', '(décision de Claude du 13/12/2026) ' + M('S003') + '.'),
          ['S003'], 'le transfert, retiré (aucun transfert de marchandises entre établissements)')
p.garde(f, 115, 140)
p.supprime(141, ['S250'], "les journaux de l'API et de ses webhooks (API refusée le 15/12/2026)")
p.vieille(f, 142, "      - les notifications de Stripe qui n'ont fait ni changé aucun paiement, un an après leur réception, et les secrets d'un compte Stripe coupé, quinze mois après sa coupure (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) " + M('S251') + ' ;',
          ['S251'], "« si le paiement en ligne est accepté » (Stripe accepté le 15/12/2026)")
p.garde(f, 143, 151)
# l. 30 : l'API disparaît, l'attestation est gardée sous « Attestation »
p.vieille(f, 30, ATTEST, ['S250'], "tout ce qui touche l'API (refusée le 15/12/2026) ; la phrase de l'attestation est gardée, sous « Attestation »")
p.garde(f, 152, 153)
p.vieille(f, 154, "- Paiement noté hors de la caisse (décision de Claude, option recommandée, 19/12/2026) : un paiement de facture noté depuis sa fiche ou depuis un rapprochement bancaire, et non à la caisse (virement, chèque reçu par courrier, acompte reçu à distance), n'entre dans aucune caisse personnelle, comme un paiement en ligne : seulement dans la clôture du jour de sa saisie, ou dans la suivante s'il est saisi après la clôture de ce jour (voir « Contenu d'une clôture »), sous son mode ; la page des relevés le montre à part, « Hors des caisses », par journée, pour que les relevés et l'« Encaissé » de la clôture se recoupent. Un paiement en espèces, d'où qu'il se note (caisse, fiche d'un document, « Nouveau paiement »), exige la caisse personnelle ouverte de qui le note dans cet établissement et entre dans son relevé ; sans elle : « Ouvrez votre caisse pour noter un paiement en espèces. » ; seuls les autres modes notés depuis une fiche ou un rapprochement vont dans « Hors des caisses » " + M('S044', 'S045') + '.',
          ['S044', 'S045'], "« seulement dans la clôture du jour de sa saisie » sans exception après la clôture de ce jour")
p.vieille(f, 155, fin(VV[154], 'pas un nombre de suites.', "pas un nombre de suites. Chaque suite reçoit : « tickets », les tickets ; « factures », toutes les factures, d'acompte, de situation et rectificatives comprises ; « avoirs », tous les avoirs ; « paiements », tout mouvement d'argent ou de crédit (paiement, contre-passation, remboursement noté, crédit d'avoir utilisé, dépôt de garantie reçu, rendu ou gardé, indemnité, paiement d'un rachat, règlement d'un déposant) ; « clôtures », les tickets Z et les clôtures du mois et de l'exercice ; « événements », chaque ligne du journal des événements. Un reçu (RP, RR, RAC, IND) est le PDF de son mouvement, pas une ligne de plus " + M('S059') + '.'),
          ['S059'], '')
p.ecrire()

# ---------------------------------------------------------------- charges-et-tva.md
f = 'charges-et-tva.md'
p = Plan(f)
VV = p.vieux
p.garde(f, 1, 11)
p.vieille(f, 12, fin(sub(VV[11], '- Charges et TVA : dans toute société, cabinet d\'expertise comptable compris (décision du 08/12/2026),', "- Charges et TVA : dans toute société de l'Étendue ou de la Complète (voir « Abonnements »), cabinet d'expertise comptable compris (décisions du 08/12/2026 et du 16/12/2026),"), "n'entre dans un établissement d'un client.", "n'entre dans un établissement d'un client " + M('S052') + '.'),
          ['S052'], 'les charges dans la Simple et l\'Essentielle')
p.garde(f, 13, 16)
p.vieille(f, 17, fin(VV[16], 'sa validation est « validée par le propriétaire ».', "sa validation est « validée par le propriétaire ». Un cabinet lié sans signataire valable ne compte pas comme comptable qui valide : tant qu'il n'en a pas, le propriétaire valide, et son « À faire » le dit (« Votre cabinet n'a plus de signataire : vous validez vos charges jusqu'à son retour. ») " + M('S064') + '.'),
          ['S064'], '')
p.garde(f, 18, 37)
p.vieille(f, 38, sub(VV[37], "; la comptabilité de l'étape 5 la reprend pour créer l'immobilisation (décision de Claude, option recommandée, 13/12/2026).", "; sa validation crée la fiche d'immobilisation de la comptabilité (voir `" + NEWF + "`, « Immobilisations et inventaire ») (décision de Claude, option recommandée, 13/12/2026) " + M('S093') + '.'),
          ['S093'], "« la comptabilité de l'étape 5 la reprend », règle qui n'existait pas")
p.garde(f, 39, 52)
p.vieille(f, 53, fin(VV[52], '(décision de Claude, option recommandée, 14/12/2026, QL6).', "(décision de Claude, option recommandée, 14/12/2026, QL6). Avant sa validation, le trajet ne montre aucun montant, seulement « Estimation, calculée à la validation » " + M('H1') + '.'),
          ['H1'], '')
p.garde(f, 54, 61)
p.vieille(f, 62, fin(sub(sub(VV[61], 'revendu neuf, donné en location, affecté', 'revendu neuf, affecté'), 'de dix places ou plus pour transporter le personnel,', 'de plus de huit places assises en plus du conducteur (catégories M2 ou M3) pour transporter le personnel jusqu\'au lieu de travail (BOI-TVA-DED-30-30-20, § 110),'), 'ou aménagé pour les chevaux ;', "ou aménagé pour les chevaux ; un pick-up qui a au moins deux rangs de places est un véhicule de tourisme ou mixte, jamais un utilitaire (BOI-TVA-DED-30-30-20, § 36) " + M('S078') + ' ;'),
          ['S078'], "« donné en location » (le BOFiP n'en fait pas une exception) ; « de dix places ou plus »")
p.garde(f, 63, 130)
p.supprime(131, ['S093'], "« L'état de TVA officiel reste à l'étape 5. » : la CA3 (« Déclaration de TVA ») et la comptabilité (« Comptabilité de la société ») ont leurs règles")
p.vieille(f, 132, "- Les charges, leur tableau, leurs exports, les notes de frais, les indemnités kilométriques et « Importer en charge » sont dans l'Étendue et la Complète (voir « Abonnements ») ; dans l'Étendue comme dans la Complète, le propriétaire valide tant qu'aucun comptable ne valide les charges de la société (ci-dessus, « Le propriétaire ne valide que quand ») ; dans la Complète, avec un cabinet lié ou un expert-comptable déclaré qui a « Charges : voir, ajouter, saisir et valider », lui seul valide (décision de l'éditeur du 16/12/2026) " + M('S047') + '.',
          ['S047'], "« dans l'Étendue, sans comptable » et « dans la Complète, le cabinet lié ou l'expert-comptable déclaré valide » : dans la Complète sans comptable, le propriétaire valide")
p.garde(f, 133, 133)
p.ecrire()

# ---------------------------------------------------------------- declaration-de-tva.md
f = 'declaration-de-tva.md'
p = Plan(f)
VV = p.vieux
p.garde(f, 1, 41)
p.vieille(f, 42, fin(VV[41], '(BOI-TVA-DECLA-20-20-20-10, § 230 et 250 ; vol. II, § 2.1.3.6).', "(BOI-TVA-DECLA-20-20-20-10, § 230 et 250 ; vol. II, § 2.1.3.6). Pour corriger une CA3 déposée, le chef de mission choisit lui-même « Remplacer le dépôt » ou « Déposer une rectificative » ; PILIQI propose le premier jusqu'à trois jours avant le jour habituel saisi, le second ensuite, et, sans jour saisi, ne propose rien et dit « Vérifiez votre date limite dans votre espace professionnel sur impots.gouv.fr : un remplacement annule le télérèglement précédent, une rectificative s'y ajoute. » ; le compte rendu du partenaire EDI qui refuse un remplacement hors délai le fait reprendre en rectificative " + M('S060') + '.'),
          ['S060'], '')
p.garde(f, 43, 65)
p.vieille(f, 66, fin(VV[65], "; 32 = 28 tant que la société n'y ajoute rien ;", "; 32 = 28 + 29, les autres lignes de ce total (accise, imputations d'un groupe) restant vides (ci-dessous, « restent vides les lignes des produits pétroliers ») " + M('S090') + ' ;'),
          ['S090'], "« 32 = 28 tant que la société n'y ajoute rien »")
p.garde(f, 67, 72)
p.vieille(f, 73, fin(VV[72], "va, en comptabilité, sur un compte d'écart paramétrable.", "va, en comptabilité, en `658` quand la TVA déclarée est la plus haute, en `758` sinon, dans l'écriture de liquidation (voir « Comptabilité de la société », « Écritures générées ») " + M('S042') + '.'),
          ['S042'], "le « compte d'écart paramétrable »")
p.garde(f, 74, 74)
p.ecrire()

# ---------------------------------------------------------------- tva-exigible-et-regimes.md
f = 'tva-exigible-et-regimes.md'
p = Plan(f)
VV = p.vieux
p.garde(f, 1, 89)
p.vieille(f, 90, fin(sub(VV[89], "la société choisit dès janvier 2027 son régime (réel normal ou régime simplifié agricole) et son rythme, avec effet au 01/01/2027, pour que ses ventes se fassent ;", "PILIQI enregistre d'office, au 01/01/2027, le régime daté « Régime simplifié jusqu'à la clôture de l'exercice ouvert en 2026 », qui finit à la date de clôture saisie ; la société choisit dès janvier 2027 le régime (réel normal ou régime simplifié agricole) et le rythme qui le suivent, avec effet le lendemain de la clôture, pour que ses ventes se fassent ;"), 'par un message de quatre dates :', 'par un message de quatre dates ' + M('S050') + ' :'),
          ['S050'], "« avec effet au 01/01/2027 » pour le régime et le rythme choisis")
p.garde(f, 91, 96)
p.ecrire()

# ---------------------------------------------------------------- facture-electronique.md
f = 'facture-electronique.md'
p = Plan(f)
VV = p.vieux
p.garde(f, 1, 42)
p.vieille(f, 43, fin(VV[42], "; celle de frais s'importe en charge (ci-dessous), celle d'un sous-traitant de travaux en autoliquidation en charge autoliquidée (voir « Charges et TVA ») ; celle de matières premières reste une facture reçue, à consulter, refuser ou contester, puis à comptabiliser à l'étape 5 ;", "; celle de frais, de matières premières ou d'autres approvisionnements s'importe en charge (ci-dessous), d'un type « Matières premières et fournitures » (`601`) ou « Autres approvisionnements » (`602`) pour les deux dernières, sans produit ni stock, sa TVA déductible en `44566` et son fournisseur en `401` (CGI, art. 271, II ; PCG, art. 1011-5) (décision de Claude du 13/12/2026), celle d'un sous-traitant de travaux en autoliquidation en charge autoliquidée (voir « Charges et TVA ») ; dans la Simple et l'Essentielle, elle se range, se lit et se télécharge, sans import (ci-dessous, « une facture reçue de frais se range ») " + M('S053') + ' ;'),
          ['S053'], "« celle de matières premières reste une facture reçue, à consulter, refuser ou contester, puis à comptabiliser à l'étape 5 »")
p.supprime(44, ['S053'], "rien : son contenu (types `601` et `602`, `44566`, `401`, sources et décision du 13/12/2026) passe dans l. 43 réécrite", 'facture-electronique.md:43')
p.garde(f, 45, 125)
p.ecrire()

# ---------------------------------------------------------------- livre-de-police-et-occasion.md
f = 'livre-de-police-et-occasion.md'
p = Plan(f)
VV = p.vieux
p.garde(f, 1, 16)
p.vieille(f, 17, fin(VV[16], 'qui ouvre, clôt et saisit : voir « Comptes et équipe » ;', "qui ouvre, clôt et saisit : voir « Comptes et équipe » ; PILIQI rappelle que l'ancien livre papier se garde cinq ans après sa clôture (fiche F39552 de service-public.fr) " + M('S076') + ' ;'),
          ['S076'], '')
p.garde(f, 18, 20)
p.vieille(f, 21, sub(sub(VV[20], 'ce journal se lit par le propriétaire, les administrateurs de tous les établissements et le responsable de l\'établissement, se présente avec le livre et s\'efface un an après chaque inscription', "ce journal se lit par qui lit le livre entier (voir « Lecture du livre ») : le propriétaire, les administrateurs des établissements de leur portée et le responsable de l'établissement ; il se présente avec le livre, la présentation faite à l'autorité le joignant toujours, et s'efface un an après chaque inscription"), 'textes à relire avant le lot qui le code (décision de Claude du 12/12/2026).', 'textes à relire avant le lot qui le code (décision de Claude du 12/12/2026) ' + M('S049') + '.'),
          ['S049'], "« les administrateurs de tous les établissements » : ce sont ceux qui lisent le livre entier, de leur portée")
p.garde(f, 22, len(VV))
p.ecrire()
print('ok')
