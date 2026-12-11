# Iris Cloud

Objectif : prédire l'espèce d'une fleur Iris (setosa, versicolor, virginica) à partir de 4 mesures.

Prérequis : Python 3.12, Poetry.

Installation : poetry install --no--root 

Données : placer iris.csv (Kaggle) dans data/raw/

Entraînement : poetry run python -m src.train

Prédiction : poetry run python -m src.predict 5.1 3.5 1.4 0.2

Tests : poetry run python -m pytest


Prédiction: poetry run python -m src.predict 6.0 2.8 4.5 1.5

Résultat de la prédiction :
- 0 = Iris-setosa
- 1 = Iris-versicolor
- 2 = Iris-virginica

Exemples (4 mesures en cm : longueur sépale, largeur sépale, longueur pétale, largeur pétale) :
- 5.1 3.5 1.4 0.2 donne 0 (setosa)
- 6.0 2.8 4.5 1.5 donne 1 (versicolor)
- 6.5 3.0 5.5 2.0 donne 2 (virginica)

Limite : exercice pédagogique, non destiné à la production.