<?php

use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Authorization\AutorisationsSociete;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Facturation\Services\CalculateurLigne;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource;
use Illuminate\Support\Facades\DB;
use Tests\Browser\Support\ContrasteDesPages;
use Tests\Browser\Support\Navigation;
use Tests\Browser\Support\SocieteDeTest;

/*
 * Les fournisseurs de la société dans le navigateur (lot FOURNISSEURS-SOCIETE,
 * images I1 à I5 acceptées par l'éditeur) : la liste et la fiche d'un
 * magasin, la fenêtre « Nouveau fournisseur » de la facture d'achat, la page
 * « Fournisseurs » de l'espace de la société (liste, tri par nom, fenêtre de
 * création, filtre « Archivés », archivage, restauration, modification, y
 * compris celle d'une fiche archivée, qui reste archivée) et sa fiche (achats
 * par magasin, phrase grise, lien vers le magasin). Chaque écran se lit en
 * clair et en sombre.
 *
 * Aucun geste de ces écrans ne change seulement l'affichage de données déjà
 * présentes dans la page : la recherche, le tri, le filtre, l'ouverture d'une
 * fenêtre, l'archivage, la restauration et chaque enregistrement appellent
 * le serveur, qui relit ou écrit la base.
 *
 * Dans la société de test (voir TestCaseDuNavigateur::remplirLeMagasin()), la
 * Boutique du Port a un fournisseur, « Grossiste du Nord », avec un achat
 * validé et un brouillon ; chaque test ajoute ce qu'il lui faut dans la
 * Boutique de la Gare.
 */

/**
 * Le fournisseur de la société de test, créé dans la Boutique du Port.
 */
function fournisseursDuNord(SocieteDeTest $societe): Fournisseur
{
    return app(TenantContext::class)->runAs($societe->magasin, fn (): Fournisseur => Fournisseur::query()->where('nom', 'Grossiste du Nord')->sole());
}

/**
 * L'achat validé de la société de test chez le Grossiste du Nord.
 */
function fournisseursAchatValideDuNord(SocieteDeTest $societe): FactureAchat
{
    return app(TenantContext::class)->runAs($societe->magasin, fn (): FactureAchat => FactureAchat::query()->where('statut', StatutFactureAchat::Validee)->orderBy('id')->firstOrFail());
}

/**
 * Le fournisseur de ce nom, lu dans la société du magasin donné.
 */
function fournisseursLu(SocieteDeTest $societe, string $nom): ?Fournisseur
{
    return app(TenantContext::class)->runAsSociete($societe->societe, fn (): ?Fournisseur => Fournisseur::withTrashed()->where('nom', $nom)->first());
}

/**
 * Le sélecteur de la ligne de ce fournisseur dans une liste.
 */
function fournisseursLigne(string $nom): string
{
    return '.fi-ta-row:has(.fi-ta-text-item-label:text-is('.Navigation::texte($nom).'))';
}

/**
 * Le sélecteur de l'action de ce libellé dans la ligne de ce fournisseur.
 */
function fournisseursActionDeLaLigne(string $nom, string $libelle): string
{
    return fournisseursLigne($nom).' .fi-ta-actions :text-is('.Navigation::texte($libelle).')';
}

/**
 * Cherche ce texte dans le tableau de la page : la recherche attend que la
 * frappe s'arrête, puis appelle le serveur.
 */
function fournisseursChercher(Navigation $onglet, string $texte): Navigation
{
    return $onglet->gesteQuiAppelleLeServeur(fn () => $onglet->element('.fi-ta-search-field input')->fill($texte), 'la recherche de « '.$texte.' »');
}

/**
 * Choisit cette option du filtre « Archivés » de la liste, puis referme le
 * menu des filtres.
 */
function fournisseursFiltrer(Navigation $onglet, string $option): Navigation
{
    $onglet->cliquer('.fi-ta-filters-dropdown .fi-dropdown-trigger');
    $onglet->gesteQuiAppelleLeServeur(fn () => $onglet->element('[id="tableFilters.trashed.value"]')->selectOption($option), 'le choix de « '.$option.' » dans le filtre « Archivés »');

    return $onglet->cliquer('.fi-ta-filters-dropdown .fi-dropdown-trigger');
}

/**
 * Le texte de la page se lit dans les deux modes : aucun texte sous le
 * seuil AA, en sombre puis en clair, que la page laisse en clair.
 */
function fournisseursSeLitEnClairEtEnSombre(Navigation $onglet): void
{
    $contraste = new ContrasteDesPages($onglet);
    $defauts = ['sombre' => $contraste->defautsDeLaPage('sombre'), 'clair' => $contraste->defautsDeLaPage('clair')];

    expect($defauts)->toBe(['sombre' => [], 'clair' => []]);
}

/**
 * Le sélecteur d'un lien visible de ce nom exact, comme le lit un lecteur
 * d'écran : « :text-is() » de Playwright ne retient que l'élément qui porte
 * lui-même le texte, jamais le lien ou le bouton de Filament dont
 * l'étiquette est dans un élément enfant.
 */
function fournisseursLien(string $nom): string
{
    return 'internal:role=link[name='.Navigation::texte($nom).'s]';
}

/**
 * Le nombre d'éléments de la page qui répondent à ce sélecteur.
 */
function fournisseursCompte(Navigation $onglet, string $selecteur): int
{
    return $onglet->element($selecteur)->count();
}

/**
 * Les noms des fournisseurs de la liste, dans l'ordre où la page les montre.
 *
 * @return list<string>
 */
function fournisseursNomsDeLaListe(Navigation $onglet): array
{
    $noms = $onglet->page()->evaluate('() => [...document.querySelectorAll(".fi-ta-row .fi-ta-cell:first-child .fi-ta-text-item-label")].map((nom) => nom.innerText.trim())');

    return is_array($noms) ? array_values(array_map(strval(...), $noms)) : [];
}

/**
 * Clique sur l'en-tête « Nom » de la liste, qui trie par nom ; le tri est
 * fait par le serveur.
 */
function fournisseursTrierParNom(Navigation $onglet): Navigation
{
    return $onglet->gesteQuiAppelleLeServeur(fn () => $onglet->element('.fi-ta-header-cell [role="button"][aria-label="Nom"]')->click(), 'le tri par nom');
}

/**
 * Le sens du tri de la colonne « Nom » : celui que l'en-tête annonce
 * (« ascending » ou « descending »), ou null quand aucun tri n'est choisi.
 */
function fournisseursSensDuTri(Navigation $onglet): ?string
{
    $sens = $onglet->page()->evaluate('() => document.querySelector(".fi-ta-header-cell[aria-sort]")?.getAttribute("aria-sort") ?? null');

    return is_string($sens) ? $sens : null;
}

/**
 * Le sélecteur du bouton « + » du champ « Fournisseur » d'une facture
 * d'achat, qui ouvre la fenêtre « Nouveau fournisseur ».
 */
const FOURNISSEURS_BOUTON_NOUVEAU = '.fi-fo-field-wrp:has([id="data.fournisseur_id"]) >> internal:role=button[name="Créer"s]';

test('le responsable cherche un fournisseur, ouvre sa fiche, suit le numéro d’un achat et revient, puis modifie la fiche depuis sa liste et depuis la fiche', function () {
    $societe = $this->societeComplete();
    $nord = fournisseursDuNord($societe);
    $achat = fournisseursAchatValideDuNord($societe);
    $this->fournisseurCreeDans($societe->autreMagasin, ['nom' => 'Crème de la Gare', 'siret' => '12121212000012']);
    $this->achatChez($societe->autreMagasin, $nord, '77.00', '2026-02-01');
    $magasin = '/app/'.$societe->magasin->uuid;
    $euros = fn (int $centimes): string => app(CalculateurLigne::class)->enEuros($centimes);

    $onglet = $this->seConnecter($societe->responsable)->aller($magasin.'/fournisseurs')
        ->voir('Grossiste du Nord')
        ->voir('Crème de la Gare');
    fournisseursSeLitEnClairEtEnSombre($onglet);

    fournisseursChercher($onglet, 'CREME')->voir('Crème de la Gare')->nePasVoir('Grossiste du Nord');
    fournisseursChercher($onglet, '');
    $onglet->voir('Grossiste du Nord');

    $onglet->cliquer(fournisseursLigne('Grossiste du Nord').' .fi-ta-text-item-label:text-is("Grossiste du Nord")')
        ->attendreLaPage('/fournisseurs/'.$nord->id.'$')
        ->voir('Achats dans ce magasin')
        ->voir((string) $achat->numero)
        ->nePasVoir('Boutique de la Gare')
        ->nePasVoir('Créée le')
        ->nePasVoir($euros(7700));
    fournisseursSeLitEnClairEtEnSombre($onglet);

    $onglet->cliquerSurLeLien((string) $achat->numero)->attendreLaPage('/facture-achats/'.$achat->id.'$');
    $onglet->aller($magasin.'/fournisseurs/'.$nord->id)->voir('Achats dans ce magasin');

    $onglet->cliquerSurLeLien('Modifier')->attendreLaPage('/fournisseurs/'.$nord->id.'/edit$')
        ->remplir('Ville', 'Lille')
        ->soumettre('Sauvegarder')
        ->attendreLaPage('/fournisseurs$')
        ->voir('Lille');
    expect(fournisseursLu($societe, 'Grossiste du Nord')->ville)->toBe('Lille');

    $onglet->cliquer(fournisseursActionDeLaLigne('Grossiste du Nord', 'Voir'))->attendreLaPage('/fournisseurs/'.$nord->id.'$')->voir('Lille');
    $onglet->aller($magasin.'/fournisseurs');
    $onglet->cliquer(fournisseursActionDeLaLigne('Grossiste du Nord', 'Modifier'))->attendreLaPage('/fournisseurs/'.$nord->id.'/edit$')
        ->remplir('Ville', 'Roubaix')
        ->soumettre('Sauvegarder')
        ->attendreLaPage('/fournisseurs$')
        ->voir('Roubaix');
    expect(fournisseursLu($societe, 'Grossiste du Nord')->ville)->toBe('Roubaix');
});

test('un magasin n’archive ni ne restaure un fournisseur, et sa fiche ne dit rien des autres magasins', function () {
    $societe = $this->societeComplete();
    $nord = fournisseursDuNord($societe);
    $this->achatChez($societe->autreMagasin, $nord, '77.00', '2026-02-01');

    $onglet = $this->seConnecter($societe->responsable)->aller('/app/'.$societe->magasin->uuid.'/fournisseurs')->voir('Grossiste du Nord');

    expect(fournisseursCompte($onglet, '.fi-ta-filters-dropdown .fi-dropdown-trigger'))->toBe(0)
        ->and(fournisseursCompte($onglet, fournisseursActionDeLaLigne('Grossiste du Nord', 'Archiver')))->toBe(0)
        ->and(fournisseursCompte($onglet, fournisseursActionDeLaLigne('Grossiste du Nord', 'Restaurer')))->toBe(0);

    $onglet->aller('/app/'.$societe->magasin->uuid.'/fournisseurs/'.$nord->id)->voir('Achats dans ce magasin');

    expect(fournisseursCompte($onglet, Navigation::bouton('Archiver')))->toBe(0)
        ->and(fournisseursCompte($onglet, Navigation::bouton('Restaurer')))->toBe(0);
    $onglet->nePasVoir('Boutique de la Gare')->nePasVoir('Créée le')->nePasVoir('dernière modification');
});

test('le responsable enregistre sans rien changer la fiche d’un fournisseur écrite dans l’autre boutique, et rien ne s’écrit : ni son nom, ni sa boutique, ni la date, ni le journal d’audit', function () {
    $societe = $this->societeComplete();
    $hugo = $this->membre($societe->autreMagasin, RoleMagasin::Responsable, null, ['name' => 'Hugo Martin']);
    $gare = $this->fournisseurCreePar($hugo, $societe->autreMagasin, ['nom' => 'Papier de la Gare', 'telephone' => '03 20 00 00 00', 'pays' => 'FR']);
    $modificationsAuJournal = fn (): int => DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $gare->id)->count();

    $onglet = $this->seConnecter($societe->responsable)->aller('/app/'.$societe->magasin->uuid.'/fournisseurs/'.$gare->id.'/edit')
        ->voir('Papier de la Gare')
        ->nePasVoir('Hugo Martin')
        ->nePasVoir('Boutique de la Gare');
    $avant = $this->instantaneDesTables('fournisseurs');

    $onglet->soumettre('Sauvegarder')->attendreLaPage('/fournisseurs$')->voir('Papier de la Gare');

    $relue = fournisseursLu($societe, 'Papier de la Gare');
    expect($this->instantaneDesTables('fournisseurs'))->toBe($avant)
        ->and($modificationsAuJournal())->toBe(0)
        ->and([$relue?->modifie_par, $relue?->modifie_par_nom, $relue?->modifie_dans_magasin_id])->toBe([$hugo->id, 'Hugo Martin', $societe->autreMagasin->id]);
});

test('le responsable crée un fournisseur depuis la facture d’achat, dans la fenêtre « Nouveau fournisseur », qui reste ouverte devant un SIRET déjà pris', function () {
    $societe = $this->societeComplete();
    $this->fournisseurCreeDans($societe->autreMagasin, ['nom' => 'Déjà là', 'siret' => '12121212000012']);

    $onglet = $this->seConnecter($societe->responsable)->aller('/app/'.$societe->magasin->uuid.'/facture-achats/create')
        ->cliquer(FOURNISSEURS_BOUTON_NOUVEAU)
        ->voir('Nouveau fournisseur');
    expect($onglet->fenetreOuverte())->toBeTrue();
    fournisseursSeLitEnClairEtEnSombre($onglet);

    $onglet->fermerLaFenetre();
    expect($onglet->fenetreOuverte())->toBeFalse();

    $onglet->cliquer(FOURNISSEURS_BOUTON_NOUVEAU)
        ->remplir('Nom', 'Papeterie du Rhône')
        ->remplir('SIRET', '12121212000012')
        ->soumettre('Créer')
        ->voir(DoublonDUneFiche::SIRET_PRIS);
    expect($onglet->fenetreOuverte())->toBeTrue()
        ->and(fournisseursLu($societe, 'Papeterie du Rhône'))->toBeNull();
    fournisseursSeLitEnClairEtEnSombre($onglet);

    $onglet->remplir('SIRET', '73282932000074')->soumettre('Créer')
        ->attendreQue('document.querySelector(".fi-modal.fi-modal-open") === null', 'la fenêtre « Nouveau fournisseur » reste ouverte')
        ->voir('Papeterie du Rhône');

    $cree = fournisseursLu($societe, 'Papeterie du Rhône');
    expect($cree)->not->toBeNull()
        ->and([$cree->siret, $cree->cree_dans_magasin_id, $cree->societe_id])->toBe(['73282932000074', $societe->magasin->id, $societe->societe->id]);
});

test('un compte qui n’a pas le droit de créer un fournisseur n’a pas le bouton « + » de la facture d’achat', function () {
    $societe = $this->societeComplete();
    $vendeur = $this->membre($societe->magasin, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_ACHAT_VIEW, PermissionRegistry::FACTURE_ACHAT_CREER, PermissionRegistry::FOURNISSEUR_VIEW], ['name' => 'Léa Marchand']);

    $onglet = $this->seConnecter($vendeur)->aller('/app/'.$societe->magasin->uuid.'/facture-achats/create')->voir('Fournisseur');

    expect(fournisseursCompte($onglet, FOURNISSEURS_BOUTON_NOUVEAU))->toBe(0);
});

test('le propriétaire crée, cherche, modifie, archive et restaure un fournisseur depuis la page « Fournisseurs » de l’espace de la société', function () {
    $societe = $this->societeComplete();
    $this->fournisseurCreeDans($societe->autreMagasin, ['nom' => 'Papier de la Gare', 'siret' => '12121212000012']);
    $espace = '/societe/'.$societe->societe->uuid;

    $onglet = $this->seConnecter($societe->proprietaire, panneau: 'societe')->aller($espace.'/fournisseurs')
        ->voir('Une fiche sert à tous les magasins de la société ; seule cette page archive et restaure.')
        ->voir('Grossiste du Nord')
        ->voir('Boutique du Port')
        ->voir('Papier de la Gare')
        ->voir('Boutique de la Gare');
    fournisseursSeLitEnClairEtEnSombre($onglet);

    $onglet->cliquerSur('Nouveau fournisseur')->voir('Identité');
    expect($onglet->fenetreOuverte())->toBeTrue();
    fournisseursSeLitEnClairEtEnSombre($onglet);
    $onglet->fermerLaFenetre();
    expect($onglet->fenetreOuverte())->toBeFalse()
        ->and(fournisseursLu($societe, 'Grossiste de la société'))->toBeNull();

    $onglet->cliquerSur('Nouveau fournisseur')
        ->remplir('Nom', 'Grossiste de la société')
        ->remplir('SIRET', '73282932000074')
        ->soumettre('Créer')
        ->voir('Fournisseur créé.')
        ->voir('La société')
        ->fermerLesAvis();
    $cree = fournisseursLu($societe, 'Grossiste de la société');
    expect($cree)->not->toBeNull()
        ->and([$cree->cree_dans_magasin_id, $cree->cree_par])->toBe([null, $societe->proprietaire->id]);

    $onglet->cliquerSur('Nouveau fournisseur')
        ->remplir('Nom', 'Doublon')
        ->remplir('SIRET', '12121212000012')
        ->soumettre('Créer')
        ->voir(FournisseurDeLaSocieteResource::SIRET_PRIS);
    expect($onglet->fenetreOuverte())->toBeTrue()
        ->and(fournisseursLu($societe, 'Doublon'))->toBeNull();
    $onglet->fermerLaFenetre()->fermerLesAvis();

    fournisseursChercher($onglet, 'SOCIETE')->voir('Grossiste de la société')->nePasVoir('Grossiste du Nord');
    fournisseursChercher($onglet, '');

    $onglet->cliquer(fournisseursActionDeLaLigne('Grossiste de la société', 'Modifier'))->attendreLaPage('/fournisseurs/'.$cree->id.'/modifier$')
        ->voir('Modifier Grossiste de la société')
        ->remplir('Ville', 'Lyon')
        ->soumettre('Sauvegarder')
        ->attendreLaPage('/fournisseurs$')
        ->voir('Lyon');
    expect(fournisseursLu($societe, 'Grossiste de la société')->ville)->toBe('Lyon');

    $onglet->cliquer(fournisseursActionDeLaLigne('Grossiste de la société', 'Voir'))->attendreLaPage('/fournisseurs/'.$cree->id.'$')->voir('Lyon');
    $onglet->aller($espace.'/fournisseurs');

    $onglet->cliquer(fournisseursActionDeLaLigne('Grossiste de la société', 'Archiver'))->voir('Archiver ce fournisseur ?');
    fournisseursSeLitEnClairEtEnSombre($onglet);
    $onglet->fermerLaFenetre();
    expect(fournisseursLu($societe, 'Grossiste de la société')->trashed())->toBeFalse();

    $onglet->cliquer(fournisseursActionDeLaLigne('Grossiste de la société', 'Archiver'))
        ->cliquerSur('Archiver')
        ->voir('Fournisseur archivé.')
        ->fermerLesAvis()
        ->nePasVoir('Grossiste de la société');
    expect(fournisseursLu($societe, 'Grossiste de la société')->trashed())->toBeTrue();

    fournisseursFiltrer($onglet, 'Seulement les archivés')->voir('Grossiste de la société')->voir('Archivé')->nePasVoir('Grossiste du Nord');
    expect(fournisseursCompte($onglet, fournisseursActionDeLaLigne('Grossiste de la société', 'Voir')))->toBe(1)
        ->and(fournisseursCompte($onglet, fournisseursActionDeLaLigne('Grossiste de la société', 'Modifier')))->toBe(1)
        ->and(fournisseursCompte($onglet, fournisseursActionDeLaLigne('Grossiste de la société', 'Restaurer')))->toBe(1)
        ->and(fournisseursCompte($onglet, fournisseursActionDeLaLigne('Grossiste de la société', 'Archiver')))->toBe(0);
    fournisseursSeLitEnClairEtEnSombre($onglet);

    $onglet->cliquer(fournisseursActionDeLaLigne('Grossiste de la société', 'Modifier'))->attendreLaPage('/fournisseurs/'.$cree->id.'/modifier$')
        ->voir('Modifier Grossiste de la société')
        ->remplir('Ville', 'Nantes');
    fournisseursSeLitEnClairEtEnSombre($onglet);
    $onglet->soumettre('Sauvegarder')->attendreLaPage('/fournisseurs$');
    $archivee = fournisseursLu($societe, 'Grossiste de la société');
    expect([$archivee->ville, $archivee->trashed()])->toBe(['Nantes', true]);

    fournisseursFiltrer($onglet, 'Seulement les archivés')->voir('Grossiste de la société')->voir('Nantes')->voir('Archivé');

    $onglet->cliquer(fournisseursActionDeLaLigne('Grossiste de la société', 'Restaurer'))
        ->voir('Fournisseur restauré.')
        ->fermerLesAvis();
    expect(fournisseursLu($societe, 'Grossiste de la société')->trashed())->toBeFalse();

    fournisseursFiltrer($onglet, 'Avec les archivés')->voir('Grossiste de la société')->voir('Grossiste du Nord');
});

test('le propriétaire lit la fiche d’un fournisseur de la société, ses achats par magasin et ses totaux, suit le lien d’un magasin, puis la modifie, l’archive et la restaure', function () {
    $societe = $this->societeComplete();
    $nord = fournisseursDuNord($societe);
    $this->achatChez($societe->autreMagasin, $nord, '77.00', '2026-02-01');
    $espace = '/societe/'.$societe->societe->uuid;
    $euros = fn (int $centimes): string => app(CalculateurLigne::class)->enEuros($centimes);

    $onglet = $this->seConnecter($societe->proprietaire, panneau: 'societe')->aller($espace.'/fournisseurs');
    $onglet->cliquer(fournisseursLigne('Grossiste du Nord').' .fi-ta-text-item-label:text-is("Grossiste du Nord")')
        ->attendreLaPage($espace.'/fournisseurs/'.$nord->id.'$')
        ->voir('Grossiste du Nord')
        ->voir('Créée le 09/03/2026 dans le magasin Boutique du Port')
        ->voir('Achats par magasin')
        ->voir('Boutique du Port')
        ->voir('Boutique de la Gare')
        ->voir('Total')
        ->voir($euros(7700))
        ->voir('Seuls les achats validés et les avoirs émis comptent ; les brouillons ne comptent pas.');
    fournisseursSeLitEnClairEtEnSombre($onglet);

    $onglet->cliquerSurLeLien('Boutique de la Gare')
        ->attendreLaPage('/app/'.$societe->autreMagasin->uuid.'/fournisseurs/'.$nord->id.'$')
        ->voir('Achats dans ce magasin')
        ->voir($euros(7700));

    $onglet->aller($espace.'/fournisseurs/'.$nord->id)
        ->cliquerSurLeLien('Modifier')
        ->attendreLaPage($espace.'/fournisseurs/'.$nord->id.'/modifier$')
        ->remplir('Ville', 'Arras')
        ->soumettre('Sauvegarder')
        ->attendreLaPage($espace.'/fournisseurs$');
    expect(fournisseursLu($societe, 'Grossiste du Nord')->ville)->toBe('Arras');

    $onglet->aller($espace.'/fournisseurs/'.$nord->id)
        ->cliquerSur('Archiver')
        ->voir('Archiver ce fournisseur ?')
        ->cliquerSur('Archiver')
        ->attendreLaPage($espace.'/fournisseurs$')
        ->nePasVoir('Grossiste du Nord');
    expect(fournisseursLu($societe, 'Grossiste du Nord')->trashed())->toBeTrue();

    $onglet->aller($espace.'/fournisseurs/'.$nord->id)->voir('Boutique de la Gare');
    expect(fournisseursCompte($onglet, fournisseursLien('Boutique de la Gare')))->toBe(0)
        ->and(fournisseursCompte($onglet, Navigation::bouton('Modifier')) + fournisseursCompte($onglet, fournisseursLien('Modifier')))->toBe(1)
        ->and(fournisseursCompte($onglet, Navigation::bouton('Archiver')))->toBe(0)
        ->and(fournisseursCompte($onglet, Navigation::bouton('Restaurer')))->toBe(1);
    fournisseursSeLitEnClairEtEnSombre($onglet);

    $onglet->cliquerSurLeLien('Modifier')
        ->attendreLaPage($espace.'/fournisseurs/'.$nord->id.'/modifier$')
        ->remplir('Ville', 'Douai')
        ->soumettre('Sauvegarder')
        ->attendreLaPage($espace.'/fournisseurs$');
    $archive = fournisseursLu($societe, 'Grossiste du Nord');
    expect([$archive->ville, $archive->trashed()])->toBe(['Douai', true]);

    $onglet->aller($espace.'/fournisseurs/'.$nord->id)->voir('Douai');
    $onglet->cliquerSur('Restaurer')->voir('Fournisseur restauré.')->fermerLesAvis();
    expect(fournisseursLu($societe, 'Grossiste du Nord')->trashed())->toBeFalse()
        ->and(fournisseursCompte($onglet, Navigation::bouton('Archiver')))->toBe(1);
});

test('l’administrateur coché « Gérer les fournisseurs de la société » d’une seule boutique ne voit ni le nom ni les chiffres de l’autre, et son menu ne montre que « Fournisseurs »', function () {
    $societe = $this->societeComplete();
    $nord = fournisseursDuNord($societe);
    $this->fournisseurCreeDans($societe->autreMagasin, ['nom' => 'Papier de la Gare']);
    $this->achatChez($societe->autreMagasin, $nord, '77.00', '2026-02-01');
    $administrateur = $this->administrateur($societe->magasin, [$societe->magasin->id], [AutorisationsSociete::FOURNISSEURS_GERER], nom: 'Lucie Moreau');
    $espace = '/societe/'.$societe->societe->uuid;
    $euros = fn (int $centimes): string => app(CalculateurLigne::class)->enEuros($centimes);

    $onglet = $this->seConnecter($administrateur, panneau: 'societe');

    expect(fournisseursCompte($onglet, '.fi-sidebar a[href$="/fournisseurs"]'))->toBe(1)
        ->and(fournisseursCompte($onglet, '.fi-sidebar a[href*="journal-audit"]'))->toBe(0)
        ->and(fournisseursCompte($onglet, '.fi-sidebar a[href*="cabinet-comptable"]'))->toBe(0);
    $onglet->nePasVoir('Journal d\'audit')->nePasVoir('Cabinet comptable');

    $onglet->cliquer('.fi-sidebar a[href$="/fournisseurs"]')->attendreLaPage($espace.'/fournisseurs$')
        ->voir('Grossiste du Nord')
        ->voir('Papier de la Gare')
        ->voir('Boutique du Port')
        ->nePasVoir('Boutique de la Gare');
    fournisseursSeLitEnClairEtEnSombre($onglet);

    $onglet->cliquer(fournisseursLigne('Grossiste du Nord').' .fi-ta-text-item-label:text-is("Grossiste du Nord")')
        ->attendreLaPage($espace.'/fournisseurs/'.$nord->id.'$')
        ->voir('Créée le 09/03/2026 dans le magasin Boutique du Port')
        ->voir('Boutique du Port')
        ->nePasVoir('Boutique de la Gare')
        ->nePasVoir($euros(7700));

    $autre = fournisseursLu($societe, 'Papier de la Gare');
    $onglet->aller($espace.'/fournisseurs/'.$autre->id)
        ->voir('Papier de la Gare')
        ->nePasVoir('Créée le')
        ->nePasVoir('ernière modification')
        ->nePasVoir('10/03/2026')
        ->nePasVoir('Boutique de la Gare')
        ->nePasVoir('dans le magasin');
    fournisseursSeLitEnClairEtEnSombre($onglet);
});

test('un administrateur sans la case « Gérer les fournisseurs de la société » n’a ni l’entrée du menu ni la page', function () {
    $societe = $this->societeComplete();
    $administrateur = $this->administrateur($societe->magasin, null, [], nom: 'Hugo Blanc');
    $espace = '/societe/'.$societe->societe->uuid;

    $onglet = $this->seConnecter($administrateur, panneau: 'societe');

    expect(fournisseursCompte($onglet, '.fi-sidebar a[href$="/fournisseurs"]'))->toBe(0);

    $this->tolerer(403, '/fournisseurs');
    $onglet->aller($espace.'/fournisseurs')->voir('403');
});

test('la case « Gérer les fournisseurs de la société » est proposée, jamais cochée d’avance, à qui crée un administrateur', function () {
    $societe = $this->societeComplete();
    $libelle = AutorisationsSociete::libelles()[AutorisationsSociete::FOURNISSEURS_GERER];

    $onglet = $this->seConnecter($societe->proprietaire, panneau: 'societe')->aller('/societe/'.$societe->societe->uuid.'/comptes')
        ->cliquerSur('Créer un administrateur')
        ->voir($libelle);

    expect($onglet->element(Navigation::FENETRE.' input[type=checkbox][value="'.AutorisationsSociete::FOURNISSEURS_GERER.'"]')->isChecked())->toBeFalse();
    fournisseursSeLitEnClairEtEnSombre($onglet);
    $onglet->fermerLaFenetre();
});

test('le tri par nom de la liste des fournisseurs de l’espace de la société : croissant, décroissant, puis retour à l’ordre par défaut', function () {
    $societe = $this->societeComplete();
    $this->fournisseurCreeDans($societe->autreMagasin, ['nom' => 'Papier de la Gare', 'siret' => '12121212000012']);
    $this->fournisseurCreeDans($societe->autreMagasin, ['nom' => 'Crème de la Gare', 'siret' => '73282932000074']);

    $onglet = $this->seConnecter($societe->proprietaire, panneau: 'societe')->aller('/societe/'.$societe->societe->uuid.'/fournisseurs')->voir('Papier de la Gare');

    expect(fournisseursNomsDeLaListe($onglet))->toBe(['Crème de la Gare', 'Grossiste du Nord', 'Papier de la Gare'])
        ->and(fournisseursSensDuTri($onglet))->toBeNull();

    fournisseursTrierParNom($onglet);
    expect(fournisseursSensDuTri($onglet))->toBe('ascending')
        ->and(fournisseursNomsDeLaListe($onglet))->toBe(['Crème de la Gare', 'Grossiste du Nord', 'Papier de la Gare']);

    fournisseursTrierParNom($onglet);
    expect(fournisseursSensDuTri($onglet))->toBe('descending')
        ->and(fournisseursNomsDeLaListe($onglet))->toBe(['Papier de la Gare', 'Grossiste du Nord', 'Crème de la Gare']);
    fournisseursSeLitEnClairEtEnSombre($onglet);

    fournisseursTrierParNom($onglet);
    expect(fournisseursSensDuTri($onglet))->toBeNull()
        ->and(fournisseursNomsDeLaListe($onglet))->toBe(['Crème de la Gare', 'Grossiste du Nord', 'Papier de la Gare']);

});

test('le tri par nom de la liste des fournisseurs d’un magasin : croissant, puis décroissant', function () {
    $societe = $this->societeComplete();
    $this->fournisseurCreeDans($societe->autreMagasin, ['nom' => 'Papier de la Gare', 'siret' => '12121212000012']);
    $this->fournisseurCreeDans($societe->autreMagasin, ['nom' => 'Crème de la Gare', 'siret' => '73282932000074']);

    $onglet = $this->seConnecter($societe->responsable)->aller('/app/'.$societe->magasin->uuid.'/fournisseurs')->voir('Grossiste du Nord');

    expect(fournisseursNomsDeLaListe($onglet))->toBe(['Crème de la Gare', 'Grossiste du Nord', 'Papier de la Gare']);

    fournisseursTrierParNom($onglet);
    expect(fournisseursSensDuTri($onglet))->toBe('ascending')
        ->and(fournisseursNomsDeLaListe($onglet))->toBe(['Crème de la Gare', 'Grossiste du Nord', 'Papier de la Gare']);

    fournisseursTrierParNom($onglet);
    expect(fournisseursSensDuTri($onglet))->toBe('descending')
        ->and(fournisseursNomsDeLaListe($onglet))->toBe(['Papier de la Gare', 'Grossiste du Nord', 'Crème de la Gare']);
    fournisseursSeLitEnClairEtEnSombre($onglet);
});
