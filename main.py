"""Calcule les pertes de charge du réseau et la puissance de la pompe."""

import csv
from pathlib import Path

import fonctions as fc

DOSSIER = Path(__file__).parent

# Hypothèses de l'étude
RHO = 998.0            # masse volumique de l'eau à 20 °C (kg/m3)
MU = 1.002e-3          # viscosité dynamique de l'eau à 20 °C (Pa.s)
DEBIT = 12 / 3600      # 12 m3/h, converti en m3/s
DENIVELE = 8.0         # hauteur entre les deux réservoirs (m)
RENDEMENT = 0.65       # rendement global de la pompe


def lire_reseau(chemin):
    """Lit les tronçons du réseau et convertit les mm en m."""
    with open(chemin, encoding="utf-8", newline="") as fichier:
        return [
            {
                "nom": ligne["troncon"],
                "longueur": float(ligne["longueur_m"]),
                "diametre": float(ligne["diametre_mm"]) / 1000,
                "rugosite": float(ligne["rugosite_mm"]) / 1000,
                "k": float(ligne["somme_k"]),
            }
            for ligne in csv.DictReader(fichier, delimiter=";")
        ]


def calculer_troncon(t, debit):
    """Renvoie les résultats de calcul d'un tronçon."""
    v = fc.vitesse(debit, t["diametre"])
    re = fc.reynolds(RHO, v, t["diametre"], MU)
    f = fc.coefficient_frottement(re, t["rugosite"], t["diametre"])
    return {
        "troncon": t["nom"],
        "vitesse_m_s": v,
        "reynolds": re,
        "regime": fc.regime(re),
        "f": f,
        "lineaire_m": fc.perte_lineaire(f, t["longueur"], t["diametre"], v),
        "singuliere_m": fc.perte_singuliere(t["k"], v),
    }


def main():
    reseau = lire_reseau(DOSSIER / "donnees" / "reseau.csv")
    resultats = [calculer_troncon(t, DEBIT) for t in reseau]

    print(f"Débit : {DEBIT * 3600:.1f} m3/h\n")
    print(f"{'Tronçon':<14}{'V (m/s)':>9}{'Re':>9}{'f':>9}{'Lin. (m)':>10}{'Sing. (m)':>11}  Régime")
    for r in resultats:
        print(
            f"{r['troncon']:<14}{r['vitesse_m_s']:>9.2f}{r['reynolds']:>9.0f}"
            f"{r['f']:>9.4f}{r['lineaire_m']:>10.2f}{r['singuliere_m']:>11.2f}  {r['regime']}"
        )

    pertes = sum(r["lineaire_m"] + r["singuliere_m"] for r in resultats)
    hauteur = DENIVELE + pertes
    puissance = fc.puissance_pompe(RHO, DEBIT, hauteur, RENDEMENT)
    print(f"\nPertes de charge totales : {pertes:.2f} m")
    print(f"Hauteur manométrique     : {hauteur:.2f} m")
    print(f"Puissance absorbée       : {puissance:.0f} W")

    sortie = DOSSIER / "resultats"
    sortie.mkdir(exist_ok=True)
    with open(sortie / "resultats.csv", "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=resultats[0].keys(), delimiter=";")
        ecrivain.writeheader()
        for r in resultats:
            ecrivain.writerow(
                {c: round(x, 4) if isinstance(x, float) else x for c, x in r.items()}
            )
    print("\nRésultats enregistrés dans resultats/resultats.csv")


if __name__ == "__main__":
    main()
