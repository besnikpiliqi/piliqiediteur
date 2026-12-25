---
paths:
  - "**/*{LienDuDevis,ReponseDuDevis,ReponseAuDevis,RepondreAuDevis}*"
  - "**/*{LienDuDevis,ReponseDuDevis,ReponseAuDevis,RepondreAuDevis}*/**"
---

# Lien d’un devis et réponse du client

Lien d’un devis envoyé et réponse du client (lien secret, lecture du devis, acceptation en deux temps, refus, rétractation en ligne, cachet du PDF, e-mail d’un envoi dont le lien ne vaut plus, aucun relevé des ouvertures) ; suit la page publique du lien et la fiche, l’envoi et le PDF du devis.

## Règles

### Devis

- Devis (partie de « Documents de vente ») (DVS16) :
  - [DVS37] Réponse du client à un devis envoyé :
    - [DVS38] Par un lien secret propre à cet envoi, valable jusqu'à la fin de la validité du devis et caduc dès sa réponse, son remplacement par une nouvelle version ou un nouvel envoi, hors la rétractation d'un particulier (voir plus bas).
    - [DVS39] Il y lit le devis en entier, avec tout ce que son PDF imprime (sauf le « PU HT exact », que seul le PDF écrit), et « Télécharger le devis (PDF) » lui donne, dès la première visite, le PDF tel qu'il a été envoyé, que l'e-mail d'envoi ne porte pas (code civil, 1127-1).
    - [DVS40] Il l'accepte en tapant son nom et en cochant « Bon pour accord », ou le refuse. Sa réponse est enregistrée une seule fois, avec ses traces, et l'établissement en est prévenu.
    - [DVS41] L'acceptation se fait en deux temps : le devis, « Nom et prénom », la case « Bon pour accord » et, pour un particulier, sa demande de commencer avant la fin du délai, puis « Vérifier ma réponse » ; ensuite le récapitulatif (numéro du devis, établissement, total TTC, nom tapé, choix du début), où « Modifier ma réponse » ramène au premier temps sans rien enregistrer, et le bouton final « Accepter le devis avec obligation de paiement » pour un particulier, « Accepter le devis » pour un professionnel (code civil, 1127-2 ; code de la consommation, L. 221-14) (décision de Claude).
    - [DVS42] Avant la réponse, un bloc « Comment ça marche » dit les deux étapes, que la page est en français, que le devis et la réponse sont gardés dix ans par l'établissement et que le client en reçoit la copie par e-mail (code civil, 1127-1) (décision de Claude).
    - [DVS43] Un second envoi du formulaire d'acceptation ou de refus (double clic, formulaire renvoyé par le navigateur) montre encore la confirmation de l'acceptation ou « Votre refus est enregistré », jamais « Ce lien n'est plus valable ».
    - [DVS44] Après une acceptation, le même lien ne montre plus que « Devis accepté le … par … » et le PDF du devis signé, tant que le devis n'est pas remplacé ; l'e-mail de confirmation porte ce PDF ; s'il n'a pas pu partir, la page dit « L'e-mail de confirmation n'a pas pu partir : téléchargez votre devis signé ci-dessous. » (décision de Claude).
    - [DVS45] Après l'acceptation en ligne d'un particulier, hors un devis sans droit de rétractation, le lien reste ouvert pour la seule rétractation jusqu'à la fin de son délai, quels que soient la validité, la facture ou un nouvel envoi, sans recevoir aucune autre réponse : « Renoncer au contrat ici » ouvre le formulaire (nom et prénom, devis, adresse de l'accusé) ; « Confirmer la rétractation » l'enregistre une seule fois, envoie aussitôt l'accusé de réception (contenu, date et heure) et rend le devis « Rétracté », avec les suites de « Noter une rétractation » (code de la consommation, L. 221-21 et D. 221-5).
      - [DVS46] Délai : quatorze jours après l'acceptation ou, pour un bien, après la date de livraison de la facture née du devis, ouvert tant qu'elle n'existe pas ; reporté au jour ouvrable suivant du territoire (L. 221-18 et L. 221-19) (décision de Claude).
    - [DVS47] Le cadre « Bon pour accord » du PDF d'un devis accepté en ligne porte le cachet « Accepté en ligne », la date et l'heure de l'acceptation, le nom tapé, la référence de l'acceptation (ACC-…, une série par établissement et par année) et le début de l'empreinte du devis accepté, jamais l'adresse IP ni le navigateur ; il reste vide pour tout autre devis (modèle D1).
    - [DVS48] L'e-mail d'un envoi dont le lien ne vaut plus à son départ ne part pas ; l'envoi en échec dit sa vraie cause (lien retiré, remplacé par un envoi plus récent ou par une nouvelle version, devis accepté ou transformé, refusé ou expiré entre-temps).
    - [DVS49] À un particulier, hors un devis sans droit de rétractation, la page du lien et l'e-mail de confirmation donnent son droit de rétractation de quatorze jours et le formulaire type, et la page recueille sa demande que la prestation commence avant la fin du délai, gardée avec son acceptation et au journal d'audit. Rien de tout cela pour un professionnel (voir aussi « Devis signé hors de l'établissement »).
    - [DVS50] La conversion en facture reste un geste de l'établissement.
    - [DVS51] Le client ne paie jamais un devis en ligne : une fois le devis accepté, l'établissement le transforme lui-même en facture, puis le client reçoit le lien qui paie cette facture (voir « Paiements et avoirs, demandes répétées », « Paiement en ligne »).

### Abonnements · forfait et fonctions

- [AFO25] « Lien ouvert le … » ne se fait ni dans le forfait ni dans une fonction : la page du lien d'un devis ne relève pas l'ouverture du lien pour le vendeur, PILIQI ne mesurant aucune ouverture (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») et un tel relevé demandant le consentement du client (loi n° 78-17, art. 82) ; QL16 ne se fait pas (décision de Claude, option recommandée).
