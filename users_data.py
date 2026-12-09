from datetime import datetime

from user import User
from service import Service
from free_subscription import FreeSubscription
from premium_subscription import PremiumSubscription
from standard_subscription import StandardSubscription


ivan = User(name="Иван")
igor = User(name="Игорь")
fedya = User(name="Федя")

xbox_live = Service("Xbox Live")

ivan_end_date = datetime(2026, 12, 31)
igor_end_date = datetime(2027, 12, 31)
fedya_end_date = datetime(2028, 12, 31)

ivan_free_user = FreeSubscription(service=xbox_live, user=ivan)
igor_free_user = FreeSubscription(service=xbox_live, user=igor)
fedya_free_user = FreeSubscription(service=xbox_live, user=fedya)

ivan_standard_user = StandardSubscription(service=xbox_live, user=ivan, end_date=ivan_end_date)
igor_standard_user = StandardSubscription(service=xbox_live, user=igor, end_date=igor_end_date)
fedya_standard_user = StandardSubscription(service=xbox_live, user=fedya, end_date=fedya_end_date)

ivan_premium_user = PremiumSubscription(service=xbox_live, user=ivan, end_date=ivan_end_date)
igor_premium_user = PremiumSubscription(service=xbox_live, user=igor, end_date=igor_end_date)
fedya_premium_user = PremiumSubscription(service=xbox_live, user=fedya, end_date=fedya_end_date)

free_users = [ivan_free_user, igor_free_user, fedya_free_user]
standard_users = [ivan_standard_user, igor_standard_user, fedya_standard_user]
premium_users = [ivan_premium_user, igor_premium_user, fedya_premium_user]

xbox_live_subscribes = [free_users, standard_users, premium_users]
