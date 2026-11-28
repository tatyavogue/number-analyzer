num1 = int(input("Введи первое число: "))
num2 = int(input("Введи второе число: "))
result = num1 + num2
print("Сумма двух чисел:", result)
result2 = num1 - num2
print("Разность двух чисел:", result2)
result3 = num1 * num2
print("Произведение двух чисел:", result3)
result4 = num1 / num2
print("Частное двух чисел:", result4)
if num1 > num2:
    print(f"{num1} больше {num2}")
elif num2 > num1:
    print(f"{num2} больше {num1}")
else:
    print("Числа равны")

if num1 % 2 == 0:
    print(f"{num1} делится на 2")
else:
    print(f"{num1} не делится на 2")

if num2 % 2 == 0:
    print(f"{num2} делится на 2")
else:
    print(f"{num2} не делится на 2")