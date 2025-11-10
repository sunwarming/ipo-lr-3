#Ввод чисел
x = float(input("Введите первое число: "))
y = float(input("Введите второе число: "))

#Проверка на равенство
if x == y:
 print("Числа равны")
else:
 min_number = x if x < y else y
 print(f"Наименьшее число: {min_number}")