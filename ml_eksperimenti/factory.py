from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier


class ModelFactory:
    @staticmethod
    def create_model(model_type):
        if model_type == "linear":
            return LinearRegression()
        elif model_type == "tree":
            return DecisionTreeRegressor(random_state=42)
        elif model_type == "knn":
            return KNeighborsRegressor(n_neighbors=3)
        elif model_type == "iris_tree":
            return DecisionTreeClassifier(random_state=42)
        elif model_type == "iris_knn":
            return KNeighborsClassifier(n_neighbors=3)
        else:
            raise ValueError("Nepoznat tip modela")
