<?php

namespace Tests\Unit;

use App\Domain\Contacts\Support\NomDuPays;
use PHPUnit\Framework\TestCase;

/**
 * Le pays d'une fiche s'écrit par son nom français (voir NomDuPays) : le
 * code se lit sans égard à la casse ni aux espaces, un code vide ne dit
 * rien, et un code inconnu reste tel quel.
 */
class NomDuPaysTest extends TestCase
{
    public function test_un_code_connu_s_ecrit_par_son_nom_francais(): void
    {
        $this->assertSame('France', NomDuPays::de('FR'));
        $this->assertSame('France', NomDuPays::de(' fr '));
        $this->assertSame('Belgique', NomDuPays::de('BE'));
        $this->assertSame('Guadeloupe', NomDuPays::de('GP'));
    }

    public function test_un_code_vide_ne_dit_rien(): void
    {
        $this->assertNull(NomDuPays::de(null));
        $this->assertNull(NomDuPays::de(''));
        $this->assertNull(NomDuPays::de('  '));
    }

    public function test_un_code_inconnu_reste_tel_quel(): void
    {
        $this->assertSame('XX', NomDuPays::de('xx'));
        $this->assertSame('ZZ', NomDuPays::de('ZZ'));
    }
}
