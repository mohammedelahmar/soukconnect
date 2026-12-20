
# Prédictions · TP4

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO) | Dépiler la dernière action | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO), deque | Enfiler / défiler | O(1) |
| Retrouver un produit par sa référence (SKU) | Table de hachage (dict) | Recherche par clé | O(1) moyen |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Décalage des éléments restants | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra **100 unités** pour 100 000 produits.

## Mesures obtenues

Résultats de `python -m mesures.mesure_tp4` sur ma machine :

| n | Linéaire (ms) | Index (ms) | pop(0) (ms) | popleft (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 0.16311 | 0.00018 | 0.14090 | 0.11230 |
| 10 000 | 1.28723 | 0.00032 | 13.95000 | 0.66680 |
| 100 000 | 12.92008 | 0.00020 | 2049.10140 | 7.78260 |

## Interprétation

**1. Quand n est multiplié par 10, par combien est multiplié chaque temps ?**

- Recherche linéaire : environ ×7.89 puis ×10.04. Le comportement est proche de O(n).
- Recherche par dictionnaire : environ ×1.78 puis ×0.63. Le temps reste pratiquement constant, conforme à O(1) en moyenne. Les petites variations sont dues au bruit de mesure.
- Vidage avec `list.pop(0)` : environ ×99 puis ×146.89. Le coût augmente très fortement.
- Vidage avec `deque.popleft()` : environ ×5.94 puis ×11.67. Le comportement se rapproche de ×10, conforme à O(n) pour vider toute la file.

**2. Est-ce conforme aux prédictions ?**

Oui. La recherche linéaire augmente avec le nombre de produits, tandis que la recherche par dictionnaire conserve un temps presque constant. La deque est également beaucoup plus efficace que la liste lorsqu'on retire successivement tous les éléments.

**3. Pourquoi vider une liste avec pop(0) est-il si lent, alors qu'un seul pop(0) paraît instantané ?**

Un seul `pop(0)` nécessite de décaler les éléments restants, ce qui coûte O(n). Le script répète cette opération jusqu'à vider toute la liste. Le coût total devient donc O(n²). Avec `deque.popleft()`, chaque retrait coûte O(1), et vider toute la file coûte O(n).
