# Mini projekat 2: mini okvir za ML eksperimente

## AI upiti

1. Za mini projekat „Predviđanje potrošnje električne energije“ u Pythonu implementiraj Factory obrazac za kreiranje ML modela koristeći biblioteku scikit-learn. Želim da mogu da biram između linearnog modela, stabla odlučivanja i kNN modela.
2. Implementiraj Strategy obrazac za izbor metrike evaluacije modela (MAE ili MSE) i Observer obrazac za praćenje procesa treniranja modela mašinskog učenja.
3. 
- Implementiraj Template Method obrazac za tok ML eksperimenta i Decorator za mjerenje vremena izvršavanja.
- Poveži postojeće obrasce Factory, Strategy, Observer, Template Method i Decorator u main.py. Dodaj klasu EnergyExperiment za predviđanje potrošnje električne energije, bez pravljenja dodatnog fajla.
4. 
- Dodaj demonstraciju na Iris skupu podataka u posebnom fajlu `iris_demo.py`, koristeći već implementirane obrasce Factory, Strategy, Observer, Template Method i Decorator iz priloženog projekta.
- Za moj projekat predviđanja potrošnje električne energije napiši 5 pytest testova za provjeru grešaka i graničnih slučajeva. Želim da provjerim šta se dešava kada kNN nema dovoljno podataka za predviđanje, kada se unese nepoznat tip modela, kada se broj ulaznih i izlaznih podataka ne poklapa, kada podaci sadrže NaN ili beskonačne vrijednosti i kada se evaluacija pokrene prije treniranja. Koristi postojeći kod projekta.
- Priložila sam svoj Python projekat. Napravi Mermaid dijagram klasa za njega. Prikaži klase, veze između njih i obrasce dizajna Factory, Strategy, Observer, Template Method i Decorator. Napiši kod dijagrama kako bih ga mogla ubaciti u README.md.

## Mermaid dijagram

```mermaid
classDiagram
    class ModelFactory {
        +create_model(model_type)
    }

    class MLExperiment {
        <<abstract>>
        +run()
        +prepare_data()
        +train()
        +evaluate()
    }

    class EnergyExperiment {
        +model
        +metric
        +notifier
        +prepare_data()
        +train()
        +evaluate()
    }

    class IrisExperiment {
        +model
        +metric
        +notifier
        +prepare_data()
        +train()
        +evaluate()
    }

    class MetricStrategy {
        <<abstract>>
        +calculate(y_true, y_pred)
    }

    class MAEStrategy {
        +calculate(y_true, y_pred)
    }

    class MSEStrategy {
        +calculate(y_true, y_pred)
    }

    class AccuracyStrategy {
        +calculate(y_true, y_pred)
    }

    class TrainingObserver {
        <<abstract>>
        +update(message)
    }

    class ConsoleObserver {
        +update(message)
    }

    class TrainingNotifier {
        +observers
        +add_observer(observer)
        +notify(message)
    }

    class measure_time {
        <<function>>
    }

    MLExperiment <|-- EnergyExperiment
    MLExperiment <|-- IrisExperiment

    MetricStrategy <|-- MAEStrategy
    MetricStrategy <|-- MSEStrategy
    MetricStrategy <|-- AccuracyStrategy

    TrainingObserver <|-- ConsoleObserver

    EnergyExperiment ..> ModelFactory : Factory
    IrisExperiment ..> ModelFactory : Factory

    EnergyExperiment --> MetricStrategy : Strategy
    IrisExperiment --> AccuracyStrategy : Strategy

    EnergyExperiment --> TrainingNotifier : Observer
    IrisExperiment --> TrainingNotifier : Observer

    TrainingNotifier o-- TrainingObserver : observers

    MLExperiment ..> measure_time : Decorator
```