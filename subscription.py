from user import User


class Subscription:
    def __init__(self):
        self.__clients: dict = {}

    def add_client(self, client: User, user_type: str) -> None:
        USER_TYPES = ["FREE", "STANDARD", "PREMIUM"]

        if user_type in USER_TYPES:
            if client not in self.__clients[user_type]:
                self.__clients[user_type] = client
            else:
                client_name = client.get_name()
                print(f"Клиент {client_name} уже подписан")
        else:
            print("Нет такого типа ")

    def get_clients(self) -> dict:
        return self.__clients
