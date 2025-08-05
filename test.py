from ryanair import Ryanair
from datetime import datetime, timedelta

api = Ryanair(currency="PLN")  # Euro currency, so could also be GBP etc. also

tomorrow = datetime.today().date() + timedelta(days=1)
tomorrow_1 = tomorrow + timedelta(days=1)

trips = api.get_cheapest_return_flights("DUB", tomorrow, tomorrow, tomorrow_1, tomorrow_1)