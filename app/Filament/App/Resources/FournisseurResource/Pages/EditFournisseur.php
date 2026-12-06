<?php

namespace App\Filament\App\Resources\FournisseurResource\Pages;

use App\Domain\Contacts\Models\Fournisseur;
use App\Filament\App\Resources\FournisseurResource;
use App\Filament\Concerns\EnregistreLesCorrectionsDeLaFiche;
use App\Filament\Concerns\RevientALaListe;
use Filament\Resources\Pages\EditRecord;

/**
 * La modification d'une fiche de fournisseur dans un magasin, pour toute la
 * société (voir EnregistreLesCorrectionsDeLaFiche). Le formulaire ne reçoit
 * que les champs de la fiche : ni son auteur, ni le magasin, ni les dates
 * de sa création ou de sa dernière écriture n'entrent dans l'état de la
 * page, que le navigateur lit (wire:snapshot) ; rien n'y dit qu'un autre
 * magasin l'a écrite.
 *
 * @property Fournisseur $record
 */
class EditFournisseur extends EditRecord
{
    use EnregistreLesCorrectionsDeLaFiche, RevientALaListe;

    protected static string $resource = FournisseurResource::class;

    /**
     * @param  array<string, mixed>  $data
     * @return array<string, mixed>
     */
    protected function mutateFormDataBeforeFill(array $data): array
    {
        return array_intersect_key($data, array_flip($this->record->getFillable()));
    }
}
