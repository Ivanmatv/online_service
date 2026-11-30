class BetaFunction:
    def __init__(self, name: str):
        self.__name = name
        self.__function: str = ""

    def add_new_functions(self, function: str) -> None:
        self.__function = function

    def get_function(self) -> str:
        return self.__function
