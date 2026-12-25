# modeles_attestation_editeur

- Niveau : Éditeur
- Partie : editeur/attestations
- Reprend : nouvelle
- Rôle : le modèle de l'attestation individuelle d'une version majeure de PILIQI, signé par le représentant légal de l'éditeur ; une version sans ligne attend sa signature, et la tâche qui délivre les attestations le lit par sa fonction de la base.
- Règles : caisse-et-clotures.md:114-117, administration-de-l-editeur.md:67, tables-de-la-base.md:163
- Droits : ajout seul
- Formulaire : signataire_nom, signataire_qualite
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| version_majeure | entier(1,9999) | non | — | version majeure attestée, avec les versions mineures de sa racine |
| texte | texte(1,50000) | non | — | texte signé, conforme au modèle de l'administration |
| signataire_nom | texte(1,255) | non | — | représentant légal de l'éditeur |
| signataire_qualite | texte(1,100) | non | — | sa qualité |
| signature_chemin | texte(1,255) | non | — | clé tirée au hasard de l'image de sa signature, chiffrée, que porte chaque attestation |
| signature_empreinte | texte(64,64) | non | — | empreinte SHA-256 de cette image |

- Unique : (version_majeure)
