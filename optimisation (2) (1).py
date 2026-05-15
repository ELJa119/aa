import numpy as np
from scipy.optimize import linprog

# ===============================
# AFFICHAGE
# ===============================
def titre(t):
    print("\n" + "="*60)
    print(" ", t)
    print("="*60)

def sous_titre(t):
    print("\n" + "-"*50)
    print(" ", t)
    print("-"*50)


# ============================================================
# CHAPITRE 1 — MÉTHODE GRAPHIQUE (VALIDÉE PAR SOLVER)
# ============================================================
def chapitre1():
    titre("CHAPITRE 1 — MÉTHODE GRAPHIQUE")

    print("\nMin Z = X1 + X2")
    print("s.c.")
    print("0.5X1 + 0.3X2 >= 15")
    print("0.2X1 + 0.1X2 >= 10")
    print("X1 + X2 >= 20")

    # Transformation >= vers <=
    c = [1, 1]

    A = [
        [-0.5, -0.3],
        [-0.2, -0.1],
        [-1, -1]
    ]

    b = [-15, -10, -20]

    res = linprog(c, A_ub=A, b_ub=b,
                  bounds=[(0,None),(0,None)],
                  method='highs')

    if res.success:
        x1, x2 = res.x
        print("\nSolution optimale :")
        print(f"X1 (Farine) = {x1:.4f} kg")
        print(f"X2 (Sucre)  = {x2:.4f} kg")
        print(f"Z* = {res.fun:.4f}")

        sous_titre("Vérification")
        print(f"Gâteau  = {0.5*x1 + 0.3*x2:.4f}")
        print(f"Biscuit = {0.2*x1 + 0.1*x2:.4f}")
        print(f"Total   = {x1 + x2:.4f}")


# ============================================================
# CHAPITRE 2 — DUALITÉ (SANS SIMPLEXE)
# ============================================================
def chapitre2():
    titre("CHAPITRE 2 — DUALITÉ")

    # ===============================
    # PRIMAL
    # ===============================
    sous_titre("Problème Primal")

    print("Min Z = X1 + 1.5X2 + 2X3")

    c = [1, 1.5, 2]

    A = [
        [-0.5, -0.3, -2],
        [-0.2, -0.1, -1],
        [-1, -1, -1]
    ]

    b = [-15, -10, -20]

    res = linprog(c, A_ub=A, b_ub=b,
                  bounds=[(0,None)]*3,
                  method='highs')

    if res.success:
        x1, x2, x3 = res.x
        print("\nSolution Primal :")
        print(f"X1 = {x1:.4f}")
        print(f"X2 = {x2:.4f}")
        print(f"X3 = {x3:.4f}")
        print(f"Z* = {res.fun:.4f}")

    # ===============================
    # DUAL
    # ===============================
    sous_titre("Problème Dual")

    print("Max W = 15Y1 + 10Y2 + 20Y3")

    c_dual = [-15, -10, -20]

    A_dual = [
        [0.5, 0.2, 1],
        [0.3, 0.1, 1],
        [2,   1,   1]
    ]

    b_dual = [1, 1.5, 2]

    res_dual = linprog(c_dual,
                       A_ub=A_dual,
                       b_ub=b_dual,
                       bounds=[(0,None)]*3,
                       method='highs')

    if res_dual.success:
        y1, y2, y3 = res_dual.x
        W = -res_dual.fun

        print("\nSolution Dual :")
        print(f"Y1 = {y1:.4f}")
        print(f"Y2 = {y2:.4f}")
        print(f"Y3 = {y3:.4f}")
        print(f"W* = {W:.4f}")

    # ===============================
    # VÉRIFICATION
    # ===============================
    sous_titre("Vérification Dualité")

    print(f"Z* = {res.fun:.4f}")
    print(f"W* = {W:.4f}")

    if abs(res.fun - W) < 1e-6:
        print("✔ Dualité forte vérifiée")


# ===============================
# MENU
# ===============================
def main():
    while True:
        print("\n1 - Chapitre 1")
        print("2 - Chapitre 2")
        print("3 - Les deux")
        print("0 - Quitter")

        choix = input("Choix : ")

        if choix == "1":
            chapitre1()
        elif choix == "2":
            chapitre2()
        elif choix == "3":
            chapitre1()
            chapitre2()
        elif choix == "0":
            break
        else:
            print("Choix invalide")

if __name__ == "__main__":
    main()