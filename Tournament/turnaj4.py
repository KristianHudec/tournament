import numpy as np

def matrixgen(n):
    P = np.zeros((n, n))    #nadefinování matice
    for i in range(n):      #vyplnění pravděpodobnostmi
        for j in range(i + 1, n):
            p = np.random.rand()
            P[i, j] = p
            P[j, i] = 1 - p
    return P

def win_pst(P):   #výpočet šance na výhru
    probs = np.zeros(4)

    probs[0] = P[0, 1] * (P[2, 3] * P[0, 2] + P[3, 2] * P[0, 3])
    probs[1] = P[1, 0] * (P[2, 3] * P[1, 2] + P[3, 2] * P[1, 3])
    probs[2] = P[2, 3] * (P[0, 1] * P[2, 0] + P[1, 0] * P[2, 1])
    probs[3] = P[3, 2] * (P[0, 1] * P[3, 0] + P[1, 0] * P[3, 1])
    return probs

if __name__ == "__main__":  #inicializace a tisk
    n = 4
    P = matrixgen(n)
    results = win_pst(P)
    print("Matice pravděpodobností:")
    print(np.round(P, 2))
    for i in range(len(results)):
        print(f"Tým {i+1} má šanci na vítězství: {results[i]:.2f}")