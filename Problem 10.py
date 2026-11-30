import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(67)
if 1:
    C = np.array([[3.0, 1.5], [1.5, 1.0]]) # covariance matrix
    X = rng.multivariate_normal([2, -1], C, size=500)

    N = X.shape[0]

    x_mean = sum(X[:,0])/N
    y_mean = sum(X[:,1])/N

    for i in range(N) :
        X[i, 0] -= x_mean
        X[i, 1] -= y_mean

    S = (X.T @ X) / N

    eigenval, eigenvec = np.linalg.eigh(S)

    U, s, Vt = np.linalg.svd(X)

    print(eigenvec)
    print(Vt)

    print(eigenval)
    print((s**2)/N)

    _, population_vec = np.linalg.eigh(C)
    print("Eigenvectors of S and C")
    print(eigenvec)
    print(population_vec)

    plt.scatter(*X.T, s=10, alpha=0.3)

    arrows = Vt.T * (s / np.sqrt(N))

    plt.quiver([0, 0], [0, 0], *arrows,
            angles="xy", scale_units="xy", scale=1,
            color=["tab:orange", "tab:red"], width=0.012)

    plt.axis("equal")

    print(eigenval[-1] / sum(eigenval)) # ~94.91%

    pc1 = eigenvec[:, -1]
    scores = X @ pc1

    projected = scores[:, None] * pc1
    plt.scatter(*projected.T, s=1, color="tab:green")
    plt.show()

    print(((projected - X)**2).sum(axis = 1).mean())
    print(eigenval[0])

if 0:
    X = rng.normal(size=(500, 2)) @ rng.normal(size=(2, 10))
    X = X + 0.05 * rng.normal(size=(500, 10)) # small noise
    X -= X.mean(axis=0)

    N = 500
    S = (X.T @ X) / N

    eigenval, eigenvec = np.linalg.eigh(S)

    print(eigenval)

    plt.plot(eigenval)
    plt.show()