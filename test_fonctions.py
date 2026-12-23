"""Tests des fonctions de calcul. Lancer avec : python -m unittest"""

import math
import unittest

import fonctions as fc


class TestFonctions(unittest.TestCase):
    def test_vitesse(self):
        # Section de 1 m2 : la vitesse est égale au débit
        self.assertAlmostEqual(fc.vitesse(2, math.sqrt(4 / math.pi)), 2)

    def test_regimes(self):
        self.assertEqual(fc.regime(1000), "laminaire")
        self.assertEqual(fc.regime(3000), "transitoire")
        self.assertEqual(fc.regime(50000), "turbulent")

    def test_frottement_laminaire(self):
        self.assertAlmostEqual(fc.coefficient_frottement(1000, 0, 0.05), 0.064)

    def test_colebrook(self):
        # La solution trouvée doit vérifier l'équation de Colebrook
        re, eps, d = 1e5, 4.5e-5, 0.05
        f = fc.coefficient_frottement(re, eps, d)
        droite = -2 * math.log10(eps / (3.7 * d) + 2.51 / (re * math.sqrt(f)))
        self.assertAlmostEqual(1 / math.sqrt(f), droite, places=6)

    def test_puissance(self):
        self.assertAlmostEqual(fc.puissance_pompe(1000, 0.01, 10, 0.5), 1962)

    def test_valeurs_interdites(self):
        with self.assertRaises(ValueError):
            fc.vitesse(1, 0)
        with self.assertRaises(ValueError):
            fc.puissance_pompe(1000, 0.01, 10, 0)


if __name__ == "__main__":
    unittest.main()
