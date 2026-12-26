"""Ajouts du lot W17 au plan de construction (L82), chacun au bout d'une puce existante : aucune puce ajoutée ni retirée.
Usage : python3 -I plan-p-w17.py <chemin du plan>  (refuse si un ajout est déjà là ou si une puce n'est pas trouvée une seule fois)."""
import sys

P = sys.argv[1]
t = open(P, encoding='utf-8').read()
debut = t.index('#### L82 · ')
fin = t.index('\n#### ', debut + 10)
sec = t[debut:fin]
assert 'W17' not in sec, 'ajouts W17 déjà faits'
lignes = sec.split('\n')

AJOUTS = [
 ('- **Écrans** : N23.1 « Paiement en ligne »',
  " Le lot W17 de l'étude (20/12/2026) dessine le mode « Paiement en ligne » choisi dans la fenêtre « Nouveau paiement » d'une "
  "facture : choisi, la fenêtre du lien avec son QR code, payé, l'envoi par e-mail et le mode grisé sans compte Stripe connecté "
  "(`images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html`, `…-lien-et-qr-code.html`, `…-paye.html`, "
  "`…-envoyer-par-e-mail.html`, `…-sans-compte-stripe.html`), l'e-mail envoyé dans les envois de la facture "
  "(`images-module-23-E23.1-message-envoye-payer-en-ligne.html`) ; il complète en place la fenêtre du lien de la fiche de la "
  "facture (`images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` : QR code, « Envoyer par e-mail », attente du paiement, "
  "« Copiez-le maintenant » retiré) et corrige l'aide SP16 (`LISEZMOI-ECH-W17a.md` ; décision de l'éditeur du 20/12/2026)."),
 ('  - le lien de paiement : ',
  " Dans la fenêtre « Nouveau paiement » d'une facture, le mode « Paiement en ligne », offert à qui peut créer le lien, se choisit "
  "seul, sans montant, référence ni date, et ouvre la fenêtre du lien, la même que « Lien de paiement » de la facture : le restant "
  "dû, le lien ouvert ou créé sous le jeton de « créer un lien », son QR code fait par PILIQI sans aucun service extérieur (un "
  "paquet libre ajouté par le lot, `outillage.md`), « Copier le lien » et « Envoyer par e-mail » (« Payer la facture [numéro] en "
  "ligne », à l'adresse du client de la facture, modifiable, avec le lien, son QR code en image jointe et le PDF de la facture, "
  "sous le jeton de l'envoi d'un document, dans les envois de la facture) ; l'état du lien relu toutes les cinq secondes, au plus "
  "quinze minutes, « En attente du paiement » puis « Payé le JJ/MM à HH:MM » ; le secret du lien gardé aussi chiffré par la clé de "
  "la configuration, jamais en clair, pour montrer de nouveau le lien ouvert et son QR code sans en créer un autre, ce qui "
  "n'écrit rien ; hors de la Complète, le mode ne se montre pas ; dans la Complète sans compte connecté, il se montre grisé avec "
  "« Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». » ; jamais à la "
  "caisse (décision de l'éditeur du 20/12/2026 ; QW17-1 à QW17-6)."),
 ('  - lien inconnu, faux, retiré ou d\'une autre société : la même page « Lien introuvable »',
  " Fenêtre du paiement (W17) : le QR code décodé rend exactement l'adresse du lien ; montrer de nouveau un lien ouvert rend le même "
  "lien et n'écrit rien ; le secret n'est jamais en clair en base ni dans un journal ; l'e-mail porte le lien, le QR code et le PDF, "
  "une fois sous son jeton ; « Paiement en ligne » avec une autre part dans le même geste refusé ; mode absent à la caisse et hors de "
  "la Complète, grisé sans compte connecté ; le suivi s'arrête au bout de quinze minutes et ne relit que l'état du lien de sa "
  "facture, dans son établissement."),
 ('  - navigateur : chaque geste de N23.1, N23.5, N23.8',
  " Et chaque geste de la fenêtre « Nouveau paiement » en mode « Paiement en ligne » : choix du mode et de la facture, « Montrer le "
  "lien et le QR code », « Copier le lien », « Envoyer par e-mail », « Envoyer », « Retour », l'attente puis « Payé », « Voir la "
  "facture », « Fermer », le mode grisé sans compte connecté (lot W17)."),
 ('- **Questions ouvertes (relevé des lots)** : S251, S252, S257',
  " QW17-1 à QW17-6 (étude W17 du 20/12/2026, `etudes/etude-w17/consignes-w17.md`) : décision de Claude, option recommandée, écrite "
  "dans les règles ; le lot code la règle écrite, sans la trancher."),
]
for prefixe, ajout in AJOUTS:
    idx = [i for i, l in enumerate(lignes) if l.startswith(prefixe)]
    assert len(idx) == 1, (prefixe, idx)
    lignes[idx[0]] = lignes[idx[0]].rstrip() + ajout
nouveau = t[:debut] + '\n'.join(lignes) + t[fin:]
assert nouveau.count('\n') == t.count('\n')
open(P, 'w', encoding='utf-8').write(nouveau)
print('ok', len(AJOUTS), 'ajouts')
