from src.predict import predict


def test_predict_classe_valide():
    # Prédit pour une fleur de référence (setosa)
    result = predict([5.1, 3.5, 1.4, 0.2])
    # Vérifie que la classe renvoyée est bien 0, 1 ou 2
    assert result in [0, 1, 2]