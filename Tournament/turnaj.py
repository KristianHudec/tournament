import numpy as np

def matrixgen(n):
    P = np.zeros((n, n))    #nadefinování matice
    for i in range(n):      #vyplnění pravděpodobnostmi
        for j in range(i + 1, n):
            p = np.random.rand()
            P[i, j] = p
            P[j, i] = 1 - p
    return P

def win_pst(P):
    n = len(P)
    rounds = int(np.log2(n))    #počet kol
    p_round = np.zeros((n, rounds + 1)) #pravděpodobnost tým postoupí do x. kola
    p_round[:, 0] = 1   # v prvním kole je pst 1

    for r in range(1, rounds + 1): #pro výpočet pst nás zajímají jenom šance týmu se kterýma se lze utkat - v druhým kole se tým může utkat jenom s jedním ze dvou týmů
        group_size = 2 ** r
        half = group_size // 2
        for i in range(n):
            group_start = (i // group_size) * group_size    #nadefinování hranic skupin
            group_mid = group_start + half
            group_end = group_start + group_size
            if i < group_mid:   #rozřazení do skupin
                opponents = range(group_mid, group_end)
            else:
                opponents = range(group_start, group_mid)

            prob = 0
            for j in opponents:
                prob += p_round[j, r - 1] * P[i, j]
            p_round[i, r] = p_round[i, r - 1] * prob

    return p_round[:, -1]

if __name__ == "__main__":
    n = int(input("Zadej počet týmů: "))
    if not (n & (n - 1) == 0):
        raise ValueError("Počet týmů musí být mocninou 2")

    P = matrixgen(n)
    print("\nMatice pravděpodobností:")
    print(np.round(P, 2))

    results = win_pst(P)
    print("\nPravděpodobnosti výhry turnaje:")
    for i in range(len(results)):
        print(f"Tým {i+1} má šanci na vítězství: {results[i]:.4f}")