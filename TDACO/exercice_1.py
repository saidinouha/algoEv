import itertools, random

V = ["A", "B", "C", "D"]
D = {("A","B"):6, ("A","C"):5, ("A","D"):8, ("B","C"):4, ("B","D"):4, ("C","D"):5}
def d(i, j): return D[(i, j)] if (i, j) in D else D[(j, i)]
def arete(i, j): return frozenset((i, j))

Q = 20
CONFIGS = {"a": (1, 1), "b": (1, 5), "c": (5, 1)}   # (alpha, beta)
RHOS = [1e-3, 1e-2, 1e-1]
TAU0 = 1.0

def longueur(tour):
    return sum(d(tour[i], tour[(i+1) % len(tour)]) for i in range(len(tour)))

def aretes_du_tour(tour):
    return [arete(tour[i], tour[(i+1) % len(tour)]) for i in range(len(tour))]

def probas(i, visitees, tau, alpha, beta):
    cand = [j for j in V if j not in visitees]
    w = {j: (tau[arete(i, j)] ** alpha) * ((1 / d(i, j)) ** beta) for j in cand}
    s = sum(w.values())
    return {j: w[j] / s for j in cand}

def chemins_avec_proba(depart, tau, alpha, beta):
    """Enumere tous les chemins d'une fourmi partie de 'depart' avec leur probabilite."""
    res = []
    for perm in itertools.permutations([v for v in V if v != depart]):
        chemin, p = [depart], 1.0
        for nxt in perm:
            pr = probas(chemin[-1], set(chemin), tau, alpha, beta)
            p *= pr[nxt]
            chemin.append(nxt)
        res.append((chemin, p))
    return res

def iteration_exacte(tau, alpha, beta, rho, verbose=False):
    depot = {e: 0.0 for e in tau}
    for depart in V:                                  # 1 fourmi par ville
        for chemin, p in chemins_avec_proba(depart, tau, alpha, beta):
            L = longueur(chemin)
            for e in aretes_du_tour(chemin):
                depot[e] += p * Q / L                 # esperance du depot
    # probabilites de choix des 3 tours distincts (fourmi partie de A)
    pt = {}
    for chemin, p in chemins_avec_proba("A", tau, alpha, beta):
        L = longueur(chemin)
        pt[L] = pt.get(L, 0) + p
    nouveau = {e: (1 - rho) * tau[e] + depot[e] for e in tau}
    return nouveau, pt

def affiche_tau(tau):
    return "  ".join(f"{''.join(sorted(e))}={tau[e]:.4f}" for e in sorted(tau, key=lambda x: sorted(x)))

def mode_exact():
    for nom, (alpha, beta) in CONFIGS.items():
        print("="*78)
        print(f"Config {nom}) alpha={alpha} beta={beta} Q={Q} tau0={TAU0}")
        # Probas de la 1ere decision depuis A (iteration 1)
        tau = {arete(i, j): TAU0 for i, j in itertools.combinations(V, 2)}
        p = probas("A", {"A"}, tau, alpha, beta)
        print("  It.1 : P(A->B,C,D) =", {k: round(v, 4) for k, v in p.items()})
        for rho in RHOS:
            tau = {arete(i, j): TAU0 for i, j in itertools.combinations(V, 2)}
            print(f"  --- rho = {rho}")
            for it in (1, 2):
                tau, pt = iteration_exacte(tau, alpha, beta, rho)
                print(f"   It.{it} P(tour L=20)={pt[20]:.3f}  P(L=21)={pt[21]:.3f}  P(L=23)={pt[23]:.3f}")
                print(f"        tau apres iteration {it} : {affiche_tau(tau)}")

def mode_simule(m=4, seed=1):
    random.seed(seed)
    print("\n" + "="*78 + "\nMODE SIMULE (tirage aleatoire, graine =", seed, ")")
    for nom, (alpha, beta) in CONFIGS.items():
        for rho in RHOS:
            tau = {arete(i, j): TAU0 for i, j in itertools.combinations(V, 2)}
            meilleur = (None, 1e9)
            for it in (1, 2):
                tours = []
                for k in range(m):
                    ch = [V[k % 4]]
                    while len(ch) < 4:
                        pr = probas(ch[-1], set(ch), tau, alpha, beta)
                        ch.append(random.choices(list(pr), weights=list(pr.values()))[0])
                    tours.append(ch)
                depot = {e: 0.0 for e in tau}
                for ch in tours:
                    for e in aretes_du_tour(ch):
                        depot[e] += Q / longueur(ch)
                tau = {e: (1-rho)*tau[e] + depot[e] for e in tau}
                for ch in tours:
                    if longueur(ch) < meilleur[1]: meilleur = (ch, longueur(ch))
            print(f"config {nom} rho={rho:<6} meilleur tour = {'-'.join(meilleur[0])}-{meilleur[0][0]}  L={meilleur[1]}")

if __name__ == "__main__":
    mode_exact()
    mode_simule()