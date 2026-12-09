from user import User
from service import Service
from subscription import Subscription


class FreeSubscription(Subscription):
    def __init__(self, service: Service, user: User):
        super().__init__(service, user)
