"""appliquer-w18.py : applique les changements du lot W18a (etude-w18/consignes-w18.md) aux pages de EC.

Chaque remplacement vise un seul endroit, hors de la bande (<aside class="annotation">) ; les lignes de bande s'ajoutent à la
fin de la liste de la bande. La page nouvelle part de sa page de départ lue dans HEAD. Python : python3 -I.
"""
import re
import subprocess

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
CONS = R + 'etude-w18/consignes-w18.md'


def show(rel):
    return subprocess.run(['git', '-C', R + 'maquette', 'show', 'HEAD:maquette-et-cahier/en-cours/' + rel],
                          capture_output=True, text=True, check=True).stdout


def lire(rel):
    return open(EC + rel, encoding='utf-8').read()


def ecrire(rel, s):
    open(EC + rel, 'w', encoding='utf-8').write(s)


def bornes(s):
    a = s.index('<aside')
    b = s.index('</aside>', a)
    return a, b


def remplacer(s, old, new):
    a, b = bornes(s)
    hors = s[:a] + '\x00' * (b - a) + s[b:]
    n = hors.count(old)
    if n != 1:
        raise SystemExit('remplacement : %d occurrence(s) hors bande de %r' % (n, old[:120]))
    i = hors.index(old)
    return s[:i] + new + s[i + len(old):]


def ajouter_bande(s, lignes):
    a, b = bornes(s)
    j = s.rindex('</ul>', a, b)
    return s[:j] + ''.join(lignes) + s[j:]


# Lignes de bande des consignes, par section
cons = open(CONS, encoding='utf-8').read()
sections = {}
for m in re.finditer(r'^### (W18a-\d+) · .*?(?=^### |\Z)', cons, re.S | re.M):
    sec = m.group(0)
    bande = sec[sec.index('- Bande'):]
    sections[m.group(1)] = re.findall(r'^  \d+\. `(<li>.*</li>)`$', bande, re.M)


def bande(sec):
    lignes = sections[sec]
    if not lignes:
        raise SystemExit('pas de ligne de bande pour ' + sec)
    return lignes


# W18a-1
p = 'images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail.html'
s = lire(p)
s = remplacer(s, '<li><span>Pièces jointes</span><span>FAC-MTR-2027-000394.pdf et le QR code du lien, en image</span></li>',
              '<li><span>Pièce jointe</span><span>Le QR code du lien, en image</span></li>')
s = remplacer(s, '<p class="fi-desc">L’e-mail compte comme un envoi de la facture : il se garde avec ses pièces jointes, sur la fiche de la facture.</p>',
              '<p class="fi-desc">La facture est déjà partie au client le 19/11/2027 : son PDF ne se joint pas.</p><p class="fi-desc">L’e-mail se garde dans les envois de la facture, avec son QR code. Dès que Stripe confirme le paiement, PILIQI envoie au client, à cette adresse, le reçu du paiement en PDF.</p>')
s = ajouter_bande(s, bande('W18a-1'))
ecrire(p, s)

# W18a-2
p = 'images-module-1d/images-module-23-E23.1-message-envoye-payer-en-ligne.html'
s = lire(p)
s = remplacer(s, 'ou scannez le QR code joint avec l’appareil photo de votre téléphone. La facture est jointe en PDF. Mobile Express · Montreuil · Croix-de-Chavaux</p>',
              'ou scannez le QR code joint avec l’appareil photo de votre téléphone. Dès que votre paiement est confirmé, son reçu vous est envoyé à cette adresse. Mobile Express · Montreuil · Croix-de-Chavaux</p>')
s = remplacer(s, '<p class="fi-desc">Pièces jointes</p><p>FAC-MTR-2027-000394.pdf · QR-FAC-MTR-2027-000394.png</p><p class="fi-desc">Empreintes SHA-256 des pièces jointes</p><p><code class="pg-code">89769f5e45fb88b799e28e4574f749d4f719ef1997685febdcc6ba7b9bfb3b72</code></p><p><code class="pg-code">7ade911512feb2e4d66d2e02b9214bd10123e10de02695a02a3a460e33420813</code></p>',
              '<p class="fi-desc">Pièce jointe</p><p>QR-FAC-MTR-2027-000394.png</p><p class="fi-desc">Empreinte SHA-256 de la pièce jointe</p><p><code class="pg-code">7ade911512feb2e4d66d2e02b9214bd10123e10de02695a02a3a460e33420813</code></p>')
s = ajouter_bande(s, bande('W18a-2'))
ecrire(p, s)

# W18a-3 : page nouvelle
dep = 'images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu.html'
p = 'images-module-1d/images-module-23-E23.1-message-envoye-recu-paiement-en-ligne.html'
s = show(dep)
s = s.replace('<title>Fiche d’une facture : payée en ligne</title>',
              '<title>Fiche d’une facture payée en ligne : reçu envoyé de lui-même</title>', 1)
a, b = bornes(s)
i = s.index('<ul class="annotation__liste">', a, b) + len('<ul class="annotation__liste">')
j = s.rindex('</ul>', a, b)
s = s[:i] + ''.join(bande('W18a-3')) + s[j:]
s = remplacer(s, '<tbody><tr><td class="">27/11/2027 à 14:05</td><td class="">Reçu de paiement</td>',
              '<tbody><tr><td class="">02/12/2027 à 14:06</td><td class="">Reçu de paiement, envoi automatique</td><td class="">compta@sasnettoyagepr.example</td><td class=""><span class="pastille pastille--ok pastille--petite">Remis au serveur du destinataire</span></td><td class=""><a class="lien-action" href="#">Voir le message envoyé</a></td></tr><tr><td class="">27/11/2027 à 14:05</td><td class="">Reçu de paiement</td>')
msg = show('images-module-1d/images-module-23-E23.1-message-envoye-recu-de-paiement.html')
k = msg.index('<div class="modal-fige">')
fin = msg.index('</body>', k)
fen = msg[k:fin]
if not fen.endswith('</div></div></div></div></div>'):
    raise SystemExit('fin de la fenêtre inattendue')
fen = fen[:-len('</div>')]
if fen.count('<div') != fen.count('</div>'):
    raise SystemExit('fenêtre déséquilibrée')
for old, new in [
    ('<li><span>Envoyé le</span><span>27/11/2027 à 14:05</span></li>', '<li><span>Envoyé le</span><span>02/12/2027 à 14:06</span></li>'),
    ('<li><span>Envoyé par</span><span>H. Perrin</span></li>', '<li><span>Envoyé par</span><span>Montreuil · Croix-de-Chavaux, envoi automatique</span></li>'),
    ('<li><span>Objet</span><span>Reçu de paiement RP-MTR-2027-000001</span></li>', '<li><span>Objet</span><span>Paiement reçu : facture FAC-MTR-2027-000394</span></li>'),
    ('<p>Bonjour, vous trouverez ci-joint le reçu de votre paiement de 118,04 € du 27/11/2027 sur la facture FAC-MTR-2027-000394. Mobile Express · Montreuil · Croix-de-Chavaux</p>',
     '<p>Bonjour, nous avons bien reçu votre paiement en ligne de 177,06 € du 02/12/2027 sur la facture FAC-MTR-2027-000394, qui est maintenant payée. Vous trouverez ci-joint le reçu de ce paiement. Mobile Express · Montreuil · Croix-de-Chavaux</p>'),
    ('<p class="fi-desc">Pièce jointe</p><p>RP-MTR-2027-000001.pdf</p><p class="fi-desc">Empreinte SHA-256 de la pièce jointe</p><p><code class="pg-code">dcca081487995f22bb5e3ce059c5805d1bbe2ce3b41c150ea4234c297406ec27</code></p>',
     '<p class="fi-desc">Pièce jointe</p><p>RP-MTR-2027-000002.pdf</p><p class="fi-desc">Empreinte SHA-256 de la pièce jointe</p><p><code class="pg-code">ea0cae424a9cdfe44c2f0b3d6c9932361d2046ed5e2c7ee9bc919b612519d48d</code></p>'),
    ('<code class="pg-code">20271127140512.8f3a6c2e@envoi.piliqi.example</code>', '<code class="pg-code">20271202140611.6c2f9e14@envoi.piliqi.example</code>'),
]:
    if fen.count(old) != 1:
        raise SystemExit('fenêtre : %d occurrence(s) de %r' % (fen.count(old), old[:80]))
    fen = fen.replace(old, new)
s = remplacer(s, '</main></div></div></body></html>', '</main></div>' + fen + '</div></body></html>')
ecrire(p, s)

# W18a-4, W18a-5
for sec, p in [('W18a-4', 'images-module-1d/images-module-09-E9.8-a-faire-de-la-societe.html'),
               ('W18a-5', 'images-module-1d/images-module-09-E9.8-a-faire-nomination-deja-decidee.html')]:
    s = lire(p)
    s = remplacer(s, 'Période d’e-reporting du 01/12 au 10/12 à transmettre avant le 20/12.',
                  'Période d’e-reporting du 01/12 au 10/12 transmise le 11/12, sans réponse de la plateforme, échéance le 20/12 : PILIQI la suit, rien à faire de votre côté.')
    s = ajouter_bande(s, bande(sec))
    ecrire(p, s)

# W18a-6
p = 'images-module-09/N9.6-e-reporting-periode-en-retard.html'
s = lire(p)
s = remplacer(s, '<span class="pastille pastille--danger pastille--petite"><span class="pastille__point"></span>En retard</span><span class="apercu__raison">En attente de la clôture du 14/11/2027</span></span></td><td class="" data-l="Transmission">—</td>',
              '<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Déposée</span><span class="apercu__raison">sans réponse de la plateforme</span></span></td><td class="" data-l="Transmission"><span class="apercu__cell"><span class="nombre-fixe">TR-005569900-20271120-T1</span><span class="apercu__raison">le 21/11/2027</span></span></td>')
s = remplacer(s, 'Période d’e-reporting du 11/11 au 20/11 à transmettre avant le 30/11.',
              'Période d’e-reporting du 11/11 au 20/11 transmise le 21/11, sans réponse de la plateforme, échéance le 30/11 : PILIQI la suit, rien à faire de votre côté.')
s = ajouter_bande(s, bande('W18a-6'))
ecrire(p, s)

# W18a-7
p = 'images-module-09/N9.6-e-reporting-periode-rejetee.html'
s = lire(p)
s = remplacer(s, 'Période d’e-reporting du 11/11 au 20/11 à transmettre avant le 30/11.',
              'Période d’e-reporting du 11/11 au 20/11 rejetée par la plateforme, échéance le 30/11 : rectifiez-la.')
s = ajouter_bande(s, bande('W18a-7'))
ecrire(p, s)

# W18a-8
for p in ['images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet.html',
          'images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-expert-comptable.html',
          'images-module-1d/images-module-14-N14.4-ventes-dans-l-union-et-e-reporting-expert-comptable.html']:
    s = lire(p)
    if 'chip warn s">À transmettre avant le 10/12' in s:
        s = remplacer(s, '<span class="chip warn s">À transmettre avant le 10/12</span>', '<span class="chip info s">Pas encore transmise · échéance le 10/12</span>')
    else:
        s = remplacer(s, '<span class="pastille pastille--attention"><span class="pastille__point"></span>À transmettre avant le 10/12</span>', '<span class="pastille pastille--info"><span class="pastille__point"></span>Pas encore transmise · échéance le 10/12</span>')
    s = ajouter_bande(s, bande('W18a-8'))
    ecrire(p, s)

# W18a-9
p = 'images-module-09/N9.6-e-reporting-attente-de-la-cloture.html'
s = lire(p)
s = remplacer(s, '<span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À transmettre</span>',
              '<span class="pastille pastille--info pastille--petite"><span class="pastille__point"></span>Pas encore transmise</span>')
s = ajouter_bande(s, bande('W18a-9'))
ecrire(p, s)

print('W18a appliqué')
