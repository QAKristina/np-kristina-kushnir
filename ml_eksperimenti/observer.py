from abc import ABC, abstractmethod


class TrainingObserver(ABC):
    @abstractmethod
    def update(self, message):
        pass


class ConsoleObserver(TrainingObserver):
    def update(self, message):
        print(message)


class TrainingNotifier:
    def __init__(self):
        self.observers = []

    def add_observer(self, observer):
        self.observers.append(observer)

    def notify(self, message):
        for observer in self.observers:
            observer.update(message)
