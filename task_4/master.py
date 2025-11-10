#Ввод трех чисел
x = float(input("Введите первое число: "))
y = float(input("Введите второе число: "))
z = float(input("Введите третье число: "))

#Определение наибольшего числа
if x >= y:
    if x >= z:
        max_number = x
    else:
        max_number = z
else:
 if y >= z:
    max_number = y
 else:
    max_number = z 
    
    #Выведение результата
    print(f"Наибольшее число: {max_number}")