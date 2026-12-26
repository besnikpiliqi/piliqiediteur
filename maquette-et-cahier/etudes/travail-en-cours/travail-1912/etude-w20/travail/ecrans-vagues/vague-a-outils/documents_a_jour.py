"""Documents des modules à mettre à jour quand le coordinateur retire les pages de la vague A (questions.md Q27).

Chaque changement est un texte exact à remplacer, présent une seule fois dans son document, et son remplaçant ; pour remise.json,
des changements par écran qui gardent la forme du fichier (dictionnaire, mêmes champs, json.dumps(ensure_ascii=False, indent=1),
sans saut de ligne final, comme l'écrit scratchpad/rm/fin.py).

Lancer :
  python3 -I documents_a_jour.py --md        écrit travail/ecrans-vagues/documents-a-mettre-a-jour.md (consignes du coordinateur)
  python3 -I documents_a_jour.py --essai     applique tout sur des copies (vague-a-outils/essai-docs/ec/), lit les seize pages
                                             retirées comme absentes et passe la porte superposée : la section D doit être à 0
  python3 -I documents_a_jour.py --appliquer pour le coordinateur seul, après les retraits : refuse tant qu'une page à retirer est
                                             encore dans la maquette ou qu'un texte à remplacer n'y est pas une fois exactement ;
                                             garde avant d'écrire une copie de chaque document dans
                                             scratchpad/retires/vague-a/documents-avant/<chemin, / remplacé par __>
Rien n'est écrit dans la maquette par --md ni par --essai.
"""
import json
import os
import re
import shutil
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
V = W + 'travail/ecrans-vagues/'
ICI = V + 'vague-a-outils/'
PORTE = W + 'verif/porte-lot-w29.py'
VERROU = W + 'verif/porte.lock'
MD = V + 'documents-a-mettre-a-jour.md'
ESSAI = ICI + 'essai-docs/'
GARDE = R + 'retires/vague-a/documents-avant/'
ADRESSE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+')
RETIRES = [r_['chemin'] for x in 'abcdefghij' for r_ in json.load(open(W + 'lots/W29%s.json' % x, encoding='utf-8'))['pages_a_retirer']]


def ote(ligne, pourquoi):
    """Ligne entière à ôter (avec son saut de ligne)."""
    return (ligne + '\n', '', pourquoi)


# ---------------------------------------------------------------------------------------------------------- documents texte
TEXTE = {
    'images-module-2/TEXTES.md': [
        ('495 textes distincts : 9 du catalogue (`maquette/demo/messages-fr.json`), 92 repris à l’identique du PILIQI existant (classe indiquée, vérifié dans `app/`, `resources/` et `lang/`), 13 adaptés du PILIQI existant, 381 proposés.',
         '482 textes distincts : 8 du catalogue (`maquette/demo/messages-fr.json`), 92 repris à l’identique du PILIQI existant (classe indiquée, vérifié dans `app/`, `resources/` et `lang/`), 13 adaptés du PILIQI existant, 369 proposés.',
         'comptes : 1 texte du catalogue et 12 textes proposés s’ôtent (lignes ci-dessous)'),
        ote('| `cat:confirmation.etablissement.proprietaire_vend.coche` | Je vends moi-même ici | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |',
            'texte de la case, sur les seules pages retirées L2'),
        ('| `cat:refus.mot_de_passe.incorrect` | Le mot de passe est incorrect. | `L2-lien-vente-mot-de-passe`, `P4-profil-mot-de-passe`, `T5-transmission-mot-de-passe` |',
         '| `cat:refus.mot_de_passe.incorrect` | Le mot de passe est incorrect. | `P4-profil-mot-de-passe`, `T5-transmission-mot-de-passe` |',
         'page retirée L2-lien-vente-mot-de-passe ôtée de la liste'),
        ote('| `prop` | Autorisations de vente et caisse personnelle dans cet établissement | `L2-lien-vente` |', 'texte de la seule page retirée L2-lien-vente'),
        ote('| `prop` | Cochée, elle vous donne dans cet établissement les autorisations de vente : créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d’avoir, vendre sans stock. | `L2-lien-vente` |', 'texte de la seule page retirée L2-lien-vente'),
        ote('| `prop` | Vos ventes sont à votre nom, comme celles de tout vendeur, et vous avez une caisse personnelle. | `L2-lien-vente` |', 'texte de la seule page retirée L2-lien-vente'),
        ote('| `prop` | Vous la décochez quand votre caisse y est fermée. Aucune vente réelle n’est possible avant la validation de la société. | `L2-lien-vente` |', 'texte de la seule page retirée L2-lien-vente'),
        ('| `prop` | Votre mot de passe | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 9 autres |',
         '| `prop` | Votre mot de passe | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 9 autres |',
         'les deux pages retirées L2 ôtées de la liste ; les 9 autres écrans ne changent pas (4 nommés et 9 autres : 13 écrans)'),
        ote('| `prop` | Redemandé pour cocher « Je vends moi-même ici ». | `L2-lien-vente` |', 'texte de la case, sur la seule page retirée L2-lien-vente'),
        ote('| `prop` | Votre vente | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |',
            'étape « Votre vente » ôtée de la frise et bloc « Votre vente » ôté du récapitulatif (W29b-C7 à C9)'),
        ote('| `prop` | Vendez-vous vous-même dans vos établissements ? Vous pourrez le changer plus tard, un établissement après l’autre. | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |', 'texte des seules pages retirées L2'),
        ote('| `prop` | « Je vends moi-même ici » cochée ; décochée à la Cave du Quai | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |', 'bloc « Votre vente » ôté du récapitulatif (W29b-C7 à C9)'),
        ('dans chacun de ses établissements, sauf celui de vendre, et votre adresse', 'dans chacun de ses établissements, vente comprise, et votre adresse',
         'texte de T1, T2, T5, T6 et T7 (W29f-C5 à C18)'),
        ote('| `prop` | Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |',
            'phrase ôtée de T1, T2, T5, T6 et T7 (W29f)'),
        ote('| `prop` | Cochez « Je vends moi-même ici » | `T3-transmission-acceptee` |', 'entrée « À faire » ôtée de T3 (W29f-C9)'),
        ote('| `prop` | Dans chaque établissement où vous vendez : elle se décoche à chaque transmission. | `T3-transmission-acceptee` |', 'entrée « À faire » ôtée de T3 (W29f-C9)'),
        ote('| `prop` | Voir les établissements | `T3-transmission-acceptee` |', 'lien de l’entrée ôtée de T3 (W29f-C9)'),
        ('une caisse personnelle de S. Haddad est encore ouverte. Elle passera', 'une caisse personnelle de S. Haddad, avec des ventes du jour, est encore ouverte. Elle passera',
         'texte de T7 (W29f-C18)'),
    ],
    'images-module-2/LISEZMOI.md': [
        ('**Acceptées le 09/12/2026** : les 97 écrans et leurs textes', '**Acceptées le 09/12/2026** : les 95 écrans et leurs textes', 'deux pages retirées (L2)'),
        ('97 écrans nouveaux (S139 de `CONTRADICTIONS.md`)', '95 écrans nouveaux (S139 de `CONTRADICTIONS.md`)', 'deux pages retirées (L2)'),
        ('- `index.html` montre les 388 images, groupées comme ci-dessous.', '- `index.html` montre les 380 images, groupées comme ci-dessous.', 'huit images de moins (quatre par page retirée)'),
        ('- Textes : 9 du catalogue `maquette/demo/messages-fr.json`, 92 repris mot pour mot du PILIQI existant (retrouvés dans son code), 13 adaptés de l\'existant, 381 proposés.',
         '- Textes : 8 du catalogue `maquette/demo/messages-fr.json`, 92 repris mot pour mot du PILIQI existant (retrouvés dans son code), 13 adaptés de l\'existant, 369 proposés.',
         'mêmes comptes que TEXTES.md'),
        ('Le message « vérifiez vos e-mails », puis les trois dernières étapes que le lien ouvre (établissements, « Je vends moi-même ici », confirmation) et le lien expiré ou déjà servi.',
         'Le message « vérifiez vos e-mails », puis les deux dernières étapes que le lien ouvre (établissements, confirmation) et le lien expiré ou déjà servi.',
         'étape « Votre vente » ôtée (W29b)'),
        ote('| `L2-lien-vente` · Le lien · étape 5, « Je vends moi-même ici » | public | Pour chaque établissement choisi, la case « Je vends moi-même ici » (cochée au siège, décochée à la Cave), ce qu’elle ouvre et le mot de passe redemandé. |', 'page retirée'),
        ote('| `L2-lien-vente-mot-de-passe` · Le lien · étape 5, mot de passe incorrect | public | Le refus du catalogue sous le champ du mot de passe redemandé. |', 'page retirée'),
        ('| `L3-lien-case-non-cochee` · Le lien · étape 6, la case', '| `L3-lien-case-non-cochee` · Le lien · étape 5, la case', 'la confirmation devient l’étape 5 (W29b-C7, C10)'),
        ('| `L3-lien-confirmation` · Le lien · étape 6, la confirmation', '| `L3-lien-confirmation` · Le lien · étape 5, la confirmation', 'la confirmation devient l’étape 5 (W29b-C8, C10)'),
        ('| `L3-lien-trop-de-courriers` · Le lien · étape 6, trop de courriers', '| `L3-lien-trop-de-courriers` · Le lien · étape 5, trop de courriers', 'la confirmation devient l’étape 5 (W29b-C9, C10)'),
        ('l’espace du nouveau propriétaire et ce qu’il lui reste à faire : cocher « Je vends moi-même ici » là où il vend. |',
         'l’espace du nouveau propriétaire et ce qu’il lui reste à faire : signer les attestations à la main. |',
         'légende de T3, comme l’index (W29b-C10, W29f-C9)'),
        ('le code et les activités de chacun, « Je vends moi-même ici », le mot de passe redemandé, la case « définitif » du type,',
         'le code et les activités de chacun, la case « définitif » du type,', 'étape « Votre vente » et son mot de passe ôtés (W29b)'),
        ('L1 à L4 : une page à six étapes en deux temps', 'L1 à L4 : une page à cinq étapes en deux temps', 'frise de cinq étapes (W29a, W29b)'),
        ('| 2. Parcours d’inscription | `.parcours`, `.parcours-court` | Six étapes en deux temps ; une barre simple à 390 px. |',
         '| 2. Parcours d’inscription | `.parcours`, `.parcours-court` | Cinq étapes en deux temps ; une barre simple à 390 px. |',
         'frise de cinq étapes dans le tableau des composants (W29a)'),
        ('Les 13 textes adaptés de l’existant et les 381 textes proposés, avec leurs écrans. Les 9 du catalogue et les 92 repris mot pour mot sont dans `TEXTES.md`.',
         'Les 13 textes adaptés de l’existant et les 369 textes proposés, avec leurs écrans. Les 8 du catalogue et les 92 repris mot pour mot sont dans `TEXTES.md`.',
         'mêmes comptes que TEXTES.md'),
        ote('| `prop` | Autorisations de vente et caisse personnelle dans cet établissement | `L2-lien-vente` |', 'texte de la seule page retirée L2-lien-vente'),
        ote('| `prop` | Cochée, elle vous donne dans cet établissement les autorisations de vente : créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d’avoir, vendre sans stock. | `L2-lien-vente` |', 'texte de la seule page retirée L2-lien-vente'),
        ote('| `prop` | Vos ventes sont à votre nom, comme celles de tout vendeur, et vous avez une caisse personnelle. | `L2-lien-vente` |', 'texte de la seule page retirée L2-lien-vente'),
        ote('| `prop` | Vous la décochez quand votre caisse y est fermée. Aucune vente réelle n’est possible avant la validation de la société. | `L2-lien-vente` |', 'texte de la seule page retirée L2-lien-vente'),
        ('| `prop` | Votre mot de passe | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `P1-profil-proprietaire`, `P2-profil-adresse-en-attente` et 11 autres |',
         '| `prop` | Votre mot de passe | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente` et 11 autres |',
         'les deux pages retirées L2 ôtées de la liste ; les 11 autres écrans ne changent pas (2 nommés et 11 autres : 13 écrans)'),
        ote('| `prop` | Redemandé pour cocher « Je vends moi-même ici ». | `L2-lien-vente` |', 'texte de la case, sur la seule page retirée L2-lien-vente'),
        ote('| `prop` | Votre vente | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `L3-lien-confirmation`, `L3-lien-case-non-cochee` et 1 autres |', 'étape et bloc « Votre vente » ôtés (W29b)'),
        ote('| `prop` | Vendez-vous vous-même dans vos établissements ? Vous pourrez le changer plus tard, un établissement après l’autre. | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |', 'texte des seules pages retirées L2'),
        ote('| `prop` | « Je vends moi-même ici » cochée ; décochée à la Cave du Quai | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |', 'bloc « Votre vente » ôté du récapitulatif (W29b-C7 à C9)'),
        ('dans chacun de ses établissements, sauf celui de vendre, et votre adresse', 'dans chacun de ses établissements, vente comprise, et votre adresse', 'texte de T1, T2, T5, T6 et T7 (W29f)'),
        ote('| `prop` | Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |', 'phrase ôtée (W29f)'),
        ote('| `prop` | Cochez « Je vends moi-même ici » | `T3-transmission-acceptee` |', 'entrée « À faire » ôtée de T3 (W29f-C9)'),
        ote('| `prop` | Dans chaque établissement où vous vendez : elle se décoche à chaque transmission. | `T3-transmission-acceptee` |', 'entrée « À faire » ôtée de T3 (W29f-C9)'),
        ote('| `prop` | Voir les établissements | `T3-transmission-acceptee` |', 'lien de l’entrée ôtée de T3 (W29f-C9)'),
        ('une caisse personnelle de S. Haddad est encore ouverte. Elle passera', 'une caisse personnelle de S. Haddad, avec des ventes du jour, est encore ouverte. Elle passera', 'texte de T7 (W29f-C18)'),
        ('Le récapitulatif de l’étape 6 (L3-lien-confirmation)', 'Le récapitulatif de l’étape 5 (L3-lien-confirmation)', 'la confirmation devient l’étape 5'),
        ('- Les 97 pages et leurs 388 PNG ont été regardés', '- Les 95 pages et leurs 380 PNG ont été regardés', 'deux pages retirées'),
        ('- `index.html` : 97 liens de pages, 388 images,', '- `index.html` : 95 liens de pages, 380 images,', 'deux pages et huit images de moins'),
    ],
    'images-module-1/LISEZMOI.md': [
        ('Vingt écrans nouveaux dans le style accepté le 08/12/2026 (`ecrans.md`) :', 'Seize écrans nouveaux dans le style accepté le 08/12/2026 (`ecrans.md`) :', 'quatre pages retirées (A-creation-etape-3, B-cocher-je-vends, C1, C2)'),
        ("- les quatorze du temps 2 : fiche d'un établissement, autorisations, « Je vends moi-même ici », étapes 3 et 4 de la création, Guyane, bulle du territoire, et cinq refus ;",
         "- les dix du temps 2 : fiche d'un établissement, autorisations, récapitulatif de la création (étape 3), Guyane, bulle du territoire, et trois refus ;",
         'quatre pages retirées ; le récapitulatif devient l’étape 3 (W29c-C10)'),
        ('- `index.html` montre les 80 images.', '- `index.html` montre les 64 images.', 'seize images de moins'),
        ("  - « Caisse » n'est au menu de Lyon que là où le propriétaire y vend (C1) ;",
         "  - « Caisse » est en tête de « Ventes » au menu du propriétaire, dans le panneau de chaque établissement ;", 'W29d (comptes-et-equipe.md l. 33)'),
        ('sauf les textes proposés, signalés (C1 et C3, puis les deux fenêtres du temps 3).', 'sauf les textes proposés, signalés (C3, puis les deux fenêtres du temps 3).', 'C1 retirée'),
        ("Le propriétaire ne vend pas à Lyon : l'interrupteur est éteint et « Caisse » n'est pas au menu.",
         "La carte du propriétaire garde son nom, « Propriétaire » et « Tous les droits » ; « Caisse » est en tête de « Ventes » au menu.", 'W29d-C4'),
        ("- `A-creation-etape-3` « Votre vente » :\n  - le propriétaire coche pour lui-même « Je vends moi-même ici » dans Cave Ferrand ;\n  - ce que la case ouvre est montré en pastilles : tickets et factures, encaissements, bons d'avoir, vente sans stock, caisse personnelle ;\n  - le mot de passe est redemandé ;\n  - la phrase « Le propriétaire seul la coche, pour lui-même » ; le détail est dans la bulle.\n",
         '', 'page retirée (W29c)'),
        ('- `A-creation-etape-4` « Récapitulatif » :\n  - quatre cartes : Établissement, Activités, Votre vente, Numéros, chacune avec « Modifier » ;',
         "- `A-creation-etape-4` « Récapitulatif », étape 3 sur 3 :\n  - trois cartes : Établissement, Activités, Numéros, chacune avec « Modifier » ;", 'W29c-C10'),
        ("  - le bouton « Créer l'établissement ».\n- `A-creation-guyane`",
         "  - le champ « Votre mot de passe * », avec l'aide « Redonnez votre mot de passe pour créer l'établissement. », juste avant le bouton « Créer l'établissement ».\n- `A-creation-guyane`",
         'W29c-C10 (societe-et-etablissements.md l. 45 ; questions.md Q22)'),
        ote("- « Votre vente » : l'état de « Je vends moi-même ici » en lecture, avec un lien vers « Équipe » (voir les questions).", 'carte « Votre vente » ôtée de la fiche (W29c-C15)'),
        ("### « Je vends moi-même ici » : `B-cocher-je-vends`\n\nUne fenêtre au-dessus de l'équipe : ce que la case ouvre, en pastilles ; « Votre mot de passe » ; « Annuler » et « Cocher ».\n\n",
         '', 'page retirée (W29d)'),
        ote('| `C1-refus-caisse-ouverte` | Supposée : le propriétaire vend à Lyon et sa caisse personnelle est ouverte depuis 08:30 ; il décoche. | Proposé, absent du catalogue : « Votre caisse personnelle est encore ouverte dans cet établissement : fermez-la avant de décocher « Je vends moi-même ici ». » |', 'page retirée (W29d)'),
        ote('| `C2-refus-mot-de-passe` | Mauvais mot de passe dans la fenêtre. | `refus.mot_de_passe.incorrect` : « Le mot de passe est incorrect. » Le champ est bordé de rouge. |', 'page retirée (W29d)'),
        ("Il n'a ni « Établissement principal » ni « Votre vente ».", "Il n'a pas « Établissement principal ».", 'carte « Votre vente » ôtée (W29d-C15, légende du refus)'),
        ("Chaque refus s'affiche en alerte à l'endroit du geste : dans la carte du propriétaire, sous le champ, ou en tête des activités.",
         "Chaque refus s'affiche en alerte à l'endroit du geste.", 'C1 (carte du propriétaire) et C2 (sous le champ) retirées'),
        ("`recapitulatif` | ce qu'ouvre « Je vends moi-même ici » ; récapitulatif de la création |", '`recapitulatif` | pastilles (`avantages`) ; récapitulatif de la création |', 'la case n’existe plus'),
        ote("  - C1 suppose que le propriétaire vend à Lyon et que sa caisse est ouverte, ce que `m01.js` n'a pas.", 'C1 retirée'),
        ote("- « Votre vente » sur la fiche est en lecture, avec un lien vers « Équipe » : les règles ne nomment que la création et l'équipe comme endroits où la cocher.", 'carte « Votre vente » ôtée de la fiche'),
        ("7. Le catalogue `messages-fr.json` n'a de message ni pour décocher « Je vends moi-même ici » caisse ouverte (C1), ni pour le déclencheur `etablissements_activite_gardee_par_ses_documents` (C3). Les deux textes de ces images sont des propositions.",
         "7. Le catalogue `messages-fr.json` n'a pas de message pour le déclencheur `etablissements_activite_gardee_par_ses_documents` (C3). Le texte de cette image est une proposition.", 'C1 retirée'),
        ('- Images · 13 pages recapturées sur 13 modifiées (52 images,', '- Images · 12 pages recapturées sur 12 modifiées (48 images,', 'A-creation-etape-3 retirée'),
        ('A-creation-etape-1, A-creation-etape-3, A-creation-etape-4, A-creation-guyane, A-etablissements, A-modification,',
         'A-creation-etape-1, A-creation-etape-4, A-creation-guyane, A-etablissements, A-modification,', 'A-creation-etape-3 retirée'),
    ],
    'images-module-1b/LISEZMOI.md': [
        ('## F1.4 : les douze pages corrigées à leur place dans `images-remises-p1-p2/`', '## F1.4 : les onze pages corrigées à leur place dans `images-remises-p1-p2/`', 'A-creation-etape-3 des remises retirée (questions.md Q18)'),
        ('`A-creation-etape-1`, `A-creation-etape-3`, `A-creation-etape-4`', '`A-creation-etape-1`, `A-creation-etape-4`', 'A-creation-etape-3 retirée'),
        ('Ces douze pages n’avaient pas de bande', 'Ces onze pages n’avaient pas de bande', 'A-creation-etape-3 retirée'),
    ],
    'images-module-06/LISEZMOI.md': [
        ('| Le propriétaire qui n’a pas coché « Je vends moi-même ici » ne voit pas « Avoir » : le bouton suit l’autorisation de créer un avoir, non le rôle. |',
         '| R. Diallo, vendeur de Montreuil sans l’autorisation « Avoirs : créer », ne voit pas « Avoir » : le bouton suit l’autorisation de créer un avoir, non le rôle. |',
         'F6.10 vue par R. Diallo (W29i-C2 ; questions.md Q1 et Q23)'),
        ('- **« Annuler le bordereau » de détaxe**, l’écran 403 du propriétaire qui n’a pas coché « Je vends moi-même ici » et la fiche d’un enregistrement du registre sont déjà existants',
         '- **« Annuler le bordereau » de détaxe** et la fiche d’un enregistrement du registre sont déjà existants', 'le propriétaire vend d’office (comptes-et-equipe.md l. 33)'),
    ],
    'images-module-22/LISEZMOI.md': [
        ('### N22.3 (6 pages)', '### N22.3 (5 pages)', 'N22.3-creer-un-jeton-proprietaire-sans-vente retirée (W29i)'),
        ("- `N22.3-creer-un-jeton-proprietaire-sans-vente`\n  - Ajout : fenêtre « Créer un jeton » : nom (100 caractères au plus), portée, durée de 30, 90 (par défaut), 180 ou 365 jours avec la date d’expiration calculée en direct sans appel au serveur (api-et-webhooks.md l. 24).\n  - Ajout : phrase « Vous ne vendez pas dans cet établissement : ce jeton ne pourra ni émettre ni noter un paiement. » : le propriétaire ne vend que là où il a coché « Je vends moi-même ici » (api-et-webhooks.md l. 32).\n",
         '', 'page retirée (W29i)'),
        ('`N22.3-creer-un-jeton-premier-jeton.html`, `N22.3-creer-un-jeton-proprietaire-sans-vente.html`, `N22.3-creer-un-jeton-refus-du-nom.html`',
         '`N22.3-creer-un-jeton-premier-jeton.html`, `N22.3-creer-un-jeton-refus-du-nom.html`', 'la page ne reste pas dans le dossier : W29i la retire'),
    ],
    'MODULE-1.md': [
        ('Établissements (liste, fiche, activités, création en quatre étapes, fermer, rouvrir)', 'Établissements (liste, fiche, activités, création en étapes, fermer, rouvrir)', 'le nombre d’étapes venait de la case'),
        ('création en quatre étapes (Sirene ou « Saisir un NIC » en diffusion partielle, nom et code, activités, « Je vends moi-même ici »)',
         'création en étapes (Sirene ou « Saisir un NIC » en diffusion partielle, nom et code, activités)', 'la case n’existe plus'),
        ('suspendre, réactiver, retirer, réintégrer, « Je vends moi-même ici »)', 'suspendre, réactiver, retirer, réintégrer)', 'la case n’existe plus'),
        ('le créer, le rouvrir ou le modifier (paramètres, activités, « Je vends moi-même ici ») est refusé', 'le créer, le rouvrir ou le modifier (paramètres, activités) est refusé', 'la case n’existe plus'),
        ('contrôle retiré de la modification, des activités et de « Je vends moi-même ici », ou ajouté à la fermeture (I1)',
         'contrôle retiré de la modification ou des activités, ou ajouté à la fermeture (I1)', 'la case n’existe plus'),
    ],
    'images-remises-p1-p2/LISEZMOI.md': [
        ('- 44 écrans : 20 de la partie 1, 24 de la partie 2.', '- 40 écrans : 16 de la partie 1, 24 de la partie 2.', 'quatre écrans de la partie 1 retirés (questions.md Q18)'),
        ote('- `B-cocher-je-vends` et `C2-refus-mot-de-passe` sont des écrans nouveaux, leur fenêtre est inchangée ; seul le fond est remis.', 'pages retirées'),
    ],
}

# ---------------------------------------------------------------------------------------------------------- remise.json
REMISE = 'images-remises-p1-p2/remise.json'
PARCOURS_AVANT = 'Le parcours en 4 étapes (Répertoire Sirene, Activités, Votre vente, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».'
PARCOURS_APRES = 'Le parcours en étapes (Répertoire Sirene, Activités, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».'
CARTE_CASE = 'Carte « Votre vente » : « Je vends moi-même ici » et mot de passe redemandé (dans le liseré « Ajout »)'
MDP_DIFF = 'Champ « Votre mot de passe * » juste avant « Créer », avec l’aide « Redonnez votre mot de passe pour créer l’établissement. »'
MDP_DECISION = 'gardé : societe-et-etablissements.md l. 45 (la création contrôle le mot de passe) ; questions.md Q20 et Q21'
TEL_AVANT = 'Le téléphone et la carte « Votre vente » de la fiche disparaissent : aucune règle ne les met sur la fiche.'
TEL_APRES = 'Le téléphone de la fiche disparaît : aucune règle ne le met sur la fiche.'
JSON_EDITS = (
    [('ote_ecran', k, None, None, 'page retirée (W29c, W29d ; questions.md Q18)')
     for k in ('A-creation-etape-3', 'B-cocher-je-vends', 'C1-refus-caisse-ouverte', 'C2-refus-mot-de-passe')]
    + [x for k in ('A-creation-etape-1', 'A-creation', 'A-creation-guyane', 'A-creation-bulle', 'A-creation-etape-4', 'C4-refus-occasion-sans-revente')
       for x in (('change', k, PARCOURS_AVANT, PARCOURS_APRES, 'l’étape « Votre vente » n’existe plus'),
                 ('remplace', k, CARTE_CASE, (MDP_DIFF, MDP_DECISION),
                  'la case n’existe plus (comptes-et-equipe.md l. 33) ; le mot de passe de la création reste, juste avant « Créer » (W29c-C10, C20 à C24)'))]
    + [('change', k, TEL_AVANT, TEL_APRES, 'la carte « Votre vente » n’existe plus')
       for k in ('A-modification', 'A-modification-decocher-revente', 'A-modification-decocher-occasion', 'C3-refus-activite-utilisee')]
    + [('change', 'C5-refus-activites-administrateur', 'Le téléphone et la carte « Votre vente » disparaissent : aucune règle.', 'Le téléphone disparaît : aucune règle.',
        'la carte « Votre vente » n’existe plus'),
       ('ote', 'B-equipe', 'Carte « Votre vente » : interrupteur « Je vends moi-même ici » (dans le liseré « Ajout »)', None,
        'bloc ôté de B-equipe (W29d-C25 ; questions.md Q25)')]
)


def applique_texte(doc, t):
    for avant, apres, _ in TEXTE[doc]:
        if t.count(avant) != 1:
            raise ValueError('%s : texte à remplacer trouvé %d fois : « %s… »' % (doc, t.count(avant), avant[:90]))
        t = t.replace(avant, apres)
    return t


def applique_remise(t):
    d = json.loads(t)
    champs = {k: sorted(v.keys()) for k, v in d['ecrans'].items()}
    for sorte, k, avant, apres, _ in JSON_EDITS:
        if k not in d['ecrans']:
            raise ValueError('remise.json : écran %s absent' % k)
        if sorte == 'ote_ecran':
            del d['ecrans'][k]
            continue
        diffs = d['ecrans'][k]['differences']
        trouves = [i for i, x in enumerate(diffs) if x['difference'] == avant]
        if len(trouves) != 1:
            raise ValueError('remise.json : %s, différence trouvée %d fois : « %s… »' % (k, len(trouves), avant[:80]))
        if sorte == 'ote':
            del diffs[trouves[0]]
        elif sorte == 'remplace':
            diffs[trouves[0]]['difference'], diffs[trouves[0]]['decision'] = apres
        else:
            diffs[trouves[0]]['difference'] = apres
    for k, v in d['ecrans'].items():
        if sorted(v.keys()) != champs[k]:
            raise ValueError('remise.json : %s a changé de champs' % k)
    return json.dumps(d, ensure_ascii=False, indent=1)


def nouveaux(lire):
    out = {}
    for doc in TEXTE:
        out[doc] = applique_texte(doc, lire(doc))
    out[REMISE] = applique_remise(lire(REMISE))
    return out


def lire_ec(doc):
    return open(EC + doc, encoding='utf-8').read()


def comptes_textes(t):
    return {s: len(re.findall(r'^\| `%s' % s, t, re.M)) for s in ('cat:', 'pil:', 'adapté:', 'prop`')}


def essai():
    """Copies masquées (adresses) dans ESSAI/ec, seize pages lues comme absentes, porte superposée : D doit être à 0."""
    res = nouveaux(lire_ec)
    for doc, t in res.items():
        f = ESSAI + 'ec/' + doc
        os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, 'w', encoding='utf-8').write(ADRESSE.sub('adresse-masquee', t))
    open(ESSAI + 'absentes.txt', 'w', encoding='utf-8').write('\n'.join(RETIRES) + '\n')
    for d_ in ('avant', 'rapports'):
        os.makedirs(ESSAI + d_, exist_ok=True)
    shutil.copyfile(V + 'empreintes-w29-avant-dessin.json', ESSAI + 'empreintes.json')
    sortie = ESSAI + 'o-porte.txt'
    r = subprocess.run(['flock', VERROU, sys.executable, '-I', PORTE, '--superpose', ESSAI + 'ec', '--absentes', ESSAI + 'absentes.txt',
                        '--avant', ESSAI + 'avant', '--rapports', ESSAI + 'rapports', '--sortie', sortie, '--empreintes',
                        ESSAI + 'empreintes.json'], capture_output=True, text=True, timeout=900)
    texte = open(sortie, encoding='utf-8').read()
    d_ = re.search(r'^== D\.[^\n]*\n((?:   [^\n]*\n)*)', texte, re.M)
    bilan = ['porte superposée : code %d' % r.returncode, d_.group(0).rstrip() if d_ else 'section D introuvable']
    tx = res['images-module-2/TEXTES.md']
    c = comptes_textes(tx)
    premiere = next(l_ for l_ in tx.split('\n') if 'textes distincts' in l_)
    entete = [re.search(r'(\d+) %s' % m, premiere) for m in ('textes distincts', 'du catalogue', 'repris', 'adaptés', 'proposés')]
    entete = [int(x.group(1)) for x in entete] if all(entete) else None
    bilan.append('TEXTES.md : lignes cat %d, pil %d, adapté %d, prop %d ; en-tête (total, catalogue, repris, adaptés, proposés) %s' % (
        c['cat:'], c['pil:'], c['adapté:'], c['prop`'], entete or 'introuvable'))
    ok_textes = entete == [sum(c.values()), c['cat:'], c['pil:'], c['adapté:'], c['prop`']]
    lm = res['images-module-2/LISEZMOI.md']
    c2 = comptes_textes(lm)
    ok_lisezmoi = c2['prop`'] == c['prop`'] and c2['adapté:'] == c['adapté:']
    bilan.append('LISEZMOI.md du module 2 : lignes adapté %d, prop %d (comme TEXTES.md : %s)' % (c2['adapté:'], c2['prop`'], ok_lisezmoi))
    rj = json.loads(res[REMISE])
    bilan.append('remise.json : JSON lisible, %d écrans, forme gardée (json.dumps indent=1, sans saut final : %s)' % (
        len(rj['ecrans']), res[REMISE] == json.dumps(rj, ensure_ascii=False, indent=1)))
    sans_case = all('moi-même ici' not in t for t in res.values())
    bilan.append('« moi-même ici » dans les documents changés : %s' % ('aucun' if sans_case else 'ENCORE'))
    ok = (r.returncode in (0, 1) and d_ is not None and re.search(r': 0 problème\(s\)\n', d_.group(0) + '\n') is not None
          and '(pas encore dessiné)' not in d_.group(0) and ok_textes and ok_lisezmoi and sans_case)
    bilan.append('ESSAI %s' % ('OK' if ok else 'EN ÉCHEC'))
    open(ESSAI + 'bilan.txt', 'w', encoding='utf-8').write('\n'.join(bilan) + '\n')
    print('\n'.join(bilan))
    return ok


def bloc(t):
    return '```text\n%s\n```' % t.rstrip('\n')


def md():
    nouveaux(lire_ec)  # refuse d'écrire des consignes qui ne s'appliquent pas à la maquette d'aujourd'hui
    for doc, eds in TEXTE.items():
        for avant, apres, _ in eds:
            if '@' in avant or '@' in apres:
                raise ValueError('adresse e-mail dans une consigne de %s' % doc)
    s = ['# Documents des modules à mettre à jour avec les retraits de la vague A', '',
         'Pour le coordinateur, quand il retire les seize pages de la vague A (lots W29b, W29c, W29d et W29i, champ `pages_a_retirer`), '
         'après le dessin des lots : questions.md Q27. Ces neuf documents décrivent les pages de leur module ; ils ne gardent ni page '
         'retirée ni la case « Je vends moi-même ici ». Les comptes rendus de lots passés (`images-module-1d/LISEZMOI-*.md`, '
         '`images-module-1c/LISEZMOI.md`) et `donnees-fixes-des-images.md` (vague C, lot W28a) ne sont pas dans cette liste.', '',
         'Chemins relatifs à `maquette-et-cahier/en-cours/`. Chaque texte « Remplacer » est dans son document une seule fois, '
         'à la lettre (apostrophes droites ou courbes comprises) ; un remplaçant vide veut dire : ôter ce texte, saut de ligne compris '
         'quand le bloc en finit un. Les changements d’un document se font dans l’ordre donné.', '',
         'Outil : `vague-a-outils/documents_a_jour.py` porte exactement ces changements. `--essai` les applique sur des copies et passe '
         'la porte avec les seize pages lues comme absentes (section D à 0 : bilan dans `vague-a-outils/essai-docs/bilan.txt`) ; '
         '`--appliquer` les fait dans la maquette, une fois les seize pages retirées, après avoir gardé chaque document dans '
         '`scratchpad/retires/vague-a/documents-avant/`. Après : `cd etude-w20 && flock verif/porte.lock python3 -I '
         'verif/porte-lot-w29.py`, section D à 0.', '']
    n = 0
    for doc, eds in TEXTE.items():
        s += ['## `%s`' % doc, '']
        for i, (avant, apres, pourquoi) in enumerate(eds, 1):
            n += 1
            s += ['%d. %s.' % (i, pourquoi[0].upper() + pourquoi[1:]), '', 'Remplacer :', '', bloc(avant), '']
            s += (['par :', '', bloc(apres), ''] if apres else ['par rien (texte ôté).', ''])
    s += ['## `%s`' % REMISE, '',
          'Fichier de données lu par aucun outil (ni le moteur de la maquette cliquable, ni etude-w20, ni dessin-1d) ; il est écrit par '
          '`scratchpad/rm/fin.py` à partir de `scratchpad/rm/remise_data.py` : relancer `fin.py` effacerait ces changements. La forme '
          'reste la même : dictionnaire `{dossier, base_maquette, ecrans}`, chaque écran avec les mêmes champs (`partie`, `titre`, '
          '`fond_maquette`, `differences`, `comparaison`, `images`, `page`), chaque différence `{difference, decision}` ; écrit par '
          '`json.dumps(d, ensure_ascii=False, indent=1)`, sans saut de ligne final. Les images des écrans ôtés partent avec leurs pages.', '']
    for i, (sorte, k, avant, apres, pourquoi) in enumerate(JSON_EDITS, 1):
        n += 1
        if sorte == 'ote_ecran':
            s += ['%d. Écran `%s` : ôter la clé de `ecrans` (%s).' % (i, k, pourquoi), '']
        elif sorte == 'ote':
            s += ['%d. Écran `%s` : ôter la différence dont `difference` vaut (%s) :' % (i, k, pourquoi), '', bloc(avant), '']
        elif sorte == 'remplace':
            s += ['%d. Écran `%s` : la différence dont `difference` vaut' % (i, k), '', bloc(avant), '',
                  'devient (%s), `difference` :' % pourquoi, '', bloc(apres[0]), '', 'et `decision` :', '', bloc(apres[1]), '']
        else:
            s += ['%d. Écran `%s` : dans la différence dont `difference` vaut' % (i, k), '', bloc(avant), '',
                  'mettre (%s) :' % pourquoi, '', bloc(apres), '']
    s += ['## Contrôle', '',
          '%d changements. Contrôle fait sur les copies (`--essai`) : la porte, avec les seize pages lues comme absentes, ne trouve '
          'rien en section D ; TEXTES.md et le LISEZMOI du module 2 gardent des comptes justes (en-tête égal aux lignes du tableau) ; '
          'remise.json reste lisible et de même forme ; aucun document ne contient plus « moi-même ici ».' % n, '']
    open(MD, 'w', encoding='utf-8').write('\n'.join(s))
    print('%s écrit (%d changements)' % (MD, n))


def appliquer():
    encore = [c for c in RETIRES if os.path.exists(EC + c)]
    if encore:
        print('refusé : %d page(s) à retirer encore dans la maquette, dont %s' % (len(encore), encore[0]))
        return False
    res = nouveaux(lire_ec)
    os.makedirs(GARDE, exist_ok=True)
    for doc, t in res.items():
        g = GARDE + doc.replace('/', '__')
        if not os.path.exists(g):
            shutil.copyfile(EC + doc, g)
        open(EC + doc, 'w', encoding='utf-8').write(t)
    print('%d documents mis à jour ; copies d’avant dans %s' % (len(res), GARDE))
    return True


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == '--md':
        md()
    elif mode == '--essai':
        sys.exit(0 if essai() else 1)
    elif mode == '--appliquer':
        sys.exit(0 if appliquer() else 1)
    else:
        print(__doc__)
        sys.exit(2)
