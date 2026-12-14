def month_to_season(set_month):
    if set_month in [12, 1, 2]:
        return "Зима"
    elif set_month in [3, 4, 5]:
        return "Весна"
    elif set_month in [6, 7, 8]:
        return "Лето"
    elif set_month in [9, 10, 11]:
        return "Осень"
    else:
        return "Неверный номер месяца"


set_month = int(input("Введите номер месяца (1-12): "))
print(month_to_season(set_month))
