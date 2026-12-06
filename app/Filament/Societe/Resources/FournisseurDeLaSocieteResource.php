<?php

namespace App\Filament\Societe\Resources;

use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Achats\Services\AchatsChezUnFournisseur;
use App\Domain\Authorization\AutorisationsSociete;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Calendrier\Calendrier;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\SiretDeFournisseurDejaPris;
use App\Domain\Facturation\Services\CalculateurLigne;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Scopes\MagasinScope;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use App\Domain\Tenancy\Support\CompteConnecte;
use App\Domain\Tenancy\Support\ValeurRequise;
use App\Domain\Tenancy\Support\ValeursLues;
use App\Filament\App\Resources\FournisseurResource;
use App\Filament\Concerns\GereLesExceptionsMetier;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource\Pages;
use App\Filament\Societe\RessourceDuPanneauSociete;
use App\Filament\TableauEntry;
use App\Models\User;
use Closure;
use Filament\Forms\Form;
use Filament\Infolists\Components\Section as InfolistSection;
use Filament\Infolists\Components\TextEntry;
use Filament\Infolists\Infolist;
use Filament\Notifications\Notification;
use Filament\Tables;
use Filament\Tables\Filters\TrashedFilter;
use Filament\Tables\Table;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\SoftDeletingScope;
use WeakMap;

/**
 * Les fournisseurs de la société, dans son espace d'administration : la
 * page où la société crée, modifie, archive et restaure leurs fiches
 * (voir GererLesFournisseursDeLaSocieteAction), ouverte à son propriétaire
 * et à l'administrateur coché « Gérer les fournisseurs de la société »
 * (voir FournisseurPolicy et AutorisationsSociete::FOURNISSEURS_GERER), à
 * une société qui a des articles et au moins un magasin : une société de
 * services n'a pas de fournisseurs, une société sans magasin n'achète rien.
 * Un cabinet, un expert-comptable de la société et tout autre compte n'en
 * ont ni l'entrée de menu ni la page.
 *
 * Seule cette page archive et restaure ; un magasin crée et modifie la
 * fiche sans jamais l'archiver. La liste montre aussi, à la demande, les
 * fiches archivées (filtre « Archivés »). Elle montre où chaque fiche est
 * née et combien d'achats validés elle a, par des lectures explicites qui
 * contournent MagasinScope, limitées à la société et aux magasins de la
 * portée de la personne connectée (tous pour le propriétaire et un
 * administrateur de tous les magasins, ceux de sa sélection pour un autre
 * administrateur) : jamais le nom, le nombre ni le montant d'un autre
 * magasin.
 */
class FournisseurDeLaSocieteResource extends RessourceDuPanneauSociete
{
    use GereLesExceptionsMetier;

    /**
     * Le refus d'un SIRET déjà pris dans la société, tel que la page de la
     * société le dit : elle seule affiche les fournisseurs archivés et les
     * restaure.
     */
    public const SIRET_PRIS = 'Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : affichez les fournisseurs archivés pour le restaurer.';

    protected static ?string $model = Fournisseur::class;

    protected static ?string $tenantOwnershipRelationshipName = 'societe';

    protected static bool $isGloballySearchable = false;

    protected static ?string $recordTitleAttribute = 'nom';

    protected static ?string $navigationIcon = 'heroicon-o-truck';

    protected static ?string $navigationLabel = 'Fournisseurs';

    protected static ?string $modelLabel = 'fournisseur';

    protected static ?string $pluralModelLabel = 'fournisseurs';

    protected static ?string $slug = 'fournisseurs';

    protected static ?int $navigationSort = 5;

    /**
     * Les totaux par magasin de la fiche ouverte, lus une fois par fiche et
     * par affichage, pour que son tableau, son total et la phrase grise
     * n'interrogent pas la base chacun.
     *
     * @var WeakMap<Fournisseur, list<array{magasin: Magasin, achats: int, achats_ht: int, avoirs: int, avoirs_ht: int, dernier_achat: string|null}>>|null
     */
    private static ?WeakMap $totauxLus = null;

    /**
     * Le compte gère-t-il les fournisseurs de cette société depuis son
     * espace : le propriétaire, ou l'administrateur coché, dans sa
     * société ; une société qui a des articles et au moins un magasin.
     */
    public static function peutOuvrirLaPage(): bool
    {
        $compte = auth()->user();
        $contexte = app(TenantContext::class);

        if (! $compte instanceof User || $contexte->has() || ! $contexte->aUneSociete()) {
            return false;
        }

        $societe = $contexte->societe();

        return $compte->societe_id === CleDuModele::de($societe)
            && $compte->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER)
            && $societe->aDesArticles()
            && Magasin::query()->where('societe_id', CleDuModele::de($societe))->exists();
    }

    public static function canViewAny(): bool
    {
        return self::peutOuvrirLaPage() && parent::canViewAny();
    }

    /**
     * Les fiches de la société, archivées comprises : le filtre « Archivés »
     * choisit celles qui s'affichent, et une fiche archivée reste lisible
     * pour être restaurée.
     *
     * @return Builder<Fournisseur>
     */
    public static function getEloquentQuery(): Builder
    {
        return parent::getEloquentQuery()->withoutGlobalScopes([SoftDeletingScope::class]);
    }

    public static function form(Form $form): Form
    {
        return $form->schema(FournisseurResource::champsDeLaFiche(self::SIRET_PRIS));
    }

    public static function infolist(Infolist $infolist): Infolist
    {
        return $infolist->schema([
            ...FournisseurResource::blocsDeLIdentite(),
            InfolistSection::make('Achats par magasin')->schema([
                TableauEntry::make('achats_par_magasin')
                    ->hiddenLabel()
                    ->placeholder('Aucun magasin dans votre portée.')
                    ->state(fn (Fournisseur $record): array => self::lignesParMagasin($record))
                    ->schema([
                        TextEntry::make('magasin')
                            ->label('Magasin')
                            ->url(fn (TextEntry $composant): ?string => self::valeurDeLaLigne($composant, 'url'))
                            ->color(fn (TextEntry $composant): ?string => self::valeurDeLaLigne($composant, 'url') !== null ? 'primary' : null),
                        TextEntry::make('achats')->label('Achats validés')->alignEnd(),
                        TextEntry::make('achats_ht')->label('Achats HT')->alignEnd(),
                        TextEntry::make('avoirs')->label('Avoirs émis')->alignEnd(),
                        TextEntry::make('avoirs_ht')->label('Avoirs HT')->alignEnd(),
                        TextEntry::make('net_ht')->label('Net HT')->alignEnd(),
                        TextEntry::make('dernier_achat')->label('Dernier achat')->placeholder('–'),
                    ])
                    ->ligneDeTotal(fn (Fournisseur $record): ?array => self::ligneDeTotal($record))
                    ->lignesDInformation(fn (Fournisseur $record): array => self::totauxDe($record) === [] ? [] : [['magasin' => 'Seuls les achats validés et les avoirs émis comptent ; les brouillons ne comptent pas.']]),
            ]),
        ]);
    }

    /**
     * La phrase grise sous le titre de la fiche : quand, où et par qui elle
     * est née, puis a été modifiée en dernier. Une écriture ne s'y lit que
     * faite dans l'espace de la société ou dans un magasin de la portée de
     * la personne connectée (tous les magasins de la société pour le
     * propriétaire) : d'une écriture faite dans un magasin hors de sa
     * portée, la phrase ne dit rien, ni ce magasin, ni son auteur, ni sa
     * date. Seule la dernière modification reste quand la création est hors
     * de sa portée, seule la création quand la dernière modification l'est,
     * et la fiche n'a aucune phrase (null) quand les deux le sont. Les jours
     * sont ceux de Paris, le calendrier de la société.
     */
    public static function phraseDeLaFiche(Fournisseur $fournisseur): ?string
    {
        $noms = [];

        foreach (self::totauxDe($fournisseur) as $ligne) {
            $noms[CleDuModele::de($ligne['magasin'])] = $ligne['magasin']->nom;
        }

        $paris = Calendrier::deParis();
        $parties = [];
        $creation = self::precisionsDeLEcriture($fournisseur->cree_dans_magasin_id, $noms, $fournisseur->cree_par_nom);
        $modification = self::precisionsDeLEcriture($fournisseur->modifie_dans_magasin_id, $noms, $fournisseur->modifie_par_nom);

        if ($creation !== null) {
            $parties[] = 'créée le '.$paris->afficher(ValeurRequise::de($fournisseur->created_at, 'la date de création du fournisseur'), 'd/m/Y').$creation;
        }

        if ($modification !== null) {
            $parties[] = 'dernière modification le '.$paris->afficher(ValeurRequise::de($fournisseur->updated_at, 'la date de modification du fournisseur'), 'd/m/Y').$modification;
        }

        return $parties === [] ? null : ucfirst(implode(' ; ', $parties)).'.';
    }

    public static function table(Table $table): Table
    {
        return $table
            ->modifyQueryUsing(fn (Builder $fournisseurs): Builder => self::avecLesLecturesDeLaPortee($fournisseurs))
            ->columns([
                Tables\Columns\TextColumn::make('nom')->label('Nom')->rechercheSansAccents()->sortable(),
                Tables\Columns\TextColumn::make('siret')->label('SIRET')->rechercheSansAccents()->placeholder('–'),
                Tables\Columns\TextColumn::make('ville')->label('Ville')->placeholder('–'),
                Tables\Columns\TextColumn::make('cree_dans')
                    ->label('Créée dans')
                    ->state(fn (Fournisseur $record): string => self::creeeDans($record)),
                Tables\Columns\TextColumn::make('achats_valides')
                    ->label('Achats validés')
                    ->state(fn (Fournisseur $record): int => self::achatsValides($record))
                    ->alignEnd(),
                Tables\Columns\TextColumn::make('etat')
                    ->label('État')
                    ->state(fn (Fournisseur $record): ?string => $record->trashed() ? 'Archivé' : null)
                    ->badge()
                    ->color('gray'),
            ])
            ->filters([
                TrashedFilter::make()
                    ->label('Archivés')
                    ->placeholder('Sans les archivés')
                    ->trueLabel('Avec les archivés')
                    ->falseLabel('Seulement les archivés'),
            ])
            ->actions([
                Tables\Actions\ViewAction::make()->label('Voir'),
                Tables\Actions\EditAction::make()->label('Modifier'),
                Tables\Actions\Action::make('archiver')
                    ->label('Archiver')
                    ->icon('heroicon-o-archive-box')
                    ->color('danger')
                    ->visible(fn (Fournisseur $record): bool => ! $record->trashed() && self::canDelete($record))
                    ->requiresConfirmation()
                    ->modalHeading('Archiver ce fournisseur ?')
                    ->modalDescription('Il ne sera plus proposé dans aucun magasin ; ses achats et ses documents le gardent, et un achat en brouillon chez lui ne se validera plus avant sa restauration.')
                    ->modalSubmitActionLabel('Archiver')
                    ->modalIcon('heroicon-o-archive-box')
                    ->action(function (Fournisseur $record): void {
                        self::archiver($record);
                    }),
                Tables\Actions\Action::make('restaurer')
                    ->label('Restaurer')
                    ->icon('heroicon-o-arrow-uturn-left')
                    ->color('gray')
                    ->visible(fn (Fournisseur $record): bool => $record->trashed() && self::canRestore($record))
                    ->action(function (Fournisseur $record): void {
                        self::restaurer($record);
                    }),
            ])
            ->bulkActions([])
            ->defaultSort('nom')
            ->emptyStateHeading('Aucun fournisseur pour le moment')
            ->emptyStateDescription('Créez le premier fournisseur de la société ici, ou à la saisie d\'un achat dans un magasin.');
    }

    /**
     * Fait ce geste d'écriture de la page de la société : le refus d'un SIRET
     * qu'une autre personne vient d'enregistrer (SiretDeFournisseurDejaPris),
     * que l'action du domaine dit comme un magasin (« demandez à la société
     * de le restaurer »), se dit ici comme le formulaire de cette page
     * (SIRET_PRIS), qui seule restaure.
     *
     * @template TResultat
     *
     * @param  Closure(): TResultat  $geste
     * @return TResultat
     *
     * @throws SiretDeFournisseurDejaPris
     */
    public static function avecLeRefusDeLaSociete(Closure $geste): mixed
    {
        try {
            return $geste();
        } catch (SiretDeFournisseurDejaPris $refus) {
            throw $refus->dit(self::SIRET_PRIS);
        }
    }

    /**
     * Archive la fiche, par l'action du domaine, qui relit sous verrou la
     * société, l'auteur et la fiche ; un refus se lit en notification.
     * Rend vrai quand la fiche est archivée.
     */
    public static function archiver(Fournisseur $fiche): bool
    {
        $archivee = false;

        static::executerLeGeste(function () use ($fiche, &$archivee): void {
            app(GererLesFournisseursDeLaSocieteAction::class)->archiver(CompteConnecte::exiger(), app(TenantContext::class)->societe(), $fiche);
            $archivee = true;
            Notification::make()->title('Fournisseur archivé.')->success()->send();
        });

        return $archivee;
    }

    /**
     * Restaure la fiche, comme archiver(). Rend vrai quand la fiche est
     * restaurée.
     */
    public static function restaurer(Fournisseur $fiche): bool
    {
        $restauree = false;

        static::executerLeGeste(function () use ($fiche, &$restauree): void {
            app(GererLesFournisseursDeLaSocieteAction::class)->restaurer(CompteConnecte::exiger(), app(TenantContext::class)->societe(), $fiche);
            $restauree = true;
            Notification::make()->title('Fournisseur restauré.')->success()->send();
        });

        return $restauree;
    }

    /**
     * Les magasins de la portée de la personne connectée, dans la société de
     * l'espace.
     *
     * @return list<int>
     */
    public static function identifiantsDeLaPortee(): array
    {
        $societe = app(TenantContext::class)->societe();

        return CleDuModele::desModeles(app(AchatsChezUnFournisseur::class)->magasinsDeLaPortee(CompteConnecte::exiger(), $societe));
    }

    public static function getPages(): array
    {
        return [
            'index' => Pages\ListFournisseursDeLaSociete::route('/'),
            'view' => Pages\VoirFournisseurDeLaSociete::route('/{record}'),
            'edit' => Pages\ModifierFournisseurDeLaSociete::route('/{record}/modifier'),
        ];
    }

    /**
     * Le nom du magasin où la fiche est née, et le nombre de ses achats
     * validés, lus avec la liste (voir creeeDans()) : deux sous-requêtes
     * explicites, limitées à la société et aux magasins de la portée de la
     * personne connectée, aux seules colonnes nécessaires. Un magasin hors
     * de sa portée n'a ni nom ni achat dans ces lectures.
     *
     * @param  Builder<Fournisseur>  $fournisseurs
     * @return Builder<Fournisseur>
     */
    private static function avecLesLecturesDeLaPortee(Builder $fournisseurs): Builder
    {
        $societe = app(TenantContext::class)->societe();
        $identifiantDeLaSociete = CleDuModele::de($societe);
        $portee = self::identifiantsDeLaPortee();

        return $fournisseurs->addSelect([
            'fournisseurs.*',
            'cree_dans_nom' => Magasin::query()
                ->select('magasins.nom')
                ->whereColumn('magasins.id', 'fournisseurs.cree_dans_magasin_id')
                ->where('magasins.societe_id', $identifiantDeLaSociete)
                ->whereIn('magasins.id', $portee),
            'achats_valides' => FactureAchat::query()
                ->withoutGlobalScope(MagasinScope::class)
                ->selectRaw('count(*)')
                ->whereColumn('factures_achat.fournisseur_id', 'fournisseurs.id')
                ->where('factures_achat.societe_id', $identifiantDeLaSociete)
                ->whereIn('factures_achat.magasin_id', $portee)
                ->where('factures_achat.statut', StatutFactureAchat::Validee),
        ]);
    }

    /**
     * Où la fiche est née : « La société » pour une fiche créée dans
     * l'espace de la société, le nom du magasin de la portée de la personne
     * connectée où elle a été créée, « — » pour un magasin hors de sa
     * portée, qu'aucun écran ne nomme.
     */
    private static function creeeDans(Fournisseur $fournisseur): string
    {
        if ($fournisseur->cree_dans_magasin_id === null) {
            return 'La société';
        }

        $nom = $fournisseur->getAttribute('cree_dans_nom');

        return is_string($nom) && $nom !== '' ? $nom : '—';
    }

    /**
     * Le nombre d'achats validés de la fiche dans les magasins de la
     * portée, lu avec la liste (voir avecLesLecturesDeLaPortee()).
     */
    private static function achatsValides(Fournisseur $fournisseur): int
    {
        $nombre = $fournisseur->getAttribute('achats_valides');

        return is_numeric($nombre) ? (int) $nombre : 0;
    }

    /**
     * « dans l'espace de la société » ou « dans le magasin X », puis
     * « par Y », pour une écriture faite dans l'espace de la société ou
     * dans un magasin de la portée de la personne connectée. Null pour une
     * écriture faite dans un magasin hors de sa portée : la phrase n'en dit
     * rien, ni ce magasin, ni son auteur, ni sa date (voir
     * phraseDeLaFiche()).
     *
     * @param  array<int, string>  $nomsDesMagasinsDeLaPortee
     */
    private static function precisionsDeLEcriture(?int $magasin, array $nomsDesMagasinsDeLaPortee, ?string $auteur): ?string
    {
        $ou = match (true) {
            $magasin === null => ' dans l\'espace de la société',
            isset($nomsDesMagasinsDeLaPortee[$magasin]) => ' dans le magasin '.$nomsDesMagasinsDeLaPortee[$magasin],
            default => null,
        };

        if ($ou === null) {
            return null;
        }

        return $ou.($auteur === null || $auteur === '' ? '' : ' par '.$auteur);
    }

    /**
     * Les totaux de la fiche dans chacun des magasins de la portée de la
     * personne connectée, lus une fois par fiche (voir
     * AchatsChezUnFournisseur::parMagasin()).
     *
     * @return list<array{magasin: Magasin, achats: int, achats_ht: int, avoirs: int, avoirs_ht: int, dernier_achat: string|null}>
     */
    private static function totauxDe(Fournisseur $fournisseur): array
    {
        self::$totauxLus ??= new WeakMap;

        return self::$totauxLus[$fournisseur] ??= app(AchatsChezUnFournisseur::class)->parMagasin(CompteConnecte::exiger(), app(TenantContext::class)->societe(), $fournisseur);
    }

    /**
     * Les lignes du tableau « Achats par magasin » : une par magasin de la
     * portée, le nom du magasin en lien vers la fiche du fournisseur dans
     * ce magasin tant que la fiche n'est pas archivée (un magasin ne montre
     * pas les fiches archivées) et que la personne connectée y voit les
     * fournisseurs (sinon le nom reste un texte), les montants écrits en
     * euros.
     *
     * @return list<array{magasin: string, url: string|null, achats: int, achats_ht: string, avoirs: int, avoirs_ht: string, net_ht: string, dernier_achat: string|null}>
     */
    private static function lignesParMagasin(Fournisseur $fournisseur): array
    {
        $lignes = [];
        $compte = CompteConnecte::exiger();

        foreach (self::totauxDe($fournisseur) as $ligne) {
            $lienPermis = ! $fournisseur->trashed() && in_array(PermissionRegistry::FOURNISSEUR_VIEW, $compte->autorisationsDans($ligne['magasin']), true);
            $lignes[] = [
                'magasin' => $ligne['magasin']->nom,
                'url' => $lienPermis ? FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $ligne['magasin']) : null,
                'achats' => $ligne['achats'],
                'achats_ht' => self::euros($ligne['achats_ht']),
                'avoirs' => $ligne['avoirs'],
                'avoirs_ht' => self::euros($ligne['avoirs_ht']),
                'net_ht' => self::euros($ligne['achats_ht'] - $ligne['avoirs_ht']),
                'dernier_achat' => $ligne['dernier_achat'] === null ? null : Calendrier::afficherJour($ligne['dernier_achat'], 'd/m/Y'),
            ];
        }

        return $lignes;
    }

    /**
     * La ligne « Total » : la somme des totaux enregistrés des magasins de
     * la portée, en centimes entiers ; aucune sans magasin.
     *
     * @return array<string, string|int|null>|null
     */
    private static function ligneDeTotal(Fournisseur $fournisseur): ?array
    {
        $lignes = self::totauxDe($fournisseur);

        if ($lignes === []) {
            return null;
        }

        $achats = array_sum(array_column($lignes, 'achats'));
        $achatsHt = array_sum(array_column($lignes, 'achats_ht'));
        $avoirs = array_sum(array_column($lignes, 'avoirs'));
        $avoirsHt = array_sum(array_column($lignes, 'avoirs_ht'));

        return [
            'magasin' => 'Total',
            'achats' => $achats,
            'achats_ht' => self::euros($achatsHt),
            'avoirs' => $avoirs,
            'avoirs_ht' => self::euros($avoirsHt),
            'net_ht' => self::euros($achatsHt - $avoirsHt),
        ];
    }

    private static function valeurDeLaLigne(TextEntry $composant, string $cle): ?string
    {
        $valeur = ValeursLues::tableau($composant->getContainer()->getState())[$cle] ?? null;

        return is_string($valeur) ? $valeur : null;
    }

    private static function euros(int $centimes): string
    {
        return app(CalculateurLigne::class)->enEuros($centimes);
    }
}
