from online_service.service import Service
from user import User


class Subscription:
    def __init__(self):
        self.__clients: dict = {}
        self.__USER_TYPES = ["FREE", "STANDARD", "PREMIUM"]

    def add_client(self, service: Service, client: User, user_type: str) -> None:
        service_name = service.get_name()

        if service_name not in self.__clients:
            print(f"Такого - {service} - сервиса нет")
            return

        if user_type not in self.__clients[service_name]:
            print(f"Такого - {user_type} - нет в сервисе")
            return

        self.__clients[service_name][user_type].append(client)

    def get_clients(self, service: Service, user_type: str) -> list:
        clients = []
        service_name = service.get_name()

        if service_name not in self.__clients:
            print(f"Такого - {service} - сервиса нет")
            return clients

        if user_type not in self.__clients[service_name]:
            print(f"Такого - {user_type} - нет в сервисе")
            return clients

        clients = self.__clients[service_name][user_type]

        return clients

    def get_clients_count(self, service: Service, user_type: str) -> int:
        clients_count = 0

        service_name = service.get_name()
        if service_name not in self.__clients:
            print(f"Такого - {service_name} - сервиса нет")
            return clients_count

        if user_type not in self.__clients[service_name]:
            print(f"Такого - {user_type} - нет в сервисе")
            return clients_count

        service = self.__clients[service_name]
        clients = service[user_type]
        clients_count = len(clients)

        return clients_count

    def get_premium_client(self, service: Service) -> list:
        PREMIUM_USER_TYPE = "PREMIUM"
        service_name = service.get_name()
        service = self.__clients[service_name]
        premium_clients = service[PREMIUM_USER_TYPE]

        return premium_clients

    def add_service(self, service: Service) -> None:
        if service not in self.__clients:
            self.__clients[service][self.__USER_TYPES] = dict()
        else:
            print(f"Такой - {service} - сервис уже есть ")