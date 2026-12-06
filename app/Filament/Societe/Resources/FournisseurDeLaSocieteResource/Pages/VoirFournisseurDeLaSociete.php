<?php

namespace App\Filament\Societe\Resources\FournisseurDeLaSocieteResource\Pages;

use App\Domain\Contacts\Models\Fournisseur;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource;
use Filament\Actions\Action;
use Filament\Actions\EditAction;
use Filament\Resources\Pages\ViewRecord;
use Illuminate\Contracts\Support\Htmlable;

/**
 * La fiche d'un fournisseur dans l'espace de la société : son identité, ses
 * coordonnées, le total de ses achats validés et de ses avoirs émis dans
 * chacun des magasins de la portée de la personne connectée (voir
 * FournisseurDeLaSocieteResource::infolist()), et, sous le titre, quand, où
 * et par qui la fiche est née et a été modifiée en dernier, sans rien
 * d'une écriture faite dans un magasin hors de la portée de la personne
 * connectée, pas même sa date (voir
 * FournisseurDeLaSocieteResource::phraseDeLaFiche()). « Modifier » et
 * « Archiver » (ou « Restaurer » pour une fiche archivée) selon la policy.
 * La fiche d'une autre société répond 404.
 *
 * @property Fournisseur $record
 */
class VoirFournisseurDeLaSociete extends ViewRecord
{
    protected static string $resource = FournisseurDeLaSocieteResource::class;

    public function getTitle(): string|Htmlable
    {
        return $this->record->nom;
    }

    public function getSubheading(): string|Htmlable|null
    {
        return FournisseurDeLaSocieteResource::phraseDeLaFiche($this->record);
    }

    protected function getHeaderActions(): array
    {
        return [
            EditAction::make()->label('Modifier'),
            Action::make('archiver')
                ->label('Archiver')
                ->color('danger')
                ->visible(fn (): bool => ! $this->record->trashed() && FournisseurDeLaSocieteResource::canDelete($this->record))
                ->requiresConfirmation()
                ->modalHeading('Archiver ce fournisseur ?')
                ->modalDescription('Il ne sera plus proposé dans aucun magasin ; ses achats et ses documents le gardent, et un achat en brouillon chez lui ne se validera plus avant sa restauration.')
                ->modalSubmitActionLabel('Archiver')
                ->modalIcon('heroicon-o-archive-box')
                ->action(function (): void {
                    if (FournisseurDeLaSocieteResource::archiver($this->record)) {
                        $this->redirect(FournisseurDeLaSocieteResource::getUrl('index'));
                    }
                }),
            Action::make('restaurer')
                ->label('Restaurer')
                ->color('gray')
                ->visible(fn (): bool => $this->record->trashed() && FournisseurDeLaSocieteResource::canRestore($this->record))
                ->action(function (): void {
                    if (FournisseurDeLaSocieteResource::restaurer($this->record)) {
                        $this->record->refresh();
                    }
                }),
        ];
    }
}
