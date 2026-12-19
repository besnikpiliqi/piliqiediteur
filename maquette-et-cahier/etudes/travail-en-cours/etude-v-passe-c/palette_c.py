"""Passe C du plan V : contraste AA des couleurs hors de la palette (ecrans.md l. 64 et l. 65), en clair et en sombre, à 1 280 et
390 px, dans le style de chaque page ; fenêtres ouvertes posées sous la bande ; une page à part dans images-module-1d pour chaque
écran de la maquette unique gardé tel quel où la passe change une couleur à l'écran (ecrans.md l. 17 ; nouveau-piliqi.md l. 35),
et ses copies identiques refaites depuis elle. Modèle : etude-v/scripts/palette_v.py (passe P).

Usage :
  python3 -I palette_c.py compter [--depuis <commit>]              compte ce qui reste à faire, règle par règle ; n'écrit rien
  python3 -I palette_c.py appliquer --essai [--depuis <commit>]    calcule toute la passe, n'écrit rien
  python3 -I palette_c.py appliquer                                fait la passe dans EC et écrit images-module-1d/LISEZMOI-ECH-C.md
  python3 -I palette_c.py essai <dossier> <page>… [--depuis <commit>]
                                    essai sur une copie : pages d'avant dans <dossier>/avant/, d'après dans <dossier>/apres/, mêmes
                                    chemins que dans EC ; EC n'est pas touché
  python3 -I palette_c.py liste                                    (étude, une fois) calcule et fige passe-c-liste.json
  python3 -I palette_c.py abonnement <page>… [--dans <dossier>] [--essai]
                                    pose la palette de la passe C sur des pages d'abonnement nommées (lots AB du plan des
                                    abonnements, 19/12/2026) : voir palette_abonnement() ; écrit dans EC (ou dans <dossier>, copie
                                    de EC hors de la maquette) ; --essai n'écrit rien. Les autres étapes ne changent pas.
Sans --depuis, les pages se lisent dans EC (dossier de travail) ; avec --depuis, dans ce commit de la maquette (lecture seule).
Option --galeries-des-lots-v (compter, appliquer, essai) : les 4 galeries des lots V reçoivent aussi la règle des liens en sombre
(QM109 a : au commit c88b3302 des lots V, leurs pages n'ont plus d'alerte, seules leurs galeries en gardent) ; option
--avec-lots-v : les pages des lots V et leurs copies identiques se changent aussi à leur place, galeries comprises (QM109 b) ;
jamais par défaut.

Pages de la passe (liste figée dans passe-c/passe-c-liste.json, calculée au commit 9d3c173b de la passe P depuis
passe-c/controles/pages-suivies.json, refait par controles/pages.py --commit 9d3c173b dans la copie des contrôles) :
 - pages des lots V1 à V6 (etude-v/plan.json) et copies identiques de ces pages : exclues, jamais touchées (les dessinateurs les
   corrigent ; elles se mesurent seulement pour le compte final) ;
 - « en_place » : pages suivies hors galeries, hors lots V et hors écrans de la maquette unique gardés tels quels (les 181 écrans
   sans page à part de la passe P, scripts/passe-p-sans-page-a-part.json), et copies identiques de ces pages, où la passe change
   quelque chose ; changées à leur place (style, et ligne de ligne_de() à la fin de la bande) ; « sans_changement » : celles où
   elle ne change rien, hors de la passe ;
 - « a_part » : écrans de la maquette unique gardés tels quels qui ont une alerte de contraste à l'écran (mesure du commit) et où
   la passe change une couleur rendue (mesure dans Chromium, avant et après, quatre variantes) : un écran sans page à part n'en
   reçoit une que s'il a une erreur à l'écran ; page à part créée, images-module-1d/<dossier>-<nom>.html, comme celles de la
   passe P : contenu de l'écran, même titre et même description, palette de la passe P et règles de la passe C appliquées ;
   bande : la ligne « Correction proposée » (couleurs d'aujourd'hui et proposées, contrastes mesurés), les lignes de la bande
   d'origine telles quelles, la ligne de la passe P, puis LIGNE ;
 - « sans_page_a_part » : écrans gardés sans alerte de contraste à l'écran (les règles n'y changent, au plus, que des couleurs
   déjà au contraste) : ni page à part, ni copie refaite, ni images ;
 - « copies » : copies identiques des écrans « a_part », refaites depuis leur page à part (palette_v.construire_copie) ;
 - « galeries » : index.html des dossiers hors lots V dont les liens sans couleur d'auteur prennent, en sombre, le bleu du
   navigateur (#0000EE, 1,86:1 et 2,04:1) : une règle sombre, bleu 300 (#93C5FD) ; pas de bande (une galerie n'en a pas) : la
   correction est dite dans LISEZMOI-ECH-C.md.
Règles (REGLES ; « clair » : teinte de la même famille qui atteint le seuil, « sombre » : 400 de la famille, ou 300) : voir REGLES.
Une déclaration sombre que la page donne déjà et qui tient le seuil AA ne change pas : règles sombres de la spécificité de la
déclaration qu'elles remplacent (« :where() »), SOMBRE_SEULEMENT et SOMBRE_GARDE (mesure/teinte-300-gardee.txt). En clair aussi
(QM110 a, décision de Claude, option recommandée, 19/12/2026) : une règle claire ne s'applique pas sur une page où chacun des
textes qu'elle change tient déjà le seuil AA dans tous ses états (repos, survol, focus, appui), CLAIR_GARDE (mesure/clair-garde.json,
outils/clair_garde.py, d'après la mesure des états, outils/etats.py).
Pages d'abonnement (décision de l'éditeur du 19/12/2026 : aucun travail sur les abonnements, il va les changer) : hors de la passe,
telles qu'au commit de base ; elles prendront la palette à leur redessin (« abonnements » de la liste ; mesure/abonnements-exclus.txt).
Une règle s'applique là où son ancre (sélecteur et déclaration exacts, en tête de règle dans un <style>) se trouve, sur toutes les
pages de la liste (même style partout, comme la passe P). Une page qui n'a pas une variable que la passe y met est signalée et
laissée telle quelle ; une page sans bande aussi. Les lignes de bande d'avant ne changent jamais ; LIGNE est toujours la dernière.
"""
import hashlib
import html as H
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
PC = R + 'etude-v/passe-c/'
COMMIT_BASE = '9d3c173b'
LISTE = PC + 'passe-c-liste.json'
LISEZMOI = 'images-module-1d/LISEZMOI-ECH-C.md'
MARQUE = 'passe C du plan V'

sys.path.insert(0, R + 'etude-v/scripts')
sys.path.insert(0, PC + 'outils')
import palette_v as P  # noqa: E402  (passe P : palette, bande, page à part, copie)

# ---------------------------------------------------------------- règles de la passe C
# En sombre, un texte de la couleur du panneau prend var(--ac-t), la couleur de texte du panneau en sombre (400, ou la teinte claire
# que la page donne déjà à son panneau : #6EE7B7, #7DD3FC…), jamais une autre famille.
# Chaque règle : sélecteur exact, condition sur le corps de la règle (« contient » : chaînes toutes présentes ; « exact » : corps
# entier, ou corps d'après la passe), remplacements en clair dans le corps, déclarations sombres ajoutées (sous les deux formes de
# la passe P : « :root[data-theme="dark"] SEL{…} » et « @media (prefers-color-scheme:dark){:root:not([data-theme="light"]) SEL{…}} »,
# juste après la règle ; dans un bloc @media, la seconde forme se met après le bloc, « @media (prefers-color-scheme:dark) and … »),
# règles sombres de plus (même place), règle claire ajoutée juste après (« apres »), et ce qu'elle corrige (styles mesurés).
# Les règles sombres que la passe ajoute ont la spécificité de la déclaration qu'elles remplacent : « :where(:root[data-theme="dark"])
# SEL{…} » et « @media (prefers-color-scheme:dark){:where(:root:not([data-theme="light"])) SEL{…}} » (« :where() » ne compte pas),
# posées juste après la règle SEL ; elles ne remplacent ainsi que cette déclaration, et toute règle plus précise que la page donne
# déjà (« .ajout .req », « .correction sup », « .cx-tabs.p21-t button.on »…) garde sa couleur en sombre : une déclaration sombre
# que la page donne déjà et qui tient le seuil AA ne change pas (QM106 a : « celle que la page donne déjà »). Seule exception,
# « forme='page' » : la règle de la pastille de la cloche (C02), recopiée telle que 4 929 pages l'ont déjà.
REGLES = [
    dict(id='C01', nom='bouton principal sur le fond 700 de la couleur du panneau en clair', sel='.b.p', exact=('box-shadow:var(--sh)',),
         clair=[('box-shadow:var(--sh)', 'box-shadow:var(--sh);background:var(--p700);border-color:var(--p700)')],
         autres=[('.b.p', 'background:var(--ac);border-color:var(--ac)'), ('.b.p:hover', 'background:var(--ac-h);border-color:var(--ac-h)')],
         corrige='S001 S027 : blanc sur --p600 en clair (3,77 émeraude, 4,10 bleu ciel) ; en sombre, le bouton garde la couleur du '
                 'panneau (deux règles sombres la lui rendent)'),
    dict(id='C01', nom='texte posé sur la couleur du panneau en gris 950 en sombre', sel=':root:not([data-theme="light"]) body',
         contient=('--ac:var(--p400)', '--on-ac:#FFFFFF'), clair=[('--on-ac:#FFFFFF', '--on-ac:var(--g950)')],
         corrige='S029 S051 : blanc sur --p400 en sombre (2,14 et 2,98), là où la page n’a pas de règle sombre propre au panneau '
                 '(les autres pages y posent déjà un texte foncé : #022C22, #0D1130, #082F49)'),
    dict(id='C01', nom='texte posé sur la couleur du panneau en gris 950 en sombre', sel=':root[data-theme="dark"] body',
         contient=('--ac:var(--p400)', '--on-ac:#FFFFFF'), clair=[('--on-ac:#FFFFFF', '--on-ac:var(--g950)')],
         corrige='même chose, forme « data-theme »'),
    dict(id='C02', nom='texte de la pastille de la cloche en gris 950 en sombre, comme sur les autres pages', sel='.badge',
         contient=('background:var(--bad)', 'color:#fff'), autres=[('.bell .badge', 'color:var(--g950)')], forme='page',
         corrige='S002 : blanc sur --da400 en sombre (2,77) ; 4 929 pages ont déjà « .bell .badge{color:var(--g950)} » sous les deux '
                 'formes sombres (7,28:1) ; elle s’ajoute aux pages qui ne l’ont pas'),
    dict(id='C03', nom='élément choisi du menu en 700', sel='.ni.on', exact=('background:var(--sf3);color:var(--p600)',),
         clair=[('color:var(--p600)', 'color:var(--p700)')], corrige='S006 : --p600 sur --sf3 (3,42)'),
    dict(id='C03', nom='icône de l’élément choisi du menu en 700', sel='.ni.on .i', exact=('color:var(--p600)',),
         clair=[('color:var(--p600)', 'color:var(--p700)')], corrige='S006 (icône, même couleur que son texte)'),
    dict(id='C04', nom='date du tableau de bord en 400 en sombre', sel='.db-date', contient=('color:var(--p600)',),
         sombre='color:var(--ac-t)', corrige='S003 : --p600 sur le fond sombre (3,20)'),
    dict(id='C05', nom='colonne triée en 400 en sombre', sel='.lx-t thead th button.on', contient=('color:var(--p600)',),
         sombre='box-shadow:inset 0 0 0 1.5px var(--ac-t);color:var(--ac-t)', corrige='S004 : --p600 sur --sf en sombre (2,82)'),
    dict(id='C06', nom='nombres des segments en gris 600', sel='.cx-seg .n', contient=('color:var(--tx3)',),
         clair=[('color:var(--tx3)', 'color:var(--tx2)')], corrige='S005 : --tx3 sur --sf3 (4,39)'),
    dict(id='C07', nom='tiret des charges sans montant en gris 500, et 400 en sombre', sel='.piliqi-charges__rien',
         contient=('color:var(--g300)',), clair=[('color:var(--g300)', 'color:var(--g500)')], corrige='S007 : --g300 sur blanc (1,47)'),
    dict(id='C07', nom='tiret des charges sans montant en 400 en sombre', sel=':root[data-theme="dark"] .piliqi-charges__rien',
         exact=('color:var(--g600)',), clair=[('color:var(--g600)', 'color:var(--g400)')], corrige='S009 : --g600 en sombre (2,35)'),
    dict(id='C07', nom='tiret des charges sans montant en 400 en sombre', sel=':root:not([data-theme="light"]) .piliqi-charges__rien',
         exact=('color:var(--g600)',), clair=[('color:var(--g600)', 'color:var(--g400)')], corrige='S009 : --g600 en sombre (2,35)'),
    dict(id='C08', nom='légende des charges en 400 en sombre', sel='.piliqi-charges__legende', contient=('color:var(--g600)',),
         sombre='color:var(--g400)', corrige='S008 : --g600 en sombre (2,35)'),
    dict(id='C09', nom='en-têtes de tableau sur le fond sombre de la page', sel=':root[data-theme="dark"] .fi-ta th',
         exact=('background:rgba(255,255,255,.05)',),
         apres='@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fi-ta th{background:rgba(255,255,255,.05)}}',
         absent=':root:not([data-theme="light"]) .fi-ta th{',
         corrige='S010 : en-tête gris 400 sur le fond clair --g50 en sombre (2,43) : la page n’avait la règle sombre que sous '
                 '« data-theme » ; sa copie pour la préférence du système s’ajoute'),
    dict(id='C10', nom='état du livre de police sur le fond sombre de la page', sel='.lp-on', contient=('background:var(--g50)',),
         sombre='background:var(--sf3)', corrige='S011 : gris 400 sur le fond clair --g50 en sombre (2,43)'),
    dict(id='C11', nom='ajout d’une photo en 400 en sombre', sel='.lp-ph-add', contient=('color:var(--p600)',),
         sombre='color:var(--ac-t)', corrige='S012 : --p600 sur --sf en sombre (2,82)'),
    dict(id='C11', nom='ajout d’une photo au survol sur le fond sombre de la page', sel='.lp-ph-add:hover',
         contient=('background:var(--p50,#EEF2FF)',), sombre='background:var(--ac-s)',
         corrige='survol de S012 (mesure des états, outils/etats.py) : le texte en 400 de la règle précédente sur le fond clair '
                 '--p50 que le survol garde en sombre (2,67) ; le fond sombre du panneau (--ac-s) le remplace en sombre'),
    dict(id='C12', nom='onglet choisi en 400 en sombre', sel='.cx-tabs button.on',
         exact=('color:var(--p600);border-bottom-color:var(--p600)',), sombre='color:var(--ac-t)',
         corrige='S015 : --p600 sur le fond sombre (3,20) ; le soulignement, bordure utile, garde --p600 en sombre : 3,20:1 en indigo, '
                 '4,92:1 en bleu ciel, 5,34:1 en émeraude sur le fond de la page (#030712), au-dessus de 3:1'),
    dict(id='C13', nom='astérisque des champs obligatoires en rouge 400 en sombre', sel='.fi-fld>.lb sup',
         contient=('color:var(--da600)',), sombre='color:var(--da400)',
         autres=[('sup[style="color:var(--da600)"]', 'color:var(--da400)!important')],
         corrige='S016 et S022 (astérisque écrit dans la page, style="color:var(--da600)") : --da600 en sombre (3,67)'),
    dict(id='C14', nom='liens des fiches en 400 en sombre', sel='.cx-dl dd a', contient=('color:var(--p600)',),
         sombre='color:var(--ac-t)', corrige='S017 : --p600 sur --sf en sombre (2,82)'),
    dict(id='C14', nom='liens des fiches en 400 en sombre', sel='.cx-ct a', contient=('color:var(--p600)',),
         sombre='color:var(--ac-t)', corrige='S052 : --p600 sur --sf en sombre (2,82)'),
    dict(id='C15', nom='petits textes gris en 600', sel='.cx-type small', contient=('color:var(--tx3)',),
         clair=[('color:var(--tx3)', 'color:var(--tx2)')], corrige='S018 : --tx3 sur --ac-s (4,32)'),
    dict(id='C15', nom='petits textes gris en 600', sel='.chip.gray', exact=('color:var(--tx3)',),
         clair=[('color:var(--tx3)', 'color:var(--tx2)')], corrige='S024 : --tx3 sur --sf3 (4,39)'),
    dict(id='C15', nom='petits textes gris en 600', sel='.nd', contient=('color:var(--tx3)',),
         clair=[('color:var(--tx3)', 'color:var(--tx2)')], corrige='S025 : --tx3 sur --sf3 (4,39)'),
    dict(id='C15', nom='petits textes gris en 600', sel='.ni__petit', contient=('color:var(--tx3)',),
         clair=[('color:var(--tx3)', 'color:var(--tx2)')], corrige='S035 : --tx3 sur --sf3 (4,39)'),
    dict(id='C15', nom='petits textes gris en 600', sel='.palres .pr small', exact=('color:var(--tx3)',),
         clair=[('color:var(--tx3)', 'color:var(--tx2)')], corrige='S048 : --tx3 sur --sf3 (4,39)'),
    dict(id='C16', nom='rouges des champs en 400 en sombre', sel='.chx-bad', exact=('color:var(--da600)!important',),
         sombre='color:var(--da400)!important', corrige='S019 : --da600 en sombre (3,67)'),
    dict(id='C16', nom='rouges des champs en 400 en sombre', sel='.cx-f .req', exact=('color:var(--da600)',),
         sombre='color:var(--da400)', corrige='S020 : --da600 en sombre (3,67)'),
    dict(id='C16', nom='rouges des champs en 400 en sombre', sel='.fi-fld .er', contient=('color:var(--da600)',),
         sombre='color:var(--da400)', corrige='S026 et S063 : --da600 en sombre (3,67)'),
    dict(id='C17', nom='textes 700 sans règle sombre en 400 en sombre', sel='.fi-prop b', exact=('color:var(--p700)',),
         sombre='color:var(--ac-t)', corrige='S023 : --p700 en sombre (2,43)'),
    dict(id='C17', nom='textes 700 sans règle sombre en 400 en sombre', sel='.ccl-aut summary', contient=('color:var(--p700)',),
         sombre='color:var(--ac-t)', corrige='S030 : --p700 en sombre (2,99)'),
    dict(id='C17', nom='textes 700 sans règle sombre en 400 en sombre', sel='.aut-mx thead .aut-tt button',
         contient=('color:var(--p600)',), sombre='color:var(--ac-t)', corrige='S037 : --p600 en sombre (2,99)'),
    dict(id='C17', nom='textes 700 sans règle sombre en 400 en sombre', sel='.p26-sys div.l:last-child',
         exact=('color:var(--in700,#1d4ed8)',), sombre='color:var(--in400,#60a5fa)', corrige='S071 : --in700 en sombre (2,81)'),
    dict(id='C18', nom='numéro des étapes de la couleur de son disque', sel='.lp-etape span', contient=('color:var(--lp-tx2)',),
         apres='.lp-etape .lp-etape__n{color:var(--lp-on)}',
         corrige='S028 et S031 : « .lp-etape span » donnait au numéro la couleur du texte (--lp-tx2) au lieu de la sienne '
                 '(--lp-on) sur son disque --lp-ac (1,94 et 1,46)'),
    dict(id='C19', nom='liens du livre de police en 700, et 400 en sombre', sel='.lk.lp-bonlk', contient=('color:var(--p600)',),
         clair=[('color:var(--p600)', 'color:var(--p700)')], sombre='color:var(--ac-t)',
         corrige='S032 S038 S045 S065 S066 : --p600 sur blanc (3,77 et 4,10) et en sombre (2,82 et 4,33)'),
    dict(id='C19', nom='liens du livre de police en 700, et 400 en sombre', sel='.lk.lp-nlk', contient=('color:var(--p600)',),
         clair=[('color:var(--p600)', 'color:var(--p700)')], sombre='color:var(--ac-t)',
         corrige='S033 S039 S046 S067 S068 : même chose'),
    dict(id='C19', nom='liens du livre de police en 700, et 400 en sombre', sel='.lp-comment summary',
         contient=('color:var(--p600)',), clair=[('color:var(--p600)', 'color:var(--p700)')], sombre='color:var(--ac-t)',
         corrige='S034 S040 S047 S053 : même chose'),
    dict(id='C20', nom='proposition en orange 700', sel='.pg-ng-prop', contient=('color:var(--wa600)',),
         clair=[('color:var(--wa600)', 'color:var(--wa700)')], corrige='S036 : --wa600 sur --bg (3,05)'),
    dict(id='C21', nom='choix du livre de police sur le fond sombre de la page', sel='.lpb-i.on',
         exact=('background:var(--p50);box-shadow:inset 0 0 0 1.5px var(--p600);color:var(--p700)',),
         sombre='background:var(--ac-s);box-shadow:inset 0 0 0 1.5px var(--ac);color:var(--ac-t)',
         corrige='S041 à S044 : textes clairs du mode sombre sur le fond clair --p50 (1,05 à 2,41)'),
    dict(id='C22', nom='raison de l’aperçu en gris 300 en sombre', sel='.apercu__raison', contient=('color:var(--tx2)',),
         sombre='color:var(--g300)', corrige='S050 : --tx2 (gris 400) sur le fond orange sombre de la fenêtre (4,23)'),
    dict(id='C23', nom='exemple du livre sur le fond sombre de la page', sel='.lp-ex', contient=('background:var(--p50,#EEF2FF)',),
         sombre='background:var(--ac-s)', corrige='S069 : gris 400 sur le fond clair --p50 en sombre (2,27)'),
    dict(id='C23', nom='segments du vendeur sur le fond sombre de la page', sel='.lp-seg', contient=('background:var(--g50)',),
         sombre='background:var(--sf3)', corrige='S070 : gris 400 sur le fond clair --g50 en sombre (2,43)'),
]
for _r in REGLES:
    _r.setdefault('contient', ())
    _r.setdefault('exact', ())
    _r.setdefault('clair', [])
    _r.setdefault('sombre', None)
    _r.setdefault('autres', [])
    _r.setdefault('apres', None)
    _r.setdefault('absent', None)
    _r.setdefault('forme', None)
    assert ',' not in _r['sel'] and all(',' not in s for s, d in _r['autres']), _r['sel']

# Déclarations que la page donne déjà et qui tiennent le seuil AA en sombre (mesure du commit de base dans Chromium, 1 280 et 390 px,
# mesure/mesure-9d3c173b.json, et mesure d'après, mesure/mesure-apres.json ; outils/sombre_au_seuil.py ; mesure/teinte-300-gardee.txt) :
#  - SOMBRE_SEULEMENT : la règle ne s'applique que sur ces pages, les seules où la déclaration est sous le seuil en sombre ; ailleurs
#    elle le tient (raison de l'aperçu, gris 400 : 6,99:1 à 7,93:1 sur le fond de la page, 5,53:1 et 5,99:1 sur les lignes
#    colorées) et ne change pas ;
#  - SOMBRE_GARDE : sur ces pages, la règle claire passe la déclaration à 700 (sous le seuil en clair), mais la couleur de la page
#    tient le seuil en sombre (émeraude 600, #059669 : 4,71:1 sur --sf) : la règle sombre lui redonne cette couleur, au lieu de la
#    teinte claire de la famille ; ou la règle sombre laisse une bordure utile qui tient 3:1 (C21, ci-dessous).
SOMBRE_SEULEMENT = {
    '.apercu__raison': frozenset({
        'images-module-19/N19.7-import-inventaire-apercu.html',
        'images-module-1d/images-module-19-E19.11-articles-fabriques-apercu.html',
    }),
}
# C21 : sur ces pages (les seules où le choix du livre de police se montre), l'anneau du choix (bordure utile, --p600) tient 3:1 en
# sombre, avant (sur --p50 : 3,58:1 émeraude, 3,84:1 bleu ciel) comme après le fond sombre (--ac-s : 3,90:1 et 4,52:1) : il ne
# change pas ; ailleurs (aucun choix montré), la règle garde l'anneau --ac, car l'indigo 600 n'a que 2,47:1 sur --ac-s.
_GARDE_LPB = frozenset({
    'images-module-1d/images-module-12-E12.2-livre-societe.html',
    'images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html',
    'images-module-21/F21.1-198-livre-de-police-completer-la-piece-d-identite.html',
    'images-module-21/F21.1-202-livre-de-police-completer-la-piece-d-identite.html',
    'images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html',
    'images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html',
})
_GARDE_LP = frozenset({
    'images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html',
    'images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html',
})
SOMBRE_GARDE = {
    '.lk.lp-bonlk': ('color:var(--p600)', _GARDE_LP),
    '.lk.lp-nlk': ('color:var(--p600)', _GARDE_LP),
    '.lp-comment summary': ('color:var(--p600)', _GARDE_LP),
    '.lpb-i.on': ('background:var(--ac-s);color:var(--ac-t)', _GARDE_LPB),
}


def sombre_de(rg, rel):
    """Déclaration sombre de la règle sur la page rel (SOMBRE_GARDE), ou None."""
    g = SOMBRE_GARDE.get(rg['sel'])
    if g and rg['sombre'] and rel in g[1]:
        return g[0]
    return rg['sombre']


def regle_sur(rg, rel):
    """Faux si la règle ne s'applique pas sur la page rel (SOMBRE_SEULEMENT)."""
    s = SOMBRE_SEULEMENT.get(rg['sel'])
    return s is None or rel in s


# CLAIR_GARDE (QM110 a, 19/12/2026, même règle qu'en sombre) : {sélecteur de la règle : pages} où chacun des textes que la règle
# claire change tient déjà le seuil AA dans tous ses états, en clair (bouton principal, élément choisi du menu et liens du livre
# de police sur un panneau indigo : 6,29:1 et 5,71:1) ; la règle n'y fait rien en clair (ni « clair », ni « autres », qui ne font
# que rendre en sombre ce que « clair » change) ; sa déclaration sombre, s'il y en a une, s'applique. Fichier écrit par
# outils/clair_garde.py decider depuis la mesure des états (outils/etats.py).
CLAIR_GARDE_FICHIER = PC + 'mesure/clair-garde.json'
_CLAIR_GARDE = {}


def clair_garde(sel):
    """Pages où la règle claire de SEL ne s'applique pas (CLAIR_GARDE)."""
    if not _CLAIR_GARDE:
        if not os.path.exists(CLAIR_GARDE_FICHIER):
            raise SystemExit('mesure/clair-garde.json absent : lancer outils/etats.py --tout puis outils/clair_garde.py decider')
        _CLAIR_GARDE.update({k: frozenset(v) for k, v in json.load(open(CLAIR_GARDE_FICHIER, encoding='utf-8')).items()})
        _CLAIR_GARDE.setdefault('', frozenset())
    return _CLAIR_GARDE.get(sel, frozenset())


# Pages d'abonnement (décision de l'éditeur du 19/12/2026 : aucun travail sur les abonnements, il va les changer) : hors de la
# passe, telles qu'au commit de base. Module 24 (Abonnements), ses copies dans 1c et 1d, écrans dont le nom dit l'abonnement, et
# écrans dont le sujet est l'abonnement (titre et en-tête de la page : résiliation, impayé, factures de PILIQI).
ABONNEMENTS_SUJET = {
    'S2-societe-resiliee.html': 'tableau de bord d’une société résiliée (résiliation de l’abonnement)',
    'N25.16-facture-de-piliqi.html': 'facture de PILIQI (abonnement), vue de l’éditeur',
    'N25.16-vue-du-mois.html': '« Abonnements et factures », vue de l’éditeur',
    'N25.4-fiche-societe-resiliee.html': 'fiche d’une société résiliée (résiliation de l’abonnement), vue de l’éditeur',
    'N25.4-fiche-societe-suspendue-impaye.html': 'fiche d’une société suspendue pour impayé (abonnement), vue de l’éditeur',
    'VC6-cabinet-resilie.html': 'vérification d’un cabinet résilié (résiliation de l’abonnement)',
}


def abonnement(rel):
    """Raison pour laquelle la page rel est une page d'abonnement, hors de la passe, ou None."""
    nom = rel.rsplit('/', 1)[-1]
    if rel.startswith('images-module-24/'):
        return 'galerie du module 24 (Abonnements)' if nom == 'index.html' else 'écran du module 24 (Abonnements)'
    if nom.startswith('images-module-24-'):
        return 'copie d’un écran du module 24 (Abonnements)'
    if 'abonnement' in nom:
        return 'écran d’abonnement (nom de la page)'
    for s, raison in ABONNEMENTS_SUJET.items():
        if nom == s or nom.endswith('-' + s):
            return 'écran d’abonnement : ' + raison
    return None


# galeries (index.html d'un dossier) : liens sans couleur d'auteur, bleu du navigateur en sombre
GALERIE_REGLE = ('\n/* liens en sombre : bleu 300 au lieu du bleu du navigateur (#0000EE), sous le contraste AA sur le fond sombre '
                 '(ecrans.md l. 64 ; passe C du plan V) */\n@media (prefers-color-scheme:dark){a{color:#93C5FD}}\n')

LIGNE_DEBUT = ('<li>\n<b>Changé</b> · contraste AA des couleurs hors de la palette, en clair et en sombre : bouton principal sur le '
               'fond 700 de la couleur du panneau en clair, là où le 600 est sous le seuil ; texte posé sur la couleur du panneau en '
               'gris 950 en sombre ; textes et liens sous le seuil, au repos ou au survol, en teinte plus foncée de leur famille en clair (700, '
               'gris 600 ou 500), en sombre dans la teinte claire de leur famille (400, ou celle que la page donne déjà à son panneau) ; fonds clairs sans règle sombre sur le fond sombre de la page ; pastille de la '
               'cloche en sombre comme sur les autres pages ; numéro des étapes de la couleur de son disque ; aucun texte ne change')
LIGNE_FIN = ' (ecrans.md l. 64 et l. 65 ; passe C du plan V).</li>'
LIGNE = LIGNE_DEBUT + LIGNE_FIN
LIGNE_FENETRE = (LIGNE_DEBUT + ' ; la fenêtre ouverte est posée sous la bande, qu’elle ne recouvre plus (ecrans.md l. 64 : chaque '
                 'fenêtre se lit)' + LIGNE_FIN)
# pages de SOMBRE_SEULEMENT['.apercu__raison'] : toutes les raisons de l'aperçu (une seule déclaration, sous le seuil sur les lignes
# en attente à 1 280 px) passent du gris 400 au gris 300 en sombre
_AUCUN = ' ; aucun texte ne change'
assert LIGNE_DEBUT.count(_AUCUN) == 1 and LIGNE_DEBUT.endswith(_AUCUN)
LIGNE_GRIS_300 = LIGNE_DEBUT.replace(_AUCUN, ' ; raisons des lignes de l’aperçu en gris 300 en sombre, au lieu du gris 400, sous le '
                                             'seuil sur les lignes en attente' + _AUCUN) + LIGNE_FIN
LIGNES = (LIGNE, LIGNE_FENETRE, LIGNE_GRIS_300)


def ligne_de(rel):
    """Ligne de la passe C pour la page rel (page à part : son chemin dans 1d ; son origine pour la raison de l'aperçu)."""
    if rel in FENETRES_C:
        return LIGNE_FENETRE
    if rel in SOMBRE_SEULEMENT['.apercu__raison']:
        return LIGNE_GRIS_300
    return LIGNE

# fenêtres ouvertes posées sur toute la page : bande au-dessus (z-index 80), fenêtre posée sur la page (position absolue) et
# poussée sous la bande, comme FENETRES de la passe P. Seize pages : huit dont la fenêtre recouvrait déjà la bande au commit de base
# (porte de la passe P : « déjà au commit de base »), et les huit de la passe P (palette_v.FENETRES), dont la fenêtre est posée sous
# la bande d'avant la passe C, que la ligne de la passe C allonge. Hauteur : bas de la bande d'après la passe C (ligne LIGNE_FENETRE
# comprise), mesuré dans Chromium (outils/fenetres_c2.py hauteurs, 15/12/2026), à 1 280 et 390 px ; la fenêtre commence 7vh plus
# bas (4vh à 390 px ; 120 px et 72 px pour le voile). « ov » : #modal .ov ; « ov-app » : la fenêtre « .ov » posée dans #app,
# après la page ; « voile » : .voile--centre (gabarit des remises p1-p2).
FENETRES_C = {
    'images-module-14/N14.1-ventes-et-achats-piece-ouverte.html': ('ov-app', 433, 823),
    'images-module-14/N14.2-etat-du-stock-expert-comptable.html': ('ov-app', 410, 836),
    'images-module-14/N14.2-etat-du-stock-sans-produit.html': ('ov-app', 387, 737),
    'images-module-1d/images-module-14-N14.1-ventes-et-achats-piece-ouverte.html': ('ov-app', 433, 823),
    'images-module-1d/images-module-14-N14.2-etat-du-stock-expert-comptable.html': ('ov-app', 410, 836),
    'images-module-1d/images-module-14-N14.2-etat-du-stock-sans-produit.html': ('ov-app', 387, 737),
    'images-module-1d/images-remises-p1-p2-A-modification-decocher-occasion.html': ('ov', 427, 1207),
    'images-module-1d/images-remises-p1-p2-A-modification-decocher-revente.html': ('ov', 430, 1130),
    # passe P (palette_v.FENETRES)
    'images-module-1d/images-remises-p1-p2-B-autorisations-observateur.html': ('ov', 412, 1292),
    'images-module-1d/images-remises-p1-p2-B-autorisations-vendeur-occasion.html': ('ov', 252, 692),
    'images-module-1d/images-remises-p1-p2-B-autorisations-vendeur.html': ('ov', 412, 1292),
    'images-module-1d/images-remises-p1-p2-B-cocher-je-vends.html': ('voile', 412, 1292),
    'images-module-1d/images-remises-p1-p2-C2-refus-mot-de-passe.html': ('voile', 412, 1292),
    'images-module-1d/images-remises-p1-p2-PR4-retirer-ce-navigateur.html': ('ov', 352, 1032),
    'images-module-1d/images-remises-p1-p2-PR4-retirer-deja-retire.html': ('ov', 352, 1032),
    'images-module-1d/images-remises-p1-p2-PR4-retirer.html': ('ov', 352, 1032),
}
STYLE_FENETRE_ID = 'fenetre-sous-la-bande'
assert not set(FENETRES_C) & SOMBRE_SEULEMENT['.apercu__raison']


def style_fenetre_c(page):
    sorte, h, h390 = FENETRES_C[page]
    tete = ('<style id="%s">\n/* la fenêtre ouverte est posée sur toute la page : elle ne doit pas recouvrir la bande (passe C du plan '
            'V) */\n.annotation{position:relative;z-index:80}\n' % STYLE_FENETRE_ID)
    if sorte == 'voile':
        # voile centré du gabarit des remises p1-p2 (comme palette_v.regles_fenetre) : 120 px en haut, 72 px à 390 px
        return tete + ('.voile--centre{padding-top:calc(120px + %dpx)}\n'
                       '@media (max-width:640px){.voile--centre{padding-top:calc(72px + %dpx)}}\n</style>\n' % (h, h390))
    sel = '#modal .ov' if sorte == 'ov' else '#app>.ov'
    return tete + ('%s{position:absolute;bottom:auto;min-height:100%%;overflow:visible;padding-top:calc(7vh + %dpx)}\n'
                   '@media (max-width:640px){%s{padding-top:calc(4vh + %dpx)}}\n</style>\n' % (sel, h, sel, h390))


REGLES_CORR = ('ecrans.md l. 64 (contraste AA : 4,5:1 pour le texte, 3:1 pour les grands textes) et l. 65 ; ecrans.md l. 17 (l’écran '
               'de la maquette unique reste tel quel) ; nouveau-piliqi.md l. 35 (zéro erreur ; l’écran se vérifie par sa page à part) ; '
               'passe C du plan V')

# ---------------------------------------------------------------- lecture des pages
_GIT = {}


def git(commit):
    if commit not in _GIT:
        import mesurer
        _GIT[commit] = mesurer.Git(commit)
    return _GIT[commit]


def lecteur(depuis):
    """Fonction rel → texte (None si la page n'existe pas) : EC (dossier de travail) ou un commit."""
    if depuis:
        g = git(depuis)
        return g

    def lire(rel):
        if not os.path.exists(EC + rel):
            return None
        with open(EC + rel, encoding='utf-8') as f:
            return f.read()
    return lire


def empreinte(t):
    return hashlib.sha1(t.encode('utf-8')).hexdigest()[:16] if t is not None else None


# ---------------------------------------------------------------- moteur des règles
STYLE = re.compile(r'<style\b[^>]*>(.*?)</style>', re.S)
AT_BLOC = re.compile(r'@(?:media|supports|layer|container)\b[^{;]*\{')


def styles(t):
    return [(m.start(1), m.end(1)) for m in STYLE.finditer(t)]


def debut_de_regle(t, i, a):
    j = i - 1
    while j >= a and t[j].isspace():
        j -= 1
    if j < a:
        return True
    return t[j] in '{}' or (t[j] == '/' and j > a and t[j - 1] == '*')


def fin_de_bloc(t, ouvre, b):
    """Position juste après l'accolade qui ferme le bloc ouvert en « ouvre » (position de « { »), ou None."""
    d = 0
    for m in re.compile(r'[{}]').finditer(t, ouvre, b):
        d += 1 if m.group(0) == '{' else -1
        if d == 0:
            return m.end()
    return None


def blocs_autour(t, i, a, b):
    """[(en-tête de la règle @, position après sa « } » fermante)] des blocs @ qui contiennent la position i, du plus proche au plus
    lointain."""
    out = []
    for m in reversed(list(AT_BLOC.finditer(t, a, i))):
        f = fin_de_bloc(t, m.end() - 1, b)
        if f is not None and f > i:
            out.append((t[m.start():m.end() - 1].strip(), f))
    return out


def formes_sombres(sel, decl, forme=None):
    """Les deux formes d'une règle sombre : « data-theme » et préférence du système (sans le bloc @media). Forme de la passe :
    « :where() » autour du thème, la règle a la spécificité de SEL ; forme='page' : celle que les pages ont déjà (C02)."""
    if forme == 'page':
        return (':root[data-theme="dark"] %s{%s}' % (sel, decl),
                ':root:not([data-theme="light"]) %s{%s}' % (sel, decl))
    return (':where(:root[data-theme="dark"]) %s{%s}' % (sel, decl),
            ':where(:root:not([data-theme="light"])) %s{%s}' % (sel, decl))


def selecteurs_sombres(sel, forme=None):
    """Sélecteurs des deux formes sombres de SEL (porte)."""
    return tuple(x[:-2] for x in formes_sombres(sel, '', forme))


def autour_de(t, i):
    """(début, fin) du contenu du <style> qui contient la position i."""
    a = t.rfind('<style', 0, i)
    a = t.index('>', a) + 1
    b = t.find('</style>', i)
    return a, (b if b >= 0 else len(t))


def appliquer_regle(t, rg, stats, rel=None):
    """(texte, nombre de déclarations changées ou ajoutées, signalements) pour une règle sur la page rel (SOMBRE_SEULEMENT,
    SOMBRE_GARDE)."""
    if not regle_sur(rg, rel):
        return t, 0, []
    garde_claire = bool(rg['clair']) and rel in clair_garde(rg['sel'])
    if garde_claire and not sombre_de(rg, rel):
        return t, 0, []
    rx = re.compile(re.escape(rg['sel']) + r'\{([^{}]*)\}')
    k, sig = 0, []
    trouvees = []
    for a, b in styles(t):
        for m in rx.finditer(t, a, b):
            if debut_de_regle(t, m.start(), a):
                trouvees.append(m.start())
    for s in reversed(trouvees):
        e = t.index('}', s) + 1
        debut_corps = s + len(rg['sel']) + 1
        corps = t[debut_corps:e - 1]
        if rg['exact'] and corps not in rg['exact'] and corps not in [_apres_clair(x, rg['clair']) for x in rg['exact']]:
            continue
        if rg['contient'] and not all(c in corps or _apres_clair(c, rg['clair']) in corps for c in rg['contient']):
            continue
        stats[rg['sel']] = stats.get(rg['sel'], 0) + 1
        # remplacements en clair (une fois faits, ils ne se refont pas)
        neuf = corps
        for o, n in ([] if garde_claire else rg['clair']):
            if o in neuf and not (n.startswith(o) and n in neuf):
                neuf = neuf.replace(o, n, 1)
                k += 1
        t = t[:debut_corps] + neuf + t[e - 1:]
        e = debut_corps + len(neuf) + 1
        a, b = autour_de(t, s)
        autour = blocs_autour(t, s, a, b)
        if len(autour) > 1:
            sig.append('%s : règle dans des blocs @ imbriqués' % rg['sel'])
            continue
        # règles sombres (deux formes) et règle d'après
        sombre = sombre_de(rg, rel)
        sombres = ([(rg['sel'], sombre)] if sombre else []) + ([] if garde_claire else list(rg['autres']))
        ajout_ici, ajout_bloc = '', ''
        cond = None
        if autour:
            if not autour[0][0].startswith('@media'):
                sig.append('%s : règle dans un bloc %s' % (rg['sel'], autour[0][0]))
                continue
            cond = autour[0][0][len('@media'):].strip()
        for sel, decl in sombres:
            nd = len([x for x in decl.split(';') if x])
            dt, mq = formes_sombres(sel, decl, rg['forme'])
            if dt not in t:
                ajout_ici += dt
                k += nd
            mqf = ('@media (prefers-color-scheme:dark){%s}' % mq) if cond is None else (
                '@media (prefers-color-scheme:dark) and %s{%s}' % (cond, mq))
            if mq not in t:
                if cond is None:
                    ajout_ici += mqf
                else:
                    ajout_bloc += mqf
                k += nd
        if rg['apres'] and rg['apres'] not in t and (rg['absent'] is None or rg['absent'] not in t):
            ajout_ici = rg['apres'] + ajout_ici
            k += 1
        if ajout_bloc:
            fin = autour[0][1]
            t = t[:fin] + ajout_bloc + t[fin:]
        if ajout_ici:
            t = t[:e] + ajout_ici + t[e:]
    return t, k, sig


def _apres_clair(s, clair):
    for o, n in clair:
        s = s.replace(o, n, 1)
    return s


def variables_ajoutees(regles_appliquees, rel=None):
    out = set()
    for rg in regles_appliquees:
        gc = bool(rg['clair']) and rel in clair_garde(rg['sel'])
        txt = (('' if gc else ''.join(n for o, n in rg['clair'])) + (sombre_de(rg, rel) or '') +
               ('' if gc else ''.join(d for s, d in rg['autres'])) + (rg['apres'] or ''))
        out |= set(re.findall(r'var\(--([\w-]+)\)', txt))
    return out


def regles_c(t, rel=None):
    """(texte, nombre de déclarations, {sélecteur: règles trouvées}, signalements) : les règles de la passe C sur la page rel
    (chemin mesuré : page à sa place, ou origine d'une page à part)."""
    k, stats, sig, appliquees = 0, {}, [], []
    for rg in REGLES:
        avant = dict(stats)
        t, c, s = appliquer_regle(t, rg, stats, rel)
        k += c
        sig += s
        if stats != avant:
            appliquees.append(rg)
    manque = sorted(x for x in variables_ajoutees(appliquees, rel) if '--%s:' % x not in t)
    if manque:
        sig.append('variables absentes de la page : ' + ', '.join('--' + x for x in manque))
    return t, k, stats, sig


def regle_galerie(t):
    """(texte, nombre de déclarations) : la règle sombre des liens d'une galerie (seulement si la galerie a un mode sombre)."""
    if GALERIE_REGLE in t or 'prefers-color-scheme' not in t:
        return t, 0
    i = t.find('</style>')
    if i < 0:
        return t, 0
    return t[:i] + GALERIE_REGLE + t[i:], 1


def avec_ligne(t, rel):
    """Texte avec la ligne de la passe à la fin de la bande (et les règles de la fenêtre), ou None si la page n'a pas de bande."""
    if MARQUE in t:
        return t
    ligne = ligne_de(rel)
    n, c = P.FIN_BANDE.subn(lambda m: m.group(1) + ligne + m.group(2), t, count=1)
    if not c:
        return None
    if rel in FENETRES_C and ('id="%s"' % STYLE_FENETRE_ID) not in n:
        if n.count('</head>') != 1:
            return None
        n = n.replace('</head>', style_fenetre_c(rel) + '</head>', 1)
    return n


# ---------------------------------------------------------------- liste figée
def lots_v():
    plan = json.load(open(R + 'etude-v/plan.json', encoding='utf-8'))
    return {(x['page'] if isinstance(x, dict) else x): k for k, xs in plan['lots'].items() for x in xs}


def pages_suivies():
    return json.load(open(PC + 'controles/pages-suivies.json', encoding='utf-8'))


def source_de(e):
    return (e.get('preuve') or {}).get('source') or e.get('se_controle_par')


def page_a_part(origine):
    return P.page_a_part(origine)


def repere(origine, ps_suiv):
    x = ps_suiv.get(origine) or {}
    rep = (x.get('ecran') or {}).get('repere')
    if rep:
        return rep
    m = re.match(r'[A-Z]+\d+(?:\.\d+)?', origine.split('/', 1)[1])
    return m.group(0) if m else origine


LIBELLES = [
    (r'\bbadge\b', 'pastille de la cloche'), (r'button\.on < th|lx-t', 'colonne triée'), (r'^sup\b', 'astérisque d’un champ obligatoire'),
    (r'piliqi-charges__rien', 'tiret d’une charge sans montant'), (r'piliqi-charges__legende|< span\.piliqi-charges', 'légende des charges'),
    (r'^th\b|< th\b|rf-tri|\.fi-ta', 'en-tête de tableau'), (r'\bb\.p\b|button\.b\.p', 'bouton principal'),
    (r'db-date', 'date du tableau de bord'), (r'cx-tabs', 'onglet choisi'), (r'\bni\b|ni\.on|ni__petit|\.nd\b', 'élément choisi du menu'),
    (r'cx-seg', 'nombre d’un segment'), (r'\.er\b|chx-bad|\.req\b', 'message d’un champ'),
]


def libelle(el):
    for rx, nom in LIBELLES:
        if re.search(rx, el):
            return nom
    return el.split(' < ')[0]


def changements(mes):
    """[(libellé, mode, rapport avant, rapport après, grand)] des textes rendus dont la couleur change (mesure avec « :diff »),
    le plus bas de chaque libellé et mode."""
    pire = {}
    for var, dif in mes.items():
        if not var.endswith(':diff'):
            continue
        mode = var.split('-')[0]
        for d in dif.get('d', []):
            if d.get('desactive'):
                continue
            cle = (libelle(d['el']), mode)
            x = pire.get(cle)
            if x is None or d['r_av'] < x[2]:
                pire[cle] = (cle[0], mode, d['r_av'], d['r_ap'], bool(d.get('grand')))
    return [pire[k] for k in sorted(pire)]


def calculer_liste():
    """Liste de la passe C (voir la docstring) ; la mesure des écrans gardés se fait dans Chromium (avant et après)."""
    import mesurer
    ps = pages_suivies()
    if not ps['commit'].startswith(COMMIT_BASE):
        raise SystemExit('pages-suivies.json de la copie des contrôles n’est pas celui de %s' % COMMIT_BASE)
    V = lots_v()
    sans_p = json.load(open(R + 'etude-v/scripts/passe-p-sans-page-a-part.json', encoding='utf-8'))
    abonnements = []
    garde = set()
    for x in sans_p['ecrans']:
        if abonnement(x['origine']):
            abonnements.append({'page': x['origine'], 'raison': abonnement(x['origine']) + ' ; écran gardé de la maquette unique'})
        else:
            garde.add(x['origine'])
    suiv = {x['page']: x for x in ps['suivies']}
    manquants = sorted(garde - set(suiv))
    if manquants:
        raise SystemExit('écrans gardés absents des pages suivies : %s' % manquants[:5])
    en_place, galeries, exclues, copies_garde = [], [], [], {}
    for x in ps['suivies']:
        p = x['page']
        if abonnement(p) and p not in V:
            if not any(a['page'] == p for a in abonnements):
                abonnements.append({'page': p, 'raison': abonnement(p)})
            continue
        if p in V:
            exclues.append({'page': p, 'raison': 'page du lot ' + V[p]})
        elif p.endswith('/index.html'):
            galeries.append(p)
        elif p not in garde:
            en_place.append(p)
    for x in ps['ecartees']:
        p = x['page']
        if abonnement(p) and p not in V and (x['raison'] == 'copie identique' or (x['raison'] == 'pas un écran' and
                                                                                    p.endswith('/index.html'))):
            abonnements.append({'page': p, 'raison': abonnement(p) + (' ; copie identique de ' + source_de(x)
                                                                      if x['raison'] == 'copie identique' else '')})
            continue
        if x['raison'] == 'pas un écran' and p.endswith('/index.html'):
            if p in V:
                exclues.append({'page': p, 'raison': 'galerie du lot ' + V[p]})
            else:
                galeries.append(p)
            continue
        if x['raison'] != 'copie identique':
            continue
        s = source_de(x)
        if p in V:
            exclues.append({'page': p, 'raison': 'page du lot ' + V[p]})
        elif s in V:
            exclues.append({'page': p, 'raison': 'copie identique de %s (lot %s)' % (s, V[s])})
        elif s in garde:
            copies_garde.setdefault(s, []).append(p)
        else:
            en_place.append(p)
    galeries = sorted(set(galeries))
    g = git(COMMIT_BASE)
    # pages à leur place où la passe ne change rien (aucune règle ne s'y applique, pas de fenêtre à poser) : hors de la liste
    en_place_a_changer, sans_changement = [], []
    for rel in sorted(set(en_place)):
        n, k, st, sig = regles_c(g(rel), rel)
        (en_place_a_changer if (k or sig or rel in FENETRES_C) else sans_changement).append(rel)
    en_place = en_place_a_changer
    print('pages à leur place : %d à changer, %d sans rien à changer (hors de la liste)' % (len(en_place), len(sans_changement)),
          flush=True)
    # écrans gardés : page à part s'ils ont une alerte à l'écran et qu'une couleur rendue change (Chromium, quatre variantes)
    textes = {}
    for o in sorted(garde):
        t = g(o)
        n, kp = P.palette(t)
        if kp < 0:
            raise SystemExit('palette de la passe P impossible : ' + o)
        n, kc, st, sig = regles_c(n, o)
        textes[page_a_part(o)] = (n, o, t)
    print('écrans gardés à mesurer : %d' % len(textes), flush=True)
    mes = mesurer.mesurer_par(sorted(textes), lambda rel: (textes[rel][0], textes[rel][1], textes[rel][2]))
    a_part, sans, copies = [], [], []
    base = json.load(open(PC + 'mesure/mesure-%s.json' % COMMIT_BASE, encoding='utf-8'))['mesures']
    for rel in sorted(textes):
        o = textes[rel][1]
        ch = changements(mes.get(rel, {}))
        alertes = [a for var, l in base.get(o, {}).items() if isinstance(l, list) for a in l if 'ratio' in a]
        if ch and alertes:
            a_part.append({'origine': o, 'page': rel, 'changements': [list(c) for c in ch],
                           'alertes_avant': None})
            for c in sorted(copies_garde.get(o, [])):
                copies.append({'copie': c, 'source': o, 'page_a_part': rel})
        else:
            sans.append({'origine': o, 'page_a_part_non_creee': rel, 'copies_non_refaites': sorted(copies_garde.get(o, [])),
                         'changements_sans_erreur': [list(c) for c in ch],
                         'raison': ('aucune alerte de contraste à l’écran : les règles n’y changent que des couleurs déjà au '
                                    'contraste' if ch else 'aucune couleur rendue ne change') +
                                   ' (mesure dans Chromium, 1 280 et 390 px, clair et sombre)'})
    for x in a_part:
        al = []
        for var, l in sorted(base.get(x['origine'], {}).items()):
            if not isinstance(l, list):
                continue
            for a in l:
                if 'ratio' in a:
                    al.append([var, a['ratio'], a['el'], a['texte'], a['fg'], a['bg']])
        x['alertes_avant'] = al
    emp = {}
    for rel in en_place + galeries + [x['origine'] for x in a_part] + [x['copie'] for x in copies]:
        emp[rel] = empreinte(g(rel))
    return {'note': 'liste figée de la passe C (palette_c.py liste), au commit %s, depuis passe-c/controles/pages-suivies.json '
                    '(controles/pages.py --commit %s) et etude-v/plan.json (lots V1 à V6 exclus)' % (COMMIT_BASE, COMMIT_BASE),
            'commit': COMMIT_BASE, 'en_place': sorted(set(en_place)), 'galeries': galeries, 'a_part': a_part, 'copies': copies,
            'sans_page_a_part': sans, 'exclues': sorted(exclues, key=lambda x: x['page']), 'empreintes': emp,
            'sans_changement': sans_changement, 'abonnements': sorted(abonnements, key=lambda x: x['page'])}


ABONNEMENTS_FICHIER = PC + 'mesure/abonnements-exclus.txt'


def ecrire_abonnements(L):
    """mesure/abonnements-exclus.txt : pages d'abonnement hors de la passe, avec leur raison."""
    ab = L['abonnements']
    lignes = ['# Passe C : pages d’abonnement hors de la passe', '',
              'Décision de l’éditeur du 19/12/2026 : aucun travail sur les abonnements, il va les changer. Ces pages sortent de la passe C '
              'et restent telles qu’au commit de base de la maquette (c88b3302), sans aucun changement ni ligne de bande ; elles '
              'prendront la palette (passes P et C du plan V) à leur redessin. Elles ne se recapturent pas non plus à la recapture '
              'finale du plan V (porte-recapture.py). Recherche : module 24 (Abonnements) et ses copies dans 1c et 1d, écrans dont le '
              'nom dit l’abonnement, et écrans dont le titre ou l’en-tête dit l’abonnement, sa résiliation, son impayé ou les factures '
              'de PILIQI (palette_c.abonnement()). Restent dans la passe les écrans d’un autre sujet qui montrent l’abonnement en '
              'passant : carte « À faire » ou bandeau « Ajoutez un moyen de paiement à votre abonnement », ligne du journal d’audit, '
              'société suspendue par l’éditeur ou révoquée, écran d’un module en lecture seule pendant une suspension.', '',
              '%d pages (dont %d galerie) :' % (len(ab), sum(1 for x in ab if x['page'].endswith('/index.html'))), '']
    lignes += ['- %s : %s' % (x['page'], x['raison']) for x in ab]
    lots_v = [x for x in L['exclues'] if abonnement(x['page'])]
    lignes += ['', 'Pages des lots V qui sont aussi des pages d’abonnement : %d. Déjà hors de la passe C (exclues avec leur lot), elles '
               'n’en reviennent jamais (--avec-lots-v, --galeries-des-lots-v) ; la même décision vaut pour leur lot V (V5, V6), à qui le '
               'signaler :' % len(lots_v), '']
    lignes += ['- %s : %s ; %s' % (x['page'], x['raison'], abonnement(x['page'])) for x in lots_v]
    with open(ABONNEMENTS_FICHIER, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lignes) + '\n')


def avec_lots_v(L, galeries_seules=False):
    """Liste avec les pages des lots V (et leurs copies identiques) changées à leur place, galeries comprises (--avec-lots-v), ou
    avec leurs seules galeries (--galeries-des-lots-v, QM109 a) : seulement sur demande, jamais par défaut."""
    L2 = dict(L)
    ep, ga, ex = list(L['en_place']), list(L['galeries']), []
    for x in L['exclues']:
        if abonnement(x['page']):
            ex.append(x)
            continue
        if x['page'].endswith('/index.html'):
            ga.append(x['page'])
        elif galeries_seules:
            ex.append(x)
        else:
            ep.append(x['page'])
    L2['en_place'], L2['galeries'] = sorted(set(ep)), sorted(set(ga))
    L2['exclues'] = ex
    return L2


def option_lots_v(args, L):
    """Applique l'option --avec-lots-v ou --galeries-des-lots-v (retirée de args) ; rend (liste, option ou None)."""
    for opt, seules in (('--avec-lots-v', False), ('--galeries-des-lots-v', True)):
        if opt in args:
            args.remove(opt)
            return avec_lots_v(L, seules), opt
    return L, None


def liste():
    if not os.path.exists(LISTE):
        raise SystemExit('liste figée absente : lancer d’abord « palette_c.py liste »')
    return json.load(open(LISTE, encoding='utf-8'))


# ---------------------------------------------------------------- pages à part et copies
def nb(x):
    return ('%.2f' % x).replace('.', ',') + ':1'


def ligne_correction(x, ps_suiv):
    rep = repere(x['origine'], ps_suiv)
    sous = [c for c in x['changements'] if c[2] < (3 if c[4] else 4.5)]
    auj, prop = [], []
    for nom, mode, ra, rp, grand in x['changements']:
        lib = nom + (' en sombre' if mode == 'sombre' else '')
        auj.append('%s %s' % (lib, nb(ra)))
        prop.append('%s %s' % (lib, nb(rp)))
    quoi = ('Sur cet écran, %s sous le contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes) ; la passe C %s sans changer de '
            'famille de couleur, chaque état garde sa couleur et son mot, aucun texte ne change ; la feuille de style prend aussi la '
            'palette de la passe P' % (('%d couleur%s %s' % (len(sous), 's' if len(sous) > 1 else '', 'sont' if len(sous) > 1 else 'est'))
                                       if sous else 'aucune couleur rendue n’est', 'les corrige' if len(sous) > 1 else
                                       ('la corrige' if sous else 'met les couleurs de l’écran au même style que toutes les pages')))
    texte = '%s. Aujourd’hui (mesuré dans le navigateur, 1 280 et 390 px) : %s. Proposé : %s' % (quoi, ' ; '.join(auj), ' ; '.join(prop))
    return ('<li><b class="marque marque--correction">Correction proposée</b> · <b>%s</b> · %s. Elle s’applique, sauf si vous dites '
            'non ; si vous dites non, l’écran reste tel qu’il est et la règle se revoit (%s).</li>' % (H.escape(rep, quote=False), texte,
                                                                                                     REGLES_CORR))


def construire_a_part(x, txt, ps_suiv):
    """(texte de la page à part, nombre de déclarations, raison si impossible)."""
    n, kp = P.palette(txt)
    if kp < 0:
        return None, 0, 'règles sombres des liens sans la forme attendue (passe P)'
    if P.sans_couleur_700(n):
        return None, 0, 'sans --p700 ou --p400 (passe P)'
    n, kc, st, sig = regles_c(n, x['origine'])
    if sig:
        return None, kp + kc, '; '.join(sig)
    corr = ligne_correction(x, ps_suiv)
    lignes_p = P.LIGNE if kp else ''
    page = x['page']
    a = P.ASIDE.search(n)
    if a:
        bande = a.group(0)
        m = P.UL.search(bande)
        if not m:
            return None, kp + kc, 'bande sans liste'
        ligne = ligne_de(page)
        neuve = bande[:m.start(2)] + corr + m.group(2) + lignes_p + ligne + bande[m.end(2):]
        n = n[:a.start()] + neuve + n[a.end():]
        if page in FENETRES_C:
            n = n.replace('</head>', style_fenetre_c(page) + '</head>', 1)
        elif P.FENETRE_OUVERTE.search(n):
            return None, kp + kc, 'fenêtre ouverte sans hauteur de bande mesurée (FENETRES_C)'
    else:
        if P.FENETRE_OUVERTE.search(n) and page not in FENETRES_C:
            return None, kp + kc, 'fenêtre ouverte sans hauteur de bande mesurée (FENETRES_C)'
        if n.count('</head>') != 1:
            return None, kp + kc, 'pas de </head> unique'
        style = P.STYLE_BANDE + (style_fenetre_c(page) if page in FENETRES_C else '')
        n = n.replace('</head>', style + '</head>', 1)
        b = re.search(r'<body\b[^>]*>', n)
        if not b:
            return None, kp + kc, 'pas de <body>'
        ligne = ligne_de(page)
        n = n[:b.end()] + P.TETE_BANDE + corr + lignes_p + ligne + P.FIN_ASIDE + n[b.end():]
    return n, kp + kc, None


# ---------------------------------------------------------------- passe
def calculer(L, lire, seulement=None, ps_suiv=None):
    """({page: (texte nouveau, façon, nombre de déclarations)}, signalements, {sélecteur: pages où la règle s'applique},
    dérives) de ce qui reste à faire."""
    if ps_suiv is None:
        ps_suiv = {x['page']: x for x in pages_suivies()['suivies']}
    a_ecrire, sig, par_regle, derives = {}, [], {}, []
    emp = L.get('empreintes', {})

    def note(st):
        for s in st:
            par_regle[s] = par_regle.get(s, 0) + 1

    for rel in L['en_place']:
        if seulement is not None and rel not in seulement:
            continue
        t = lire(rel)
        if t is None:
            sig.append('page absente : ' + rel)
            continue
        if emp.get(rel) and empreinte(t) != emp[rel]:
            derives.append(rel)
        n, k, st, s = regles_c(t, rel)
        note(st)
        if s:
            sig.append('%s : %s' % (rel, '; '.join(s)))
            continue
        if MARQUE in t:
            if k:
                sig.append('ligne de la passe déjà là, mais des règles restent à appliquer : ' + rel)
            continue
        if not k and rel not in FENETRES_C:
            continue
        n2 = avec_ligne(n, rel)
        if n2 is None:
            sig.append('sans bande (ou sans </head> unique pour la fenêtre) : ' + rel)
            continue
        a_ecrire[rel] = (n2, 'en_place', k)
    for rel in L['galeries']:
        if seulement is not None and rel not in seulement:
            continue
        t = lire(rel)
        if t is None:
            sig.append('galerie absente : ' + rel)
            continue
        if emp.get(rel) and empreinte(t) != emp[rel]:
            derives.append(rel)
        n, k = regle_galerie(t)
        if k:
            a_ecrire[rel] = (n, 'galerie', k)
    textes_a_part = {}
    for x in L['a_part']:
        if seulement is not None and x['origine'] not in seulement and x['page'] not in seulement:
            if not any(cp['source'] == x['origine'] and cp['copie'] in seulement for cp in L['copies']):
                continue
        t = lire(x['origine'])
        if emp.get(x['origine']) and empreinte(t) != emp[x['origine']]:
            derives.append(x['origine'])
        deja = lire(x['page'])
        if deja is not None:
            # page à part venue entre-temps : elle se corrige à sa place
            textes_a_part[x['origine']] = deja
            n, k, st, s = regles_c(deja, x['origine'])
            note(st)
            if s:
                sig.append('%s : %s' % (x['page'], '; '.join(s)))
                continue
            if MARQUE in deja:
                continue
            n2 = avec_ligne(n, x['page'])
            if n2 is None:
                sig.append('page à part déjà là, sans bande : ' + x['page'])
                continue
            textes_a_part[x['origine']] = n2
            a_ecrire[x['page']] = (n2, 'a_part_existante', k)
            continue
        n, k, pourquoi = construire_a_part(x, t, ps_suiv)
        if pourquoi:
            sig.append('%s : %s' % (x['origine'], pourquoi))
            continue
        textes_a_part[x['origine']] = n
        a_ecrire[x['page']] = (n, 'a_part', k)
    for x in L['copies']:
        if seulement is not None and x['copie'] not in seulement:
            continue
        t = lire(x['copie'])
        if t is None:
            sig.append('copie absente : ' + x['copie'])
            continue
        if MARQUE in t:
            continue
        src = textes_a_part.get(x['source'])
        if src is None:
            sig.append('copie sans sa page à part : ' + x['copie'])
            continue
        a_ecrire[x['copie']] = (P.construire_copie(t, src, lire(x['source'])), 'copie', 0)
    return a_ecrire, sig, par_regle, derives


def compte_de(rel, ps_suiv, ecart):
    x = ps_suiv.get(rel)
    if x is None and rel in ecart:
        x = ps_suiv.get(source_de(ecart[rel]) or '')
    return (x or {}).get('compte') or '—'


def ecrire_lisezmoi(L, faits, chemin):
    ps = pages_suivies()
    suiv = {x['page']: x for x in ps['suivies']}
    ecart = {x['page']: x for x in ps['ecartees']}
    par = {}
    for rel, (_, fa, k) in faits.items():
        par[fa] = par.get(fa, 0) + 1
    lignes = ['# LISEZMOI de la passe ECH-C', '',
              '15/12/2026. Plan V, passe C : contraste AA des couleurs hors de la palette (ecrans.md l. 64 et l. 65), en clair et en '
              'sombre, à 1 280 et 390 px, dans le style de chaque page, par etude-v/passe-c/palette_c.py, après les lots V1 à V6 (dont '
              'les pages ne changent pas ici). %d pages changées à leur place (pages de Claude, pages à part existantes, écrans du '
              'cabinet, copies identiques) ; %d pages à part créées dans images-module-1d pour les écrans de la maquette unique gardés '
              'tels quels où la passe change une couleur à l’écran, l’écran d’origine restant tel quel (ecrans.md l. 17 ; '
              'nouveau-piliqi.md l. 35) ; %d copies de ces écrans refaites depuis leur page à part ; %d galeries (liens en sombre, '
              'pas de bande). Chaque page, hors galeries, reçoit à la fin de sa bande la ligne « Changé · contraste AA des couleurs '
              'hors de la palette … (passe C du plan V) » ; aucune ligne d’avant ne change. Une déclaration sombre que la page donne déjà '
              'et qui tient le seuil AA ne change pas (etude-v/passe-c/mesure/teinte-300-gardee.txt) ; en clair non plus, quand chacun '
              'de ses textes tient le seuil dans tous ses états, survol compris (19/12/2026, etude-v/passe-c/mesure/clair-garde.txt). '
              'Les pages d’abonnement ne changent pas : l’éditeur va les changer (19/12/2026, '
              'etude-v/passe-c/mesure/abonnements-exclus.txt). Seize pages qui montrent une fenêtre '
              'ouverte posée sur toute la page ont la fenêtre posée sous la bande d’après la passe : huit où elle recouvrait la '
              'bande, huit de la passe P dont la ligne nouvelle allonge la bande. La passe ne capture rien : chaque page se capture à la '
              'recapture finale du plan V (etude-v/passe-c/porte-recapture.py).' % (
                  par.get('en_place', 0), par.get('a_part', 0) + par.get('a_part_existante', 0), par.get('copie', 0),
                  par.get('galerie', 0)), '',
              '## Pages traitées', '', '| Dossier | Page | Compte | Façon | Ce qui change | Règles |', '|---|---|---|---|---|---|']
    for rel in sorted(faits):
        n, fa, k = faits[rel]
        d, b = rel[:-5].split('/', 1)
        if fa == 'a_part':
            o = next(x['origine'] for x in L['a_part'] if x['page'] == rel)
            f = ('page à part créée dans 1d depuis %s (page d’origine inchangée), première ligne de bande « Correction proposée », '
                 'puis les lignes de la page d’origine telles quelles, la ligne de la passe P et celle de la passe C ; quatre images '
                 'à la recapture finale' % o)
            quoi = 'Correction proposée · contraste AA ‖ Changé · palette au contraste AA ‖ Changé · contraste AA des couleurs hors de la palette'
            cpt = compte_de(o, suiv, ecart)
            regles = 'ecrans.md l. 64 et l. 65 ; ecrans.md l. 17 ; nouveau-piliqi.md l. 35'
        elif fa == 'a_part_existante':
            f = 'page à part de 1d corrigée à sa place ; quatre images à la recapture finale'
            quoi = 'Changé · contraste AA des couleurs hors de la palette'
            cpt = compte_de(rel, suiv, ecart)
            regles = 'ecrans.md l. 64 et l. 65'
        elif fa == 'copie':
            x = next(x for x in L['copies'] if x['copie'] == rel)
            f = ('copie refaite depuis %s (HTML de la page à part, bande de la copie gardée, puis les lignes des passes P et C) ; '
                 'quatre images à la recapture finale' % x['page_a_part'])
            quoi = 'Changé · palette au contraste AA ‖ Changé · contraste AA des couleurs hors de la palette'
            cpt = compte_de(x['source'], suiv, ecart)
            regles = 'ecrans.md l. 64 et l. 65'
        elif fa == 'galerie':
            f = 'galerie corrigée à sa place, sans image (pas de bande)'
            quoi = 'liens en sombre : bleu 300 (#93C5FD) au lieu du bleu du navigateur (#0000EE)'
            cpt = '—'
            regles = 'ecrans.md l. 64 et l. 66'
        else:
            f = 'corrigée à sa place ; quatre images à la recapture finale' + (' ; fenêtre ouverte posée sous la bande'
                                                                             if rel in FENETRES_C else '')
            quoi = 'Changé · contraste AA des couleurs hors de la palette'
            cpt = compte_de(rel, suiv, ecart)
            regles = 'ecrans.md l. 64 et l. 65'
        lignes.append('| %s | %s | %s | %s | %s | %s |' % (d, b, cpt, f, quoi, regles))
    with open(chemin, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lignes) + '\n')


def resume(a_ecrire, sig, par_regle, derives, L):
    par = {}
    decl = 0
    for rel, (_, fa, k) in a_ecrire.items():
        par[fa] = par.get(fa, 0) + 1
        decl += k
    print('liste : %d pages à leur place, %d galeries, %d pages à part à créer, %d copies à refaire, %d écrans gardés sans page à '
          'part, %d pages exclues (lots V), %d pages d’abonnement hors de la passe' % (
              len(L['en_place']), len(L['galeries']), len(L['a_part']), len(L['copies']), len(L['sans_page_a_part']),
              len(L['exclues']), len(L.get('abonnements', []))))
    print('à faire : %d pages (%s) ; déclarations %d ; signalements %d ; pages changées depuis le commit %s : %d' % (
        len(a_ecrire), ', '.join('%s %d' % kv for kv in sorted(par.items())), decl, len(sig), L['commit'], len(derives)))
    print('règles (sélecteur : pages où l’ancre est trouvée) :')
    for rg in REGLES:
        print('  %s %-55s %5d' % (rg['id'], rg['sel'], par_regle.get(rg['sel'], 0)))
    for s in sig[:60]:
        print('  signalement :', s)
    for d in derives[:20]:
        print('  page changée depuis le commit de la liste (la passe s’applique au texte d’aujourd’hui) :', d)


# ---------------------------------------------------------------- pages d'abonnement (lots AB, ajouté le 19/12/2026)
# Les pages d'abonnement sont hors de la passe (liste figée, « abonnements ») : « essai » et « appliquer » ne les touchent pas. Elles
# prennent la palette à leur redessin, page par page, par l'étape « abonnement », qui n'applique que les règles de la passe C
# (regles_c) et sa ligne de bande ; une copie se refait depuis sa source (etude-abonnements/scripts/copies_ab.py), jamais ici.
PLAN_AB = R + 'etude-abonnements/plan.json'


def pages_ab():
    """{page: façon} des lots du plan des abonnements."""
    if not os.path.exists(PLAN_AB):
        return {}
    plan = json.load(open(PLAN_AB, encoding='utf-8'))
    return {x['page']: x['facon'] for xs in plan['lots'].values() for x in xs}


def palette_abonnement(t, rel):
    """(texte, nombre de déclarations, signalements) : règles de la passe C sur la page d'abonnement rel, et sa ligne à la fin de la
    bande quand une règle s'applique. La ligne ne se pose qu'une fois : elle se cherche elle-même, pas seulement MARQUE, qu'une ligne
    écrite par le dessinateur peut citer. Rien ne s'applique (0 déclaration) : la page tient déjà la palette, aucune ligne."""
    n, k, _, s = regles_c(t, rel)
    if s:
        return t, k, s
    if not k:
        return t, 0, []
    if any(l in n for l in LIGNES):
        return n, k, []
    n2, c = P.FIN_BANDE.subn(lambda m: m.group(1) + ligne_de(rel) + m.group(2), n, count=1)
    if not c:
        return t, k, ['page sans bande']
    return n2, k, []


def etape_abonnement(args):
    """palette_c.py abonnement <page>… [--dans <dossier>] [--essai]"""
    racine = EC
    if '--dans' in args:
        i = args.index('--dans')
        racine = os.path.abspath(args[i + 1]) + '/'
        del args[i:i + 2]
        if os.path.normpath(racine).startswith(os.path.normpath(DEPOT)):
            raise SystemExit('--dans : une copie hors de la maquette (sans --dans, la page s’écrit dans EC)')
    essai = '--essai' in args
    pages = [a for a in args[1:] if a != '--essai']
    if not pages:
        raise SystemExit('usage : palette_c.py abonnement <page>… [--dans <dossier>] [--essai]')
    ab = pages_ab()
    faits, sig = [], []
    for rel in pages:
        if rel.startswith('/') or not rel.endswith('.html'):
            sig.append('%s : chemin depuis EC attendu (images-module-24/N24.1-….html)' % rel)
            continue
        if not (abonnement(rel) or rel in ab):
            sig.append('%s : ni page d’abonnement (palette_c.abonnement()) ni page des lots AB : refusée' % rel)
            continue
        if ab.get(rel) in ('copie', 'galerie'):
            sig.append('%s : façon « %s » du plan AB : une copie se refait depuis sa source (copies_ab.py), une galerie n’a pas '
                       'de bande ; refusée' % (rel, ab[rel]))
            continue
        if not os.path.isfile(racine + rel):
            sig.append('%s : page absente de %s' % (rel, racine))
            continue
        t = open(racine + rel, encoding='utf-8').read()
        n, k, s = palette_abonnement(t, rel)
        if s:
            sig.append('%s : %s' % (rel, '; '.join(s)))
            continue
        faits.append((rel, n, k, n != t))
    for rel, n, k, change in faits:
        print('  %-14s %s%s' % ('palette posée' if change else 'rien à poser', rel, (' (%d déclarations)' % k) if change else ''))
    for s in sig:
        print('  signalement :', s)
    if sig:
        raise SystemExit('signalements : rien n’est écrit')
    if essai:
        print('essai : rien n’est écrit')
        return
    for rel, n, k, change in faits:
        if change:
            with open(racine + rel, 'w', encoding='utf-8') as f:
                f.write(n)
    print('écrit : %d pages dans %s' % (sum(1 for x in faits if x[3]), racine))


def main():
    args = sys.argv[1:]
    depuis = None
    if '--depuis' in args:
        i = args.index('--depuis')
        depuis = args[i + 1]
        del args[i:i + 2]
    etape = args[0] if args else 'compter'
    if etape == 'abonnement':
        if depuis:
            raise SystemExit('« abonnement » lit la page dans EC (ou --dans) : pas de --depuis')
        etape_abonnement(args)
        return
    if etape == 'liste':
        if os.path.exists(LISTE):
            raise SystemExit('liste déjà figée : ' + LISTE)
        L = calculer_liste()
        with open(LISTE, 'w', encoding='utf-8') as f:
            json.dump(L, f, ensure_ascii=False, indent=0)
        ecrire_abonnements(L)
        print('écrit : %s (%d à leur place, %d galeries, %d pages à part, %d copies, %d sans page à part, %d exclues, %d pages '
              'd’abonnement hors de la passe, %d sans rien à changer)' % (
                  LISTE, len(L['en_place']), len(L['galeries']), len(L['a_part']), len(L['copies']), len(L['sans_page_a_part']),
                  len(L['exclues']), len(L['abonnements']), len(L['sans_changement'])))
        return
    L = liste()
    L, _ = option_lots_v(args, L)
    lire = lecteur(depuis)
    if etape == 'essai':
        dossier = os.path.abspath(args[1]) + '/'
        if os.path.normpath(dossier).startswith(os.path.normpath(DEPOT)):
            raise SystemExit('l’essai s’écrit hors de la maquette')
        pages = args[2:]
        a_ecrire, sig, par_regle, derives = calculer(L, lire, set(pages))
        resume(a_ecrire, sig, par_regle, derives, L)
        for rel, (n, fa, k) in sorted(a_ecrire.items()):
            orig = next(x['origine'] for x in L['a_part'] if x['page'] == rel) if fa == 'a_part' else rel
            for racine, rr, txt in ((dossier + 'avant/', orig, lire(orig)), (dossier + 'apres/', rel, n)):
                os.makedirs(os.path.dirname(racine + rr), exist_ok=True)
                with open(racine + rr, 'w', encoding='utf-8') as f:
                    f.write(txt)
                P.copier_ressources(rr if fa != 'a_part' or racine.endswith('avant/') else orig, txt, racine)
            print('  essai %-16s %s%s' % (fa, rel, (' (depuis %s)' % orig) if orig != rel else ''))
        return
    a_ecrire, sig, par_regle, derives = calculer(L, lire)
    resume(a_ecrire, sig, par_regle, derives, L)
    if etape == 'compter':
        return
    if etape != 'appliquer':
        raise SystemExit('étape inconnue : ' + etape)
    if sig:
        raise SystemExit('signalements : rien n’est écrit')
    if '--essai' in args:
        return
    if depuis:
        raise SystemExit('« appliquer » écrit dans EC depuis EC : pas de --depuis')
    for rel, (n, fa, k) in sorted(a_ecrire.items(), key=lambda kv: kv[1][1] == 'copie'):
        with open(EC + rel, 'w', encoding='utf-8') as f:
            f.write(n)
    ecrire_lisezmoi(L, a_ecrire, EC + LISEZMOI)
    print('écrit : %d pages ; %s' % (len(a_ecrire), LISEZMOI))


if __name__ == '__main__':
    main()
