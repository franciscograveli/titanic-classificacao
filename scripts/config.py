"""Valores comuns às soluções: mesma semente e mesma validação."""
from sklearn.model_selection import StratifiedKFold

SEMENTE = 42
ALVO = "Survived"
ID = "PassengerId"


def validacao():
    return StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMENTE)
