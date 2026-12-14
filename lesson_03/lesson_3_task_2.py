from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 15", "+79001112233"),
    Smartphone("Samsung", "Galaxy S24 Ultra", "+79112223344"),
    Smartphone("Xiaomi", "14 Pro", "+79263334455"),
    Smartphone("Google", "Pixel 8", "+79034445566"),
    Smartphone("Nothing", "Phone (2)", "+79995556677"),
]

for n in catalog:
    print(f"{n.phone_brand} - {n.phone_model}. {n.phone_number}")
