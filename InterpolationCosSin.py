import numpy as np


def InterpolationCosSin(x_interpolation, y_interpolation, n_points):
    """coefficients trigonométriques et les points."""
    m = len(x_interpolation)
    if m == 0 or m != len(y_interpolation):
        raise ValueError("Les vecteurs x et y doivent avoir la même longueur non nulle.")
    if n_points < 2:
        raise ValueError("Il faut au moins deux points pour tracer la courbe.")

    # Nombre d'harmoniques qui comportent à la fois un cosinus et un sinus
    k = (m - 1) // 2
    t = np.arange(m) * (2 * np.pi / m)
    t_courbe = np.linspace(0, 2 * np.pi, n_points)

    #première colonne
    A = np.ones((m, m))
    A_courbe = np.ones((n_points, m))

    for n in range(1, k + 1):
        A[:, 2 * n - 1] = np.cos(n * t)
        A[:, 2 * n] = np.sin(n * t)
        A_courbe[:, 2 * n - 1] = np.cos(n * t_courbe)
        A_courbe[:, 2 * n] = np.sin(n * t_courbe)

    if m % 2 == 0:
        
        A[:, -1] = np.cos(n * t)
        A_courbe[:, -1] = np.cos(n * t_courbe)

    alpha = np.linalg.solve(A, x_interpolation)
    beta = np.linalg.solve(A, y_interpolation)

    x_courbe = A_courbe @ alpha
    y_courbe = A_courbe @ beta
    return x_courbe, y_courbe, alpha, beta

