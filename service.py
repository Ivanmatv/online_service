from beta_functions import BetaFunction


class Service:
    def __init__(self, name: str):
        self.__name = name
        self.__beta_functions = []
        self.__premium_users = []

    def get_name(self) -> str:
        return self.__name

    def add_beta_function(self, beta_function: BetaFunction) -> None:
        self.__beta_functions.append(beta_function)

    def get_beta_functions(self) -> list:
        return self.__beta_functions
