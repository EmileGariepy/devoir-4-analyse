import numpy as np


def ErreurInterpolation(alpha1, beta1, alpha2, beta2):
    """Retourne les écarts absolus entre les coefficients"""
    taille_alpha = max(len(alpha1), len(alpha2))
    alpha1 = np.pad(alpha1, (0, taille_alpha - len(alpha1)))
    alpha2 = np.pad(alpha2, (0, taille_alpha - len(alpha2)))

    taille_beta = max(len(beta1), len(beta2))
    beta1 = np.pad(beta1, (0, taille_beta - len(beta1)))
    beta2 = np.pad(beta2, (0, taille_beta - len(beta2)))

    erreur_alpha = np.abs(alpha1 - alpha2)
    erreur_beta = np.abs(beta1 - beta2)
    return erreur_alpha, erreur_beta