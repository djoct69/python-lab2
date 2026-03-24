# simple_calculator.py
a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
op = input("Введіть операцію (+, -, *, /): ")
if op == '+':
    print("Результат:", a + b)
elif op == '-':
    print("Результат:", a - b)
elif op == '*':
    print("Результат:", a * b)
elif op == '/' and b != 0:
    print("Результат:", a / b)
else:
    print("Некоректна операція або ділення на нуль")
