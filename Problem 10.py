import numpy as np
import math
import matplotlib.pyplot as plt

A = plt.imread("canva-MAHA8XxHPJk.jpg").mean(axis=2)

U, s, Vt = np.linalg.svd(A, full_matrices=False)

if 0:
    ranks = [i for i in range(1, len(s) + 1)]

    plt.semilogy(ranks, s, "o-")
    plt.xlabel("Rank")
    plt.ylabel("Singular value")
    plt.show()

if 0:
    for k in [1, 5, 20, 50] :
        Ak = np.zeros_like(A)
        for i in range(0, k) :
            Ak += s[i] * np.outer(U[:, i], Vt[i, :])
        #plt.imshow(Ak, cmap="gray", vmin=0, vmax=255)
        #plt.axis("off")
        #plt.show()
        #print(np.linalg.norm(A - Ak))
        #print(np.linalg.norm(s[k:]))
        n, m = A.shape
        print(k * (m + n + 1) / (m * n))

print(np.linalg.norm(A, 2))
print(s[0])

print(np.linalg.norm(A, 'fro'))
print(np.linalg.norm(s))    