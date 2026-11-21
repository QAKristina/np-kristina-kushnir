import pytest

from sklearn.exceptions import NotFittedError
from factory import ModelFactory
from strategy import MAEStrategy
from main import EnergyExperiment


# 1. kNN nema dovoljno podataka za predvidjanje
def test_knn_nedovoljno_podataka():
    model = ModelFactory.create_model("knn")
    model.fit([[10], [20]], [100, 150])

    with pytest.raises(ValueError):
        model.predict([[15]])


# 2. Nepoznat tip modela
def test_nepoznat_tip_modela():
    with pytest.raises(ValueError, match="Nepoznat tip modela"):
        ModelFactory.create_model("nepoznat")


# 3. Razlicit broj ulaznih i izlaznih podataka
def test_nepoklapanje_broja_podataka():
    model = ModelFactory.create_model("linear")

    X = [[10], [20], [30]]
    y = [100, 150]

    with pytest.raises(ValueError):
        model.fit(X, y)


# 4. NaN i beskonacne vrijednosti
@pytest.mark.parametrize("neispravna_vrijednost", [
    float("nan"),
    float("inf"),
    float("-inf"),
])
def test_neispravne_vrijednosti(neispravna_vrijednost):
    model = ModelFactory.create_model("linear")

    X = [[10], [neispravna_vrijednost], [30]]
    y = [100, 150, 200]

    with pytest.raises(ValueError):
        model.fit(X, y)


# 5. Evaluacija prije treniranja
def test_evaluacija_prije_treniranja():
    experiment = EnergyExperiment("linear", MAEStrategy())
    experiment.prepare_data()

    with pytest.raises(NotFittedError):
        experiment.evaluate()
