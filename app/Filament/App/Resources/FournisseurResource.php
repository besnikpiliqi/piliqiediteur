<?php

namespace App\Filament\App\Resources;

use App\Domain\Achats\Enums\StatutAvoirFournisseur;
use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\AvoirFournisseur;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Achats\Services\AchatsChezUnFournisseur;
use App\Domain\Calendrier\Calendrier;
use App\Domain\Calendrier\Casts\Instant;
use App\Domain\Contacts\Actions\CreerUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Rules\HorsDeLEntrepriseDuMagasin;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Contacts\Support\NomDuPays;
use App\Domain\Facturation\Rules\NumeroTvaAuFormat;
use App\Domain\Facturation\Services\CalculateurLigne;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use App\Domain\Tenancy\Support\CompteConnecte;
use App\Domain\Tenancy\Support\ValeursLues;
use App\Filament\App\FicheDUnDocument;
use App\Filament\App\Resources\FournisseurResource\Pages;
use App\Filament\Concerns\GereLesExceptionsMetier;
use App\Filament\TableauEntry;
use DateTimeInterface;
use Filament\Forms\Components\Section;
use Filament\Forms\Components\TextInput;
use Filament\Forms\Form;
use Filament\Infolists\Components\Section as InfolistSection;
use Filament\Infolists\Components\TextEntry;
use Filament\Infolists\Infolist;
use Filament\Resources\Resource;
use Filament\Tables;
use Filament\Tables\Table;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Validation\Rules\Unique;
use WeakMap;

/**
 * Les fournisseurs de la société, proposés dans le magasin actif : la
 * liste (nom, SIRET, ville, téléphone et le jour du dernier achat validé
 * ici), la fiche de consultation, avec les seuls achats et avoirs
 * fournisseur de ce magasin (voir AchatsChezUnFournisseur::dansLeMagasin()),
 * et la création et la modification pour toute la société. Rien n'y dit
 * qu'un autre magasin achète chez le même fournisseur : ni l'auteur, ni le
 * magasin, ni la date de création ou de modification de la fiche. Un
 * magasin ne l'archive ni ne la restaure jamais : seul l'espace de la
 * société le fait (voir FournisseurDeLaSocieteResource).
 */
class FournisseurResource extends Resource
{
    use GereLesExceptionsMetier;

    protected static ?string $model = Fournisseur::class;

    /**
     * Un fournisseur est de la société, proposé dans chacun de ses magasins
     * (voir Fournisseur) : la ressource n'est pas limitée au magasin par
     * Filament, qui filtrerait par une relation magasin qu'il n'a plus ;
     * SocieteScope limite ses requêtes à la société du magasin, et
     * FournisseurPolicy exige que la fiche soit de cette société. Un magasin
     * crée et modifie une fiche, il ne l'archive ni ne la restaure jamais
     * (seule la société le fait, dans son espace) : la liste ne montre pas
     * les fournisseurs archivés, et l'écran n'a ni bouton ni action groupée
     * d'archivage.
     */
    protected static bool $isScopedToTenant = false;

    protected static bool $isGloballySearchable = false;

    protected static ?string $recordTitleAttribute = 'nom';

    protected static ?string $navigationIcon = 'heroicon-o-truck';

    protected static ?string $navigationGroup = 'Achats';

    protected static ?string $modelLabel = 'fournisseur';

    protected static ?string $pluralModelLabel = 'fournisseurs';

    /**
     * Les achats et les avoirs de la fiche ouverte, lus une fois par
     * fiche et par affichage, pour que ses deux tableaux, leur total et
     * leurs lignes d'information n'interrogent pas la base chacun.
     *
     * @var WeakMap<Fournisseur, array{achats: list<array{document: FactureAchat, numero: string|null, numero_fournisseur: string|null, jour: string, statut: StatutFactureAchat, ht: int, ttc: int}>, avoirs: list<array{document: AvoirFournisseur, numero: string|null, numero_fournisseur: string|null, jour: string, statut: StatutAvoirFournisseur, ht: int, ttc: int}>, total_achats_ht: int, total_achats_ttc: int, total_avoirs_ht: int, total_avoirs_ttc: int}>|null
     */
    private static ?WeakMap $achatsLus = null;

    public static function form(Form $form): Form
    {
        return $form->schema(self::champsDeLaFiche());
    }

    /**
     * Les deux blocs de la fiche, « Identité » et « Coordonnées », de la
     * page de création et de modification et de la fenêtre « Nouveau
     * fournisseur » d'une facture d'achat. Le refus d'un SIRET déjà pris
     * dit, selon l'espace, qui peut restaurer la fiche archivée (voir
     * FournisseurDeLaSocieteResource).
     *
     * @return list<Section>
     */
    public static function champsDeLaFiche(string $siretPris = DoublonDUneFiche::SIRET_PRIS): array
    {
        return [
            Section::make('Identité')->schema([
                TextInput::make('nom')->required()->maxLength(150)->columnSpanFull(),
                TextInput::make('siret')
                    ->label('SIRET')
                    ->maxLength(14)
                    ->regex('/^\d{14}$/')
                    // Unique dans la société, archivés compris, comme l'index
                    // unique (societe_id, siret) de la table : un fournisseur
                    // archivé ou créé dans un autre magasin de la société
                    // n'est pas recréé : le refus le dit. La fiche ignorée
                    // est celle que le formulaire modifie, jamais
                    // l'enregistrement d'un formulaire parent : dans la fenêtre « Nouveau
                    // fournisseur » d'une facture d'achat, ignoreRecord
                    // ignorerait le fournisseur de même identifiant que la
                    // facture.
                    ->unique(
                        table: Fournisseur::class,
                        ignorable: fn (?Model $record): ?Fournisseur => $record instanceof Fournisseur ? $record : null,
                        modifyRuleUsing: fn (Unique $rule): Unique => $rule->where('societe_id', CleDuModele::de(app(TenantContext::class)->societe())),
                    )
                    // Acheter à un autre magasin de la même société n'est
                    // pas un achat (voir HorsDeLEntrepriseDuMagasin).
                    ->rule(new HorsDeLEntrepriseDuMagasin('Ce SIRET est celui de votre propre entreprise : un achat entre magasins d\'une même société n\'est pas un achat.'))
                    ->validationMessages([
                        'regex' => 'Le SIRET compte 14 chiffres, sans espace.',
                        'unique' => $siretPris,
                    ]),
                // Saisi avec ses séparateurs s'il le faut : il s'enregistre
                // sans eux (voir NumeroTvaNormalise). Le SIRET étant
                // facultatif, le n° de TVA écarte lui aussi l'entreprise du
                // magasin.
                TextInput::make('numero_tva')
                    ->label('N° TVA intracommunautaire')
                    ->maxLength(20)
                    ->rule(new NumeroTvaAuFormat)
                    ->rule(new HorsDeLEntrepriseDuMagasin('Ce n° de TVA est celui de votre propre entreprise : un achat entre magasins d\'une même société n\'est pas un achat.')),
            ])->columns(2),

            Section::make('Coordonnées')->schema([
                TextInput::make('adresse')->label('Adresse')->maxLength(255)->columnSpanFull(),
                TextInput::make('complement_adresse')->label('Complément d\'adresse')->maxLength(255)->columnSpanFull(),
                TextInput::make('code_postal')->label('Code postal')->maxLength(10),
                TextInput::make('ville')->label('Ville')->maxLength(100),
                TextInput::make('pays')->label('Pays')->maxLength(2)->default('FR'),
                TextInput::make('telephone')->label('Téléphone')->tel()->maxLength(30),
                TextInput::make('email')->label('E-mail')->email()->maxLength(150),
            ])->columns(2),
        ];
    }

    /**
     * Le fournisseur créé depuis la fenêtre « Nouveau fournisseur » d'une
     * facture d'achat, par l'action du domaine, qui relit sous verrou la
     * société, le magasin et son auteur et l'inscrit au journal d'audit
     * (voir CreerUneFicheAction) ; un refus se lit en notification et la
     * fenêtre reste ouverte. Rend son identifiant.
     *
     * @param  array<string, mixed>  $data
     */
    public static function creerUnFournisseur(array $data): int
    {
        return CleDuModele::de(static::executerOuInterrompre(fn (): Fournisseur => app(CreerUneFicheAction::class)->handle(CompteConnecte::exiger(), Fournisseur::class, $data)));
    }

    public static function table(Table $table): Table
    {
        return $table
            ->modifyQueryUsing(fn (Builder $fournisseurs): Builder => self::voitLesAchats() ? self::avecLeDernierAchatIci($fournisseurs) : $fournisseurs)
            ->columns([
                Tables\Columns\TextColumn::make('nom')->rechercheSansAccents()->sortable(),
                Tables\Columns\TextColumn::make('siret')->label('SIRET')->rechercheSansAccents(),
                Tables\Columns\TextColumn::make('ville')->label('Ville'),
                Tables\Columns\TextColumn::make('telephone')->label('Téléphone'),
                Tables\Columns\TextColumn::make('dernier_achat')
                    ->label('Dernier achat ici')
                    ->visible(fn (): bool => self::voitLesAchats())
                    ->state(fn (Fournisseur $record): ?string => self::voitLesAchats() ? self::dernierAchatIci($record) : null)
                    ->placeholder('–'),
            ])
            ->defaultSort('nom')
            ->actions([
                Tables\Actions\ViewAction::make(),
                Tables\Actions\EditAction::make(),
            ]);
    }

    /**
     * Le compte connecté voit-il les factures d'achat du magasin : seul
     * celui-là lit, dans la liste, le jour du dernier achat validé ici (la
     * colonne et ses sous-requêtes) ; un compte qui voit les fournisseurs
     * sans voir les achats (un vendeur, un compte d'un cabinet à qui le
     * client n'accorde pas les achats) n'en lit rien.
     */
    private static function voitLesAchats(): bool
    {
        return CompteConnecte::exiger()->can('viewAny', FactureAchat::class);
    }

    /**
     * Le jour du dernier achat validé dans ce magasin, lu avec la liste
     * seulement (MagasinScope limite les sous-requêtes au magasin actif) :
     * la fiche ouverte pour sa modification n'en porte jamais rien.
     *
     * @param  Builder<Fournisseur>  $fournisseurs
     * @return Builder<Fournisseur>
     */
    private static function avecLeDernierAchatIci(Builder $fournisseurs): Builder
    {
        return $fournisseurs
            ->addSelect([
                'fournisseurs.*',
                'dernier_achat_date_facture' => FactureAchat::query()->selectRaw('max(date_facture)')
                    ->whereColumn('factures_achat.fournisseur_id', 'fournisseurs.id')
                    ->where('statut', StatutFactureAchat::Validee),
                'dernier_achat_valide_le' => FactureAchat::query()->selectRaw('max(date_validation)')
                    ->whereColumn('factures_achat.fournisseur_id', 'fournisseurs.id')
                    ->where('statut', StatutFactureAchat::Validee)
                    ->whereNull('date_facture'),
            ])
            ->withCasts(['dernier_achat_valide_le' => Instant::class]);
    }

    /**
     * Le jour du dernier achat validé de ce fournisseur dans le magasin
     * actif, « JJ/MM/AAAA » : le plus récent de la date de facture du
     * fournisseur et, pour un achat sans date (reçu par l'API), du jour de
     * sa validation dans le calendrier du magasin ; null sans achat validé.
     */
    private static function dernierAchatIci(Fournisseur $fournisseur): ?string
    {
        $jours = [];
        $dateDeFacture = $fournisseur->getAttribute('dernier_achat_date_facture');
        $valideLe = $fournisseur->getAttribute('dernier_achat_valide_le');

        if (is_string($dateDeFacture) && $dateDeFacture !== '') {
            $jours[] = $dateDeFacture;
        }

        if ($valideLe instanceof DateTimeInterface) {
            $jours[] = app(TenantContext::class)->magasin()->calendrier()->jourDe($valideLe);
        }

        return $jours === [] ? null : Calendrier::afficherJour(max($jours), 'd/m/Y');
    }

    public static function infolist(Infolist $infolist): Infolist
    {
        return $infolist->schema([
            ...self::blocsDeLIdentite(),
            InfolistSection::make('Achats dans ce magasin')
                ->visible(fn (): bool => self::voitLesAchats())
                ->schema([
                    TableauEntry::make('achats_dans_ce_magasin')
                        ->hiddenLabel()
                        ->placeholder('Aucun achat de ce fournisseur dans ce magasin.')
                        ->state(fn (Fournisseur $record): array => self::lignesDeLaFiche($record, 'achats'))
                        ->schema(self::colonnesDesDocuments('N° du fournisseur'))
                        ->ligneDeTotal(fn (Fournisseur $record): ?array => self::lire($record)['achats'] === [] ? null : [
                            'numero' => 'Total des achats validés',
                            'ht' => self::euros(self::lire($record)['total_achats_ht']),
                            'ttc' => self::euros(self::lire($record)['total_achats_ttc']),
                        ])
                        ->lignesDInformation(fn (Fournisseur $record): array => self::lire($record)['achats'] === [] ? [] : [['numero' => 'Les brouillons ne comptent pas dans le total.']]),
                ]),
            InfolistSection::make('Avoirs fournisseur dans ce magasin')
                ->visible(fn (): bool => CompteConnecte::exiger()->can('viewAny', AvoirFournisseur::class))
                ->schema([
                    TableauEntry::make('avoirs_dans_ce_magasin')
                        ->hiddenLabel()
                        ->placeholder('Aucun avoir de ce fournisseur dans ce magasin.')
                        ->state(fn (Fournisseur $record): array => self::lignesDeLaFiche($record, 'avoirs'))
                        ->schema(self::colonnesDesDocuments('N° de l\'avoir du fournisseur'))
                        ->ligneDeTotal(fn (Fournisseur $record): ?array => self::lire($record)['avoirs'] === [] ? null : [
                            'numero' => 'Total des avoirs émis',
                            'ht' => self::euros(self::lire($record)['total_avoirs_ht']),
                            'ttc' => self::euros(self::lire($record)['total_avoirs_ttc']),
                        ])
                        ->lignesDInformation(fn (Fournisseur $record): array => self::lire($record)['avoirs'] === [] ? [] : [['numero' => 'Les brouillons ne comptent pas dans le total.']]),
                ]),
        ]);
    }

    /**
     * Les blocs « Identité » et « Coordonnées » d'une fiche en
     * consultation, ceux de la fiche d'un magasin comme ceux de l'espace
     * de la société : « – » en gris pour une valeur vide, le pays par son
     * nom (« France »), jamais par son code.
     *
     * @return list<InfolistSection>
     */
    public static function blocsDeLIdentite(): array
    {
        return [
            InfolistSection::make('Identité')->columns(3)->schema([
                TextEntry::make('nom')->label('Nom')->placeholder('–'),
                TextEntry::make('siret')->label('SIRET')->placeholder('–'),
                TextEntry::make('numero_tva')->label('N° TVA intracommunautaire')->placeholder('–'),
            ]),
            InfolistSection::make('Coordonnées')->columns(3)->schema([
                TextEntry::make('adresse')->label('Adresse')->placeholder('–')->columnSpan(2),
                TextEntry::make('complement_adresse')->label('Complément d\'adresse')->placeholder('–'),
                TextEntry::make('code_postal')->label('Code postal')->placeholder('–'),
                TextEntry::make('ville')->label('Ville')->placeholder('–'),
                TextEntry::make('pays')->label('Pays')->placeholder('–')->formatStateUsing(fn (?string $state): ?string => NomDuPays::de($state)),
                TextEntry::make('telephone')->label('Téléphone')->placeholder('–'),
                TextEntry::make('email')->label('E-mail')->placeholder('–'),
            ]),
        ];
    }

    /**
     * Les colonnes d'un tableau de documents de la fiche (achats ou avoirs).
     *
     * @return list<TextEntry>
     */
    private static function colonnesDesDocuments(string $libelleDuNumeroDuFournisseur): array
    {
        return [
            TextEntry::make('numero')
                ->label('N°')
                ->url(fn (TextEntry $composant): ?string => self::valeurDeLaLigne($composant, 'url'))
                ->color(fn (TextEntry $composant): ?string => self::valeurDeLaLigne($composant, 'url') !== null ? 'primary' : (self::ligneGrise($composant) ? 'gray' : null)),
            TextEntry::make('numero_fournisseur')->label($libelleDuNumeroDuFournisseur)->placeholder('–')->color(fn (TextEntry $composant): ?string => self::ligneGrise($composant) ? 'gray' : null),
            TextEntry::make('date')->label('Date')->color(fn (TextEntry $composant): ?string => self::ligneGrise($composant) ? 'gray' : null),
            TextEntry::make('statut')->label('État')->badge(),
            TextEntry::make('ht')->label('Total HT')->alignEnd()->color(fn (TextEntry $composant): ?string => self::ligneGrise($composant) ? 'gray' : null),
            TextEntry::make('ttc')->label('Total TTC')->alignEnd()->color(fn (TextEntry $composant): ?string => self::ligneGrise($composant) ? 'gray' : null),
        ];
    }

    /**
     * Les lignes d'un tableau de la fiche : le numéro en lien vers la fiche
     * du document pour qui peut la voir, « Brouillon » pour un brouillon
     * sans numéro, les montants écrits en euros ; un brouillon est une ligne
     * grise.
     *
     * @param  'achats'|'avoirs'  $sorte
     * @return list<array{numero: string, url: string|null, numero_fournisseur: string|null, date: string, statut: StatutFactureAchat|StatutAvoirFournisseur, ht: string, ttc: string, gris: bool}>
     */
    private static function lignesDeLaFiche(Fournisseur $fournisseur, string $sorte): array
    {
        $lignes = [];

        foreach (self::lire($fournisseur)[$sorte] as $ligne) {
            $numero = $ligne['numero'];
            $brouillon = $ligne['statut'] === StatutFactureAchat::Brouillon || $ligne['statut'] === StatutAvoirFournisseur::Brouillon;
            $lignes[] = [
                'numero' => $numero ?? 'Brouillon',
                'url' => $numero === null ? null : FicheDUnDocument::adresse($ligne['document']),
                'numero_fournisseur' => $ligne['numero_fournisseur'],
                'date' => Calendrier::afficherJour($ligne['jour'], 'd/m/Y'),
                'statut' => $ligne['statut'],
                'ht' => self::euros($ligne['ht']),
                'ttc' => self::euros($ligne['ttc']),
                'gris' => $brouillon,
            ];
        }

        return $lignes;
    }

    /**
     * Les achats et les avoirs de la fiche dans le magasin actif, lus une
     * fois par fiche (voir AchatsChezUnFournisseur::dansLeMagasin()).
     *
     * @return array{achats: list<array{document: FactureAchat, numero: string|null, numero_fournisseur: string|null, jour: string, statut: StatutFactureAchat, ht: int, ttc: int}>, avoirs: list<array{document: AvoirFournisseur, numero: string|null, numero_fournisseur: string|null, jour: string, statut: StatutAvoirFournisseur, ht: int, ttc: int}>, total_achats_ht: int, total_achats_ttc: int, total_avoirs_ht: int, total_avoirs_ttc: int}
     */
    private static function lire(Fournisseur $fournisseur): array
    {
        self::$achatsLus ??= new WeakMap;

        return self::$achatsLus[$fournisseur] ??= app(AchatsChezUnFournisseur::class)->dansLeMagasin($fournisseur);
    }

    private static function valeurDeLaLigne(TextEntry $composant, string $cle): ?string
    {
        $valeur = ValeursLues::tableau($composant->getContainer()->getState())[$cle] ?? null;

        return is_string($valeur) ? $valeur : null;
    }

    private static function ligneGrise(TextEntry $composant): bool
    {
        return (ValeursLues::tableau($composant->getContainer()->getState())['gris'] ?? false) === true;
    }

    private static function euros(int $centimes): string
    {
        return app(CalculateurLigne::class)->enEuros($centimes);
    }

    public static function getPages(): array
    {
        return [
            'index' => Pages\ListFournisseurs::route('/'),
            'create' => Pages\CreateFournisseur::route('/create'),
            'view' => Pages\ViewFournisseur::route('/{record}'),
            'edit' => Pages\EditFournisseur::route('/{record}/edit'),
        ];
    }
}
