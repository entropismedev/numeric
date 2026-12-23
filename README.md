# Calcul des pertes de charge d'un réseau hydraulique

Auteur : Quentin Hermant QHgote, 2eme année 

## Contexte

Une pompe transfère de l'eau à 20 °C entre deux réservoirs, à travers quatre
tronçons de conduite en acier. Pour choisir la pompe, il faut connaître les
pertes de charge du réseau. Le cas étudié est fictif : les données ont été
choisies pour l'exercice.

## Objectifs

- Calculer les pertes de charge linéaires et singulières de chaque tronçon.
- En déduire la hauteur manométrique et la puissance de la pompe.
- Étudier l'influence du diamètre sur la puissance.
- Suivre le développement du projet avec Git et GitHub.

## Fonctionnalités réalisées

- Lecture du réseau depuis un fichier CSV modifiable.
- Calcul de la vitesse, du nombre de Reynolds et du régime d'écoulement.
- Coefficient de frottement : 64/Re en laminaire, équation de Colebrook sinon.
- Export des résultats en CSV.
- Comparaison de plusieurs diamètres pour le tronçon le plus pénalisant.
- Tests des fonctions de calcul.

## Technologies utilisées

- Python 3 (bibliothèque standard uniquement, rien à installer)
- Git et GitHub

## Utilisation

```
python main.py
python etude_diametre.py
python -m unittest
```

## Organisation

| Fichier | Rôle |
|---|---|
| `donnees/reseau.csv` | Caractéristiques des tronçons |
| `fonctions.py` | Formules de calcul |
| `main.py` | Calcul complet du réseau |
| `etude_diametre.py` | Comparaison des diamètres |
| `test_fonctions.py` | Tests |
| `resultats/resultats.csv` | Résultats produits par `main.py` |

## Hypothèses

| Grandeur | Valeur |
|---|---|
| Débit | 12 m³/h |
| Masse volumique | 998 kg/m³ |
| Viscosité dynamique | 1,002 × 10⁻³ Pa·s |
| Rugosité de l'acier | 0,045 mm |
| Dénivelé | 8 m |
| Rendement de la pompe | 0,65 |

## Résultats

| Tronçon | Vitesse (m/s) | Reynolds | Pertes linéaires (m) | Pertes singulières (m) |
|---|---|---|---|---|
| Aspiration (DN 80) | 0,66 | 52 840 | 0,04 | 0,06 |
| Refoulement (DN 65) | 1,00 | 65 034 | 0,79 | 0,22 |
| Distribution (DN 50) | 1,70 | 84 544 | 1,96 | 0,53 |
| Raccordement (DN 65) | 1,00 | 65 034 | 0,21 | 0,09 |

- Pertes de charge totales : 3,89 m
- Hauteur manométrique : 11,89 m
- Puissance absorbée : 597 W

La distribution représente environ 64 % des pertes. Passer ce tronçon de
50 à 65 mm réduit la puissance à 508 W, soit environ 15 % de moins. Au-delà
de 65 mm, le gain devient faible.
