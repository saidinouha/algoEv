# Exercice 1 : Optimisation par colonies de fourmis (ACO) sur un TSP à 4 villes

dans le file : [code d'exercice 1](exercice_1.py)

Le script lance deux modes à la suite :

1. **Mode exact** : calcule les espérances (probabilités de chaque tour et phéromones après chaque itération). Le résultat est déterministe et vérifiable à la main.
2. **Mode simulé** : tire réellement les fourmis au hasard (graine fixée à 1) et affiche le meilleur tour trouvé pour chaque configuration.



## Résultat d'exécution
 
Sortie du programme sous PyCharm (`exit code 0`). Elle est présentée en 4 captures.
 
### Capture 1 : configuration a) (α=1, β=1)
 
![Capture 1 : config a](TDACO/screenshot/capture1_config_a.png)
 
La probabilité de départ depuis A est `B=0.339, C=0.4068, D=0.2542`. À l'itération 2, `P(L=20)=0.370`, soit un léger gain par rapport à l'itération 1 (0.350). Les phéromones augmentent sur les arêtes AC et BD.
 
### Capture 2 : configuration b) (α=1, β=5)
 
![Capture 2 : config b](TDACO/screenshot/capture2_config_b.png)
 
La probabilité de départ est `B=0.2684, C=0.6679, D=0.0637` : les fourmis sont gloutonnes. `P(L=21)` passe de 0.551 à 0.635 tandis que `P(L=20)` baisse de 0.299 à 0.264. Les phéromones se concentrent sur AC et BD (≈ 7,6 pour ρ=10⁻³).
 
### Capture 3 : configuration c) (α=5, β=1)
 
![Capture 3 : config c](TDACO/screenshot/capture3_config_c.png)
 
À l'itération 1, les résultats sont identiques à ceux de a), car τ est uniforme. À l'itération 2, `P(L=20)` monte à 0.437 (0.439 pour ρ=10⁻¹) et `P(L=23)` tombe à 0.146 : l'effet de α se voit seulement à partir de l'itération 2.
 
### Capture 4 : mode simulé (graine = 1)
 
![Capture 4 : mode simulé](TDACO/screenshot/capture4_mode_simule.png)
 
Le tirage aléatoire des fourmis trouve le tour optimal (L=20) dans 7 cas sur 9. Pour la config a) avec ρ=0.1 et la config b) avec ρ=0.01, le meilleur tour trouvé est de longueur 21. Ce résultat dépend de la graine.
 
## Formules utilisées (cours Heur_Metaheur_LSI3, slides 159 à 161)
 
- Visibilité : η_ij = 1 / d_ij
- Probabilité de transition de la fourmi k, de la ville i vers j :
  p_ij^k = (τ_ij^α · η_ij^β) / Σ_{l ∈ J_i^k} (τ_il^α · η_il^β)
  où J_i^k est l'ensemble des villes non encore visitées.
- Dépôt de la fourmi k : Δτ_ij^k = Q / L_k pour chaque arête (i,j) de son tour, L_k étant la longueur du tour.
- Mise à jour : τ_ij ← (1 − ρ) · τ_ij + Σ_k Δτ_ij^k


## Hypothèses

- m = 4 fourmis, une par ville de départ.
- Graphe symétrique : τ_AB = τ_BA, et le dépôt sur une arête compte pour les deux sens.
- Le mode exact utilise l'espérance des dépôts (somme sur tous les chemins possibles pondérée par leur probabilité).
- Le dépôt et l'évaporation sont appliqués à la fin de chaque itération.

## Les tours possibles

| Tour | Longueur L | Dépôt Q/L (Q = 20) |
|---|---|---|
| A-B-D-C-A | **20** (optimal) | 1,000 |
| A-C-B-D-A | 21 | 0,952 |
| A-B-C-D-A | 23 | 0,870 |

## Résultats

### Première décision depuis A (itération 1)

| Config | P(A→B) | P(A→C) | P(A→D) |
|---|---|---|---|
| a) α=1, β=1 | 0,339 | 0,407 | 0,254 |
| b) α=1, β=5 | 0,268 | 0,668 | 0,064 |
| c) α=5, β=1 | 0,339 | 0,407 | 0,254 |


### Probabilité qu'une fourmi partie de A suive chaque tour

| Config | Itération | P(L=20) | P(L=21) | P(L=23) |
|---|---|---|---|---|
| a) | 1 | 0,350 | 0,367 | 0,282 |
| a) | 2 | 0,370 | 0,379 | 0,251 |
| b) | 1 | 0,299 | 0,551 | 0,150 |
| b) | 2 | 0,264 | 0,635 | 0,101 |
| c) | 1 | 0,350 | 0,367 | 0,282 |
| c) | 2 | 0,437 | 0,417 | 0,146 |

Ces valeurs sont les mêmes pour les trois valeurs de ρ, à 0,001 près. Les phéromones détaillées pour chaque ρ sont dans la sortie du script.

### Phéromones après l'itération 2 (ρ = 10⁻¹)

| Config | AB | AC | AD | BC | BD | CD |
|---|---|---|---|---|---|---|
| a) | 5,369 | 6,286 | 5,191 | 5,191 | 6,286 | 5,369 |
| b) | 4,109 | 7,165 | 5,687 | 5,687 | 7,165 | 4,109 |
| c) | 5,298 | 6,701 | 4,945 | 4,945 | 6,701 | 5,298 |

## Conclusions

1. **α sans effet à l'itération 1** : la configuration c) est identique à a), car τ est uniforme. L'effet de α n'apparaît qu'à partir de l'itération 2.
2. **β élevé (config b)** : les fourmis deviennent gloutonnes (P(A→C) = 0,668) et suivent le plus proche voisin, ce qui mène au tour de longueur 21. La probabilité du tour optimal baisse (0,299 → 0,264). C'est de l'intensification rapide, avec un risque de manquer l'optimum.
3. **α élevé (config c)** : la trace de phéromone est amplifiée, les mauvais tours sont éliminés plus vite (P(L=23) : 0,282 → 0,146) et P(optimum) monte à 0,437. La convergence est plus rapide, avec un risque de stagnation sur la première solution renforcée.
4. **Évaporation ρ** : entre 10⁻³ et 10⁻², les résultats sont presque identiques sur 2 itérations. À ρ = 10⁻¹, les phéromones sont environ 7 % plus faibles. L'effet de l'évaporation (oublier les mauvaises solutions) ne se voit vraiment que sur un grand nombre d'itérations.
5. **Compromis** : il faut équilibrer α et β (intensification contre diversification). La configuration a) est la plus équilibrée ici.

note:
- Seulement 2 itérations, 4 villes et 3 tours possibles : les tendances sont indicatives.
- Le mode simulé est stochastique : le meilleur tour trouvé varie selon la graine.



---

# Exercice 2 : Choix de modules (sac à dos) par colonies de fourmis (ACO)


## Exécution

dans le file : [code d'exercice ](exercice_2.py)


Le script répond aux questions 4b et 4c, calcule l'optimum par recherche exhaustive (vérification), lance l'ACO (graine 42) et mesure le taux de succès sur 300 exécutions.

## Réponses

### 1. Type de problème
Problème d'**optimisation combinatoire** (espace de recherche dénombrable), **avec contrainte**, **mono-objectif**, de **maximisation**. C'est le **problème du sac à dos 0/1** , NP-difficile.

### 2. Taille de l'espace de recherche
Chaque module est pris ou non : 2⁵ = **32** configurations.

### 3. Formulation 
- Variables : xᵢ ∈ {0,1} (xᵢ = 1 si le module i est choisi)
- Objectif : max z = 8x₁ + 5x₂ + 2x₃ + 7x₄ + 4x₅
- Contrainte : 24x₁ + 20x₂ + 30x₃ + 40x₄ + 12x₅ ≤ 50

Solution optimale (vérifiée par énumération des 32 combinaisons) : **modules {1, 2}**, 13 crédits, 44 h.

### 4a. Composantes d'une solution
Les **modules**. Dans le graphe de l'ACO, les nœuds sont les modules 1 à 5. Une fourmi construit une solution en ajoutant des modules un par un tant que la capacité de 50 h est respectée .

### 4b. Probabilités après le module 1 (α = β = τ₀ = 2)
- Ratios hᵢ/cᵢ : 3 ; 4 ; 15 ; 5,714 ; 3
- d(1,2) = 2 ; d(1,3) = 13 ; d(1,4) = 3,714 ; d(1,5) = 1
- p₁ⱼ ∝ τ²·(1/d)². Comme τ = τ₀ est le même partout, il se simplifie : p₁ⱼ ∝ 1/d².

| Module | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| Sans la contrainte (somme = 1,3284) | 0,1882 | 0,0045 | 0,0546 | 0,7528 |
| Avec la contrainte (reste 26 h : seuls 2 et 5 rentrent) | 0,2 | 0 | 0 | 0,8 |

### 4c. Phéromone ajoutée à l'arête 1-2
Dans le cours, Δτ = Q / L_k , où L_k est un coût à minimiser. Ici on maximise, donc on dépose proportionnellement à la qualité : **Δτ = Q × crédits**. La solution {1,2} occupe 44 h ; il reste 6 h, aucun module ne rentre : elle est complète, avec 13 crédits. Donc **Δτ(1-2) = 13·Q** (13 si Q = 1). L'énoncé ne donne pas Q : c'est une hypothèse à préciser.

## Adaptation de ACO_TSP.py au sac à dos

| ACO_TSP.py | aco_sac_a_dos.py |
|---|---|
| Villes, matrice des distances | Modules, d(i,j) = \|hᵢ/cᵢ − hⱼ/cⱼ\| + 1 |
| La fourmi visite toutes les villes et revient au départ | La fourmi s'arrête quand plus aucun module ne rentre (pas de retour) |
| Aucune contrainte | On ne propose que les modules dont hⱼ ≤ capacité restante |
| Coût = distance totale (à minimiser) | Valeur = crédits (à maximiser) |
| Dépôt = 1 / distance | Dépôt = Q × crédits |
| Évaporation `*= taux_evaporation` | `*= (1 − rho)`, conforme à la formule du cours (slide 161) |

## Résultats d'exécution

![img.png](TDACO/screenshot/img.png)

### Influence de Q (taux de succès sur 300 exécutions, optimum = 13 crédits)

| Q | 1 | 0,1 | 0,01 |
|---|---|---|---|
| Optimum trouvé | 87,3 % | 97,7 % | 100 % |

Avec un Q trop grand, le dépôt Q × crédits écrase la visibilité : les fourmis se concentrent sur l'arête 1-5 (solution {1,5} à 12 crédits, très attractive car d(1,5) = 1) et la colonie stagne (convergence prématurée). Sur 300 graines avec Q = 1, les 38 échecs renvoient tous exactement {1,5}. Un Q plus petit garde un meilleur équilibre entre exploration et intensification (slide 160).

## Limites

- L'instance est minuscule (32 combinaisons) : l'optimum est déjà trouvé à la première itération dans 80 % des exécutions (avant tout effet de la phéromone), ce qui valide le code mais ne mesure pas les performances de l'ACO.
- Les résultats dépendent de la graine ; le taux de succès est calculé sur 300 graines.
- Une solution à un seul module ne dépose aucune phéromone, car le dépôt se fait sur les arêtes.
