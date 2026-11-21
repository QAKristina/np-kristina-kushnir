from abc import ABC, abstractmethod
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.metrics import accuracy_score


class MetricStrategy(ABC):
    @abstractmethod
    def calculate(self, y_true, y_pred):
        pass


class MAEStrategy(MetricStrategy):
    def calculate(self, y_true, y_pred):
        return mean_absolute_error(y_true, y_pred)


class MSEStrategy(MetricStrategy):
    def calculate(self, y_true, y_pred):
        return mean_squared_error(y_true, y_pred)


class AccuracyStrategy(MetricStrategy):
    def calculate(self, y_true, y_pred):
        return accuracy_score(y_true, y_pred)
