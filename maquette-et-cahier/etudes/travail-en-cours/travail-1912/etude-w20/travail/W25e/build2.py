import sys, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25e')
_argv = sys.argv
sys.argv = ['build', '__rien__']
import build as B
sys.argv = _argv
from lib import *

ONLY = set(sys.argv[1:])
RN = 'connexion-et-securite.md'
D8 = 'images-module-2/N2-profil-expert-comptable-2fa-en-service.html'
d8 = lire(D8)


def sortie(nom, s):
    if ONLY and nom not in ONLY:
        return
    ecrire('images-module-2/%s.html' % nom, s)


def fenetre_de(modele):
    s = lire(modele)
    i = s.find('<div class="voile voile--centre">')
    assert i > 0, modele
    k = s.find('</section></div>', i) + len('</section></div>')
    return s[i:k]


def completer_css(s, fen, modele):
    """recopie du modèle les règles des classes de la fenêtre que la page n'a pas"""
    m = lire(modele)
    classes = set()
    for c in re.findall(r'class="([^"]*)"', fen):
        classes.update(c.split())
    add = []
    for c in sorted(classes):
        mot = r'\.' + re.escape(c) + r'(?![\w-])'
        if not a_regle(s, mot):
            add += regles(m, mot)
    add = list(dict.fromkeys(add))
    if add:
        s = B.rep(s, '</head>', '<style>' + '\n'.join(add) + '</style></head>')
    return s


def poser(s, fen):
    # la page 8 a déjà ses fenêtres retirées : la fenêtre se pose avant la fin de #app
    return B.rep(s, '</main></div></div></body>', '</main></div>' + fen + '</div></body>')


def adapter(fen, remplacements):
    for a, b in remplacements:
        assert fen.count(a) >= 1, a[:80]
        fen = fen.replace(a, b)
    return fen


CODE = '482 915'

# ------------------------------------------------------------------ 9 : désactiver
M8 = 'images-module-2b/P8-profil-2fa-desactiver-v2.html'
fen = fenetre_de(M8)
fen = adapter(fen, [
    ('Vous ne pourrez plus donner l’accord de la société sur une déclaration de TVA ni gérer le lien avec un cabinet.',
     'Vous ne pourrez plus donner l’accord sur une déclaration de TVA ni gérer le lien avec un cabinet.'),
    ('name="code" type="text" value=""', 'name="code" type="text" value="%s"' % CODE),
])
s = B.titre(d8, 'Désactiver la double authentification')
s = B.css_si_absent(s)
s = completer_css(s, fen, M8)
s = poser(s, fen)
s = B.bande(s, [
    B.nouveau('profil de S. Marchetti, expert-comptable de SAS Maison Ferrand : fenêtre « Désactiver la double authentification », mot de passe actuel et code de l’application ou code de secours (%s l. 33 et l. 36).' % RN),
    '<b>Ajout</b> · pour ce compte la double authentification est proposée, non obligatoire : la désactiver lui est permis ; gérer la double authentification demande toujours le mot de passe actuel et un code de l’application ou un code de secours (%s l. 33 et l. 36).' % RN,
    '<b>Ajout</b> · « Désactiver » mène au profil où la double authentification est « non activée » ; la désactivation s’inscrit au journal d’audit et un e-mail d’alerte part à la personne (%s l. 33 et l. 48).' % RN,
])
sortie('N2-fenetre-desactiver-double-authentification-expert-comptable', s)

# ------------------------------------------------------------------ 10 : changer d'application
M13 = 'images-module-2b/P13-profil-changer-application.html'
fen = fenetre_de(M13)
fen = adapter(fen, [
    ('Compte C. Ferrand', 'Compte S. Marchetti'),
    ('value="482 915"', 'value="%s"' % CODE),
])
s = B.titre(d8, 'Changer d’application d’authentification')
s = B.css_si_absent(s)
s = completer_css(s, fen, M13)
s = poser(s, fen)
s = B.bande(s, [
    B.nouveau('profil de S. Marchetti, expert-comptable de SAS Maison Ferrand : fenêtre « Changer d’application d’authentification » : mot de passe actuel, code de l’application actuelle ou code de secours, QR code de la nouvelle application et son code à six chiffres (%s l. 33 et l. 36).' % RN),
    '<b>Ajout</b> · la nouvelle application remplace l’ancienne ; les codes de secours restent valables ; gérer la double authentification demande toujours le mot de passe actuel et un code (%s l. 36).' % RN,
    '<b>Données fixes</b> · la clé et le QR code sont de démonstration.',
])
sortie('N2-fenetre-changer-d-application-expert-comptable', s)

# après
a = d8
a = B.titre(a, 'Application d’authentification changée')
a = B.css_si_absent(a)
a = B.rep(a, 'La double authentification est en service. Vos codes de secours sont en service.',
        'Votre nouvelle application est réglée.')
a = B.bande(a, [
    B.nouveau('profil de S. Marchetti après « Remplacer l’application » : « Application d’authentification réglée le 03/12/2027 », codes de secours inchangés, bandeau de réussite (%s l. 33 et l. 36).' % RN),
    '<b>Ajout</b> · la nouvelle application remplace l’ancienne ; les codes de secours restent valables (%s l. 36).' % RN,
    '<b>Données fixes</b> · 03/12/2027 est le jour des autres images du profil.',
])
sortie('N2-fenetre-changer-d-application-expert-comptable-apres', a)

# ------------------------------------------------------------------ 11 : nouveaux codes de secours
M14 = 'images-module-2b/P14-profil-nouveaux-codes-etape-1.html'
fen = fenetre_de(M14)
fen = adapter(fen, [
    ('<label class="champ__libelle" for="code-app">', '<label class="champ__libelle" for="code-app">'),
    ('Code de votre application</label>', 'Code de votre application ou code de secours</label>'),
    ('value="482 915"', 'value="%s"' % CODE),
])
s = B.titre(d8, 'Nouveaux codes de secours')
s = B.css_si_absent(s)
s = completer_css(s, fen, M14)
s = poser(s, fen)
s = B.bande(s, [
    B.nouveau('profil de S. Marchetti, expert-comptable de SAS Maison Ferrand : fenêtre « Nouveaux codes de secours », étape 1 : mot de passe actuel et code de l’application ou code de secours (%s l. 33 et l. 36).' % RN),
    '<b>Ajout</b> · dix nouveaux codes remplaceront les anciens, qui ne vaudront plus ; générer de nouveaux codes demande toujours le mot de passe actuel et un code (%s l. 36 et l. 37).' % RN,
])
sortie('N2-fenetre-nouveaux-codes-de-secours-expert-comptable', s)

# étape 2 : les dix codes, sur la page 8
M14b = 'images-module-2b/P14-profil-nouveaux-codes-etape-2-gardes.html'
fen = fenetre_de(M14b)
a = d8
a = B.titre(a, 'Vos nouveaux codes de secours')
a = B.css_si_absent(a)
a = completer_css(a, fen, M14b)
a = poser(a, fen)
a = B.bande(a, [
    B.nouveau('profil de S. Marchetti après « Générer de nouveaux codes » : étape 2, les dix nouveaux codes montrés une seule fois, les anciens qui ne valent plus ; « Terminer » ramène au profil (%s l. 36 et l. 37).' % RN),
    '<b>Ajout</b> · un lot de codes de secours n’est en service qu’après « Terminer » ; les codes de secours ne se revoient jamais : « Générer de nouveaux codes » remplace le lot (%s l. 33 et l. 37).' % RN,
    '<b>Données fixes</b> · les codes sont de démonstration.',
])
sortie('N2-fenetre-nouveaux-codes-de-secours-expert-comptable-apres', a)
print('ok2')
