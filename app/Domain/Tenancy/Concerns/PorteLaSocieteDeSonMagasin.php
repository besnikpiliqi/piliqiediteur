<?php

namespace App\Domain\Tenancy\Concerns;

use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\ValeurSimple;
use Illuminate\Database\Eloquent\Model;
use LogicException;

/**
 * À appliquer, avec BelongsToMagasin, sur un modèle d'un magasin qui vise
 * une fiche de sa société : un produit et une facture d'achat visent un
 * fournisseur de la société (voir Fournisseur). Sa table porte
 * societe_id, la société de son magasin, que deux clés composées
 * tiennent : (societe_id, magasin_id) → magasins (societe_id, id), qui la
 * garde égale à celle de son magasin, et (societe_id, fournisseur_id) →
 * fournisseurs (societe_id, id), qui refuse le fournisseur d'une autre
 * société.
 *
 * societe_id est TOUJOURS celui du magasin actif à la création, quelle
 * que soit la valeur reçue : il ne figure jamais dans $fillable. Il ne
 * change jamais ensuite.
 */
trait PorteLaSocieteDeSonMagasin
{
    public static function bootPorteLaSocieteDeSonMagasin(): void
    {
        static::creating(function (Model $model): void {
            $model->setAttribute('societe_id', ValeurSimple::enEntier(app(TenantContext::class)->magasin()->getAttribute('societe_id')));
        });

        static::updating(function (Model $model): void {
            if ($model->isDirty('societe_id')) {
                throw new LogicException('La société d\'une donnée d\'un magasin ne change jamais.');
            }
        });
    }

    /**
     * La société se lit toujours en entier, comme le magasin (voir
     * BelongsToMagasin::initializeBelongsToMagasin()).
     */
    public function initializePorteLaSocieteDeSonMagasin(): void
    {
        $this->mergeCasts(['societe_id' => 'integer']);
    }
}
