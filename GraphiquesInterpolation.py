import matplotlib.pyplot as plt


def GraphiquesInterpolation(x_interpolation, y_interpolation, x_courbe, y_courbe):
    """Prépare les trois figures demandées dans l'énoncé."""
    fig1, ax1 = plt.subplots()
    ax1.plot(x_interpolation, y_interpolation, "ro", fillstyle="none", markersize=3)
    ax1.set_title("Ensemble de points")

    fig2, ax2 = plt.subplots()
    ax2.plot(x_courbe, y_courbe, "b-")
    ax2.set_title("Courbe recherchée")

    fig3, ax3 = plt.subplots()
    ax3.plot(x_courbe, y_courbe, "b-")
    ax3.plot(x_interpolation, y_interpolation, "ro", fillstyle="none", markersize=3)
    ax3.set_title("Courbe recherchée avec l'ensemble de points")

    for ax in (ax1, ax2, ax3):
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_aspect("equal")

    return fig1, fig2, fig3

