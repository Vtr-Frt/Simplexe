# Algorithme du Simplexe en Python
 
Implémentation de la méthode du Simplexe (méthode des tableaux) pour résoudre un problème de programmation linéaire de **maximisation** sous contraintes de type **≤**.
 
## Problème traité
 
On cherche à résoudre un problème de la forme :
 
```
Maximiser   z = c1·x1 + c2·x2 + ... + cn·xn
sous        A · x ≤ d
            x ≥ 0
```
 
Chaque contrainte « ≤ » est transformée en égalité grâce à une **variable d'écart**, qui représente la marge restante avant d'atteindre la limite.
 
## Structure du tableau
 
Le tableau `T` est une liste 2D :
 
| Position | Contenu |
|---|---|
| Ligne 0 | En-tête : noms des variables (`1`, `2`, ..., `n + m`) |
| Colonne 0 | Noms des variables de base |
| Lignes 1 à m | Une ligne par contrainte : coefficients de `A`, matrice identité des variables d'écart, puis `b` |
| Dernière ligne | Ligne `Z` : coefficients de la fonction objectif |
| Dernière colonne | Second membre `b` |
 
Les variables `1` à `n` sont les **variables de décision**, les variables `n + 1` à `n + m` sont les **variables d'écart**.
 
## Méthodes de la classe `Simplexe`
 
| Méthode | Rôle |
|---|---|
| `__init__(A, z, d)` | Construit le tableau initial à partir de la matrice des contraintes `A`, des coefficients de la fonction objectif `z` et des seconds membres `d`. |
| `printT()` | Affiche le tableau. |
| `var_entrante()` | Renvoie l'indice de la colonne du pivot (plus grand coefficient positif de la ligne `Z`). |
| `ligne_limitante(i)` | Renvoie l'indice de la ligne du pivot (plus petit rapport `b / coefficient` parmi les coefficients strictement positifs de la colonne `i`). |
| `echange(i, j)` | Affiche l'échange entre la variable sortante et la variable entrante, puis inscrit le nom de la variable entrante dans la colonne 0. |
| `pivot(i, j)` | Effectue le pivot de Gauss autour de `T[j][i]` : la colonne du pivot devient un 1 sur la ligne du pivot et des 0 ailleurs. Les calculs sont faits en fractions exactes. |
| `arret_simplexe()` | Renvoie `True` quand tous les coefficients de la ligne `Z` sont négatifs ou nuls (solution optimale atteinte). |
 
Convention : `i` désigne la **colonne** du pivot et `j` la **ligne** du pivot.
 
## Utilisation
 
```python
A = [[2, 4, 5, 7],
     [1, 1, 2, 2],
     [1, 2, 3, 3]]
z = [7, 9, 18, 17]
d = [42, 17, 24]
 
s1 = Simplexe(A, z, d)
s1.printT()
 
while not s1.arret_simplexe():
    x = s1.var_entrante()
    y = s1.ligne_limitante(x)
    s1.echange(x, y)
    s1.pivot(x, y)
    s1.printT()
```
 
## Exemple
 
Problème :
 
```
Maximiser   z = 7·x1 + 9·x2 + 18·x3 + 17·x4
sous        2·x1 + 4·x2 + 5·x3 + 7·x4 ≤ 42
            1·x1 + 1·x2 + 2·x3 + 2·x4 ≤ 17
            1·x1 + 2·x2 + 3·x3 + 3·x4 ≤ 24
```
 
L'algorithme converge en **2 itérations** :
 
1. `7 <-> 3` : x3 entre dans la base, x7 en sort.
2. `6 <-> 1` : x1 entre dans la base, x6 en sort.
 
Tableau final (valeurs exactes) :
 
| Base | x1 | x2 | x3 | x4 | x5 | x6 | x7 | b |
|---|---|---|---|---|---|---|---|---|
| x5 | 0 | 1 | 0 | 2 | 1 | -1 | -1 | 1 |
| x1 | 1 | -1 | 0 | 0 | 0 | 3 | -2 | 3 |
| x3 | 0 | 1 | 1 | 1 | 0 | -1 | 1 | 7 |
| Z | 0 | -2 | 0 | -1 | 0 | -3 | -4 | -147 |
 
Solution optimale :
 
- **x1 = 3**, **x3 = 7**, x2 = x4 = 0
- x5 = 1 (marge restante sur la contrainte 1), x6 = x7 = 0 (contraintes 2 et 3 saturées)
- **z = 147**
 
## Calculs exacts avec `fractions`
 
Les divisions par le pivot produisent normalement des flottants, ce qui entraîne des erreurs d'arrondi (par exemple `2.9999999999999996` au lieu de 3). Pour les éviter, le programme utilise le module `fractions` de Python :
 
```python
from fractions import Fraction
```
 
- Dans `pivot`, la valeur du pivot est convertie en `Fraction`. Chaque division donne alors une fraction exacte (`1/3` au lieu de `0.333…`), et tout le tableau devient exact au fil des itérations.
- `var_entrante` accepte les valeurs de type `Fraction` en plus des `int` et des `float`.
- `printT` convertit chaque valeur en chaîne (`str(val)`) avant de la formater, ce qui fonctionne avec les fractions quelle que soit la version de Python.
 
Avec les fractions, le tableau final ne contient que des valeurs exactes, et la comparaison à 0 dans `arret_simplexe` est fiable.
 
## Remarques
 
- Si `ligne_limitante` ne trouve aucun coefficient strictement positif dans la colonne du pivot, le problème n'est pas borné.
 