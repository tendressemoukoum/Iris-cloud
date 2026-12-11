# Bibliothèques utilisées
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


def load_data():
    """Charge le CSV brut (chemin relatif depuis la racine du projet)."""
    df = pd.read_csv("data/raw/iris.csv")
    # Supprime la colonne Id : elle ne sert pas à prédire
    if "Id" in df.columns:
        df = df.drop(columns=["Id"])
    return df


def main():
    df = load_data()
    # X = les 4 mesures, y = l'espèce transformée en nombres (0, 1, 2)
    X = df.drop(columns=["Species"]).values
    y = LabelEncoder().fit_transform(df["Species"])

    # Sépare 80 % pour entraîner et 20 % pour tester
    # random_state=42 : le tirage est identique pour tout le monde
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Pipeline : mise à l'échelle des données, puis modèle de classification
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=200)),
    ])
    # Entraînement uniquement sur les données d'entraînement
    pipeline.fit(X_train, y_train)

    # Évalue le modèle sur les données de test (jamais vues)
    accuracy = accuracy_score(y_test, pipeline.predict(X_test))
    print("Accuracy :", accuracy)

    # Crée le dossier models s'il n'existe pas, puis sauvegarde le modèle
    os.makedirs("models", exist_ok=True)
    joblib.dump(pipeline, "models/iris.joblib")


# Lance main() seulement si on exécute ce fichier directement
if __name__ == "__main__":
    main()