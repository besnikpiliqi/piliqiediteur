"""Met à jour LISEZMOI.md du site public (nouvel aspect du 15/12/2026). usage : python3 -I maj-lisezmoi.py"""
import json, re
R = '/tmp/claude-0/s/776445562285/scratchpad/'
SP = R + 'maquette/maquette-et-cahier/en-cours/site-public/'
P = SP + 'LISEZMOI.md'
t = open(P, encoding='utf-8').read()
if '## Nouvel aspect' in t:
    raise SystemExit('déjà mis à jour')
rap = json.load(open(R + 'dessin-1d/SPA/rapport.json'))
av = json.load(open(R + 'site-public/avant-aspect/mesures-avant.json'))
ap = json.load(open(R + 'site-public/outils-aspect/mesures-apres.json'))
ver = json.load(open(SP + 'verification-aspect.json'))
rec = json.load(open(SP + 'recadrages.json'))

# ---- tableau des pages : idées de l'aspect ajoutées en fin de ligne
AJ = {
 'SP1': '214 à 235, 238 (option a), 410',
 'SP2': '214 à 218, 221 à 223, 229 à 235 ; 300 à 303 ; 304 (option a, déjà placée)',
 'SP3': '214 à 218, 221, 223, 229 à 235',
 'SP4': '214 à 218, 221, 223, 229 à 235',
 'SP5': '214 à 218, 221, 223, 229 à 235',
 'SP6': '214 à 218, 221, 223, 229 à 235 ; 306',
 'SP7': '214 à 218, 221, 223, 229 à 235 ; 305',
 'SP8': '214 à 218, 229 à 233, 235, 236, 238 ; 400 à 410 (117 et 114 remplacées)',
 'SP9': '214 à 218, 221, 223, 229 à 235 ; 307',
 'SP10': '214 à 218, 229 à 233, 235, 237 ; 22 et 112 (phrases Stripe)',
 'SP11': '214 à 218, 229 à 233, 235',
 'SP12': '214 à 218, 229 à 233, 235',
 'SP13': '214 à 218, 221, 223, 229 à 235',
}
def ligne(m):
    lot = m.group(1)
    return m.group(0)
out = []
for l in t.split('\n'):
    m = re.match(r'\| (SP\d+|Suite|Tout) \| ([^|]+) \| `(SP(\d+))-[^`]+\.html` \| ([^|]+) \|$', l)
    if m:
        l = l[:-2] + ' ; nouvel aspect (15/12/2026) : ' + AJ['SP' + m.group(4)] + ' |'
    out.append(l)
t = '\n'.join(out)
t = t.replace('Chaque page a ses quatre captures `.webp` à côté d\'elle', 'Chaque page a ses quatre captures `.webp` à côté d\'elle, refaites le 15/12/2026 après le nouvel aspect')

def morceaux(nom):
    r = rap[nom]; return r
def ko(n): return '{:,}'.format(n).replace(',', ' ')

lignes_m = []
for i in range(1, 14):
    nom = [k for k in av if k.startswith('SP%d-' % i)][0]
    a, b = av[nom], ap[nom]
    lignes_m.append('| %s | %s | %s | %s | %s | %s | %s |' % (
        nom.split('-')[0], ko(a['ordinateur']['octets']), ko(b['ordinateur']['octets']),
        '%d → %d' % (a['ordinateur']['requetes'], b['ordinateur']['requetes']),
        ko(b['telephone']['octets']), ko(b['ordinateur']['htmlGzip']), '%d ms' % b['ordinateur']['lcp']))
tableau = '\n'.join(lignes_m)

nouveau = '''## Nouvel aspect (15/12/2026)

Les treize pages sont redessinées avec l'aspect du prototype (`comparaison/site/prototype/SP1-accueil-prototype.html` et ses règles `comparaison/site/principes.md`) : mêmes jetons de couleur, une seule police (Inter, servie par la page, 47 Ko), trois couleurs pour les trois espaces (indigo pour l'établissement, émeraude pour la société, bleu ciel pour le comptable), en-tête fixe avec menu sans script sous 1 220 px, pied en trois colonnes, bande finale verte, clair et sombre. Aucune idée déjà placée n'a changé de texte ni de section (dix sections au plus par page) ; chaque bande d'annotation garde toutes ses lignes et reçoit, à la fin, une ligne par changement, qui cite l'idée et la règle relue (« fichier.md l. N ») ou « affichage seul ».

### Ce qui change

- **Aspect (idées 214 à 218, 229 à 235 ; question 215 option a, appliquée sans réponse).** Inter seule, servie depuis `polices/` ; aucun script de cadre, aucune requête vers un autre site ; images recadrées sans bande d'annotation ni marque « Ajout » (idées 221, 223, 234, option a, voir plus bas).
- **Fil sur l'accueil (idée 222, option a), boutons du milieu (idée 225, option a), prix de l'accueil (idée 238, option a).** Les neuf étapes du fil sont dessinées sur l'accueil, en colonne sur téléphone ; les boutons sont dans un encadré vert pâle après les quatre cartes, avec la phrase de l'idée 136 ; l'accueil dit « 15 €, 29 € ou 49 € HT par établissement et par mois », sans « dès », sans « à partir de », sans « tout compris » et sans formule mise en avant, avec le lien vers la page « Abonnements ».
- **Page « Abonnements » (SP8 ; idées 236, 400 à 410).** Titre de l'idée 410, phrase d'ouverture de l'idée 401. Trois formules côte à côte, sans aucune mise en avant : Légère 15 € HT, 50 factures par mois ; Étendue 29 € HT, 300 factures, chiffres clés, graphiques et « Trésorerie » ; Complète 49 € HT, sans limite, toutes les fonctions et le paiement des factures par Stripe. Le prix est toujours « par établissement et par mois, HT », et la ligne TTC suit (18,00 / 34,80 / 58,80 € en métropole, 16,28 / 31,47 / 53,17 € à 8,5 %, le prix HT sans TVA là où il n'y en a pas ; TVA arrondie une fois au centime : `abonnements.md`, ligne « arrondi une fois au centime »). Tableau de comparaison ; calculateur « Quelle formule pour vous ? », d'affichage seul : il ne calcule que le prix de chaque formule pour le nombre d'établissements et de factures saisis (prix + 0,20 € HT par facture au-delà de la limite, jamais plus que la formule au-dessus) et repère la moins chère, sans rien envoyer. Section « Dans chaque formule » (idée 405) ; « Au-delà de la limite » (403, avertissement à 80 %) ; prix gardé douze mois, descendre n'efface rien, aucune remise à l'année, aucun essai gratuit, aucun prix barré, aucun compte à rebours, aucun badge « populaire ». L'API n'est dans aucune formule : la page ne la nomme pas.
- **Paiement en ligne (idées 22 et 112, partout où il en est parlé : SP1, SP2, SP8, SP10).** Une seule formulation, d'après `integrations-et-paiement-en-ligne.md` l. 17 à 19 : le client paie la facture par carte bancaire (Apple Pay et Google Pay compris) avec un lien envoyé avec la facture, sur le compte Stripe de la société ; la société paie ses commissions à Stripe et y reçoit son argent ; PILIQI ne touche jamais l'argent ; formule Complète seulement ; aucun autre moyen.
- **Cartes ajoutées, texte des idées mot pour mot :** 300, 301 et 302 (SP2, « Acheter »), 303 (SP2, « Plusieurs établissements »), 305 (SP7), 306 (SP6), 307 (SP9). L'idée 304 (question, option a) est déjà placée : l'idée 21 est complétée par l'idée 169, rien de plus à dessiner.
- **Mesures de vitesse (idée 232).** Voir « Mesures » plus bas.

### Phrases remplacées (avant → après)

- **Idée 22 (SP2, carte « Au comptoir comme à distance »).** Avant : « Votre client paie une facture à distance, par un lien, par carte ou depuis sa banque : l'argent va directement sur votre compte chez votre prestataire de paiement, et la facture est payée aussitôt. » Après : « Votre client paie une facture à distance, par carte bancaire (Apple Pay et Google Pay compris), avec un lien envoyé avec la facture : l'argent va directement sur votre compte chez Stripe, et la facture est payée aussitôt. Ce paiement est dans la formule Complète. »
- **Idée 112 (SP1 section de l'abonnement, SP8, SP10).** Avant : « L'abonnement compte vos établissements, et PILIQI ne prend rien sur les paiements en ligne de vos clients : seul votre prestataire de paiement prend ses frais, sur votre compte chez lui. » Après : « L'abonnement compte vos établissements, et PILIQI ne touche jamais l'argent des paiements en ligne de vos clients : vous payez vos commissions à Stripe, qui vous verse votre argent sur votre compte chez lui. »
- **SP1, prix de l'accueil.** Avant : « 49 € HT par établissement ouvert et par mois, tout compris. » (QS1, option a de l'ancienne revue). Après : l'idée 410 et l'option a de l'idée 238. QS1 reste dans la revue, marquée remplacée.
- **SP8, tout le haut de la page.** Avant : une seule ligne de prix, « 49 € HT par établissement ouvert et par mois, tout compris », avec trois lignes TTC. Après : trois formules (idées 400 à 410).
- **SP8, les lignes TTC de l'ancien prix unique.** Les trois phrases TTC d'un seul prix (« France métropolitaine et Corse : 58,80 € TTC (TVA 20 %). », « Guadeloupe, Martinique et La Réunion : 53,17 € TTC (TVA 8,5 %). », « Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon : 49,00 €, sans TVA. ») ne sont plus écrites ; chaque formule a ses lignes TTC.
- **SP8, carte « Tout le mois, en métropole » et exemple chiffré.** Avant : « Une société de trois établissements ouverts tout le mois, en métropole, paie 147,00 € HT, soit 176,40 € TTC. » Après : la même société, dite « dans la formule Complète » (147,00 € HT, 176,40 € TTC) : la phrase reste vraie, le prix n'est plus le seul.
- **SP8, ancien calculateur « Votre mois, ligne par ligne ».** Le tableau « Établissements (1 à 20) », ses zones (France métropolitaine et Corse, Guadeloupe…), « Février 2027 : 28 jours », « Février 2028 : 29 jours », « Jours d'ouverture », « Jours comptés » et la note « Chaque ligne : 49,00 € HT au prorata des jours d'ouverture du mois, arrondi au centime ; la TVA se calcule sur le total hors taxes du mois. » sont remplacés par « Quelle formule pour vous ? » (idée 117 remplacée, voir sa ligne de bande). Le prorata au jour près reste dit, dans « Au jour près ».
- **SP8, « Quand, comment, et ce qui se passe en cas d'impayé ».** Titre remplacé par « Changer, payer, partir » ; ses cartes gardent leurs phrases (le paiement, l'impayé, le nouveau prix).
- **SP8, phrase des cabinets.** Avant : « Vous êtes un cabinet d'expertise comptable ? Votre cabinet paie ses propres établissements ; chacun de vos clients paie son abonnement. » Après : idée 408 (« Cabinets : vous choisissez votre formule comme toute société… »).
- **SP8, liste « Tout est dans le prix ».** Devient « Dans chaque formule » (idée 405).
- **Pieds de page.** « Texte à jour au 14/12/2026 » devient « Texte à jour au 03/12/2027 » (plan U, voir plus bas).
- **Légendes d'images.** Chaque légende d'une image recadrée de nouveau dit l'espace (Établissement, Société, Votre comptable) et la même chose qu'avant sur l'écran montré ; la légende de SP2 « La caisse : plusieurs modes de paiement sur une même vente. » devient « La caisse : le client, les produits et le total de la vente. » parce que le nouveau recadrage de la caisse (sans marque « Ajout ») ne montre plus la zone des modes de paiement ; la phrase de l'idée 20 sur les modes de paiement reste dans le texte.

### Phrases retirées (avec leur page)

- **SP5, bâtiment :** « PILIQI ne fait ni bibliothèque d'ouvrages et de prix, ni métré, ni planning des équipes. » → « PILIQI ne fait ni bibliothèque d'ouvrages et de prix, ni métré. » (« planning et pointage » : fonction écartée, `nouveau-piliqi.md` l. 40).
- **SP5, restauration :** « PILIQI ne fait ni plan de salle, ni envoi en cuisine, ni réservation de tables, ni vente à emporter en ligne. » → « PILIQI ne fait pas de réservation de tables. » (plan de salle, envoi en cuisine et boutique en ligne : fonctions écartées, `nouveau-piliqi.md` l. 40 ; la ligne reste vraie : la réservation de tables n'est pas une fonction de PILIQI).
- **SP2, SP8, SP10, SP1 :** aucune phrase sur l'API, un webhook, un connecteur ou la lecture automatique des pièces n'existait déjà dans le texte visible (vérifié par script sur le texte visible des treize pages) ; seule la phrase « L'API n'est dans aucune formule » est écrite dans les bandes (règle), jamais dans le texte visible. Aucun « bientôt », aucun bouton grisé.
- **SP2, carte « Acheter » :** aucun transfert de marchandises entre établissements (déjà retiré le 14/12/2026, `achats-et-stock.md` l. 118).
- **Mots interdits :** vérifié par script sur le texte visible des treize pages : aucun « API », « webhook », « connecteur », « bientôt », « essai gratuit », « tout compris » (hors la Complète, où il n'est pas écrit non plus), « à partir de » ; « dès » n'apparaît que pour une date (« dès le retour », « dès votre accord »), jamais devant un prix ; aucun « 49 € » seul.

### Images (idées 221, 223, 234 ; question 234 option a)

- 41 recadrages des captures de la maquette (`recadrages.json` : cadre d'origine, taille, largeurs, poids), sans la bande d'annotation, sans cadres en pointillés « Ajout » ni leurs étiquettes, sans ligne d'en-tête de tableau restée claire en mode sombre ; chaque recadrage en WebP, clair et sombre, 640 et 1 280 px de large, avec `srcset` et `sizes` ; 164 fichiers, 4,9 Mo en tout, le plus gros 85,7 Ko (limite 150 Ko). Les images sous le premier écran sont paresseuses (`loading="lazy"`), la première image du haut de page est chargée tout de suite ; largeur et hauteur écrites (aucun saut de mise en page).
- Les images viennent des captures de la maquette (`maquette/modeles/ecrans/`, `images-module-*`), recadrées, jamais refaites. À la mise en production, la question 234 option a dit : refaire les captures depuis la démonstration publique.
- Recadrages corrigés après essai : la caisse (E6.1, Client / Produits / Totaux, sans marque « Ajout »), l'équipe et les établissements (sans la ligne d'en-tête du tableau), l'abonnement (seulement « Ce mois-ci » : le recadrage évite « Un seul prix… tout compris » et le menu de l'API de l'ancienne capture), la facture reçue, l'accord TVA et les messages (strictement dans leurs cadres « Ajout »).

### Mesures (idée 232 ; ordinateur 1 280 px, avant → après)

| Page | Octets avant | Octets après | Requêtes | Téléphone, octets après | HTML gzip après | LCP après |
|---|---:|---:|---|---:|---:|---:|
''' + tableau + '''

Aucune requête vers un autre site (0 sur les treize pages) ; une seule police chargée (Inter, 47 Ko) ; saut de mise en page (CLS) 0 sur toutes les pages ; chaque page pèse moins de 100 Ko de HTML et de style compressés (le plus lourd : 21,6 Ko de HTML compressé) ; moins de 15 requêtes (au plus 7) et moins de 500 Ko sur ordinateur (le plus lourd : 217 Ko), moins de 300 Ko sur téléphone (le plus lourd : 169 Ko). Mesures : `site-public/outils-aspect/mesure-poids.js` (Chromium, téléphone avec réseau 4G ralenti) ; contrôle d'aspect : `verification-aspect.json` (contraste AA clair et sombre à 1 280 et 390 px : le plus bas 4,72 sur toutes les pages ; aucun défilement de côté de 320 à 1 440 px, ni avec le texte à 200 % ; mouvement réduit respecté ; contour visible au clavier ; aucune requête vers un autre site), produit par une adaptation de `verifier-prototype.js` aux treize pages.

### Plan U (erreurs listées dans `etude-u/site-public-erreurs.md`)

Le fichier existe (créé le 15/12/2026). Il liste 13 erreurs du contrôle « dates » (J09), une par page : « Texte à jour au 15/12/2026 » doit dire « Texte à jour au 03/12/2027 », le jour des images (`donnees-fixes-des-images.md`), comme « État au 03/12/2027 » de SP12. Corrigé sur les treize pages (une seule source, le pied commun et le haut de page) ; ligne ajoutée à la fin de chaque bande. Point douteux du même fichier : « Texte à jour au » peut vouloir dire le jour réel de relecture ; si l'éditeur le veut ainsi, le contrôle J09 se retire et la date se remet au jour de mise en ligne.

### Écarts avec la consigne

- Outil de capture : `cap-lot.sh` ne charge pas les images paresseuses et refuse la police « PILIQI Inter » ; remplacé par `site-public/outils-aspect/cap-aspect.js` (même facteur d'échelle 2, mêmes morceaux de 4 000 px, images paresseuses chargées avant la capture, aucune requête externe).
- Le paiement de l'abonnement lui-même (« Prélèvement SEPA ou carte, le 15 de chaque mois… ») est gardé : c'est la facturation de l'éditeur (`abonnements.md`), pas un paiement en ligne des clients de la société.
'''

# ---- remplace « Écrans du logiciel montrés » et « Pages trop hautes »
i1 = t.index('## Écrans du logiciel montrés')
i2 = t.index('## Doutes à trancher')
def liste_morceaux():
    res = []
    for nom, r in rap.items():
        plus = {k: v for k, v in r['morceaux'].items() if v > 1}
        if plus:
            res.append('- `%s` : %s (les variantes sombres ont les mêmes morceaux).' % (nom, ' ; '.join('%s en %d morceaux' % (k, v) for k, v in plus.items() if k.startswith('clair'))))
    return '\n'.join(res)
captures = '''## Captures des pages (refaites le 15/12/2026)

Les captures sont faites par `site-public/outils-aspect/cap-aspect.js` (Chromium, échelle 2, images paresseuses chargées avant la capture) : `<page>-clair-1280`, `<page>-sombre-1280`, `<page>-clair-390`, `<page>-sombre-390`, en `.webp` sans perte à côté de la page. Une page de plus de 8 190 px CSS de haut se coupe en morceaux de 4 000 px au plus, nommés `<page>-<variante>-1.webp`, `-2.webp`… ; les anciens morceaux sont supprimés. Aucune alerte de requête externe, de débordement ni d'image non chargée.

''' + liste_morceaux() + '''

Pages sans capture du logiciel : État du service, Aide et contact (aucune idée n'en demande), Démonstration (le bouton ouvre la maquette `../../maquette/piliqi-demo-publique.html`).

'''
t = t[:i1] + captures + t[i2:]

# ---- doutes mis à jour
t = t.replace('1. Prix : « 49 € HT par établissement ouvert et par mois, tout compris. » est l\'option a de Q24.1',
              '1. (Remplacé le 15/12/2026 par les trois formules, idées 400 à 410, et la question 238 option a : les chiffres 15, 29 et 49 € attendent l\'accord écrit de l\'éditeur, Q24.1.) Ancien doute : « 49 € HT par établissement ouvert et par mois, tout compris. » est l\'option a de Q24.1')
t = t.replace('5. « Texte à jour au 14/12/2026 » est la date du dessin : à refaire à la mise en ligne.',
              '5. « Texte à jour au 03/12/2027 » est le jour des images (plan U) : si l\'éditeur veut le jour réel de relecture, le contrôle J09 se retire et la date se refait à la mise en ligne.')
t = t.rstrip('\n') + '\n'
# ---- « Refaire les pages » : nouveau générateur
t = t.replace('`/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/SP1/gen/`', '`/tmp/claude-0/s/776445562285/scratchpad/site-public/gen-aspect/` (`css-proto.css` et `css-compat.css` pour l\'aspect, `recadrages_def.py` et `recadrer_aspect.py` pour les images, `aspect.py` pour les lignes de bande, `verif_aspect.py` pour la vérification ; l\'ancien générateur est en `lib-ancien.py`)')
# ---- insertion de la section avant « Tout PILIQI, relié »
j = t.index('## Tout PILIQI, relié')
t = t[:j] + nouveau + '\n' + t[j:]
open(P, 'w', encoding='utf-8').write(t)
print('LISEZMOI : %d caractères' % len(t))
