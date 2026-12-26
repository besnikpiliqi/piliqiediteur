<?php

namespace App\Filament\Societe\Resources\FournisseurDeLaSocieteResource\Pages;

use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CompteConnecte;
use App\Domain\Tenancy\Support\FicheLue;
use App\Filament\Concerns\EnregistreLesCorrectionsDeLaFiche;
use App\Filament\Concerns\RevientALaListe;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource;
use Filament\Resources\Pages\EditRecord;
use Illuminate\Contracts\Support\Htmlable;
use Illuminate\Database\Eloquent\Model;

/**
 * La modification d'une fiche de fournisseur depuis l'espace de la société,
 * pour toute la société : la page garde la fiche telle qu'elle l'a lue
 * (voir EnregistreLesCorrectionsDeLaFiche), et l'enregistrement passe par
 * GererLesFournisseursDeLaSocieteAction, qui relit sous verrou la société,
 * l'auteur et la fiche, n'écrit que les corrections de la personne et
 * refuse celle qui porte sur un attribut qu'une autre personne a changé
 * entre-temps ; un refus se lit en notification et la saisie reste à
 * l'écran. Une fiche archivée se modifie aussi, et reste archivée. Après
 * l'enregistrement, retour à la liste. Le formulaire ne reçoit que les
 * champs de la fiche : ni ses auteurs, ni les magasins, ni les dates de
 * ses écritures n'entrent dans l'état de la page, que le navigateur lit
 * (wire:snapshot) ; un administrateur n'y lit rien d'un magasin hors de sa
 * portée.
 *
 * @property Fournisseur $record
 */
class ModifierFournisseurDeLaSociete extends EditRecord
{
    use EnregistreLesCorrectionsDeLaFiche, RevientALaListe;

    protected static string $resource = FournisseurDeLaSocieteResource::class;

    public function getTitle(): string|Htmlable
    {
        return 'Modifier '.$this->record->nom;
    }

    /**
     * @param  array<string, mixed>  $data
     * @return array<string, mixed>
     */
    protected function mutateFormDataBeforeFill(array $data): array
    {
        return array_intersect_key($data, array_flip($this->record->getFillable()));
    }

    protected function handleRecordUpdate(Model $record, array $data): Model
    {
        $enregistree = static::executerOuInterrompre(fn (): Fournisseur => FournisseurDeLaSocieteResource::avecLeRefusDeLaSociete(
            fn (): Fournisseur => app(GererLesFournisseursDeLaSocieteAction::class)->modifier(CompteConnecte::exiger(), app(TenantContext::class)->societe(), $this->record, $this->ficheLue, $data),
        ));
        $this->ficheLue = FicheLue::de($enregistree)->valeurs();

        return $enregistree;
    }
}
