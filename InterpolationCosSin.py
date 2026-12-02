import numpy as np


def InterpolationCosSin(x_interpolation, y_interpolation, n_points):
    """Calcule les coefficients trigonométriques et les points du tracé"""
    m = len(x_interpolation)
    if m != len(y_interpolation) or m % 2 == 0:
        raise ValueError("Les vecteurs x et y doivent avoir la même longueur impaire.")
    if n_points < 2:
        raise ValueError("Il faut au moins deux points pour tracer la courbe.")

    # Avec 2k + 1 coefficients
    k = (m - 1) // 2
    t = np.arange(m) * (2 * np.pi / m)
    t_courbe = np.linspace(0, 2 * np.pi, n_points)

    #première colonne
    A = np.ones((m, 2 * k + 1))
    A_courbe = np.ones((n_points, 2 * k + 1))

    for n in range(1, k + 1):
        A[:, 2 * n - 1] = np.cos(n * t)
        A[:, 2 * n] = np.sin(n * t)
        A_courbe[:, 2 * n - 1] = np.cos(n * t_courbe)
        A_courbe[:, 2 * n] = np.sin(n * t_courbe)

    alpha = np.linalg.solve(A, x_interpolation)
    beta = np.linalg.solve(A, y_interpolation)

    x_courbe = A_courbe @ alpha
    y_courbe = A_courbe @ beta
    return x_courbe, y_courbe, alpha, beta
