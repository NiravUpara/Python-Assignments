# 3) Display your age in years, months and days

from datetime import date

today = date.today()

year = int(input("Enter birth year (YYYY): "))
month = int(input("Enter birth month (1-12): "))
day = int(input("Enter birth day (1-31): "))

birth_date = date(year, month, day)

delta = today - birth_date

years = delta.days // 365
months = (delta.days % 365) // 30
days = (delta.days % 365) % 30

print(f"Your age is {years} years, {months} months, and {days} days.")


