"""Compare plusieurs diamètres pour le tronçon le plus pénalisant du réseau."""

import fonctions as fc
from main import DEBIT, DENIVELE, DOSSIER, RENDEMENT, RHO, calculer_troncon, lire_reseau

DIAMETRES_MM = [40, 50, 65, 80, 100, 125]


def perte_totale(troncon):
    r = calculer_troncon(troncon, DEBIT)
    return r["lineaire_m"] + r["singuliere_m"]


def main():
    reseau = lire_reseau(DOSSIER / "donnees" / "reseau.csv")
    critique = max(reseau, key=perte_totale)
    autres = sum(perte_totale(t) for t in reseau if t is not critique)

    print(f"Tronçon étudié : {critique['nom']}\n")
    print(f"{'D (mm)':>7}{'V (m/s)':>10}{'Pertes (m)':>12}{'Puissance (W)':>15}")
    for d in DIAMETRES_MM:
        essai = {**critique, "diametre": d / 1000}
        perte = perte_totale(essai)
        p = fc.puissance_pompe(RHO, DEBIT, DENIVELE + autres + perte, RENDEMENT)
        print(f"{d:>7}{fc.vitesse(DEBIT, d / 1000):>10.2f}{perte:>12.2f}{p:>15.0f}")


if __name__ == "__main__":
    main()
