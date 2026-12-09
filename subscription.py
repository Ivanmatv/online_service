from datetime import datetime
from typing import Optional

from online_service.service import Service
from user import User


class Subscription:
    def __init__(
            self,
            service: Service,
            user: User,
            end_date: Optional[datetime] = None
    ):
        self.__user = user
        self.__service = service
        self.__start_date = datetime.now()
        self.__end_date = end_date

    def get_user(self) -> User:
        return self.__user

    def get_service(self) -> Service:
        return self.__service

    def get_start_date(self) -> datetime:
        return self.__start_date

    def get_end_date(self) -> datetime:
        return self.__end_date
