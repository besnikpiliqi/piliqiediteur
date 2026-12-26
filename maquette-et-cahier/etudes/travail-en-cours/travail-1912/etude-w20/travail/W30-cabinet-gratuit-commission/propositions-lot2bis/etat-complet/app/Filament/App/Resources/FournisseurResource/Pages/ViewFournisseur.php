<?php

namespace App\Filament\App\Resources\FournisseurResource\Pages;

use App\Domain\Contacts\Models\Fournisseur;
use App\Filament\App\Resources\FournisseurResource;
use Filament\Actions\EditAction;
use Filament\Resources\Pages\ViewRecord;
use Illuminate\Contracts\Support\Htmlable;

/**
 * La fiche d'un fournisseur dans un magasin : son identité, ses
 * coordonnées et les seuls achats et avoirs fournisseur de ce magasin
 * (voir FournisseurResource::infolist()), sans l'auteur, le magasin ni la
 * date de sa création ou de sa dernière modification. « Modifier » pour
 * qui peut modifier la fiche ; jamais « Archiver » : seule la société
 * archive, depuis son espace. L'enregistrement relu par Filament passe par
 * SocieteScope : la fiche d'une autre société répond 404.
 *
 * @property Fournisseur $record
 */
class ViewFournisseur extends ViewRecord
{
    protected static string $resource = FournisseurResource::class;

    public function getTitle(): string|Htmlable
    {
        return $this->record->nom;
    }

    protected function getHeaderActions(): array
    {
        return [
            EditAction::make(),
        ];
    }
}
