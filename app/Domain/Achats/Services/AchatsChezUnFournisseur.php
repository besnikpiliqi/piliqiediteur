<?php

namespace App\Domain\Achats\Services;

use App\Domain\Achats\Enums\StatutAvoirFournisseur;
use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\AvoirFournisseur;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Calendrier\Calendrier;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Services\CalculateurLigne;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Scopes\MagasinScope;
use App\Domain\Tenancy\Scopes\SocieteScope;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use App\Domain\Tenancy\Support\ValeurRequise;
use App\Models\User;
use Illuminate\Database\Eloquent\Collection;

/**
 * Les achats et les avoirs fournisseur d'un fournisseur de la société, lus
 * pour les deux fiches du fournisseur :
 * - dansLeMagasin() : la fiche dans un magasin (voir ViewFournisseur), qui
 *   ne lit que le magasin actif (MagasinScope) : rien n'y dit qu'un autre
 *   magasin achète chez ce fournisseur ;
 * - parMagasin() : la fiche dans l'espace de la société (voir
 *   VoirFournisseurDeLaSociete), un total par magasin de la portée de la
 *   personne connectée (tous les magasins de la société pour le
 *   propriétaire, ceux de sa sélection pour un administrateur : jamais le
 *   nom, le nombre ni le montant d'un autre magasin), lu par des requêtes
 *   qui contournent MagasinScope et filtrent explicitement par la société,
 *   le fournisseur et les magasins de la portée, aux seules colonnes
 *   nécessaires. Seuls les achats validés et les avoirs émis comptent, en
 *   centimes entiers additionnés ici à partir des montants enregistrés :
 *   aucune somme en base, aucune TVA recalculée.
 */
final class AchatsChezUnFournisseur
{
    public function __construct(private readonly CalculateurLigne $calculateur) {}

    /**
     * Les achats (brouillons compris) et les avoirs fournisseur (brouillons
     * compris) de ce fournisseur dans le magasin actif, du plus récent au
     * plus ancien, avec le total des achats validés et celui des avoirs
     * émis.
     *
     * @return array{achats: list<array{document: FactureAchat, numero: string|null, numero_fournisseur: string|null, jour: string, statut: StatutFactureAchat, ht: int, ttc: int}>, avoirs: list<array{document: AvoirFournisseur, numero: string|null, numero_fournisseur: string|null, jour: string, statut: StatutAvoirFournisseur, ht: int, ttc: int}>, total_achats_ht: int, total_achats_ttc: int, total_avoirs_ht: int, total_avoirs_ttc: int}
     */
    public function dansLeMagasin(Fournisseur $fournisseur): array
    {
        $calendrier = app(TenantContext::class)->magasin()->calendrier();
        $achats = [];
        $avoirs = [];
        $totaux = ['achats_ht' => 0, 'achats_ttc' => 0, 'avoirs_ht' => 0, 'avoirs_ttc' => 0];

        $factures = FactureAchat::query()
            ->where('fournisseur_id', $fournisseur->getKey())
            ->get(['id', 'magasin_id', 'numero', 'numero_fournisseur', 'date_facture', 'date_validation', 'created_at', 'statut', 'total_ht', 'total_ttc']);

        foreach ($factures as $facture) {
            $ligne = [
                'document' => $facture,
                'numero' => $facture->numero,
                'numero_fournisseur' => $facture->numero_fournisseur,
                'jour' => $this->jourDeLAchat($facture, $calendrier),
                'statut' => $facture->statut,
                'ht' => $this->calculateur->enCentiemes($facture->total_ht),
                'ttc' => $this->calculateur->enCentiemes($facture->total_ttc),
            ];
            $achats[] = $ligne;

            if ($facture->statut === StatutFactureAchat::Validee) {
                $totaux['achats_ht'] += $ligne['ht'];
                $totaux['achats_ttc'] += $ligne['ttc'];
            }
        }

        $notes = AvoirFournisseur::query()
            ->whereIn('facture_achat_id', FactureAchat::query()->select('id')->where('fournisseur_id', $fournisseur->getKey()))
            ->get(['id', 'magasin_id', 'numero', 'numero_fournisseur', 'date_emission', 'created_at', 'statut', 'total_ht', 'total_ttc']);

        foreach ($notes as $avoir) {
            $ligne = [
                'document' => $avoir,
                'numero' => $avoir->numero,
                'numero_fournisseur' => $avoir->numero_fournisseur,
                'jour' => $calendrier->jourDe($avoir->date_emission ?? ValeurRequise::de($avoir->created_at, 'la date de création de l\'avoir fournisseur')),
                'statut' => $avoir->statut,
                'ht' => $this->calculateur->enCentiemes($avoir->total_ht),
                'ttc' => $this->calculateur->enCentiemes($avoir->total_ttc),
            ];
            $avoirs[] = $ligne;

            if ($avoir->statut === StatutAvoirFournisseur::Emise) {
                $totaux['avoirs_ht'] += $ligne['ht'];
                $totaux['avoirs_ttc'] += $ligne['ttc'];
            }
        }

        usort($achats, fn (array $a, array $b): int => [$b['jour'], $b['document']->id] <=> [$a['jour'], $a['document']->id]);
        usort($avoirs, fn (array $a, array $b): int => [$b['jour'], $b['document']->id] <=> [$a['jour'], $a['document']->id]);

        return [
            'achats' => $achats,
            'avoirs' => $avoirs,
            'total_achats_ht' => $totaux['achats_ht'],
            'total_achats_ttc' => $totaux['achats_ttc'],
            'total_avoirs_ht' => $totaux['avoirs_ht'],
            'total_avoirs_ttc' => $totaux['avoirs_ttc'],
        ];
    }

    /**
     * Les magasins de la portée de cette personne dans cette société, dans
     * l'ordre de leurs noms, aux seules colonnes que la fiche, le calendrier
     * du magasin et l'adresse de son panneau demandent, chacun portant cette
     * société déjà lue (les autorisations de la personne dans le magasin la
     * lisent) : tous ceux de la société pour le propriétaire et un
     * administrateur de tous les magasins, ceux de sa sélection pour un
     * autre administrateur, aucun pour un compte d'une autre société.
     *
     * @return Collection<int, Magasin>
     */
    public function magasinsDeLaPortee(User $compte, Societe $societe): Collection
    {
        if ($compte->societe_id !== CleDuModele::de($societe)) {
            return new Collection;
        }

        return $compte->magasinsDeSaPortee()
            ->setEagerLoads([])
            ->orderBy('magasins.nom')
            ->orderBy('magasins.id')
            ->get(['magasins.id', 'magasins.uuid', 'magasins.societe_id', 'magasins.nom', 'magasins.territoire'])
            ->each(fn (Magasin $magasin): Magasin => $magasin->setRelation('societe', $societe));
    }

    /**
     * Pour chaque magasin de la portée de cette personne, dans l'ordre de
     * leurs noms, y compris celui où rien ne s'est acheté : le nombre et le
     * montant hors taxe des achats validés de ce fournisseur, le nombre et
     * le montant hors taxe de ses avoirs émis, et le jour de son dernier
     * achat validé.
     *
     * @return list<array{magasin: Magasin, achats: int, achats_ht: int, avoirs: int, avoirs_ht: int, dernier_achat: string|null}>
     */
    public function parMagasin(User $compte, Societe $societe, Fournisseur $fournisseur): array
    {
        $magasins = $this->magasinsDeLaPortee($compte, $societe);

        if ($magasins->isEmpty()) {
            return [];
        }

        $identifiants = CleDuModele::desModeles($magasins);
        $fiche = Fournisseur::query()
            ->withoutGlobalScope(SocieteScope::class)
            ->withTrashed()
            ->where('societe_id', CleDuModele::de($societe))
            ->whereKey($fournisseur->getKey())
            ->firstOrFail();

        $achatsDeLaFiche = FactureAchat::query()
            ->withoutGlobalScope(MagasinScope::class)
            ->where('societe_id', CleDuModele::de($societe))
            ->where('fournisseur_id', $fiche->getKey())
            ->whereIn('magasin_id', $identifiants);

        $achatsValides = (clone $achatsDeLaFiche)
            ->where('statut', StatutFactureAchat::Validee)
            ->get(['id', 'magasin_id', 'total_ht', 'date_facture', 'date_validation']);

        $avoirsEmis = AvoirFournisseur::query()
            ->withoutGlobalScope(MagasinScope::class)
            ->whereIn('magasin_id', $identifiants)
            ->where('statut', StatutAvoirFournisseur::Emise)
            ->whereIn('facture_achat_id', (clone $achatsDeLaFiche)->select('id'))
            ->get(['id', 'magasin_id', 'total_ht']);

        $lignes = [];

        foreach ($magasins as $magasin) {
            $calendrier = $magasin->calendrier();
            $ligne = ['magasin' => $magasin, 'achats' => 0, 'achats_ht' => 0, 'avoirs' => 0, 'avoirs_ht' => 0, 'dernier_achat' => null];

            foreach ($achatsValides->where('magasin_id', $magasin->getKey()) as $achat) {
                $jour = $this->jourDeLAchat($achat, $calendrier);
                $ligne['achats']++;
                $ligne['achats_ht'] += $this->calculateur->enCentiemes($achat->total_ht);
                $ligne['dernier_achat'] = $ligne['dernier_achat'] === null || $jour > $ligne['dernier_achat'] ? $jour : $ligne['dernier_achat'];
            }

            foreach ($avoirsEmis->where('magasin_id', $magasin->getKey()) as $avoir) {
                $ligne['avoirs']++;
                $ligne['avoirs_ht'] += $this->calculateur->enCentiemes($avoir->total_ht);
            }

            $lignes[] = $ligne;
        }

        return $lignes;
    }

    /**
     * Le jour d'un achat : la date de la facture du fournisseur ou, quand
     * elle manque (achat reçu par l'API), le jour de sa validation dans le
     * calendrier de son magasin, comme le classe le téléchargement des
     * documents par période (voir DocumentsDeLaPeriode) ; un brouillon sans
     * date, le jour de sa création.
     */
    private function jourDeLAchat(FactureAchat $facture, Calendrier $calendrier): string
    {
        return $facture->date_facture ?? $calendrier->jourDe($facture->date_validation ?? ValeurRequise::de($facture->created_at, 'la date de création de la facture d\'achat'));
    }
}
