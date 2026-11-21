from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

from experiment import MLExperiment
from factory import ModelFactory
from strategy import AccuracyStrategy
from observer import TrainingNotifier, ConsoleObserver


class IrisExperiment(MLExperiment):
    def __init__(self, model_type):
        self.model = ModelFactory.create_model(model_type)
        self.metric = AccuracyStrategy()

        self.notifier = TrainingNotifier()
        self.notifier.add_observer(ConsoleObserver())

    def prepare_data(self):
        iris = load_iris()

        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            iris.data,
            iris.target,
            test_size=0.2,
            random_state=42
        )

        print("Iris podaci su pripremljeni")

    def train(self):
        self.notifier.notify("Pocetak treniranja Iris modela")
        self.model.fit(self.X_train, self.y_train)
        self.notifier.notify("Treniranje Iris modela je zavrseno")

    def evaluate(self):
        predictions = self.model.predict(self.X_test)
        result = self.metric.calculate(self.y_test, predictions)
        print(f"Tacnost modela: {result:.4f}")


def main():
    print("Demonstracija na Iris skupu podataka")

    experiment1 = IrisExperiment("iris_tree")
    experiment1.run()

    experiment2 = IrisExperiment("iris_knn")
    experiment2.run()


if __name__ == "__main__":
    main()