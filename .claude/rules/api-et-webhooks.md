---
paths:
  - "routes/api.php"
  - "app/Domain/Api/**"
  - "app/Http/Controllers/Api/**"
  - "app/Http/Requests/Api/**"
  - "app/Http/Resources/**"
  - "app/Filament/**/Api/**"
  - "tests/Feature/Api/**"
  - "tests/Browser/Api/**"
  - "**/*{JetonApi,AdresseWebhook,EnvoiWebhook,AppelApi,Webhook}*"
  - "**/*{JetonApi,AdresseWebhook,EnvoiWebhook,AppelApi,Webhook}*/**"
---
# API et webhooks

- L'API publique, ses webhooks et OAuth 2.0 ne se font pas (décision de l'éditeur du 15/12/2026) : aucune route `/api`, aucun jeton, aucune adresse de webhook, aucun écran ni aucune entrée de menu « API et webhooks », aucune ligne de journal ni de conservation propre à l'API, et rien dans la démonstration. Une écriture de PILIQI vient toujours d'un écran, de SUPER PDP, d'une notification de Stripe, du livre de police ou d'une tâche de PILIQI. Le retour de l'OAuth de Stripe et l'adresse des notifications de Stripe ne sont ni une API ni un webhook de PILIQI : PILIQI y est client de Stripe (voir « Intégrations et paiement en ligne »). Si l'éditeur revient sur sa décision, ce fichier se réécrit depuis l'étude de la partie 22 (décision de Claude, option recommandée, 19/12/2026, S250) (décision de Claude, option recommandée, 19/12/2026, S257-Q1, question posée à l'éditeur).
