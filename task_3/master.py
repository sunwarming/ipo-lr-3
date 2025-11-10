#Ввод дня и месяца
day = int(input("Введите день: "))
month = int(input("Введите месяц: "))

#Определение времени года
if (month == 12 and day >= 1) or (month == 2) or (month == 3 and day < 1):
    print("Зима")
elif (month == 3 and day >= 1) or (month == 4) or (month == 5) or (month == 6 and day < 1):
    print("Весна")
elif (month == 6 and day >= 1) or (month == 7) or (month == 8) or (month == 9 and day < 1):
    print("Лето")
else:
    print("Осень")