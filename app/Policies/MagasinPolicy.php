<?php

namespace App\Policies;

use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use Illuminate\Database\Eloquent\Model;

/**
 * Base commune à toutes les policies de modèles BelongsToMagasin.
 *
 * Deuxième ligne de défense après MagasinScope (voir
 * app/Domain/Tenancy/Scopes/MagasinScope.php) : le global scope filtre déjà
 * les requêtes, mais une policy doit re-vérifier explicitement
 * l'appartenance au magasin actif avant toute action view/update/delete,
 * au cas où l'enregistrement aurait été résolu autrement (route model
 * binding avec une clé différente, relation déjà chargée avant un switch
 * de contexte, etc.). On ne fait jamais confiance à une seule couche.
 *
 * Une fiche de la société proposée dans chacun de ses magasins (un
 * fournisseur) se compare, elle, à la société du magasin actif (voir
 * appartientALaSocieteDuMagasinActif()).
 */
abstract class MagasinPolicy
{
    protected function appartientAuMagasinActif(Model $model): bool
    {
        $contexte = app(TenantContext::class);

        return $contexte->has() && $model->getAttribute('magasin_id') === $contexte->id();
    }

    /**
     * Pour une fiche de la société proposée dans chacun de ses magasins (un
     * fournisseur) : un magasin est actif et la fiche est de sa société.
     * Les droits du compte se lisent ensuite dans ce magasin.
     */
    protected function appartientALaSocieteDuMagasinActif(Model $model): bool
    {
        $contexte = app(TenantContext::class);

        return $contexte->has() && $model->getAttribute('societe_id') === CleDuModele::de($contexte->societe());
    }
}
