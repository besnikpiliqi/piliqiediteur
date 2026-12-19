import sys
RACINE = "/home/user/piliqiediteur/.claude/rules/"
E = {}
def r(f, a, n): E.setdefault(f, []).append((a, n))
F = "outillage.md"
r(F, "  - Paquets : pendant le développement, aucune mise à jour, sauf à la demande de l'éditeur ; seul `composer install` sert, jamais `composer update`, et un `composer.lock` ou des fichiers publiés de Filament changés par l'environnement se remettent tels qu'ils sont commités. Question ouverte : passer les paquets à leur dernière version, version majeure comprise (Filament 5, Livewire 4, Pest 5 avec PHPUnit 13), au premier lot du code (L01), puis chaque version corrective d'une faille publiée dans un commit à part ; Filament 3 n'a plus de correctif de sécurité après le 01/01/2027, et le verrou (Filament 3.3.55, Laravel 13.42.0) porte des failles publiées, corrigées en Filament 3.3.59 et Laravel 13.46.0 ; tant que l'éditeur n'a pas répondu, la règle de cette ligne vaut (`organisation-du-travail.md`, « Une recommandation ne remplace jamais ») (question posée à l'éditeur, 19/12/2026, S256).",
  "  - Paquets : au premier lot du code (L01), chaque paquet passe à sa dernière version stable, version majeure comprise (au 19/12/2026 : Filament 5, Livewire 4, Pest 5 avec PHPUnit 13, Laravel 13.46.0 ou plus récent), après l'analyse de ce qui change, et la CI passe tout ; ensuite, chaque version corrective d'une faille publiée d'un paquet passe dans un commit à part, aussitôt connue ; hors ces deux cas, pendant le développement, aucune mise à jour, sauf à la demande de l'éditeur ; seul `composer install` sert, jamais `composer update` hors ces cas, et un `composer.lock` ou des fichiers publiés de Filament changés par l'environnement se remettent tels qu'ils sont commités (Filament 3 n'a plus de correctif de sécurité après le 01/01/2027 ; décision de l'éditeur du 19/12/2026, S256).")
F = "ecrans.md"
r(F, "`'unsafe-eval'` venant seulement de ce que Livewire 3.8 et son Alpine évaluent leurs expressions par le constructeur de fonctions, sans version qui s'en passe avant Livewire 4 ; `style-src 'self' 'nonce-…'` et `style-src-attr 'unsafe-inline'`, les composants de Filament 3.3 portant des attributs `style` qu'aucun nonce ne couvre ;",
  "`'unsafe-eval'` venant seulement de ce que Livewire et son Alpine évaluent leurs expressions par le constructeur de fonctions ; au premier lot du code, qui passe à Livewire 4 et Filament 5 (voir « Outillage », « Paquets »), `'unsafe-eval'` s'enlève si leur mode sans évaluation fait marcher tous les écrans, ce que ce lot vérifie en navigateur et écrit ici, sinon il reste avec la raison relevée ; `style-src 'self' 'nonce-…'` et `style-src-attr 'unsafe-inline'`, les composants de Filament portant des attributs `style` qu'aucun nonce ne couvre, ce que le même lot revérifie ;")
ok = True
for f, ps in E.items():
    p = RACINE + f; t = open(p, encoding="utf-8").read()
    for a, n in ps:
        c = t.count(a)
        if c != 1: print("ÉCHEC", f, c, a[:80]); ok = False; continue
        t = t.replace(a, n)
    if ok and "--ecrire" in sys.argv: open(p, "w", encoding="utf-8").write(t)
print("ok" if ok else "pas écrit")
