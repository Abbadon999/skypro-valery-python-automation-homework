from address import Address
from mailing import Mailing

to_address = Address("125009", "Москва", "ул. Тверская", "12", "45")
from_address = Address("191186",
                       "Санкт-Петербург",
                       "Невский проспект",
                       "28",
                       "24")
mailing = Mailing(to_address, from_address, 450, "BBX004928174")

print(f"Отправление {mailing.track} из "
      f"{mailing.from_address.postal_code}, "
      f"{mailing.from_address.city}, "
      f"{mailing.from_address.street}, "
      f"{mailing.from_address.house} - "
      f"{mailing.from_address.apartment} в "
      f"{mailing.to_address.postal_code}, "
      f"{mailing.to_address.city}, "
      f"{mailing.to_address.street}, "
      f"{mailing.to_address.house} - "
      f"{mailing.to_address.apartment}. "
      f"Стоимость {mailing.cost} рублей.")
