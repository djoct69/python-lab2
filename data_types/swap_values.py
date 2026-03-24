# swap_values.py
a = int(input("Введіть перше число: "))
b = int(input("Введіть друге число: "))
a, b = b, a
print("Після обміну: a =", a, ", b =", b)
