from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from ErreurInterpolation import ErreurInterpolation
from GraphiquesInterpolation import GraphiquesInterpolation
from InterpolationCosSin import InterpolationCosSin


def main():
    # Chercher les données dans le dossier
    dossier = Path(__file__).resolve().parent
    x1 = np.load(dossier / "x1_python.npy")
    y1 = np.load(dossier / "y1_python.npy")
    x2 = np.load(dossier / "x2_python.npy")
    y2 = np.load(dossier / "y2_python.npy")

    n_points = 1000
    x_courbe1, y_courbe1, alpha1, beta1 = InterpolationCosSin(x1, y1, n_points)
    x_courbe2, y_courbe2, alpha2, beta2 = InterpolationCosSin(x2, y2, n_points)

    # Produire les trois figures
    figures = GraphiquesInterpolation(x1, y1, x_courbe1, y_courbe1)
    dossier_figures = dossier / "figures"
    dossier_figures.mkdir(exist_ok=True)
    for numero, figure in enumerate(figures, start=1):
        figure.savefig(dossier_figures / f"figure_{numero}.png", dpi=300, bbox_inches="tight")

    # Comparer les coefficients
    erreur_alpha, erreur_beta = ErreurInterpolation(alpha1, beta1, alpha2, beta2)
    print(f"Écart maximal pour les coefficients alpha : {erreur_alpha.max():.6g}")
    print(f"Écart maximal pour les coefficients beta : {erreur_beta.max():.6g}")
    print(f"Les trois figures ont été enregistrées dans {dossier_figures}.")

    plt.show()


if __name__ == "__main__":
    main()