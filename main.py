from service import Service
from users_data import xbox_live_subscribes, premium_users


xbox_live = Service("Xbox Live")
psn = Service("PSN")


def get_users_count(subscribes: list) -> int:
    users_count = 0

    for groups_subscribes in subscribes:
        for _ in groups_subscribes:
            users_count += 1

    return users_count

def show_users(subscribes: list, service: Service) -> None:
    service_name = service.get_name()
    users_count = get_users_count(subscribes)

    print(f"Сервис '{service_name}' содержит количество клиентов {users_count}:")
    for groups_subscribes in subscribes:
        for subscribe in groups_subscribes:
            user = subscribe.get_user()
            user_name = user.get_name()
            print(f" - {user_name}")
