from datetime import datetime, timedelta

from user import User
from service import Service
from subscription import Subscription


class PremiumSubscription(Subscription):
    def __init__(self, service: Service, user: User, end_date: datetime):
        super().__init__(service, user)
        self.__end_date = end_date + timedelta(days=10)
