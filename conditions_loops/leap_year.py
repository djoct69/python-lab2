# leap_year.py
year = int(input("Введіть рік: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Це високосний рік")
else:
    print("Це не високосний рік")
