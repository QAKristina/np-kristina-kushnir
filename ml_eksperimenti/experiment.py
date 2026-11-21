from abc import ABC, abstractmethod
from decorator import measure_time


class MLExperiment(ABC):

    @measure_time
    def run(self):
        self.prepare_data()
        self.train()
        self.evaluate()

    @abstractmethod
    def prepare_data(self):
        pass

    @abstractmethod
    def train(self):
        pass

    @abstractmethod
    def evaluate(self):
        pass
