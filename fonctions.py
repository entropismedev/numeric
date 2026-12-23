"""Fonctions de calcul des pertes de charge dans une conduite circulaire.

Toutes les grandeurs sont en unités SI.
"""

import math

G = 9.81  # accélération de la pesanteur (m/s2)


def vitesse(debit, diametre):
    """Vitesse moyenne (m/s) pour un débit (m3/s) et un diamètre (m)."""
    if diametre <= 0:
        raise ValueError("Le diamètre doit être strictement positif.")
    return 4 * debit / (math.pi * diametre**2)


def reynolds(rho, v, diametre, mu):
    """Nombre de Reynolds (sans dimension)."""
    return rho * v * diametre / mu


def regime(re):
    """Nom du régime d'écoulement."""
    if re < 2000:
        return "laminaire"
    if re < 4000:
        return "transitoire"
    return "turbulent"


def coefficient_frottement(re, rugosite, diametre):
    """Coefficient de perte de charge linéaire (Darcy).

    Laminaire : 64 / Re.
    Sinon : équation de Colebrook, résolue par point fixe sur x = 1/sqrt(f).
    Le régime transitoire est traité comme turbulent (choix prudent).
    """
    if re <= 0:
        raise ValueError("Le nombre de Reynolds doit être strictement positif.")
    if re < 2000:
        return 64 / re
    x = 7.0  # valeur de départ, soit f = 0,02 environ
    for _ in range(100):
        suivant = -2 * math.log10(rugosite / (3.7 * diametre) + 2.51 * x / re)
        if abs(suivant - x) < 1e-10:
            break
        x = suivant
    return 1 / suivant**2


def perte_lineaire(f, longueur, diametre, v):
    """Perte de charge linéaire (m), formule de Darcy-Weisbach."""
    return f * longueur / diametre * v**2 / (2 * G)


def perte_singuliere(k, v):
    """Perte de charge singulière (m), k = somme des coefficients."""
    return k * v**2 / (2 * G)


def puissance_pompe(rho, debit, hauteur, rendement):
    """Puissance absorbée par la pompe (W)."""
    if not 0 < rendement <= 1:
        raise ValueError("Le rendement doit être compris entre 0 et 1.")
    return rho * G * debit * hauteur / rendement
