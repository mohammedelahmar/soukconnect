
# Rapport de mesures · TP5

Binôme : Réalisation individuelle · Date : 21/12/2026 · Machine : Intel Core i5-6200U, mémoire 8 Go, Python 3.14.3

## 1. Prédictions

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n + k), avec h ≈ O(log n) | Environ 1,7 unité |
| Liste triée + bisect | O(log n + k) | Environ 1,7 unité |
| Construction de l'arbre avec des prix déjà triés | O(n²) | Doubler n multiplie le temps par environ 4 |

## 2. Mesures

Résultats de `python -m mesures.bench_tp5` (médiane de 5 séries, temps par requête).

| n | Hauteur de l'arbre | Linéaire (ms) | Arbre (ms) | Bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 23 | 0.2375 | 0.0055 | 0.0014 |
| 10 000 | 30 | 2.2884 | 0.0065 | 0.0017 |
| 100 000 | 39 | 20.0820 | 0.0061 | 0.0031 |

### Construction d'un arbre dégénéré

| n | Hauteur | Temps de construction (ms) |
|---:|---:|---:|
| 1 000 | 1 000 | 175.9 |
| 2 000 | 2 000 | 606.3 |
| 4 000 | 4 000 | 2759.4 |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation

**1. Prédictions et mesures**

Le filtre linéaire augmente d'environ ×9.64 puis ×8.78 lorsque le nombre de produits est multiplié par 10, ce qui est proche de la croissance attendue en O(n). La recherche dans l'arbre reste presque constante : ×1.18 puis ×0.94. Bisect augmente de ×1.21 puis ×1.82. Ces résultats sont cohérents avec les complexités attendues O(h + k) et O(log n + k), car les recherches portent sur environ dix résultats.

**2. Explication des écarts**

Les temps très faibles de l'arbre et de bisect sont influencés par les constantes d'exécution et le cache du processeur. Les comparaisons de Decimal, les allocations de listes et le ramasse-miettes ajoutent également des coûts qui ne sont pas directement visibles dans la notation asymptotique. Pour l'arbre dégénéré, doubler la taille multiplie le temps par ×3.45 puis ×4.55, ce qui confirme la tendance quadratique O(n²).

**3. Recommandation pour SoukConnect**

Pour l'écran « produits entre 100 et 300 DH », je recommande une liste triée avec bisect lorsque les données changent peu, car elle donne les meilleurs temps mesurés. L'arbre binaire de recherche constitue une alternative intéressante lorsque les insertions sont fréquentes, à condition de maintenir son équilibrage afin de conserver une hauteur logarithmique. Sans équilibrage, un arbre rempli dans l'ordre croissant devient une longue branche et ses opérations peuvent atteindre O(n).
