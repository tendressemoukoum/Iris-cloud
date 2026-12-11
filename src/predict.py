# Importe sys pour lire les valeurs tapées dans le terminal
import sys
# Importe joblib pour charger le modèle sauvegardé
import joblib

# Noms des espèces : la position dans la liste = numéro de classe (0, 1, 2)
noms = ["setosa", "versicolor", "virginica"]


def predict(values):
    """Prédit la classe d'une fleur à partir de 4 mesures en cm.
    Entrée : liste de 4 nombres. Sortie : 0, 1 ou 2."""
    # Charge le modèle entraîné par train.py
    model = joblib.load("models/iris.joblib")
    # Prédit sur une seule fleur et renvoie le numéro de classe
    return int(model.predict([values])[0])


# Ce bloc s'exécute seulement quand on lance le fichier directement
if __name__ == "__main__":
    # Convertit les textes tapés dans le terminal en nombres décimaux
    values = [float(a) for a in sys.argv[1:]]
    # Calcule la prédiction (0, 1 ou 2)
    result = predict(values)
    # Affiche le numéro et le nom de l'espèce
    print(result, noms[result])