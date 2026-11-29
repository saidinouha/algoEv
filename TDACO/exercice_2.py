"""
Exercice 2 - Sac a dos (choix de modules) par colonies de fourmis (ACO)
"""
import random
import itertools
import numpy as np

# ---------------------------------------------------------------- Donnees
credits = [8, 5, 2, 7, 4]          # c_i
heures = [24, 20, 30, 40, 12]      # h_i
CAPACITE = 50
N = len(credits)
ratio = [h / c for h, c in zip(heures, credits)]   # h_i / c_i


def distance(i, j):
    """d(i,j) = |h_i/c_i - h_j/c_j| + 1  (le +1 evite la division par zero : modules 1 et 5 ont le meme ratio)."""
    return abs(ratio[i] - ratio[j]) + 1


# ---------------------------------------------------------------- Parametres ACO
num_ants = 10
nb_iterations = 50
alpha = 1.0
beta = 2.0
rho = 0.1                # taux d'evaporation : tau <- (1 - rho) * tau
Q = 0.01                 # Q trop grand => convergence prematuree (voir taux_de_succes)
tau0 = 1.0


# ---------------------------------------------------------------- Fonctions
def valeur(solution):
    """Credits obtenus (fonction objectif a maximiser)."""
    return sum(credits[i] for i in solution)


def volume(solution):
    return sum(heures[i] for i in solution)


def calculer_probabilites(i, candidats, tau, alpha, beta):
    """p_ij = tau_ij^alpha * (1/d_ij)^beta / somme sur les candidats"""
    poids = [(j, (tau[i][j] ** alpha) * ((1 / distance(i, j)) ** beta)) for j in candidats]
    total = sum(p for _, p in poids)
    return [(j, p / total) for j, p in poids]


def choisir_prochain_module(probabilites):
    r = random.random()
    cumul = 0.0
    for j, p in probabilites:
        cumul += p
        if r <= cumul:
            return j
    return probabilites[-1][0]          # securite contre les erreurs d'arrondi


def construire_solution(tau, depart=None):
    """Une fourmi ajoute des modules un par un tant que la capacite le permet."""
    if depart is None:
        depart = random.randint(0, N - 1)
    chemin = [depart]
    reste = CAPACITE - heures[depart]
    while True:
        candidats = [j for j in range(N) if j not in chemin and heures[j] <= reste]
        if not candidats:               # plus aucun module ne rentre : la solution est complete
            break
        probas = calculer_probabilites(chemin[-1], candidats, tau, alpha, beta)
        j = choisir_prochain_module(probas)
        chemin.append(j)
        reste -= heures[j]
    return chemin


def mettre_a_jour_pheromones(tau, solutions):
    """Evaporation puis depot : tau <- (1-rho)*tau + somme_k Q * credits_k sur les aretes du chemin de la fourmi k."""
    tau *= (1 - rho)
    for chemin in solutions:
        depot = Q * valeur(chemin)
        for a, b in zip(chemin, chemin[1:]):
            tau[a][b] += depot
            tau[b][a] += depot          # graphe symetrique


def colonie_de_fourmis(nb_fourmis, nb_iter):
    tau = np.full((N, N), tau0, dtype=float)
    meilleure, meilleure_val = None, -1
    historique = []
    for it in range(nb_iter):
        solutions = [construire_solution(tau) for _ in range(nb_fourmis)]
        mettre_a_jour_pheromones(tau, solutions)
        for s in solutions:
            if valeur(s) > meilleure_val:
                meilleure, meilleure_val = s, valeur(s)
        historique.append(meilleure_val)
    return meilleure, meilleure_val, historique, tau


def recherche_exhaustive():
    """Verification : on teste les 2^5 = 32 combinaisons."""
    meilleur, meilleur_val = None, -1
    for bits in itertools.product([0, 1], repeat=N):
        sol = [i for i in range(N) if bits[i]]
        if volume(sol) <= CAPACITE and valeur(sol) > meilleur_val:
            meilleur, meilleur_val = sol, valeur(sol)
    return meilleur, meilleur_val


def taux_de_succes(nb_essais=300):
    """Proportion d'executions (graines 0..nb_essais-1) qui trouvent l'optimum."""
    _, val_opt = recherche_exhaustive()
    ok = 0
    for graine in range(nb_essais):
        random.seed(graine)
        _, v, _, _ = colonie_de_fourmis(num_ants, nb_iterations)
        ok += (v == val_opt)
    return ok / nb_essais


# ---------------------------------------------------------------- Questions 4b et 4c
def question_4b():
    print("=" * 70)
    print("Question 4b : fourmi ayant deja le module 1, alpha = beta = tau0 = 2")
    print("  ratios h_i/c_i :", [round(r, 3) for r in ratio])
    tau = np.full((N, N), 2.0)
    for j in range(1, N):
        print(f"  d(1,{j + 1}) = {distance(0, j):.4f}")
    p = calculer_probabilites(0, [1, 2, 3, 4], tau, 2, 2)
    print("  Sans tenir compte de la contrainte :")
    for j, pj in p:
        print(f"    P(module {j + 1}) = {pj:.4f}")
    reste = CAPACITE - heures[0]
    cand = [j for j in range(1, N) if heures[j] <= reste]
    p = calculer_probabilites(0, cand, tau, 2, 2)
    print(f"  Avec la contrainte (reste {reste} h, modules possibles {[j + 1 for j in cand]}) :")
    for j, pj in p:
        print(f"    P(module {j + 1}) = {pj:.4f}")


def question_4c():
    print("=" * 70)
    print("Question 4c : phéromone ajoutee a l'arete 1-2 si la fourmi prend le module 2")
    sol = [0, 1]
    print(f"  Solution {{1,2}} : {volume(sol)} h (reste {CAPACITE - volume(sol)} h, aucun module ne rentre), "
          f"credits = {valeur(sol)}")
    print(f"  delta_tau(1-2) = Q * credits = {valeur(sol)} * Q   ->  {Q * valeur(sol)} pour Q = {Q}")


# ---------------------------------------------------------------- Programme principal
if __name__ == "__main__":
    question_4b()
    question_4c()

    print("=" * 70)
    sol_opt, val_opt = recherche_exhaustive()
    print(f"Recherche exhaustive (32 combinaisons) : modules {[i + 1 for i in sol_opt]}, "
          f"credits = {val_opt}, volume = {volume(sol_opt)} h")

    random.seed(42)
    best, best_val, hist, tau = colonie_de_fourmis(num_ants, nb_iterations)
    print("=" * 70)
    print(f"ACO ({num_ants} fourmis, {nb_iterations} iterations, alpha={alpha}, beta={beta}, rho={rho}, Q={Q})")
    print("Meilleure solution : modules", sorted(i + 1 for i in best))
    print("Credits :", best_val, "| Volume horaire :", volume(best), "h /", CAPACITE)
    print("Meilleure valeur apres chaque iteration (1, 5, 10, 25, 50) :",
          [hist[k - 1] for k in (1, 5, 10, 25, 50)])
    print("Matrice des pheromones finale :")
    print(np.round(tau, 1))
    print(f"Taux de succes sur 300 executions (graines 0 a 299) : {taux_de_succes(300):.1%}")