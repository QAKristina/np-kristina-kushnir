from experiment import MLExperiment
from factory import ModelFactory
from strategy import MAEStrategy, MSEStrategy
from observer import TrainingNotifier, ConsoleObserver


class EnergyExperiment(MLExperiment):

    def __init__(self, model_type, metric):
        self.model = ModelFactory.create_model(model_type)
        self.metric = metric

        self.notifier = TrainingNotifier()
        self.notifier.add_observer(ConsoleObserver())

    def prepare_data(self):
        self.X_train = [[10], [15], [20], [25], [30]]
        self.y_train = [100, 120, 150, 170, 200]

        self.X_test = [[12], [22]]
        self.y_test = [110, 160]

        print("Podaci su pripremljeni")

    def train(self):
        self.notifier.notify("Pocetak treniranja")
        self.model.fit(self.X_train, self.y_train)
        self.notifier.notify("Treniranje je zavrseno")

    def evaluate(self):
        predictions = self.model.predict(self.X_test)
        result = self.metric.calculate(self.y_test, predictions)
        print(f"Rezultat evaluacije: {result:.4f}")


def main():
    print("Mini projekat 2 - ML eksperimenti")
    print("Predvidjanje potrosnje elektricne energije")

    experiment1 = EnergyExperiment("linear", MAEStrategy())
    experiment1.run()

    experiment2 = EnergyExperiment("tree", MSEStrategy())
    experiment2.run()

    experiment3 = EnergyExperiment("knn", MAEStrategy())
    experiment3.run()


if __name__ == "__main__":
    main()
